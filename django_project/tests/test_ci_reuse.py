"""Whole-tree promotion proof, missing-evidence fallback and artifact boundaries."""
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.error import URLError
from urllib.request import Request
from zipfile import ZipFile

from django_project.ci_inventory import make_plan
from django_project.ci_reuse import ARTIFACT, GitHub, SafeRedirect, WORKFLOW, probe, record_receipt, reusable
from django_project.ci_scope import require_validation


BASE, HEAD, MERGE, TREE, BLOB, TESTED = [c * 40 for c in 'abcdef']
NOW = datetime(2026, 12, 7, 12, tzinfo=timezone.utc)


class API:
    repo = 'example/jsk'

    def __init__(self):
        self.pr = {'number': 7, 'merged_at': NOW.isoformat(), 'merge_commit_sha': MERGE,
            'base': {'ref': 'main', 'sha': MERGE, 'repo': {'full_name': self.repo}},
            'head': {'sha': HEAD, 'repo': {'full_name': self.repo}}}
        self.run = {'id': 123, 'updated_at': NOW.isoformat(), 'status': 'completed',
            'conclusion': 'success', 'event': 'pull_request', 'head_sha': HEAD,
            'path': WORKFLOW, 'head_repository': {'full_name': self.repo}}
        self.proof = dict(schema=1, repository=self.repo, workflow=WORKFLOW, run_id=123,
            pr=7, head=HEAD, base=BASE, tested_commit=TESTED, tree=TREE, workflow_blob=BLOB, tests=1500)
        self.commit = {'sha': TESTED, 'tree': {'sha': TREE}, 'parents': [{'sha': BASE}, {'sha': HEAD}]}
        self.jobs = {'total_count': 2, 'jobs': [dict(name=name,status='completed',conclusion='success')
                                             for name in ['django', 'container']]}

    def json(self, path):
        if path.startswith('/commits/'): return [deepcopy(self.pr)]
        if path.startswith('/actions/workflows/'): return {'workflow_runs': [deepcopy(self.run)]}
        if path.startswith('/git/commits/'): return deepcopy(self.commit)
        if path.endswith('/jobs?per_page=100'): return deepcopy(self.jobs)
        raise AssertionError(path)

    def receipt(self, run_id):
        assert run_id == 123
        return deepcopy(self.proof)


