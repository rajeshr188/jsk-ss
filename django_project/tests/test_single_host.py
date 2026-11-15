"""Refuse external databases/TLS downgrades and public-media backup repositories."""
import unittest
from copy import deepcopy
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch
from deploy.single_host import validate_connection, validate_image_reference, validate_repository, validate_topology


class SingleHostIsolationTests(unittest.TestCase):
    def test_private_recovery_accepts_full_image_ids_but_never_mutable_tags(self):
        for value in ('sha256:'+'a'*64, 'private-image@sha256:'+'b'*64):
            validate_image_reference(value)
        for value in ('private-image:latest', 'sha256:abcdef', 'a'*64,
                'sha256:'+'A'*64, 'private-image@sha256:'+'b'*63, ' sha256:'+'a'*64):
            with self.assertRaises(ValueError):
                validate_image_reference(value)

    def test_r2_rehearsal_never_uses_production_prefix_or_changes_recovery_key(self):
        from deploy.capacity.r2_recovery import evaluation_config
        import configparser
        text='[global]\nrepo1-type=s3\nrepo1-path=/jsk-evaluation-123abc\nrepo1-cipher-type=aes-256-cbc\nrepo1-cipher-pass='+'x'*48+'\n'+(
            'repo1-s3-endpoint='+'a'*32+'.r2.cloudflarestorage.com\nrepo1-s3-bucket=jsk-postgres-backups\n'
            'repo1-s3-key=synthetic-id\nrepo1-s3-key-secret=synthetic-secret\nprocess-max=1\n'
            '[jsk]\npg1-path=/var/lib/postgresql/18/docker\n')
        derived,prefix,secrets=evaluation_config(text,'jsk-postgres-backups','1234567890')
        config=configparser.ConfigParser(interpolation=None);config.read_string(derived)
        self.assertEqual(prefix,'/jsk-evaluation-123abc/run-1234567890')
        self.assertEqual(config['global']['repo1-cipher-pass'],'x'*48)
        self.assertEqual(config['global']['repo1-s3-key-secret'],'synthetic-secret')
        self.assertEqual(config['global']['repo1-bundle'],'y')
        for bad in (text.replace('/jsk-evaluation-123abc','/jsk-postgres'),
                text.replace('jsk-postgres-backups','public-media')):
            with self.assertRaises(ValueError): evaluation_config(bad,'jsk-postgres-backups','1234567890')
        with self.assertRaises(ValueError) as captured:
            evaluation_config('[global]\nSYNTHETIC_PRIVATE_LINE_WITHOUT_EQUALS\n','jsk-postgres-backups','1234567890')
        self.assertNotIn('SYNTHETIC_PRIVATE_LINE',str(captured.exception))

    def test_backup_egress_is_exclusive_and_secret_output_is_redacted(self):
        from deploy.capacity import three_container as lab
        valid={'services':{name:{'mem_limit':128*1024**2,'memswap_limit':128*1024**2,'networks':['edge']}
            for name in ('web','postgres','caddy')},'networks':{'database':{'internal':True},'edge':{},'backup_egress':{}},
            'volumes':{'postgres_data':{'external':True,'name':'synthetic-data'}}}
        valid['services']['postgres']['networks']=['database','backup_egress']
        valid['services']['caddy']['volumes']=[]
        valid['services']['web']['environment']={
            'DATABASE_URL':'postgresql://jsk_app:synthetic@postgres:5432/jsk_savings?sslmode=verify-full&sslrootcert=/run/secrets/single_host_ca',
            'EMAIL_BACKEND':'django.core.mail.backends.locmem.EmailBackend','PAYMENT_GATEWAY':'mock','MEDIA_STORAGE_BACKEND':'filesystem'}
        result=lab.isolated_profile(valid,'synthetic','x'*48,Path('/synthetic'),{'web':'app','postgres':'pg','caddy':'proxy'},r2=True)
        self.assertFalse(result['networks']['backup_egress']['internal'])
        self.assertTrue(result['networks']['edge']['internal'])
        valid['services']['web']['networks'].append('backup_egress')
        with self.assertRaises(ValueError):
            lab.isolated_profile(valid,'synthetic','x'*48,Path('/synthetic'),{'web':'app','postgres':'pg','caddy':'proxy'},r2=True)
        with patch.object(lab,'SECRET_VALUES',('synthetic-secret','synthetic-passphrase')):
            self.assertEqual(lab.redact('error synthetic-secret and synthetic-passphrase'), 'error [REDACTED] and [REDACTED]')

    def test_separate_workload_refuses_live_configuration_or_wrong_marker(self):
        from deploy.capacity.workload import synthetic_target_allowed
        valid = {'DATABASE_URL':'postgresql://jsk_app:synthetic@postgres:5432/jsk_savings',
            'JSK_CAPACITY_THREE_CONTAINER':'x'*48,'EMAIL_BACKEND':'django.core.mail.backends.locmem.EmailBackend',
            'PAYMENT_GATEWAY':'mock','MEDIA_STORAGE_BACKEND':'filesystem'}
        marker = {'synthetic':True,'token':'x'*48}
        self.assertTrue(synthetic_target_allowed(valid, marker))
        self.assertFalse(synthetic_target_allowed(valid, marker | {'token':'y'*48}))
        for key,value in (('DATABASE_URL',valid['DATABASE_URL'].replace('@postgres:','@production.invalid:')),
                ('RAZORPAY_KEY_SECRET','live-secret'),('EMAIL_HOST_PASSWORD','smtp-secret'),
                ('R2_SECRET_ACCESS_KEY','media-secret'),('EMAIL_BACKEND','django.core.mail.backends.smtp.EmailBackend')):
            with self.subTest(key=key):
                self.assertFalse(synthetic_target_allowed(valid | {key:value}, marker))

    def test_separate_profile_isolates_networks_ports_and_volume_names(self):
        from deploy.capacity.three_container import isolated_profile
        valid = {'services':{name:{'mem_limit':128*1024**2,'memswap_limit':128*1024**2}
            for name in ('web','postgres','caddy')}, 'networks':{'database':{'internal':True},'edge':{}},
            'volumes':{'postgres_data':{'external':True,'name':'jsk-postgres18-real'}}}
        valid['services']['web']['environment'] = {
            'DATABASE_URL':'postgresql://jsk_app:synthetic@postgres:5432/jsk_savings?sslmode=verify-full&sslrootcert=/run/secrets/single_host_ca',
            'EMAIL_BACKEND':'django.core.mail.backends.locmem.EmailBackend','PAYMENT_GATEWAY':'mock','MEDIA_STORAGE_BACKEND':'filesystem'}
        valid['services']['caddy']['volumes'] = []
        valid['services']['caddy']['ports'] = [{'published':'443','target':443}]
        before=deepcopy(valid)
        result=isolated_profile(valid,'synthetic-project','x'*48,Path('/synthetic'),{'web':'app','postgres':'pg','caddy':'proxy'})
        self.assertEqual(valid,before)
        self.assertTrue(all(net['internal'] for net in result['networks'].values()))
        self.assertTrue(all(net['name'].startswith('synthetic-project-') for net in result['networks'].values()))
        self.assertEqual(result['volumes']['postgres_data']['name'],'synthetic-project-postgres_data')
        self.assertFalse(result['services']['caddy']['ports'])
        self.assertFalse(result['services']['web'].get('ports'))
        self.assertFalse(result['services']['postgres'].get('ports'))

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
                ('cap_add',['SYS_ADMIN']),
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
