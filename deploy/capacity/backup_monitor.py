"""Only called by the isolated R2 harness; no production targets or host mutations."""
import json
import time

from deploy import check_database_backups as monitor


def exercise(*, docker, container, report):
    pg = container('postgres')

    def sql(statement):
        return docker('exec', '--user', 'postgres', pg, 'psql', '-X', '-q', '-A', '-t',
            '-d', 'jsk_savings', '-v', 'ON_ERROR_STOP=1', '-c', statement).stdout.strip()

    def run(*args):
        return docker(*args, timeout=40).stdout

    def filesystem():
        available, block, total, inodes, free_inodes = map(int, run('exec', pg,
            'stat', '-f', '-c', '%a %S %b %c %d', '/var/lib/postgresql/18/docker').split())
        return {'free': available * block, 'total': total * block,
            'inodes_free': free_inodes, 'inodes_total': inodes}

    def facts():
        return monitor.collect(postgres=pg, web=container('web'), caddy=container('caddy'),
            run=run, disk_probe=filesystem)

    # Workstation Docker filesystem for both disk probes; real Ubuntu root/inodes
    # and an actual external responder remain deployment acceptance.
    print('THREE_CONTAINER_PHASE=automatic_R2_archival', flush=True)
    sql('CREATE TABLE capacity_archive_probe (n int PRIMARY KEY)')
    sql('INSERT INTO capacity_archive_probe VALUES (1)')
    wal = sql('SELECT pg_walfile_name(pg_current_wal_insert_lsn())')
    started = time.monotonic()
    deadline = started + 180
    while sql("SELECT EXISTS (SELECT 1 FROM pg_ls_archive_statusdir() WHERE name='" + wal + ".done')") != 't':
        if time.monotonic() > deadline:
            raise RuntimeError('Automatic WAL archival did not complete within the trial bound')
        time.sleep(2)
    elapsed = round(time.monotonic() - started, 3)
    docker('exec', '--user', 'postgres', pg, 'pgbackrest', '--stanza=jsk', 'archive-get',
        wal, '/var/lib/postgresql/monitor-retrieved-wal', timeout=120)
    observed = facts()
    issues = monitor.assess(observed)
    if issues:
        raise AssertionError('Healthy backup monitor refused: ' + ','.join(issues))
    print('THREE_CONTAINER_PHASE=archive_failure_detection', flush=True)
    docker('exec', '--user', 'postgres', pg, 'pgbackrest', '--stanza=jsk', 'stop')
    try:
        sql('INSERT INTO capacity_archive_probe VALUES (2)')
        deadline = time.monotonic() + 150
        while not json.loads(sql(monitor.SQL))['archive_failed']:
            if time.monotonic() > deadline:
                raise RuntimeError('Injected archive failure was not observed')
            time.sleep(2)
        failed = monitor.assess(facts())
        if 'archive_failure' not in failed:
            raise AssertionError('Monitor missed the real archive failure')
    finally:
        docker('exec', '--user', 'postgres', pg, 'pgbackrest', '--stanza=jsk', 'start')
    deadline = time.monotonic() + 150
    while True:
        state = json.loads(sql(monitor.SQL))
        if not state['archive_failed'] and not state['pending_count']:
            break
        if time.monotonic() > deadline:
            raise RuntimeError('Archive did not recover after releasing the synthetic stop')
        time.sleep(2)
    if monitor.assess(facts()):
        raise AssertionError('Monitor did not return healthy after archive recovery')
    report['backup_monitor'] = {'healthy': True, 'automatic_archive_seconds': elapsed,
        'archive_retrieval': True, 'injected_archive_failure_detected': True,
        'recovery_healthy': True, 'disk_scope': 'workstation Docker data filesystem; not production host',
        'external_alert_delivery': 'not exercised; no real recipient contacted'}
