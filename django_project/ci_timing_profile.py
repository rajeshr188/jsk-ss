"""Regenerate placement hints only from verified complete successful CI reports."""
import argparse
from collections import defaultdict
import json
import math
from pathlib import Path

from .ci_inventory import verify_reports


def profile(directory, *, revision, run_id):
    root = Path(directory)
    plans = list(root.rglob('plan.json'))
    if len(plans) != 1:
        raise ValueError('One authoritative full discovery plan required.')
    plan = json.loads(plans[0].read_text(encoding='utf-8'))
    reports = [json.loads(p.read_text(encoding='utf-8')) for p in root.rglob('shard-*.json')]
    verify_reports(plan, reports, revision=revision)
    seconds = defaultdict(float)
    for report in reports:
        if (len(report['durations']) != len(report['executed'])
                or {r['id'] for r in report['durations']} != set(report['executed'])):
            raise ValueError('Complete per-test timing evidence required.')
        for row in report['durations']:
            if type(row['seconds']) not in (int, float) or not math.isfinite(row['seconds']) or row['seconds'] < 0:
                raise ValueError('Timing evidence must be finite nonnegative seconds.')
            seconds[row['id'].rsplit('.', 1)[0]] += row['seconds']
    return dict(schema=1, source_revision=revision, source_run_id=run_id,
        class_seconds={name: max(0.001, round(value, 3)) for name, value in sorted(seconds.items())})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory'); parser.add_argument('--revision', required=True)
    parser.add_argument('--run-id', type=int, required=True); parser.add_argument('--output', required=True)
    args = parser.parse_args()
    Path(args.output).write_text(json.dumps(profile(args.directory, revision=args.revision,
        run_id=args.run_id), indent=2) + '\n', encoding='utf-8')
