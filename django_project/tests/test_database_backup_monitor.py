"""Backup alerts must fail closed without exposing provider secrets or mutating finance."""
from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
import json
import os
from pathlib import Path
import shutil
import ssl
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
from http.server import BaseHTTPRequestHandler, HTTPServer
import unittest
from unittest.mock import MagicMock, Mock, patch
import urllib.error

from deploy import check_database_backups as monitor


NOW = 1_800_000_000


def healthy():
    disk = {'total': 25 * monitor.GIB, 'free': 10 * monitor.GIB,
        'inodes_total': 1000, 'inodes_free': 900}
    return {'probe_errors': [], 'database': {'system_id': '123456', 'recovery': False,
        'archive_on': True, 'archive_command_ok': True, 'archive_timeout': 60, 'archive_failed': False,
        'pending_count': 0, 'pending_age': 0, 'wal_bytes': 64 * monitor.MIB},
        'repository': [{'name': 'jsk', 'cipher': 'aes-256-cbc', 'status': {'code': 0},
            'db': [{'id': 1, 'system-id': 123456}], 'backup': [
                {'type': 'full', 'database': {'id': 1}, 'timestamp': {'stop': NOW - 7 * 86400}},
                {'type': 'diff', 'database': {'id': 1}, 'timestamp': {'stop': NOW - 3600}}]}],
        'host_disk': disk, 'database_disk': deepcopy(disk), 'certificate_ok': True,
        'containers': {name: {'running': True, 'health': None if name == 'caddy' else 'healthy', 'oom': False}
            for name in ('postgres', 'web', 'caddy')}}


