"""Deletion boundaries, release races and headroom on the small shared host."""
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from deploy.image_housekeeping import (
    GIB, SOURCE, cleanup, cleanup_plan, is_app_image, maintenance_lock, save_pins, space_budget, validate_pins,
)


NOW = datetime(2026, 12, 7, tzinfo=timezone.utc)


def image(number, *, age=10, refs=None, source=SOURCE):
    return {'Id': 'sha256:' + format(number, '064x'),
            'Created': (NOW - timedelta(days=age)).isoformat(),
            'RepoTags': refs if refs is not None else ['jsk-savings:release-' + str(number)],
            'RepoDigests': [], 'Config': {'Labels': {
                'org.opencontainers.image.source': source,
                'org.opencontainers.image.revision': format(number, '040x')}}}


def container(img, *, name='jsk-savings-web-1', running=True):
    return {'Id': 'container-' + name, 'Name': '/' + name, 'Image': img['Id'],
            'State': {'Running': running, 'Health': {'Status': 'healthy'}}}


class Docker:
    def __init__(self, images, containers):
        self.images, self.containers = deepcopy(images), deepcopy(containers)
        self.commands = []
        self.before_recheck = None
        self.refuse = False

    def __call__(self, *args):
        self.commands.append(args)
        if args[:2] == ('image', 'ls'):
            if self.before_recheck and len(self.commands) > 4:
                fn, self.before_recheck = self.before_recheck, None
                fn(self)
            return '\n'.join(i['Id'] for i in self.images)
        if args[:2] == ('container', 'ls'):
            return '\n'.join(c['Id'] for c in self.containers)
        if args[:2] == ('image', 'inspect'):
            return json.dumps([i for i in self.images if i['Id'] in args[2:]])
        if args[:2] == ('container', 'inspect'):
            return json.dumps(self.containers)
        if args[:2] == ('image', 'rm'):
            if self.refuse:
                raise RuntimeError('docker_command_failed')
            assert args[2] == '--no-prune' and len(args) == 4
            self.images = [i for i in self.images if i['Id'] != args[-1]]
            return ''
        raise AssertionError('Unexpected Docker operation')