class CiReuseTests(unittest.TestCase):
    def setUp(self): self.api = API()

    def reuse(self):
        return reusable(self.api, commit=MERGE, parents=[BASE, HEAD], tree=TREE, workflow_blob=BLOB, now=NOW)

    def test_identical_tree_and_complete_fresh_same_repo_gates_are_required(self):
        self.assertEqual(self.reuse(), {'run_id': 123, 'tests': 1500, 'tree': TREE})
        # PR base.sha may now point at the merged base branch. The immutable receipt
        # and independently checked tested-commit parents retain the original base.
        self.assertEqual(self.api.pr['base']['sha'], MERGE)

    def test_squash_rebase_direct_push_or_wrong_merge_cannot_reuse(self):
        for parents in [[], [BASE], [BASE, HEAD, TESTED]]:
            self.assertIsNone(reusable(self.api, commit=MERGE, parents=parents, tree=TREE, workflow_blob=BLOB, now=NOW))
        for key, value in [('merge_commit_sha', HEAD), ('merged_at', None)]:
            self.api = API(); self.api.pr[key] = value
            self.assertIsNone(self.reuse())

    def test_untrusted_repo_workflow_or_nonterminal_run_is_not_reused(self):
        for key, value in [('status','in_progress'),('conclusion','failure'),('head_sha',BASE),
                           ('event','workflow_dispatch'),('path','.github/workflows/other.yml'),
                           ('head_repository',{'full_name':'other/repo'})]:
            self.api = API(); self.api.run[key] = value
            self.assertIsNone(self.reuse(), key)
        self.api = API();self.api.pr['head']['repo']['full_name'] = 'fork/repo'
        self.assertIsNone(self.reuse())

    def test_old_or_future_evidence_falls_back_to_full(self):
        for stamp in [NOW-timedelta(days=8),NOW+timedelta(seconds=1)]:
            self.api.run['updated_at'] = stamp.isoformat()
            self.assertIsNone(self.reuse())

    def test_receipt_identity_tree_workflow_and_inventory_cannot_drift(self):
        for key, value in [('schema',2),('repository','other/repo'),('workflow','wrong'),
                           ('run_id',124),('pr',8),('head',BASE),('base',HEAD),('tree',BASE),
                           ('workflow_blob',BASE),('tests',0),('tests',True),('tested_commit','bad')]:
            self.api = API();self.api.proof[key] = value
            self.assertIsNone(self.reuse(), key)

    def test_independent_commit_lookup_and_both_jobs_must_agree(self):
        for field, value in [('sha',HEAD),('tree',{'sha':HEAD}),('parents',[{'sha':HEAD},{'sha':BASE}])]:
            self.api = API();self.api.commit[field] = value
            self.assertIsNone(self.reuse())
        for field, value in [('status','in_progress'),('conclusion','skipped'),('conclusion','cancelled')]:
            self.api = API();self.api.jobs['jobs'][0][field] = value
            self.assertIsNone(self.reuse())
        self.api = API();self.api.jobs['total_count'] = 101
        self.assertIsNone(self.reuse())
        self.api = API();self.api.jobs['jobs'].pop()
        self.assertIsNone(self.reuse())

    def test_probe_does_not_reuse_on_pr_or_manual_run_and_errors_fall_back(self):
        for event in ['pull_request','workflow_dispatch']:
            self.assertIsNone(probe(env={'GITHUB_EVENT_NAME':event},api=self.api))
        env={'GITHUB_EVENT_NAME':'push','GITHUB_REF':'refs/heads/main','GITHUB_SHA':MERGE}
        with patch('django_project.ci_reuse.reusable',side_effect=URLError('simulated timeout')):
            self.assertIsNone(probe(env=env,api=self.api,git_read=lambda *args:MERGE))
        self.assertIsNone(probe(env=env,api=self.api,git_read=lambda *args:HEAD))

    def test_required_gate_allows_reuse_only_for_main_push_and_skipped_duplicate_jobs(self):
        values=dict(scope_result='success',mode='full',checks_result='skipped',tests_result='skipped',
                    reused=True,event='push',ref='refs/heads/main')
        self.assertIn('Identical merged tree',require_validation(**values))
        for change in [dict(event='pull_request'),dict(event='workflow_dispatch'),dict(ref='refs/heads/feature'),
                       dict(scope_result='failure'),dict(reused=False),dict(tests_result='cancelled'),dict(checks_result='failure')]:
            with self.subTest(change=change),self.assertRaises(ValueError):
                require_validation(**(values|change))

    def test_receipt_writer_reverifies_complete_actual_reports(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp);ids=[f'synthetic.Case{i}.test_one' for i in range(4)]
            plan=make_plan(ids,shards=4,revision=TESTED)
            (root/'plan.json').write_text(json.dumps(plan))
            for i,group in enumerate(plan['assignments']):
                (root/f'shard-{i}.json').write_text(json.dumps(dict(version=1,revision=TESTED,shard=i,
                    fingerprint=plan['fingerprint'],planned=group,executed=group,successful=True,
                    tests_run=len(group),suite_seconds=1.0,durations=[])))
            pr=deepcopy(self.api.pr);pr['base']['sha']=BASE
            event=root/'event.json';event.write_text(json.dumps({'pull_request':pr}))
            env={'GITHUB_EVENT_NAME':'pull_request','GITHUB_REPOSITORY':self.api.repo,
                 'GITHUB_SHA':TESTED,'GITHUB_RUN_ID':'123','GITHUB_EVENT_PATH':str(event)}
            def local_git(*args):
                return {('rev-parse','HEAD'):TESTED,('rev-parse','HEAD^{tree}'):TREE,
                        ('rev-parse','HEAD:'+WORKFLOW):BLOB,
                        ('show','-s','--format=%P','HEAD'):BASE+' '+HEAD}[args]
            with patch('sys.stdout',new_callable=io.StringIO):
                self.assertEqual(record_receipt(root,env=env,git_read=local_git)['tests'],4)
                (root/'shard-3.json').unlink()
                with self.assertRaises(ValueError): record_receipt(root,env=env,git_read=local_git)

    def archive(self, members):
        data=io.BytesIO()
        with ZipFile(data,'w') as archive:
            for name,content in members: archive.writestr(name,content)
        return data.getvalue()

    def test_artifact_digest_single_member_size_and_expiry_are_checked(self):
        api=GitHub('example/jsk','synthetic-token')
        good=self.archive([('validation.json',json.dumps(self.api.proof))])
        def artifact(data):return {'id':42,'name':ARTIFACT,'expired':False,'size_in_bytes':len(data),
                                   'digest':'sha256:'+hashlib.sha256(data).hexdigest()}
        with patch.object(api,'json',return_value={'artifacts':[artifact(good)]}),patch.object(api,'read',return_value=good):
            self.assertEqual(api.receipt(123),self.api.proof)
        for data in [self.archive([('../validation.json','{}')]),self.archive([('validation.json','x'*16385)]),
                     self.archive([('validation.json','{}'),('extra.json','{}')])]:
            with patch.object(api,'json',return_value={'artifacts':[artifact(data)]}),patch.object(api,'read',return_value=data),self.assertRaises(ValueError):api.receipt(123)
        for change in [{'expired':True},{'size_in_bytes':65537},{'digest':'wrong'}]:
            with patch.object(api,'json',return_value={'artifacts':[artifact(good)|change]}),patch.object(api,'read',return_value=good),self.assertRaises(ValueError):api.receipt(123)

    def test_signed_download_redirect_cannot_receive_github_authorization(self):
        req=Request('https://api.github.com/source',headers={'Authorization':'Bearer synthetic'})
        redirect=SafeRedirect().redirect_request(req,None,302,'',{},'https://objects.example.invalid/signed')
        self.assertIsNone(redirect.get_header('Authorization'))
        with self.assertRaises(URLError):
            SafeRedirect().redirect_request(req,None,302,'',{},'http://objects.example.invalid/signed')

    @unittest.skipUnless(shutil.which('git'), 'Real Git shallow checkout fixture')
    def test_real_depth_two_checkout_retains_parents_and_distinct_merge_same_tree(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'source';source.mkdir()
            def run(*args,cwd=source):
                return subprocess.check_output(['git',*args],cwd=cwd,stderr=subprocess.DEVNULL,text=True).strip()
            run('init','-b','main');run('config','user.name','Synthetic CI proof')
            run('config','user.email','ci-proof@example.invalid')
            workflow=source/WORKFLOW;workflow.parent.mkdir(parents=True);workflow.write_text('synthetic workflow')
            run('add','.');run('commit','-m','Synthetic base');base=run('rev-parse','HEAD')
            run('checkout','-b','feature');(source/'app.txt').write_text('reviewed app')
            run('add','.');run('commit','-m','Synthetic feature');head=run('rev-parse','HEAD')
            run('checkout','main');run('merge','--no-ff','feature','-m','Synthetic tested merge')
            tested=run('rev-parse','HEAD');tree=run('rev-parse','HEAD^{tree}')
            actual=run('commit-tree',tree,'-p',base,'-p',head,'-m','Actual merged message')
            run('update-ref','refs/heads/main',actual)
            checkout=root/'checkout'
            run('clone','--depth','2','--branch','main',source.as_uri(),str(checkout),cwd=root)
            self.assertEqual(run('show','-s','--format=%P','HEAD',cwd=checkout).split(),[base,head])
            self.assertEqual(run('rev-parse','HEAD^{tree}',cwd=checkout),tree)
            self.assertNotEqual(tested,actual)
