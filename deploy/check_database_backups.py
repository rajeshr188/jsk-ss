"""Read-only single-host backup monitor; stdlib only, no Django process/secrets in logs."""
import argparse
from http.client import HTTPException
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request


MIB = 1024 ** 2
GIB = 1024 ** 3
SQL = """
SET statement_timeout='5s';
SET default_transaction_read_only=on;
SELECT json_build_object(
 'system_id', (SELECT system_identifier::text FROM pg_control_system()),
 'recovery', pg_is_in_recovery(),
 'archive_on', current_setting('archive_mode') = 'on',
 'archive_command_ok', current_setting('archive_command') = 'pgbackrest --stanza=jsk archive-push %p',
 'archive_timeout', EXTRACT(EPOCH FROM current_setting('archive_timeout')::interval),
 'archive_failed', last_failed_time IS NOT NULL AND
    (last_archived_time IS NULL OR last_failed_time > last_archived_time),
 'pending_count', (SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'),
 'pending_age', (SELECT COALESCE(MAX(EXTRACT(EPOCH FROM
    clock_timestamp() - (pg_stat_file('pg_wal/archive_status/' || name, true)).modification)), 0)
    FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'),
 'wal_bytes', (SELECT COALESCE(sum(size), 0) FROM pg_ls_waldir())
) FROM pg_stat_archiver;
"""


def command(*args):
    result = subprocess.run(['/usr/bin/docker', *args], capture_output=True,
        text=True, encoding='utf-8', errors='replace', timeout=40)
    if result.returncode:
        # Repository errors can include protected URLs. Emit only our fixed issue codes.
        raise RuntimeError('probe_failed')
    return result.stdout


def collect(*, postgres='jsk-savings-postgres-1', web='jsk-savings-web-1',
        caddy='jsk-savings-caddy-1', disk_path='/var/lib/docker', run=command, disk_probe=None):
    """Each failure is independent: an unreachable repository must not hide disk/WAL pressure."""
    facts = {'probe_errors': [], 'containers': {}}

    def probe(name, action):
        try:
            facts[name] = action()
        except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.TimeoutExpired):
            facts['probe_errors'].append(name + '_unavailable')

    probe('repository', lambda: json.loads(run('exec', '--user', 'postgres', postgres,
        'pgbackrest', '--stanza=jsk', '--output=json', '--io-timeout=10',
        '--protocol-timeout=30', 'info')))
    probe('database', lambda: json.loads(run('exec', '--user', 'postgres', postgres,
        'psql', '-X', '-q', '-A', '-t', '-d', 'postgres', '-v', 'ON_ERROR_STOP=1', '-c', SQL)))

    def disk():
        usage = shutil.disk_usage(disk_path)
        stats = os.statvfs(disk_path)
        return {'free': usage.free, 'total': usage.total,
            'inodes_free': stats.f_favail, 'inodes_total': stats.f_files}

    probe('host_disk', disk_probe or disk)

    def database_disk():
        # Also inspect PGDATA's filesystem if Docker uses a separate data mount.
        available, block, total, inodes, free_inodes = map(int, run('exec', postgres,
            'stat', '-f', '-c', '%a %S %b %c %d', '/var/lib/postgresql/18/docker').split())
        return {'free': available * block, 'total': total * block,
            'inodes_free': free_inodes, 'inodes_total': inodes}

    probe('database_disk', database_disk)
    for name, container in (('postgres', postgres), ('web', web), ('caddy', caddy)):
        try:
            state = json.loads(run('inspect', '--format', '{{json .State}}', container))
            values = run('exec', container, 'cat', '/sys/fs/cgroup/memory.events').splitlines()
            events = dict(line.split() for line in values)
            facts['containers'][name] = {'running': state['Running'],
                'health': state.get('Health', {}).get('Status'),
                'oom': state.get('OOMKilled') or int(events['oom']) > 0 or int(events['oom_kill']) > 0}
        except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.TimeoutExpired):
            facts['probe_errors'].append(name + '_unavailable')
    # Check expiry only; application connections continue to verify the database certificate.
    probe('certificate_ok', lambda: run('exec', postgres, 'openssl', 'x509', '-noout',
        '-checkend', '604800', '-in', '/run/postgresql/server.crt') is not None)
    return facts