class DatabaseBackupMonitorTests(unittest.TestCase):
    def setUp(self):
        defaults = patch.dict(monitor.os.environ, {'DATABASE_BACKUP_ALERT_MODE': 'external'})
        defaults.start()
        self.addCleanup(defaults.stop)

    def test_idle_database_does_not_need_recent_archived_wal(self):
        # No forced WAL switch, SQL write or invented archive freshness for an idle DB.
        self.assertEqual(monitor.assess(healthy(), now=NOW), [])
        facts = healthy()
        facts['database'].update(pending_count=1, pending_age=179)
        self.assertEqual(monitor.assess(facts, now=NOW), [])

    def test_archive_failure_backlog_and_wal_pressure_are_independent(self):
        for change, issue in (({'archive_failed': True}, 'archive_failure'),
                ({'pending_count': 2, 'pending_age': 181}, 'archive_queue_stale'),
                ({'wal_bytes': monitor.GIB}, 'wal_growth'),
                ({'archive_on': False}, 'archive_configuration'),
                ({'archive_command_ok': False}, 'archive_configuration'),
                ({'archive_timeout': 0}, 'archive_configuration'),
                ({'recovery': True}, 'archive_configuration')):
            facts = healthy(); facts['database'].update(change)
            with self.subTest(issue=issue):
                self.assertIn(issue, monitor.assess(facts, now=NOW))

    def test_only_complete_current_cluster_encrypted_backups_count(self):
        cases = ('empty', 'old_cluster', 'repository_error', 'unencrypted', 'future', 'errored', 'no_full')
        for case in cases:
            facts = healthy(); stanza = facts['repository'][0]
            if case == 'empty': stanza['backup'] = []
            if case == 'old_cluster': stanza['db'][0]['system-id'] = 9999
            if case == 'repository_error': stanza['status']['code'] = 99
            if case == 'unencrypted': stanza['cipher'] = 'none'
            if case == 'future': stanza['backup'][-1]['timestamp']['stop'] = NOW + 301
            if case == 'errored':
                for backup in stanza['backup']: backup['error'] = True
            if case == 'no_full': stanza['backup'] = stanza['backup'][1:]
            with self.subTest(case=case):
                self.assertTrue(monitor.assess(facts, now=NOW))

    def test_backup_and_full_chain_have_independent_age_deadlines(self):
        facts = healthy()
        facts['repository'][0]['backup'][0]['timestamp']['stop'] = NOW - 9 * 86400
        self.assertEqual(monitor.assess(facts, now=NOW), ['full_backup_stale'])
        facts['repository'][0]['backup'][-1]['timestamp']['stop'] = NOW - 31 * 3600
        self.assertEqual(monitor.assess(facts, now=NOW), ['backup_stale', 'full_backup_stale'])

    def test_host_and_database_disks_inodes_oom_health_and_certificate(self):
        facts = healthy()
        facts['host_disk']['free'] = monitor.GIB
        facts['database_disk']['free'] = 3 * monitor.GIB
        facts['database_disk']['inodes_free'] = 9
        facts['containers']['web']['oom'] = True
        facts['containers']['postgres']['health'] = 'unhealthy'
        facts['certificate_ok'] = False
        self.assertEqual(monitor.assess(facts, now=NOW), ['database_certificate_expiry',
            'database_disk_inodes', 'database_disk_space', 'host_disk_space', 'postgres_unhealthy', 'web_oom'])

    def test_probe_errors_are_sanitized_and_do_not_short_circuit_other_probes(self):
        run = Mock(side_effect=RuntimeError('SYNTHETIC_SECRET_PROVIDER_VALUE'))
        with patch.object(monitor.shutil, 'disk_usage', side_effect=OSError('private path')):
            facts = monitor.collect(run=run)
        self.assertGreater(run.call_count, 5)
        self.assertNotIn('SYNTHETIC_SECRET', json.dumps(facts))
        self.assertIn('repository_unavailable', monitor.assess(facts, now=NOW))

    def test_heartbeat_sends_no_payload_and_requires_https_without_redirects(self):
        response = Mock(status=204)
        opener = MagicMock(); opener.open.return_value.__enter__.return_value = response
        monitor.notify('https://heartbeat.example.invalid/secret-token', failed=True, opener=opener)
        request = opener.open.call_args.args[0]
        self.assertEqual(request.full_url, 'https://heartbeat.example.invalid/secret-token/fail')
        self.assertEqual(request.data, b'')
        self.assertIsNone(monitor.NoRedirect().redirect_request(None, None, 302, '', {}, 'https://other.invalid'))
        for url in ('', 'http://example.invalid/key', 'https://user:pass@example.invalid/key',
                'https://example.invalid/key?secret=yes', 'https://example.invalid/key#fragment'):
            with self.subTest(url=url), self.assertRaises(ValueError):
                monitor.notify(url, failed=False, opener=opener)

    def test_local_only_is_explicit_and_no_external_contact_occurs(self):
        output = StringIO()
        with patch.object(monitor, 'collect', return_value=healthy()), patch.object(monitor, 'time') as clock, \
                patch.object(monitor, 'notify') as notify, redirect_stdout(output):
            clock.time.return_value = NOW
            self.assertEqual(monitor.main(['--local-only']), 0)
            notify.assert_not_called()
        self.assertIn('delivery=local_only', output.getvalue())

    def test_healthchecks_false_success_is_not_accepted_as_delivery(self):
        for host in ('hc-ping.com', 'hchk.io'):
            for body in (b'OK', b'OK\n', b'OK (not found)', b'OK (rate limited)', b''):
                opener = MagicMock()
                response = opener.open.return_value.__enter__.return_value
                response.status = 200
                response.read.return_value = body
                with self.subTest(host=host, body=body):
                    if body.strip() == b'OK':
                        monitor.notify('https://' + host + '/synthetic-id', failed=True, opener=opener)
                    else:
                        with self.assertRaises(ValueError):
                            monitor.notify('https://' + host + '/synthetic-id', failed=True, opener=opener)
                    response.read.assert_called_once_with(64)

    def test_delivery_failure_is_nonzero_and_no_secret_is_printed(self):
        for error in (urllib.error.URLError('SYNTHETIC_PRIVATE_URL'), monitor.HTTPException('SYNTHETIC_PRIVATE_URL')):
            output = StringIO()
            with patch.object(monitor, 'collect', return_value=healthy()), patch.object(monitor, 'time') as clock, \
                    patch.object(monitor, 'notify', side_effect=error), redirect_stdout(output):
                clock.time.return_value = NOW
                self.assertEqual(monitor.main([]), 1)
            self.assertIn('alert_delivery_failed', output.getvalue())
            self.assertNotIn('SYNTHETIC_PRIVATE', output.getvalue())

    def test_daily_and_weekly_deadlines_and_command_failure_remain_distinct(self):
        variables = {'DATABASE_BACKUP_FULL_HEARTBEAT_URL': 'https://example.invalid/full',
            'DATABASE_BACKUP_DAILY_HEARTBEAT_URL': 'https://example.invalid/daily',
            'DATABASE_ARCHIVE_CHECK_HEARTBEAT_URL': 'https://example.invalid/archive'}
        for job, expected in (('backup-full', ['full', 'daily']),
                ('backup-diff', ['daily']), ('archive-check', ['archive'])):
            for status in (0, 75):
                with patch.dict(monitor.os.environ, variables), patch.object(monitor, 'notify') as notify, \
                        patch.object(monitor, 'collect') as collect, redirect_stdout(StringIO()):
                    self.assertEqual(monitor.main(['--report-job', job, '--job-status', str(status)]), bool(status))
                    self.assertEqual([(call.args[0], call.kwargs['failed']) for call in notify.call_args_list],
                        [('https://example.invalid/' + purpose, bool(status)) for purpose in expected])
                    collect.assert_not_called()

    def test_full_backup_attempts_both_channels_even_if_one_delivery_fails(self):
        variables = {'DATABASE_BACKUP_FULL_HEARTBEAT_URL': 'https://example.invalid/full',
            'DATABASE_BACKUP_DAILY_HEARTBEAT_URL': 'https://example.invalid/daily'}
        with patch.dict(monitor.os.environ, variables), patch.object(monitor, 'notify',
                side_effect=[urllib.error.URLError('private'), None]) as notify, redirect_stdout(StringIO()):
            self.assertEqual(monitor.main(['--report-job', 'backup-full']), 1)
            self.assertEqual(notify.call_count, 2)

    def test_explicit_manual_checks_preserve_failure_without_external_delivery(self):
        for failed in (False, True):
            facts = healthy()
            if failed:
                facts['database']['archive_failed'] = True
            output = StringIO()
            with patch.dict(monitor.os.environ, {'DATABASE_BACKUP_ALERT_MODE': 'manual'}), \
                    patch.object(monitor, 'collect', return_value=facts), patch.object(monitor, 'time') as clock, \
                    patch.object(monitor, 'notify') as notify, redirect_stdout(output):
                clock.time.return_value = NOW
                self.assertEqual(monitor.main([]), int(failed))
                notify.assert_not_called()
            self.assertIn('delivery=manual_review unattended_alerts=false', output.getvalue())

    def test_explicit_manual_job_mode_retains_backup_failure(self):
        for job in ('backup-full', 'backup-diff', 'archive-check'):
            for status in (0, 7):
                with patch.dict(monitor.os.environ, {'DATABASE_BACKUP_ALERT_MODE': 'manual'}), \
                        patch.object(monitor, 'notify') as notify, redirect_stdout(StringIO()) as output:
                    self.assertEqual(monitor.main(['--report-job', job, '--job-status', str(status)]), bool(status))
                    notify.assert_not_called()
                    self.assertIn('unattended_alerts=false', output.getvalue())

    def test_unknown_alert_mode_is_not_a_silent_manual_fallback(self):
        with patch.dict(monitor.os.environ, {'DATABASE_BACKUP_ALERT_MODE': 'typo'}), \
                patch.object(monitor, 'collect') as collect, patch.object(monitor, 'notify') as notify, \
                patch('sys.stderr', StringIO()), self.assertRaises(SystemExit) as error:
            monitor.main([])
        self.assertEqual(error.exception.code, 2)
        collect.assert_not_called()
        notify.assert_not_called()

    @unittest.skipUnless(os.name == 'posix' and shutil.which('flock'), 'Linux maintenance wrapper')
    def test_linux_job_wrapper_retains_command_lock_and_delivery_failures(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            deploy = Path(monitor.__file__).parent
            script = (deploy / 'single-host-job.sh').read_text().replace('/usr/bin/docker', str(root / 'docker'))
            script = script.replace('/usr/bin/python3', sys.executable).replace('flock --wait 180', 'flock --wait 0')
            (root / 'job.sh').write_text(script)
            (root / 'docker').write_text('#!/bin/sh\necho SYNTHETIC_PRIVATE_COMMAND_OUTPUT\nexit "${FAKE_DOCKER_EXIT:-0}"\n')
            (root / 'docker').chmod(0o700)
            (root / 'check_database_backups.py').write_text(
                'import os,sys,json\nfrom pathlib import Path\n'
                'Path(os.environ["CALL_FILE"]).write_text(json.dumps(sys.argv[1:]))\n'
                'sys.exit(int(os.environ.get("FAKE_DELIVERY_EXIT","0")))\n')
            env = dict(os.environ, JSK_JOB_LOCK_FILE=str(root / 'jobs.lock'), CALL_FILE=str(root / 'call.json'))
            for docker_exit, delivery_exit, expected in ((0, 0, 0), (7, 0, 7), (0, 1, 69), (7, 1, 7)):
                run = subprocess.run(['bash', str(root / 'job.sh'), 'backup-full'], env=env | {
                    'FAKE_DOCKER_EXIT': str(docker_exit), 'FAKE_DELIVERY_EXIT': str(delivery_exit)},
                    text=True, capture_output=True)
                self.assertEqual(run.returncode, expected)
                self.assertEqual(json.loads((root / 'call.json').read_text()),
                    ['--report-job', 'backup-full', '--job-status', str(docker_exit)])
                self.assertNotIn('SYNTHETIC_PRIVATE', run.stdout + run.stderr)
            import fcntl
            with (root / 'jobs.lock').open('w') as locked:
                fcntl.flock(locked, fcntl.LOCK_EX | fcntl.LOCK_NB)
                run = subprocess.run(['bash', str(root / 'job.sh'), 'archive-check'], env=env,
                    text=True, capture_output=True)
            self.assertEqual(run.returncode, 75)
            self.assertEqual(json.loads((root / 'call.json').read_text()),
                ['--report-job', 'archive-check', '--job-status', '75'])

    @unittest.skipUnless(shutil.which('openssl'), 'Local TLS transport fixture needs openssl')
    def test_real_https_transport_rejects_redirect_and_carries_only_status(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '1',
                '-subj', '/CN=localhost', '-addext', 'subjectAltName=DNS:localhost',
                '-keyout', str(root / 'key'), '-out', str(root / 'cert')],
                check=True, capture_output=True)
            received = []

            class Handler(BaseHTTPRequestHandler):
                def do_POST(self):
                    received.append((self.path, self.rfile.read(int(self.headers.get('Content-Length', '0')))))
                    self.send_response(302 if self.path.endswith('redirect') else 204)
                    if self.path.endswith('redirect'):
                        self.send_header('Location', '/must-not-follow')
                    self.end_headers()

                def log_message(self, *args):
                    pass

            server = HTTPServer(('127.0.0.1', 0), Handler)
            context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
            context.load_cert_chain(str(root / 'cert'), str(root / 'key'))
            server.socket = context.wrap_socket(server.socket, server_side=True)
            thread = Thread(target=server.serve_forever, daemon=True); thread.start()
            trusted = ssl.create_default_context(cafile=str(root / 'cert'))
            opener = monitor.urllib.request.build_opener(monitor.NoRedirect,
                monitor.urllib.request.ProxyHandler({}), monitor.urllib.request.HTTPSHandler(context=trusted))
            base = 'https://localhost:' + str(server.server_port)
            try:
                monitor.notify(base + '/synthetic', failed=False, opener=opener)
                monitor.notify(base + '/synthetic', failed=True, opener=opener)
                with self.assertRaises(urllib.error.HTTPError):
                    monitor.notify(base + '/redirect', failed=False, opener=opener)
            finally:
                server.shutdown(); server.server_close(); thread.join(timeout=5)
            self.assertEqual(received, [('/synthetic', b''), ('/synthetic/fail', b''), ('/redirect', b'')])


if __name__ == '__main__':
    unittest.main()
