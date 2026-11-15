"""All-in-one SYNTHETIC lab: not a production entrypoint or deployment tool.

Run only with --synthetic-local, Docker --network=none and an explicit memory cap.
No .env, bind mount, Docker socket, production database or external service is read.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import secrets
import signal
import subprocess
import sys
from threading import Event, Thread
import time
import urllib.request
import ssl

ROOT = Path('/capacity')
REPORT = ROOT / 'report.json'
CHILDREN = []
SAMPLES = []
STOP = Event()
PHASE = 'initialization'


def command(args, *, user=None, capture=False, env=None, timeout=180):
    if user:
        args = ['gosu', user, *args]
    try:
        return subprocess.run(args, check=True, text=True, env=env,
            stdout=subprocess.PIPE if capture else None, timeout=timeout).stdout
    except subprocess.CalledProcessError as error:
        if capture and error.stdout:
            print(error.stdout[-4000:], file=sys.stderr, flush=True)
        raise


def spawn(args, name, *, user=None):
    handle = (ROOT / (name + '.log')).open('w')
    child = subprocess.Popen((['gosu', user] if user else []) + args,
        stdout=handle, stderr=subprocess.STDOUT, start_new_session=True)
    CHILDREN.append((child, handle, name))
    return child


def stop(name):
    for child, handle, label in CHILDREN:
        if label == name and child.poll() is None:
            os.killpg(child.pid, signal.SIGTERM)
            try:
                child.wait(timeout=45)
            except subprocess.TimeoutExpired:
                os.killpg(child.pid, signal.SIGKILL)
                child.wait(timeout=10)


def number(name):
    return int((Path('/sys/fs/cgroup') / name).read_text().strip())


def events():
    return dict(line.split() for line in Path('/sys/fs/cgroup/memory.events').read_text().splitlines())


def sample():
    previous = None
    while not STOP.wait(0.25):
        if PHASE != previous:
            print('CAPACITY_PHASE=' + PHASE, flush=True)
            previous = PHASE
        SAMPLES.append({'phase': PHASE, 'seconds': round(time.monotonic() - STARTED, 3),
            'bytes': number('memory.current'), 'swap_bytes': number('memory.swap.current')})


def wait_db(port=5432, *, require_primary=False):
    deadline = time.monotonic() + 120
    while time.monotonic() < deadline:
        if subprocess.run(['pg_isready', '-q', '-h', '127.0.0.1', '-p', str(port)]).returncode == 0:
            # A standby may accept read-only connections before the named target.
            # Do not inspect recovered business rows until target-action=promote
            # has actually completed.
            if not require_primary or sql('SELECT NOT pg_is_in_recovery()', port=port, database='postgres') == 't':
                return
        time.sleep(0.25)
    raise RuntimeError('Synthetic PostgreSQL did not become ready')


def sql(statement, port=5432, database='jsk_capacity'):
    return command(['psql', '-X', '-A', '-t', '-p', str(port), '-d', database,
        '-v', 'ON_ERROR_STOP=1', '-c', statement], user='postgres', capture=True).strip()


def pg(data, name, port=5432):
    return spawn(['postgres', '-D', str(data), '-p', str(port),
        '-c', 'listen_addresses=127.0.0.1', '-c', 'max_connections=20',
        '-c', 'shared_buffers=64MB', '-c', 'work_mem=2MB',
        '-c', 'maintenance_work_mem=32MB', '-c', 'max_parallel_workers=0',
        '-c', 'max_wal_size=256MB',
        '-c', 'ssl=on', '-c', f'ssl_cert_file={ROOT}/cert.pem',
        '-c', f'ssl_key_file={ROOT}/postgres.key', '-c', 'archive_timeout=60s',
        '-c', 'archive_mode=on' if port == 5432 else 'archive_mode=off',
        '-c', 'archive_command=pgbackrest --stanza=jsk archive-push %p'], name, user='postgres')


def workload(action, timeout=900):
    output = command(['python', '/lab/workload.py', action], user='capacityapp', capture=True, timeout=timeout)
    lines = output.splitlines()
    for line in reversed(lines):
        if line.startswith('CAPACITY_RESULT='):
            return json.loads(line.split('=', 1)[1])
    raise RuntimeError('Synthetic workload did not produce a result: ' + output[-1500:])


def request(path, cookie=''):
    request = urllib.request.Request('https://127.0.0.1:8443' + path)
    if cookie:
        request.add_header('Cookie', cookie)
    at = time.monotonic()
    with urllib.request.urlopen(request, context=ssl.create_default_context(cafile=str(ROOT / 'cert.pem')),
            timeout=45) as response:
        body = response.read()
        if response.status != 200:
            raise RuntimeError('Synthetic HTTP request failed')
    return round(time.monotonic() - at, 4), len(body)


def exercise(manifest):
    paths = [('/health/ready/', ''), ('/plans/', ''),
        *[(path, manifest['owner_cookie']) for path in manifest['owner_paths']],
        *[(path, manifest['customer_cookie']) for path in manifest['customer_paths']]]
    before = workload('snapshot')
    timings = []
    # Actual TLS/proxy/WSGI/database responses, two concurrent clients.
    def visit(item):
        path, cookie = item
        elapsed, size = request(path, cookie)
        return {'path': path, 'seconds': elapsed, 'bytes': size}
    with ThreadPoolExecutor(max_workers=2) as pool:
        for result in pool.map(visit, paths * 3):
            timings.append(result)
    if workload('snapshot') != before:
        raise AssertionError('HTTP reads changed retained financial evidence')
    return timings


def main():
    global PHASE, STARTED
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--synthetic-local', action='store_true', required=True)
    parser.add_argument('--workers', type=int, choices=(1, 2), default=1)
    args = parser.parse_args()
    # This helper cannot be repointed using ambient database/provider credentials.
    if ROOT.exists() or number('memory.max') > 805306368:
        raise RuntimeError('Requires a fresh disposable container capped at 768 MiB or less')
    routes = Path('/proc/net/route').read_text().splitlines()[1:]
    if any(line.split()[1] == '00000000' for line in routes):
        raise RuntimeError('Requires --network=none, without an external default route')
    if Path('/var/run/docker.sock').exists():
        raise RuntimeError('Docker socket must never be mounted in the lab')
    STARTED = time.monotonic()
    ROOT.mkdir(mode=0o755)
    for directory in ('source', 'restore', 'backups', 'media'):
        (ROOT / directory).mkdir()
    command(['chown', '-R', 'postgres:postgres', str(ROOT / 'source'), str(ROOT / 'restore'), str(ROOT / 'backups')])
    command(['chown', 'capacityapp:capacityapp', str(ROOT / 'media')])
    command(['openssl', 'req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '1',
        '-subj', '/CN=localhost', '-addext', 'subjectAltName=DNS:localhost,IP:127.0.0.1',
        '-keyout', str(ROOT / 'postgres.key'), '-out', str(ROOT / 'cert.pem')], capture=True)
    (ROOT / 'caddy.key').write_bytes((ROOT / 'postgres.key').read_bytes())
    command(['chown', 'postgres:postgres', str(ROOT / 'postgres.key')])
    command(['chown', 'capacityapp:capacityapp', str(ROOT / 'caddy.key')])
    for name in ('postgres.key', 'caddy.key'):
        (ROOT / name).chmod(0o600)
    password = secrets.token_urlsafe(24)
    (ROOT / 'pw').write_text(password)
    command(['chown', 'postgres:postgres', str(ROOT / 'pw')])
    (ROOT / 'pw').chmod(0o600)
    # Scrub inherited configuration instead of loading any developer .env.
    for name in list(os.environ):
        if name.startswith(('DJANGO_', 'DATABASE_', 'RAZORPAY_', 'R2_', 'GOOGLE_', 'POSTMARK_',
                'EMAIL_', 'PUBLIC_', 'SCHEME_', 'PGBACKREST_')):
            os.environ.pop(name, None)
    os.environ.update(DJANGO_SETTINGS_MODULE='django_project.settings',
        DJANGO_SECRET_KEY=secrets.token_urlsafe(48), DJANGO_DEBUG='False',
        DATABASE_URL=f'postgresql://jsk_app:{password}@127.0.0.1:5432/jsk_capacity?sslmode=verify-full&sslrootcert={ROOT}/cert.pem',
        ALLOWED_HOSTS='localhost,127.0.0.1,testserver', CSRF_TRUSTED_ORIGINS='https://127.0.0.1:8443',
        EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend', PAYMENT_GATEWAY='mock',
        MEDIA_STORAGE_BACKEND='filesystem', MEDIA_ROOT=str(ROOT / 'media'),
        IN_STORE_CASH_CONTRIBUTIONS_ENABLED='True', CONFIGURED_PLANS_ENABLED='False',
        PUBLIC_CUSTOMER_REGISTRATION_ENABLED='True', CUSTOMER_ENROLMENT_REQUESTS_ENABLED='True',
        SCHEME_REMINDERS_ENABLED='True', SCHEME_REMINDER_BASE_URL='https://127.0.0.1:8443',
        DEFAULT_FROM_EMAIL='capacity@example.invalid', SERVER_EMAIL='capacity@example.invalid',
        APP_RELEASE='synthetic-capacity-only',
        PGBACKREST_CONFIG=str(ROOT / 'pgbackrest.conf'))
    (ROOT / 'pgbackrest.conf').write_text('[global]\nrepo1-path=/capacity/backups\nrepo1-retention-full=2\n'
        'repo1-cipher-type=aes-256-cbc\nrepo1-cipher-pass=' + secrets.token_urlsafe(32) +
        '\nprocess-max=1\nlog-level-console=warn\n[jsk]\npg1-path=/capacity/source\npg1-socket-path=/var/run/postgresql\n')
    command(['chown', 'postgres:postgres', str(ROOT / 'pgbackrest.conf')])
    (ROOT / 'pgbackrest.conf').chmod(0o600)
    command(['initdb', '-D', str(ROOT / 'source'), '--auth-host=scram-sha-256', '--auth-local=peer',
        '--pwfile=' + str(ROOT / 'pw')], user='postgres', capture=True)
    sampler = Thread(target=sample, daemon=True)
    sampler.start()
    report = {'workers': args.workers, 'threads': 2 if args.workers == 1 else 1,
        'shared_limit_bytes': number('memory.max'), 'host_ram_assumption_bytes': 961 * 1024 * 1024,
        'network': 'none', 'synthetic': True, 'started_utc': datetime.now(timezone.utc).isoformat(),
        'scope': 'one cgroup; PostgreSQL, Caddy, Django, load client, maintenance and restore; not a complete VM'}
    try:
        PHASE = 'database_and_migration'
        pg(ROOT / 'source', 'postgres')
        wait_db()
        report['postgres_version'] = sql('SHOW server_version', database='postgres')
        report['python_version'] = sys.version.split()[0]
        # CREATEDB is lab-only, for isolated Django transaction/concurrency tests.
        sql("CREATE ROLE jsk_app LOGIN CREATEDB PASSWORD '" + password + "'", database='postgres')
        command(['createdb', '-O', 'jsk_app', 'jsk_capacity'], user='postgres')
        command(['pgbackrest', '--stanza=jsk', 'stanza-create'], user='postgres')
        manifest = workload('seed')
        report['seed'] = {k:v for k,v in manifest.items() if 'cookie' not in k}
        baseline = workload('snapshot')
        (ROOT / 'Caddyfile').write_text('{\nadmin off\nauto_https disable_redirects\n}\n'
            'https://localhost:8443 {\ntls /capacity/cert.pem /capacity/caddy.key\n'
            'reverse_proxy 127.0.0.1:8000\n}\n')
        PHASE = 'web_and_proxy_startup'
        spawn(['gunicorn', '--bind', '127.0.0.1:8000', '--workers', str(args.workers),
            '--threads', str(report['threads']), '--timeout', '45', '--max-requests', '200',
            '--max-requests-jitter', '20', '--error-logfile', '-', 'django_project.wsgi'], 'gunicorn', user='capacityapp')
        spawn(['caddy', 'run', '--config', str(ROOT / 'Caddyfile'), '--adapter', 'caddyfile'], 'caddy', user='capacityapp')
        deadline = time.monotonic() + 90
        while True:
            try:
                request('/health/ready/')
                break
            except Exception:
                if time.monotonic() > deadline:
                    raise
                time.sleep(0.5)
        PHASE = 'concurrent_http'
        report['http'] = exercise(manifest)
        PHASE = 'jobs_and_http'
        with ThreadPoolExecutor(max_workers=2) as pool:
            reads = pool.submit(exercise, manifest)
            report['jobs'] = workload('jobs')
            report['http_with_jobs'] = reads.result()
        PHASE = 'financial_tests_and_http'
        with ThreadPoolExecutor(max_workers=2) as pool:
            reads = pool.submit(exercise, manifest)
            report['financial_tests'] = workload('financial-tests', timeout=1200)
            report['http_with_financial_tests'] = reads.result()
        PHASE = 'image_upload'
        report['image'] = workload('image')
        PHASE = 'backup_and_http'
        with ThreadPoolExecutor(max_workers=2) as pool:
            reads = pool.submit(exercise, manifest)
            at = time.monotonic()
            command(['pgbackrest', '--stanza=jsk', '--type=full', 'backup'], user='postgres', timeout=240)
            report['backup_seconds'] = round(time.monotonic() - at, 3)
            report['http_with_backup'] = reads.result()
        if workload('snapshot') != baseline:
            raise AssertionError('Retained synthetic history changed')
        PHASE = 'pitr_and_restart'
        sql('CREATE TABLE capacity_marker (name text PRIMARY KEY)')
        sql("INSERT INTO capacity_marker VALUES ('before')")
        sql("SELECT pg_create_restore_point('jsk_capacity_safe')")
        sql("INSERT INTO capacity_marker VALUES ('after')")
        wal = sql('SELECT pg_walfile_name(pg_current_wal_insert_lsn())')
        sql('SELECT pg_switch_wal()')
        command(['pgbackrest', '--stanza=jsk', 'check'], user='postgres')
        # An actual archive retrieval proves the recovery WAL left pg_wal.
        command(['pgbackrest', '--stanza=jsk', 'archive-get', wal, '/capacity/backups/retrieved-wal'], user='postgres')
        stop('gunicorn'); stop('caddy'); stop('postgres')
        at = time.monotonic()
        command(['pgbackrest', '--stanza=jsk', '--pg1-path=/capacity/restore', '--type=name',
            '--target=jsk_capacity_safe', '--target-action=promote', 'restore'], user='postgres', timeout=240)
        pg(ROOT / 'restore', 'restored-postgres', port=5433)
        wait_db(port=5433, require_primary=True)
        if sql('SELECT string_agg(name,\',\' ORDER BY name) FROM capacity_marker', port=5433) != 'before':
            raise AssertionError('Point-in-time restore did not exclude the later committed marker')
        os.environ['DATABASE_URL'] = os.environ['DATABASE_URL'].replace(':5432/', ':5433/')
        if workload('snapshot') != baseline:
            raise AssertionError('Restored retained financial records differ')
        report['restore_checks'] = workload('jobs')
        report['pitr_seconds'] = round(time.monotonic() - at, 3)
        report['pitr_marker'] = 'before present; after absent'
        stop('restored-postgres')
        pg(ROOT / 'restore', 'restored-restart', port=5433)
        wait_db(port=5433, require_primary=True)
        if workload('snapshot') != baseline:
            raise AssertionError('Restart lost restored financial records')
        report['restart_persistence'] = True
        report['status'] = 'passed'
    except BaseException as error:
        report['status'] = 'failed'
        report['failed_phase'] = PHASE
        report['error'] = str(error)
        for _, handle, name in CHILDREN:
            handle.flush()
            print(name + ': ' + (ROOT / (name + '.log')).read_text(errors='replace')[-3000:], file=sys.stderr)
        raise
    finally:
        STOP.set(); sampler.join(timeout=5)
        for _, _, name in reversed(CHILDREN):
            stop(name)
        report['memory_peak_bytes'] = number('memory.peak')
        report['memory_events'] = events()
        report['memory_samples'] = SAMPLES
        report['duration_seconds'] = round(time.monotonic() - STARTED, 3)
        REPORT.write_text(json.dumps(report, indent=2, sort_keys=True))
        print('CAPACITY_REPORT=' + json.dumps({k:v for k,v in report.items() if k not in {
            'memory_samples','http','http_with_jobs','http_with_financial_tests','http_with_backup'}}), flush=True)


if __name__ == '__main__':
    main()
