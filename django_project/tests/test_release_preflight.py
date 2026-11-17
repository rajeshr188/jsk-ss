"""App-only releases must preserve the database, limits, secrets and business flags."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from deploy.single_host import validate_app_release, validate_running_web


OLD = 'a' * 40
NEW = 'b' * 40


def current_profile():
    limits = {'web': 384, 'postgres': 256, 'caddy': 48}
    services = {name: {'image': 'example.invalid/' + name + '@sha256:' + 'a' * 64,
        'mem_limit': size * 1024**2, 'memswap_limit': size * 1024**2,
        'environment': {}, 'labels': {}} for name, size in limits.items()}
    for name in ('web', 'caddy'):
        services[name]['environment']['APP_RELEASE'] = OLD
        services[name]['labels']['com.jsk.release'] = OLD
    services['web']['environment'].update(
        DATABASE_URL='postgresql://jsk_app:synthetic@postgres:5432/jsk_savings?sslmode=verify-full&sslrootcert=/run/secrets/single_host_ca',
        CONFIGURED_PLANS_ENABLED='True', PROVIDER_SECRET='SYNTHETIC_NOT_FOR_LOGS')
    return {'services': services, 'networks': {'database': {'internal': True}},
        'volumes': {'postgres_data': {'external': True, 'name': 'jsk-postgres18-synthetic'}},
        'secrets': {'server_key': {'file': '/protected/synthetic.key'}}}


def candidate_profile(current):
    candidate = deepcopy(current)
    candidate['services']['web']['image'] = 'example.invalid/web@sha256:' + 'b' * 64
    for name in ('web', 'caddy'):
        candidate['services'][name]['environment']['APP_RELEASE'] = NEW
        candidate['services'][name]['labels']['com.jsk.release'] = NEW
    return candidate


def running_web(current):
    selected = current['services']['web']
    return [{'Name': '/jsk-savings-web-1', 'State': {'Running': True},
        'Config': {'Image': selected['image'], 'Labels': deepcopy(selected['labels']),
            'Env': [k+'='+v for k, v in selected['environment'].items()] + ['PATH=/synthetic']},
        'HostConfig': {'Memory': selected['mem_limit'], 'MemorySwap': selected['memswap_limit']}}]


class AppReleasePreflightTests(unittest.TestCase):
    def test_running_baseline_accepts_image_defaults_without_silently_applying_staged_settings(self):
        current = current_profile()
        inspection = running_web(current)
        validate_running_web(current, inspection)
        current['services']['web']['environment']['PROVIDER_SECRET'] = 'STAGED_NOT_RUNNING_SECRET'
        with self.assertRaises(ValueError): validate_running_web(current, inspection)

    def test_wrong_or_stopped_container_and_runtime_image_limit_drift_are_refused(self):
        for change in ('wrong_container', 'stopped', 'image', 'limit', 'command'):
            with self.subTest(change=change):
                current = current_profile(); inspection = running_web(current)
                if change == 'wrong_container': inspection[0]['Name'] = '/other-web-1'
                if change == 'stopped': inspection[0]['State']['Running'] = False
                if change == 'image': inspection[0]['Config']['Image'] = 'different-image'
                if change == 'limit': inspection[0]['HostConfig']['Memory'] = 0
                if change == 'command': current['services']['web']['command'] = ['gunicorn', '--workers', '4']
                with self.assertRaises(ValueError): validate_running_web(current, inspection)

    def test_accepts_only_immutable_app_and_consistent_release_metadata_without_mutating_input(self):
        current = current_profile()
        candidate = candidate_profile(current)
        before = deepcopy((current, candidate))
        validate_app_release(current, candidate, revision=NEW)
        self.assertEqual((current, candidate), before)

    def test_database_proxy_volume_secrets_limits_and_flags_cannot_drift(self):
        changes = [
            (('services', 'postgres', 'image'), 'example.invalid/pg@sha256:' + 'b' * 64),
            (('services', 'postgres', 'command'), ['postgres', '-c', 'archive_mode=off']),
            (('services', 'caddy', 'image'), 'example.invalid/caddy@sha256:' + 'b' * 64),
            (('services', 'web', 'mem_limit'), 320 * 1024**2),
            (('services', 'web', 'environment', 'CONFIGURED_PLANS_ENABLED'), 'False'),
            (('services', 'web', 'environment', 'PROVIDER_SECRET'), 'DIFFERENT_SYNTHETIC_SECRET'),
            (('volumes', 'postgres_data', 'name'), 'jsk-postgres18-other'),
            (('secrets', 'server_key', 'file'), '/protected/other.key'),
        ]
        for keys, value in changes:
            with self.subTest(keys=keys):
                current = current_profile()
                candidate = candidate_profile(current)
                parent = candidate
                for key in keys[:-1]: parent = parent[key]
                parent[keys[-1]] = value
                with self.assertRaises(ValueError):
                    validate_app_release(current, candidate, revision=NEW)

    def test_mutable_images_tls_downgrade_and_mismatched_revision_are_refused(self):
        for change in ('tag', 'tls', 'metadata', 'short_revision'):
            with self.subTest(change=change):
                current = current_profile()
                candidate = candidate_profile(current)
                if change == 'tag': candidate['services']['web']['image'] = 'example.invalid/web:latest'
                if change == 'tls': candidate['services']['web']['environment']['DATABASE_URL'] = 'postgresql://jsk_app:synthetic@postgres:5432/jsk_savings?sslmode=disable'
                if change == 'metadata': candidate['services']['caddy']['labels']['com.jsk.release'] = OLD
                with self.assertRaises(ValueError):
                    validate_app_release(current, candidate, revision='short' if change == 'short_revision' else NEW)

    def test_cli_does_not_leak_credentials_from_a_rejected_configuration(self):
        current = current_profile()
        candidate = candidate_profile(current)
        candidate['services']['web']['environment']['PROVIDER_SECRET'] = 'OTHER_SYNTHETIC_NOT_FOR_LOGS'
        with TemporaryDirectory() as folder:
            old, new = Path(folder)/'old.json', Path(folder)/'new.json'
            runtime = Path(folder)/'running.json'
            old.write_text(json.dumps(current)); new.write_text(json.dumps(candidate))
            runtime.write_text(json.dumps(running_web(current)))
            result = subprocess.run([sys.executable, str(Path(__file__).resolve().parents[2]/'deploy/single_host.py'),
                '--rendered-config', str(old), '--compare-app-release', str(new), '--expected-release', NEW,
                '--running-web', str(runtime)],
                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn('category=ValueError', result.stderr)
        self.assertNotIn('SYNTHETIC_NOT_FOR_LOGS', result.stdout+result.stderr)