class ImageHousekeepingTests(unittest.TestCase):
    def setUp(self):
        self.current, self.rollback, self.old = image(1), image(2), image(3)
        self.images = [self.current, self.rollback, self.old]
        self.containers = [container(self.current)]
        self.pins = {'schema': 1, 'current': self.current['Id'], 'rollback': self.rollback['Id'],
                     'candidate': '', 'preserve': [], 'reason': 'Reviewed release pins',
                     'recorded_at': NOW.isoformat()}

    def plan(self):
        return cleanup_plan(self.images, self.containers, self.pins, now=NOW)

    def test_only_old_unpinned_app_is_removed_and_default_is_read_only(self):
        run = Docker(self.images, self.containers)
        self.assertEqual(cleanup(self.pins, run=run, now=NOW)['candidates'], [self.old['Id']])
        self.assertFalse(any(c[:2] == ('image', 'rm') for c in run.commands))
        result = cleanup(self.pins, apply=True, run=run, now=NOW)
        self.assertEqual(result['removed'], [self.old['Id']])
        self.assertEqual({i['Id'] for i in run.images}, {self.current['Id'], self.rollback['Id']})
        self.assertTrue(all(c[:2] in {('image', 'ls'), ('container', 'ls'), ('image', 'inspect'),
                                     ('container', 'inspect'), ('image', 'rm')} for c in run.commands))

    def test_candidate_digest_pin_preserves_image_before_and_after_pull(self):
        digest = 'ghcr.io/rajeshr188/jsk-savings@sha256:' + 'a' * 64
        self.pins['candidate'] = digest
        self.assertEqual(self.plan(), [self.old['Id']])  # Not pulled yet.
        self.old['RepoDigests'] = [digest]
        self.assertEqual(self.plan(), [])

    def test_extra_recovery_pin_and_stopped_other_project_container_are_preserved(self):
        self.pins['preserve'] = [self.old['Id']]
        self.assertEqual(self.plan(), [])
        self.pins['preserve'] = []
        self.containers.append(container(self.old, name='unrelated-stopped', running=False))
        self.assertEqual(self.plan(), [])

    def test_post_release_stale_pins_and_missing_rollback_fail_closed(self):
        self.containers = [container(self.old)]
        with self.assertRaisesMessage(ValueError, 'update_pins'):
            self.plan()
        self.containers = [container(self.current)]
        self.images.remove(self.rollback)
        with self.assertRaisesMessage(ValueError, 'recovery_image_missing'):
            self.plan()

    def test_missing_unhealthy_or_stopped_live_web_refuses_cleanup(self):
        for containers in [[], [container(self.current, running=False)],
                           [container(self.current), container(self.current)]]:
            with self.subTest(containers=containers), self.assertRaises(ValueError):
                cleanup_plan(self.images, containers, self.pins, now=NOW)
        self.containers[0]['State']['Health']['Status'] = 'unhealthy'
        with self.assertRaises(ValueError):
            self.plan()

    def test_unrelated_labels_shared_aliases_and_database_proxy_images_are_not_candidates(self):
        for extra in [image(4, source='https://github.com/someone/else'),
                      image(5, refs=['postgres:18.6']), image(6, refs=['caddy:2.11.4']),
                      image(7, refs=['jsk-savings:old', 'another-project:shared'])]:
            self.assertFalse(is_app_image(extra))
            self.images.append(extra)
        self.assertEqual(self.plan(), [self.old['Id']])

    def test_dangling_image_needs_source_and_revision_and_recent_or_future_image_is_kept(self):
        self.old['RepoTags'] = []
        self.assertEqual(self.plan(), [self.old['Id']])
        self.old['Config']['Labels'].pop('org.opencontainers.image.revision')
        self.assertEqual(self.plan(), [])
        for age in [6, -1]:
            self.images = [self.current, self.rollback, image(4, age=age)]
            self.assertEqual(self.plan(), [])

    def test_each_removal_rechecks_new_container_use_and_shared_aliases(self):
        for mutate in [lambda d: d.containers.append(container(d.images[-1], name='new-user')),
                       lambda d: d.images[-1]['RepoTags'].append('other-project:shared')]:
            run = Docker(self.images, self.containers)
            run.before_recheck = mutate
            result = cleanup(self.pins, apply=True, run=run, now=NOW)
            self.assertEqual(result['removed'], [])
            self.assertEqual(result['skipped'], [self.old['Id']])

    def test_docker_refusal_never_retries_with_force(self):
        run = Docker(self.images, self.containers)
        run.refuse = True
        result = cleanup(self.pins, apply=True, run=run, now=NOW)
        self.assertEqual(result['skipped'], [self.old['Id']])
        self.assertFalse(any('--force' in c for c in run.commands))

    def test_automatic_batch_is_bounded(self):
        self.images.extend(image(n) for n in range(10, 50))
        self.assertEqual(len(self.plan()), 20)

    def test_mutable_or_malformed_pins_refuse_deletion(self):
        for key, value in [('candidate', 'jsk-savings:latest'), ('rollback', 'sha256:abc'),
                           ('preserve', ['postgres:latest']), ('schema', 2), ('reason', '')]:
            pins = self.pins | {key: value}
            with self.subTest(key=key), self.assertRaises((ValueError, TypeError)):
                validate_pins(pins)

    def test_recovery_pins_are_saved_atomically_and_not_through_symlinks(self):
        run = Docker(self.images, self.containers)
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'pins.json'
            saved = save_pins(path, rollback=self.rollback['Id'], candidate='', preserve=[],
                              reason='Reviewed compatible rollback', run=run)
            self.assertEqual(json.loads(path.read_text()), saved)
            self.assertEqual(list(Path(tmp).iterdir()), [path])
            with self.assertRaises(ValueError):
                save_pins(path, rollback='jsk-savings:latest', candidate='', preserve=[], reason='No', run=run)
            self.assertEqual(json.loads(path.read_text()), saved)

    def test_space_check_reserves_image_scratch_before_preserving_floor(self):
        usage = SimpleNamespace(total=25 * GIB, free=8 * GIB)
        self.assertEqual(space_budget(usage, required_bytes=2 * GIB,
            free_inodes=100, total_inodes=1000)['reserved_bytes'], 2 * GIB)
        with self.assertRaisesMessage(ValueError, 'disk_headroom'):
            space_budget(usage, required_bytes=5 * GIB, free_inodes=100, total_inodes=1000)
        with self.assertRaisesMessage(ValueError, 'inode_headroom'):
            space_budget(usage, required_bytes=0, free_inodes=99, total_inodes=1000)
        with self.assertRaises(ValueError):
            space_budget(usage, required_bytes=-1, free_inodes=100, total_inodes=1000)

    @unittest.skipUnless(os.name == 'posix', 'Native production lock and symlink semantics')
    def test_native_shared_lock_refuses_overlap_and_releases_on_error(self):
        with TemporaryDirectory() as tmp:
            path = str(Path(tmp) / 'jobs.lock')
            with maintenance_lock(path):
                with patch('deploy.image_housekeeping.time.monotonic', side_effect=[0, 16]):
                    with self.assertRaisesMessage(RuntimeError, 'lock_busy'):
                        with maintenance_lock(path):
                            self.fail('Overlapping maintenance must not start')
            with self.assertRaises(RuntimeError):
                with maintenance_lock(path):
                    raise RuntimeError('simulated operation failure')
            with maintenance_lock(path):
                pass

    @unittest.skipUnless(os.name == 'posix', 'Native protected file semantics')
    def test_native_pin_file_mode_and_symlink_refusal(self):
        run = Docker(self.images, self.containers)
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'pins.json'
            save_pins(path, rollback=self.rollback['Id'], candidate='', preserve=[], reason='Reviewed', run=run)
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)
            link = Path(tmp) / 'link.json'
            link.symlink_to(path)
            before = path.read_bytes()
            with self.assertRaises(ValueError):
                save_pins(link, rollback=self.rollback['Id'], candidate='', preserve=[], reason='No', run=run)
            self.assertEqual(path.read_bytes(), before)

    # unittest.TestCase has assertRaisesRegex rather than Django's convenience helper.
    assertRaisesMessage = unittest.TestCase.assertRaisesRegex
