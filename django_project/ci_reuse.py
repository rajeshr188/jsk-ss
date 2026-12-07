"""Reuse complete PR validation only for an identical, freshly merged Git tree.

Unavailable/expired/ambiguous evidence always falls back to the complete suite.
This never promotes a PR image or changes application/financial state.
"""
import argparse
from datetime import datetime, timezone
import hashlib
from http.client import HTTPException
import io
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from zipfile import BadZipFile, ZipFile

from .ci_inventory import verify_directory


WORKFLOW = '.github/workflows/ci.yml'
ARTIFACT = 'ci-validated-tree'
SHA = re.compile(r'[a-f0-9]{40}\Z')


class SafeRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urlsplit(newurl).scheme != 'https':
            raise URLError('HTTPS required')
        redirected = super().redirect_request(req, fp, code, msg, headers, newurl)
        if urlsplit(req.full_url).netloc != urlsplit(newurl).netloc:
            redirected.remove_header('Authorization')
        return redirected


class GitHub:
    def __init__(self, repo, token):
        if not re.fullmatch(r'[\w.-]+/[\w.-]+', repo) or not token:
            raise ValueError('Repository/read token required')
        self.repo, self.token = repo, token

    def read(self, path, limit=1024 * 1024):
        request = Request('https://api.github.com/repos/' + self.repo + path,
            headers={'Authorization': 'Bearer ' + self.token,
                     'Accept': 'application/vnd.github+json', 'User-Agent': 'jsk-ci-validation'})
        with build_opener(SafeRedirect()).open(request, timeout=5) as response:
            data = response.read(limit + 1)
        if len(data) > limit:
            raise ValueError('Oversized API response')
        return data

    def json(self, path):
        return json.loads(self.read(path))

    def receipt(self, run_id):
        artifacts = self.json(f'/actions/runs/{run_id}/artifacts?name={ARTIFACT}&per_page=100')['artifacts']
        if len(artifacts) != 1:
            raise ValueError('One validation receipt required')
        artifact, = artifacts
        if artifact['name'] != ARTIFACT or artifact['expired'] or artifact['size_in_bytes'] > 65536:
            raise ValueError('Invalid/expired receipt')
        artifact_id = int(artifact['id'])
        data = self.read(f'/actions/artifacts/{artifact_id}/zip', limit=65536)
        if artifact.get('digest') != 'sha256:' + hashlib.sha256(data).hexdigest():
            raise ValueError('Artifact checksum mismatch')
        with ZipFile(io.BytesIO(data)) as archive:
            if archive.namelist() != ['validation.json'] or archive.infolist()[0].file_size > 16384:
                raise ValueError('Unexpected validation archive')
            return json.loads(archive.read('validation.json'))


def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()


def record_receipt(report_dir, *, env=os.environ, git_read=git):
    event = json.loads(Path(env['GITHUB_EVENT_PATH']).read_text(encoding='utf-8'))
    pr = event['pull_request']
    repo, revision = env['GITHUB_REPOSITORY'], env['GITHUB_SHA']
    if (env['GITHUB_EVENT_NAME'] != 'pull_request' or not SHA.fullmatch(revision)
            or git_read('rev-parse', 'HEAD') != revision
            or pr['head']['repo']['full_name'] != repo or pr['base']['repo']['full_name'] != repo):
        raise ValueError('Same-repository checked-out PR required')
    if git_read('show', '-s', '--format=%P', 'HEAD').split() != [pr['base']['sha'], pr['head']['sha']]:
        raise ValueError('Receipt must describe the exact tested PR merge parents')
    # Reverify all executed reports before issuing the small reuse receipt.
    verify_directory(report_dir, revision=revision)
    plan = json.loads((Path(report_dir) / 'plan.json').read_text(encoding='utf-8'))
    return dict(schema=1, repository=repo, workflow=WORKFLOW, run_id=int(env['GITHUB_RUN_ID']),
        pr=int(pr['number']), head=pr['head']['sha'], base=pr['base']['sha'],
        tested_commit=revision, tree=git_read('rev-parse', 'HEAD^{tree}'),
        workflow_blob=git_read('rev-parse', 'HEAD:' + WORKFLOW), tests=len(plan['inventory']))


