"""Refuse external databases/TLS downgrades and public-media backup repositories."""
import unittest
from copy import deepcopy
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch
from deploy.single_host import validate_connection, validate_repository, validate_topology


class SingleHostIsolationTests(unittest.TestCase):
    def test_recovery_waits_for_promotion_before_reading_restored_records(self):
        from deploy.capacity import run as lab
        with patch.object(lab.subprocess, 'run', return_value=Mock(returncode=0)), \
                patch.object(lab, 'sql', side_effect=['f', 'f', 't']) as query, \
                patch.object(lab.time, 'sleep') as sleep:
            lab.wait_db(port=5433, require_primary=True)
        self.assertEqual(query.call_count, 3)
        self.assertEqual(sleep.call_count, 2)
        query.assert_called_with('SELECT NOT pg_is_in_recovery()', port=5433, database='postgres')

    def test_cli_does_not_echo_malformed_protected_configuration(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / 'repository.conf'
            secret = 'SYNTHETIC_PRIVATE_VALUE_WITHOUT_EQUALS'
            path.write_text('[global]\n' + secret + '\n')
            result = subprocess.run([sys.executable, str(Path(__file__).resolve().parents[2] /
                'deploy/single_host.py'), '--repository', str(path)], capture_output=True, text=True,
                env={'APP_IMAGE':'example.invalid/app@sha256:' + 'a'*64,
                    'POSTGRES_IMAGE':'example.invalid/pg@sha256:' + 'b'*64,
                    'POSTGRES_DATA_VOLUME':'jsk-postgres18-synthetic',
                    'SINGLE_HOST_DATABASE_URL':'postgresql://jsk_app:synthetic@postgres:5432/jsk_savings?sslmode=verify-full&sslrootcert=/run/secrets/single_host_ca'})
            self.assertEqual(result.returncode, 1)
            self.assertIn('single_host_preflight=failed category=ParsingError', result.stderr)
            self.assertNotIn(secret, result.stdout + result.stderr)

    def test_exposure_unbounded_memory_or_disposable_data_volume_is_refused(self):
        valid = {'services':{name:{'mem_limit':128*1024*1024,'memswap_limit':128*1024*1024}
            for name in ('web','postgres','caddy')},'networks':{'database':{'internal':True}},
            'volumes':{'postgres_data':{'external':True}}}
        valid['services']['web']['environment'] = {'DATABASE_URL':
            'postgresql://jsk_app:synthetic@postgres:5432/jsk_savings?sslmode=verify-full&sslrootcert=/run/secrets/single_host_ca'}
        validate_topology(valid)
        rendered = deepcopy(valid)
        for service in rendered['services'].values():
            service['mem_limit'] = str(service['mem_limit'])
            service['memswap_limit'] = str(service['memswap_limit'])
        validate_topology(rendered)
        for key,value in (('ports',[{'published':'5432'}]),('mem_limit',0),
                ('memswap_limit',-1),('mem_limit','128m'),
                ('privileged',True),('network_mode','host'),('build',{'context':'.'})):
            bad = deepcopy(valid)
            bad['services']['postgres'][key] = value
            with self.subTest(key=key),self.assertRaises(ValueError):
                validate_topology(bad)
        for area,key in (('networks','database'),('volumes','postgres_data')):
            bad = deepcopy(valid)
            bad[area][key] = {}
            with self.assertRaises(ValueError): validate_topology(bad)

    def test_connection_requires_local_role_database_and_tls(self):
        valid = 'postgresql://jsk_app:synthetic@postgres:5432/jsk_savings?sslmode=verify-full&sslrootcert=/run/secrets/single_host_ca'
        validate_connection(valid)
        for value in (valid.replace('@postgres:', '@production.invalid:'),
                valid.replace('jsk_app:', 'postgres:'), valid.replace('verify-full','disable'),
                valid + '&sslmode=disable', valid + '&options=-csearch_path=other',
                valid.replace('single_host_ca','wrong_ca'),valid + '&connect_timeout=0'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_connection(value)

    def test_repository_requires_separate_bucket_encryption_and_verified_r2(self):
        valid = '[global]\nrepo1-type=s3\nrepo1-cipher-type=aes-256-cbc\nrepo1-cipher-pass=' + 'x'*40 + '\n' + (
            'repo1-s3-endpoint=' + 'a'*32 + '.r2.cloudflarestorage.com\n'
            'repo1-s3-bucket=private-backups\nrepo1-s3-key=synthetic\nrepo1-s3-key-secret=synthetic\n'
            'process-max=1\n[jsk]\npg1-path=/var/lib/postgresql/18/docker\n')
        validate_repository(valid,media_bucket='public-media')
        for value in (valid.replace('private-backups','public-media'),
                valid.replace('aes-256-cbc','none'),valid.replace('process-max=1','process-max=8'),
                valid.replace('[jsk]','repo1-storage-verify-tls=n\n[jsk]'),
                valid.replace('.r2.cloudflarestorage.com','.example.invalid')):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_repository(value,media_bucket='public-media')


if __name__ == '__main__':
    unittest.main()
