"""Opt-in local PostgreSQL wrapper smoke; synthetic resources only, no production env."""
import argparse
import json
from pathlib import Path
import secrets
import subprocess
import time
import uuid

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--synthetic-local', action='store_true', required=True)
parser.add_argument('--output-dir', type=Path, required=True, help='Ignored local scratch directory')
args = parser.parse_args()
root = args.output_dir.resolve() / ('pg-smoke-' + uuid.uuid4().hex[:10])
root.mkdir()
name = 'jsk-capacity-pg-smoke-' + uuid.uuid4().hex[:8]
volume = name + '-data'
label = 'com.jsk.synthetic-capacity=true'
def run(*args, check=True):
    result = subprocess.run(['docker', *args], text=True, capture_output=True)
    if check and result.returncode:
        raise RuntimeError(result.stderr[-2000:] + result.stdout[-2000:])
    return result
admin = secrets.token_urlsafe(24)
app = secrets.token_urlsafe(24)
(root/'postgres_admin_password').write_text(admin)
(root/'postgres_app_password').write_text(app)
(root/'pgbackrest_configuration').write_text('[global]\nrepo1-path=/var/lib/postgresql/backup\nrepo1-retention-full=2\nrepo1-cipher-type=aes-256-cbc\nrepo1-cipher-pass=' + secrets.token_urlsafe(32) + '\nprocess-max=1\nlog-level-console=warn\n[jsk]\npg1-path=/var/lib/postgresql/18/docker\npg1-socket-path=/run/postgresql\n')
run('run','--rm','--network','none','--entrypoint','openssl','--mount',f'type=bind,src={root},dst=/synthetic',
    'jsk-capacity:single-host','req','-x509','-newkey','rsa:2048','-nodes','-days','1','-subj','/CN=postgres',
    '-addext','subjectAltName=DNS:postgres,IP:127.0.0.1',
    '-keyout','/synthetic/postgres_server_key','-out','/synthetic/postgres_server_certificate')
run('volume','create','--label',label,volume)
def start():
    run('run','-d','--name',name,'--label',label,'--network','none','--read-only',
        '--memory','256m','--memory-swap','256m','--cpus','1','--pids-limit','64',
        '--tmpfs','/run/postgresql:rw,size=8m,mode=0755','--tmpfs','/tmp:rw,size=16m,mode=1777',
        '--mount',f'type=bind,src={root},dst=/run/secrets,readonly',
        '--mount',f'type=volume,src={volume},dst=/var/lib/postgresql',
        '-e','POSTGRES_USER=postgres','-e','POSTGRES_DB=jsk_savings',
        '-e','POSTGRES_PASSWORD_FILE=/run/secrets/postgres_admin_password',
        '-e','PGDATA=/var/lib/postgresql/18/docker','-e','PGBACKREST_CONFIG=/run/postgresql/pgbackrest.conf',
        'jsk-postgres:single-host-candidate','postgres',
        '-c','shared_buffers=64MB','-c','work_mem=2MB','-c','maintenance_work_mem=32MB',
        '-c','max_connections=20','-c','max_parallel_workers=0','-c','max_wal_size=256MB',
        '-c','ssl=on','-c','ssl_cert_file=/run/postgresql/server.crt','-c','ssl_key_file=/run/postgresql/server.key',
        '-c','archive_mode=on','-c','archive_timeout=60s',
        '-c','archive_command=pgbackrest --stanza=jsk archive-push %p')
    deadline = time.monotonic() + 90
    while time.monotonic() < deadline:
        r = run('exec',name,'pg_isready','-q','-h','127.0.0.1',check=False)
        if r.returncode == 0:
            return
        time.sleep(.5)
    raise RuntimeError(run('logs',name).stdout[-3000:])
def psql(sql):
    url = f'postgresql://jsk_app:{app}@127.0.0.1:5432/jsk_savings?sslmode=verify-full&sslrootcert=/run/secrets/postgres_server_certificate'
    return run('exec',name,'psql','-X','-A','-t',url,'-v','ON_ERROR_STOP=1','-c',sql).stdout.strip()
report = {'scope':'synthetic PostgreSQL wrapper; read-only root; 256MiB/no-swap; no external network'}
try:
    start()
    assert psql('SELECT rolsuper OR rolcreatedb OR rolcreaterole FROM pg_roles WHERE rolname=current_user') == 'f'
    assert psql('SELECT ssl FROM pg_stat_ssl WHERE pid=pg_backend_pid()') == 't'
    psql('CREATE TABLE capacity_persistence (n int PRIMARY KEY); INSERT INTO capacity_persistence VALUES (42)')
    for args in (('stanza-create',),('check',),('--type=full','backup')):
        run('exec','--user','postgres',name,'pgbackrest','--stanza=jsk',*args)
    report['encrypted_backup'] = True
    inspect = json.loads(run('inspect',name).stdout)[0]
    assert inspect['HostConfig']['Memory'] == 256*1024**2
    assert not inspect['NetworkSettings']['Ports'].get('5432/tcp')
    run('rm','-f',name)
    start()
    assert psql('SELECT n FROM capacity_persistence') == '42'
    report['container_replacement_preserves_data'] = True
    report['least_privilege_and_verified_tls'] = True
    report['status'] = 'passed'
except Exception as e:
    report['status'] = 'failed'
    report['error'] = str(e)
    print(run('logs',name,check=False).stdout[-3000:])
    raise
finally:
    # Exact synthetic resources created above, never production or other projects.
    run('rm','-f',name,check=False)
    run('volume','rm',volume,check=False)
    (root/'report.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report))
