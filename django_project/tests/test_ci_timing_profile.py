from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import unittest

from django_project.ci_inventory import make_plan
from django_project.ci_timing_profile import profile


class CiTimingProfileTests(unittest.TestCase):
    def test_only_complete_successful_source_reports_can_supply_placement_hints(self):
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            plan=make_plan([f'fixture.Case{i}.test_one' for i in range(4)],revision='synthetic')
            (root/'plan.json').write_text(json.dumps(plan))
            reports=[]
            for i,group in enumerate(plan['assignments']):
                report=dict(version=1,revision='synthetic',shard=i,fingerprint=plan['fingerprint'],
                    planned=group,executed=group,tests_run=len(group),successful=True,
                    durations=[{'id':x,'seconds':1.2} for x in group])
                reports.append(report)
                (root/f'shard-{i}.json').write_text(json.dumps(report))
            result=profile(root,revision='synthetic',run_id=42)
            self.assertEqual(result['class_seconds'],{f'fixture.Case{i}':1.2 for i in range(4)})
            for change in [{'successful':False},{'executed':[]},{'durations':[]},
                           {'durations':reports[0]['durations']*2},
                           {'durations':[{'id':reports[0]['executed'][0],'seconds':float('nan')}]}]:
                (root/'shard-0.json').write_text(json.dumps(reports[0]|change))
                with self.subTest(change=change),self.assertRaises(ValueError):
                    profile(root,revision='synthetic',run_id=42)