def assess(facts, *, now=None):
    """Return fixed, non-sensitive issue codes; missing/malformed evidence fails closed."""
    now = time.time() if now is None else now
    issues = list(facts.get('probe_errors', []))
    try:
        db = facts['database']
        if (db['recovery'] or not db['archive_on'] or not db['archive_command_ok']
                or not 0 < float(db['archive_timeout']) <= 60):
            issues.append('archive_configuration')
        if db['archive_failed']:
            issues.append('archive_failure')
        if int(db['pending_count']) and float(db['pending_age']) > 180:
            issues.append('archive_queue_stale')
        if int(db['wal_bytes']) >= GIB:
            issues.append('wal_growth')
    except (KeyError, TypeError, ValueError):
        issues.append('database_evidence_invalid')
    try:
        stanza, = facts['repository']
        if stanza['name'] != 'jsk' or stanza['status']['code'] != 0 or stanza['cipher'] != 'aes-256-cbc':
            raise ValueError('repository_not_healthy')
        # Never let a recent backup from an old/recreated cluster conceal missing protection.
        current_ids = {item['id'] for item in stanza['db']
            if str(item['system-id']) == str(facts['database']['system_id'])}
        backups = [item for item in stanza['backup'] if item['database']['id'] in current_ids
            and not item.get('error', False)]
        newest = max(int(item['timestamp']['stop']) for item in backups)
        full = max(int(item['timestamp']['stop']) for item in backups if item['type'] == 'full')
        if newest > now + 300 or full > now + 300:
            issues.append('backup_clock_invalid')
        if now - newest > 30 * 3600:
            issues.append('backup_stale')
        if now - full > 8 * 86400:
            issues.append('full_backup_stale')
    except (KeyError, TypeError, ValueError):
        issues.append('backup_evidence_invalid')
    for name in ('host_disk', 'database_disk'):
        try:
            disk = facts[name]
            if disk['total'] <= 0 or disk['free'] < 2 * GIB or disk['free'] * 100 < disk['total'] * 15:
                issues.append(name + '_space')
            if disk['inodes_total'] <= 0 or disk['inodes_free'] * 100 < disk['inodes_total'] * 10:
                issues.append(name + '_inodes')
        except (KeyError, TypeError, ValueError):
            issues.append(name + '_invalid')
    for name in ('postgres', 'web', 'caddy'):
        try:
            container = facts['containers'][name]
            if not container['running'] or container['health'] not in (('healthy',) if name != 'caddy' else (None, 'healthy')):
                issues.append(name + '_unhealthy')
            if container['oom']:
                issues.append(name + '_oom')
        except (KeyError, TypeError):
            issues.append(name + '_evidence_invalid')
    if not facts.get('certificate_ok'):
        issues.append('database_certificate_expiry')
    return sorted(set(issues))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        return None


def notify(url, *, failed, opener=None):
    """Only a status signal, no SQL/repository/customer/host facts or redirect leaks."""
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != 'https' or not parts.hostname or parts.username or parts.password or parts.query or parts.fragment:
        raise ValueError('Invalid protected heartbeat URL')
    target = url.rstrip('/') + ('/fail' if failed else '')
    request = urllib.request.Request(target, data=b'', method='POST')
    opener = opener or urllib.request.build_opener(NoRedirect)
    with opener.open(request, timeout=10) as response:
        if not 200 <= response.status < 300:
            raise ValueError('Heartbeat rejected')
        # Healthchecks deliberately also returns 200 for unknown/rate-limited
        # UUIDs. HTTP success alone must not mark a missing check as delivered.
        if parts.hostname in {'hc-ping.com', 'hchk.io'} and response.read(64).strip() != b'OK':
            raise ValueError('Heartbeat acknowledgement rejected')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--local-only', action='store_true', help='Explicit engineering check; no external acceptance')
    parser.add_argument('--postgres-container', default='jsk-savings-postgres-1')
    parser.add_argument('--web-container', default='jsk-savings-web-1')
    parser.add_argument('--caddy-container', default='jsk-savings-caddy-1')
    parser.add_argument('--disk-path', default='/var/lib/docker')
    parser.add_argument('--report-job', choices=('backup-full', 'backup-diff', 'archive-check'))
    parser.add_argument('--job-status', type=int, default=0)
    args = parser.parse_args(argv)
    alert_mode = os.environ.get('DATABASE_BACKUP_ALERT_MODE', 'external')
    if alert_mode not in {'external', 'manual'}:
        parser.error('DATABASE_BACKUP_ALERT_MODE must be external or manual')
    if args.report_job:
        if args.local_only or not 0 <= args.job_status <= 255:
            parser.error('Job reporting refuses local-only and requires a valid exit status')
        if alert_mode == 'manual':
            print('database_backup_job job=' + args.report_job + ' status=' +
                ('failed' if args.job_status else 'ok') +
                ' delivery=manual_review unattended_alerts=false')
            return 1 if args.job_status else 0
        # A full backup also satisfies the daily backup deadline on Sunday.
        # Daily differential success never clears the independent weekly signal.
        variables = {'backup-full': ('DATABASE_BACKUP_FULL_HEARTBEAT_URL', 'DATABASE_BACKUP_DAILY_HEARTBEAT_URL'),
            'backup-diff': ('DATABASE_BACKUP_DAILY_HEARTBEAT_URL',),
            'archive-check': ('DATABASE_ARCHIVE_CHECK_HEARTBEAT_URL',)}[args.report_job]
        delivery = 'heartbeat'
        for variable in variables:
            try:
                notify(os.environ.get(variable, ''), failed=bool(args.job_status))
            except (OSError, ValueError, urllib.error.URLError, HTTPException):
                delivery = 'failed'
        print('database_backup_job job=' + args.report_job + ' status=' +
            ('failed' if args.job_status or delivery == 'failed' else 'ok') + ' delivery=' + delivery)
        return 1 if args.job_status or delivery == 'failed' else 0
    issues = assess(collect(postgres=args.postgres_container, web=args.web_container,
        caddy=args.caddy_container, disk_path=args.disk_path))
    if args.local_only:
        delivery = 'local_only'
    elif alert_mode == 'manual':
        delivery = 'manual_review unattended_alerts=false'
    else:
        try:
            notify(os.environ.get('DATABASE_BACKUPS_HEARTBEAT_URL', ''), failed=bool(issues))
            delivery = 'heartbeat'
        except (OSError, ValueError, urllib.error.URLError, HTTPException):
            delivery = 'failed'
            issues.append('alert_delivery_failed')
    print('database_backup_check status=' + ('failed' if issues else 'ok') +
        ' delivery=' + delivery + ' issues=' + (','.join(issues) or 'none'))
    return 1 if issues else 0


if __name__ == '__main__':
    sys.exit(main())