def reusable(api, *, commit, parents, tree, workflow_blob, now=None):
    """Normal two-parent merge only. Squash/rebase/direct pushes run the full suite."""
    if len(parents) != 2 or any(not SHA.fullmatch(v) for v in [commit, tree, workflow_blob, *parents]):
        return None
    base, head = parents
    pulls = api.json(f'/commits/{commit}/pulls?per_page=30')
    pulls = [p for p in pulls if p.get('merged_at') and p.get('merge_commit_sha') == commit
        and p['base']['ref'] == 'main' and p['head']['sha'] == head
        and p['base']['repo']['full_name'] == api.repo and p['head']['repo']['full_name'] == api.repo]
    if len(pulls) != 1:
        return None
    pr, = pulls
    runs = api.json(f'/actions/workflows/ci.yml/runs?event=pull_request&head_sha={head}&status=success&per_page=3')['workflow_runs']
    now = datetime.now(timezone.utc) if now is None else now
    for run in runs[:3]:
        age = (now - datetime.fromisoformat(run['updated_at'].replace('Z', '+00:00'))).total_seconds()
        if (run['status'] != 'completed' or run['conclusion'] != 'success'
                or run['event'] != 'pull_request' or run['head_sha'] != head
                or run['path'] != WORKFLOW or run['head_repository']['full_name'] != api.repo
                or not 0 <= age <= 7 * 86400):
            continue
        receipt = api.receipt(run['id'])
        if (receipt.get('schema') != 1 or receipt.get('repository') != api.repo
                or receipt.get('workflow') != WORKFLOW or receipt.get('run_id') != run['id']
                or receipt.get('pr') != pr['number'] or receipt.get('head') != head
                or receipt.get('base') != base or receipt.get('tree') != tree
                or receipt.get('workflow_blob') != workflow_blob
                or type(receipt.get('tests')) is not int or receipt['tests'] <= 0
                or not SHA.fullmatch(receipt.get('tested_commit', ''))):
            continue
        tested = api.json('/git/commits/' + receipt['tested_commit'])
        if (tested['sha'] != receipt['tested_commit'] or tested['tree']['sha'] != tree
                or [p['sha'] for p in tested['parents']] != [base, head]):
            continue
        # A run is reusable only after BOTH authoritative gates finished successfully.
        jobs = api.json(f"/actions/runs/{run['id']}/jobs?per_page=100")
        required = [j for j in jobs['jobs'] if j['name'] in {'django', 'container'}]
        if jobs['total_count'] > 100 or len(required) != 2 or {j['name'] for j in required} != {'django', 'container'}:
            continue
        if all(j['status'] == 'completed' and j['conclusion'] == 'success' for j in required):
            return {'run_id': run['id'], 'tests': receipt['tests'], 'tree': tree}
    return None


def probe(*, env=os.environ, git_read=git, api=None):
    if env.get('GITHUB_EVENT_NAME') != 'push' or env.get('GITHUB_REF') != 'refs/heads/main':
        return None
    try:
        commit = env['GITHUB_SHA']
        if git_read('rev-parse', 'HEAD') != commit:
            return None
        api = api or GitHub(env['GITHUB_REPOSITORY'], env['GH_TOKEN'])
        parents = git_read('show', '-s', '--format=%P', 'HEAD').split()
        return reusable(api, commit=commit, parents=parents, tree=git_read('rev-parse', 'HEAD^{tree}'),
                        workflow_blob=git_read('rev-parse', 'HEAD:' + WORKFLOW))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError,
            RuntimeError, BadZipFile, URLError, HTTPException, subprocess.SubprocessError):
        # Permission/network/receipt failures are NOT a passing validation result.
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    p = sub.add_parser('probe'); p.add_argument('--output', required=True)
    r = sub.add_parser('record'); r.add_argument('--reports', required=True); r.add_argument('--output', required=True)
    args = parser.parse_args()
    if args.command == 'record':
        Path(args.output).write_text(json.dumps(record_receipt(args.reports)), encoding='utf-8')
    else:
        result = probe()
        with open(args.output, 'a', encoding='utf-8') as out:
            out.write('reused=' + ('true' if result else 'false') + '\n')
        print('CI validation reuse: ' + (json.dumps(result) if result else 'unavailable; complete validation required'))


if __name__ == '__main__':
    main()
