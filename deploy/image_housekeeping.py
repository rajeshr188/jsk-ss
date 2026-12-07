"""Bounded JSK image retention and pre-pull disk checks; never prune volumes/backups."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time


GIB = 1024 ** 3
WEB = 'jsk-savings-web-1'
REPOSITORIES = {'ghcr.io/rajeshr188/jsk-savings', 'jsk-savings'}
SOURCE = 'https://github.com/rajeshr188/jsk-ss'
IMAGE_ID = re.compile(r'sha256:[0-9a-f]{64}\Z')
REFERENCE = re.compile(r'(?:[^\s@]+@)?sha256:[0-9a-f]{64}\Z')


def docker(*args):
    result = subprocess.run(['/usr/bin/docker', *args], capture_output=True,
                            text=True, timeout=300 if args[:2] == ('image', 'pull') else 40)
    if result.returncode:
        # Inspect output can contain environment secrets. Never echo subprocess output.
        raise RuntimeError('docker_command_failed')
    return result.stdout


def references(image):
    return {ref for ref in (image.get('RepoTags') or []) + (image.get('RepoDigests') or [])
            if ref not in ('<none>:<none>', '<none>@<none>')}


def repository(ref):
    return ref.split('@', 1)[0].rsplit(':', 1)[0] if '@' not in ref else ref.split('@', 1)[0]


def is_app_image(image):
    labels = image.get('Config', {}).get('Labels') or {}
    refs = references(image)
    # Untagged images are eligible only with JSK source AND revision provenance.
    # Any unrelated alias protects a shared image even if its JSK label matches.
    return (labels.get('org.opencontainers.image.source', '').removesuffix('.git') == SOURCE
            and bool(re.fullmatch(r'[0-9a-f]{40}', labels.get('org.opencontainers.image.revision', '')))
            and all(repository(ref) in REPOSITORIES for ref in refs))


def read_inventory(run=docker):
    ids = sorted(set(run('image', 'ls', '--quiet', '--no-trunc').split()))
    container_ids = sorted(set(run('container', 'ls', '--all', '--quiet', '--no-trunc').split()))
    images = json.loads(run('image', 'inspect', *ids)) if ids else []
    containers = json.loads(run('container', 'inspect', *container_ids)) if container_ids else []
    if {i['Id'] for i in images} != set(ids) or len(containers) != len(container_ids):
        raise ValueError('incomplete_inventory')
    if any(not IMAGE_ID.fullmatch(i['Id']) for i in images):
        raise ValueError('invalid_image_identity')
    return images, containers


def validate_pins(pins):
    if (set(pins) != {'schema', 'current', 'rollback', 'candidate', 'preserve', 'reason', 'recorded_at'}
            or pins['schema'] != 1 or not pins['reason'].strip()
            or not isinstance(pins['preserve'], list)):
        raise ValueError('invalid_pins')
    if not IMAGE_ID.fullmatch(pins['current']) or not IMAGE_ID.fullmatch(pins['rollback']):
        raise ValueError('pins_require_local_full_image_ids')
    if any(not REFERENCE.fullmatch(ref) for ref in pins['preserve'] + ([pins['candidate']] if pins['candidate'] else [])):
        raise ValueError('pins_require_immutable_references')
    return {pins['current'], pins['rollback'], *pins['preserve'], *([pins['candidate']] if pins['candidate'] else [])}


def current_web(containers):
    matches = [c for c in containers if c['Name'] == '/' + WEB]
    if len(matches) != 1 or not matches[0]['State']['Running'] or matches[0]['State'].get('Health', {}).get('Status') != 'healthy':
        raise ValueError('requires_healthy_running_web')
    return matches[0]['Image']


def cleanup_plan(images, containers, pins, *, now=None):
    keep = validate_pins(pins)
    if current_web(containers) != pins['current']:
        raise ValueError('update_pins_after_release_before_cleanup')
    available = {image['Id'] for image in images}
    if not {pins['current'], pins['rollback']} <= available:
        raise ValueError('required_recovery_image_missing')
    used = {container['Image'] for container in containers}  # Includes stopped containers and other projects.
    now = datetime.now(timezone.utc) if now is None else now
    candidates = []
    for image in images:
        image_id = image['Id']
        if image_id in used or image_id in keep or references(image) & keep or not is_app_image(image):
            continue
        # Docker can include nanosecond timestamps; fromisoformat accepts them.
        created = datetime.fromisoformat(image['Created'].replace('Z', '+00:00'))
        if created.tzinfo is None or (now - created).total_seconds() < 7 * 86400:
            continue
        candidates.append((created, image_id))
    return [image_id for _, image_id in sorted(candidates)[:20]]


def cleanup(pins, *, apply=False, run=docker, now=None):
    images, containers = read_inventory(run)
    plan = cleanup_plan(images, containers, pins, now=now)
    removed, skipped = [], []
    if apply:
        for image_id in plan:
            # Recheck every candidate, live baseline and every container before deletion.
            fresh_images, fresh_containers = read_inventory(run)
            if image_id not in cleanup_plan(fresh_images, fresh_containers, pins, now=now):
                skipped.append(image_id)
                continue
            try:
                run('image', 'rm', '--no-prune', image_id)  # Never --force; never remove ancestors.
            except RuntimeError:
                skipped.append(image_id)  # Docker refuses newly used or multiply tagged images.
                continue
            remaining, _ = read_inventory(run)
            if image_id in {i['Id'] for i in remaining}:
                skipped.append(image_id)
            else:
                removed.append(image_id)
    return {'mode': 'apply' if apply else 'dry-run', 'candidates': plan, 'removed': removed, 'skipped': skipped}


def space_budget(usage, *, required_bytes, free_inodes, total_inodes):
    if type(required_bytes) is not int or required_bytes < 0 or usage.total <= 0:
        raise ValueError('invalid_space_budget')
    floor = max(2 * GIB, (usage.total * 15 + 99) // 100)
    if usage.free - required_bytes < floor:
        raise ValueError('insufficient_disk_headroom')
    if total_inodes <= 0 or free_inodes * 100 < total_inodes * 10:
        raise ValueError('insufficient_inode_headroom')
    return {'free_bytes': usage.free, 'reserved_bytes': required_bytes, 'required_free_floor': floor}


def preflight(path, *, required_bytes):
    stats = os.statvfs(path)
    return space_budget(shutil.disk_usage(path), required_bytes=required_bytes,
                        free_inodes=stats.f_favail, total_inodes=stats.f_files)


@contextmanager
def maintenance_lock(path):
    import fcntl  # The production helper runs on Linux; pure planning/tests are portable.
    with open(path, 'a') as handle:
        deadline = time.monotonic() + 15
        while True:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise RuntimeError('maintenance_lock_busy') from None
                time.sleep(0.25)
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def save_pins(path, *, rollback, candidate, preserve, reason, run=docker):
    images, containers = read_inventory(run)
    current = current_web(containers)
    if not IMAGE_ID.fullmatch(rollback) or rollback not in {i['Id'] for i in images}:
        raise ValueError('rollback_requires_existing_full_image_id')
    pins = {'schema': 1, 'current': current, 'rollback': rollback, 'candidate': candidate,
            'preserve': preserve, 'reason': reason, 'recorded_at': datetime.now(timezone.utc).isoformat()}
    validate_pins(pins)
    if path.is_symlink():
        raise ValueError('pins_must_not_be_symlink')
    # State contains no credentials. Atomic mode-0600 replacement preserves a whole pin set.
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        try:
            os.chmod(temporary, 0o600)
            json.dump(pins, handle, indent=2)
            handle.flush()
            os.fsync(handle.fileno())
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)
    return pins


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lock', default='/run/jsk-maintenance/jobs.lock')
    commands = parser.add_subparsers(dest='command', required=True)
    for name in ('cleanup', 'pins', 'pull'):
        command = commands.add_parser(name)
        command.add_argument('--pins', type=Path, required=True)
        if name == 'cleanup':
            command.add_argument('--apply', action='store_true')
        elif name == 'pins':
            command.add_argument('--rollback', required=True)
            command.add_argument('--candidate', default='')
            command.add_argument('--preserve', action='append', default=[])
            command.add_argument('--reason', required=True)
        else:
            command.add_argument('--image', required=True)
            command.add_argument('--required-bytes', type=int, required=True)
            command.add_argument('--path', default='/var/lib/docker')
    check = commands.add_parser('preflight')
    check.add_argument('--path', default='/var/lib/docker')
    check.add_argument('--required-bytes', type=int, required=True)
    args = parser.parse_args()
    if args.command == 'preflight':
        print(json.dumps(preflight(args.path, required_bytes=args.required_bytes)))
        return
    with maintenance_lock(args.lock):
        if args.command == 'pins':
            save_pins(args.pins, rollback=args.rollback, candidate=args.candidate,
                      preserve=args.preserve, reason=args.reason)
            print('image_pins=recorded; operator must separately verify rollback compatibility')
            return
        if args.pins.is_symlink():
            raise ValueError('pins_must_not_be_symlink')
        pins = json.loads(args.pins.read_text(encoding='utf-8'))
        if args.command == 'cleanup':
            print(json.dumps(cleanup(pins, apply=args.apply)))
        else:
            if (args.required_bytes < 2 * GIB or not REFERENCE.fullmatch(args.image)
                    or '@' not in args.image or repository(args.image) not in REPOSITORIES
                    or pins['candidate'] != args.image):
                raise ValueError('pull_requires_pinned_candidate_and_at_least_2GiB_scratch_budget')
            images, containers = read_inventory()
            cleanup_plan(images, containers, pins)  # Validate current/rollback availability; no deletion.
            print(json.dumps(preflight(args.path, required_bytes=args.required_bytes)), flush=True)
            docker('image', 'pull', args.image)
            preflight(args.path, required_bytes=0)
            print('image_pull=complete; source/migration/health checks still required')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.TimeoutExpired):
        print('image_housekeeping=failed; inspect local policy/space/Docker status; no broad prune permitted', file=sys.stderr)
        raise SystemExit(1) from None
