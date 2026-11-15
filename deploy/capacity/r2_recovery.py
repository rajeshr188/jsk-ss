"""Synthetic R2 recovery helpers. Never accepts a production repository prefix."""
import configparser
from io import StringIO
import json
import re
import time

from deploy.single_host import validate_repository


def evaluation_config(text, bucket, run_id):
    try:
        validate_repository(text, media_bucket='jsk-production-media')
        config=configparser.ConfigParser(interpolation=None)
        config.read_string(text)
    except (configparser.Error, ValueError, KeyError):
        # ConfigParser otherwise echoes malformed credential lines in tracebacks.
        raise ValueError('Protected R2 configuration is invalid; inspect it locally') from None
    values=config['global']
    prefix=values.get('repo1-path','')
    if (bucket!='jsk-postgres-backups' or values['repo1-s3-bucket']!=bucket
            or not re.fullmatch(r'/jsk-evaluation-[a-f0-9]+',prefix)
            or not re.fullmatch(r'[a-f0-9]{10}',run_id)
            or any('REPLACE_' in value for value in values.values())):
        raise ValueError('Requires the approved backup bucket and a fresh synthetic evaluation prefix')
    values['repo1-path']=prefix+'/run-'+run_id
    # Fewer small S3 objects while retaining a small retry/memory boundary.
    values['repo1-bundle']='y'
    values['repo1-bundle-size']='4MiB'
    values['repo1-bundle-limit']='1MiB'
    output=StringIO(); config.write(output)
    secrets=tuple(values[key] for key in ('repo1-s3-key','repo1-s3-key-secret','repo1-cipher-pass'))
    return output.getvalue(), values['repo1-path'], secrets


def recover_from_r2(*, docker, compose, container, profile, profile_path, token,
        project, baseline, workload, client_action, report, volumes):
    """Delete the stopped synthetic source, then recover onto an empty new volume."""
    def sql(statement):
        return docker('exec','--user','postgres',container('postgres'),'psql','-X','-A','-t',
            '-d','jsk_savings','-v','ON_ERROR_STOP=1','-c',statement).stdout.strip()
    def pgbackrest(*args,timeout=900):
        return docker('exec','--user','postgres',container('postgres'),'pgbackrest','--stanza=jsk',*args,timeout=timeout)
    print('THREE_CONTAINER_PHASE=R2_archive_and_restore_point',flush=True)
    target='jsk_r2_safe_'+project.rsplit('-',1)[1]
    sql('CREATE TABLE capacity_marker (name text PRIMARY KEY)')
    sql("INSERT INTO capacity_marker VALUES ('before')")
    sql("SELECT pg_create_restore_point('"+target+"')")
    sql("INSERT INTO capacity_marker VALUES ('after')")
    assert sql("SELECT string_agg(name,',' ORDER BY name) FROM capacity_marker")=='after,before'
    wal=sql('SELECT pg_walfile_name(pg_current_wal_insert_lsn())')
    sql('SELECT pg_switch_wal()')
    pgbackrest('check')
    pgbackrest('archive-get',wal,'/var/lib/postgresql/evaluation-retrieved-wal')
    archive_sha=docker('exec',container('postgres'),'sha256sum','/var/lib/postgresql/evaluation-retrieved-wal').stdout.split()[0]
    info=json.loads(pgbackrest('--output=json','info').stdout)[0]
    if info['status']['code']!=0 or info.get('cipher')!='aes-256-cbc' or not info['backup']:
        raise AssertionError('No valid encrypted backup in R2')
    report['r2_backup_summary']={'cipher':info['cipher'],'backup_count':len(info['backup']),
        'last_backup_type':info['backup'][-1]['type'],'archive_retrieved_sha256':archive_sha}
    old_volume=profile['volumes']['postgres_data']['name']
    compose('stop','web','caddy','postgres',timeout=180)
    compose('rm','-f','web','caddy','postgres')
    owned=json.loads(docker('volume','inspect',old_volume).stdout)[0]
    if owned['Labels'].get('com.jsk.synthetic-capacity')!=token:
        raise RuntimeError('Refusing unrelated source volume deletion')
    docker('volume','rm',old_volume)
    report['source_volume_removed_before_restore']=True
    fresh=project+'-restored-data'
    docker('volume','create','--label','com.jsk.synthetic-capacity='+token,fresh)
    volumes.append(fresh)
    profile['volumes']['postgres_data']['name']=fresh
    profile_path.write_text(json.dumps(profile))
    print('THREE_CONTAINER_PHASE=fresh_R2_PITR',flush=True)
    at=time.monotonic()
    command=('install -d -o postgres -g postgres -m 0700 /var/lib/postgresql/18/docker && '
        'exec gosu postgres pgbackrest --stanza=jsk --type=name --target='+target+' --target-action=promote restore')
    compose('run','--rm','--no-deps','postgres','bash','-c',command,timeout=900)
    compose('up','-d','--no-deps','--no-build','--pull','never','postgres')
    deadline=time.monotonic()+180
    while True:
        ready=docker('exec','--user','postgres',container('postgres'),'psql','-X','-A','-t',
            '-d','postgres','-c','SELECT NOT pg_is_in_recovery()',check=False)
        if ready.returncode==0 and ready.stdout.strip()=='t': break
        if time.monotonic()>deadline: raise RuntimeError('R2 recovery did not reach target promotion')
        time.sleep(.5)
    if sql("SELECT string_agg(name,',' ORDER BY name) FROM capacity_marker")!='before':
        raise AssertionError('R2 PITR included later committed data')
    compose('up','-d','--no-build','--pull','never','web','caddy',timeout=180)
    if workload('snapshot')!=baseline: raise AssertionError('R2 restore changed financial row hashes')
    report['restored_integrity']=workload('jobs')
    client_action('verify')
    report['r2_restore_seconds']=round(time.monotonic()-at,3)
    report['r2_target_marker']='before present; after absent'
    report['r2_financial_hashes_match']=True
    # Restart both application/database generations after the independent restore.
    compose('restart','web','postgres',timeout=180)
    deadline=time.monotonic()+120
    while True:
        if docker('inspect',container('web'),'--format','{{.State.Health.Status}}').stdout.strip()=='healthy': break
        if time.monotonic()>deadline: raise RuntimeError('Restored app restart was not healthy')
        time.sleep(.5)
    if workload('snapshot')!=baseline: raise AssertionError('Restart lost restored financial rows')
    client_action('verify')
    report['r2_restart_persistence']=True
    # Leave only non-secret local evidence. Delete just this fresh run's stanza.
    compose('stop','web','postgres',timeout=180)
    compose('run','--rm','--no-deps','postgres','bash','-c',
        'gosu postgres pgbackrest --stanza=jsk stop && exec gosu postgres pgbackrest --stanza=jsk --force stanza-delete',timeout=300)
    report['r2_synthetic_stanza_deleted']=True
    remaining=json.loads(compose('run','--rm','--no-deps','postgres','gosu','postgres','pgbackrest',
        '--output=json','repo-ls',timeout=120).stdout)
    report['r2_evaluation_prefix_empty']=not (set(remaining)-{'.'})
    if not report['r2_evaluation_prefix_empty']:
        raise AssertionError('Synthetic R2 objects remain; cleanup needs review')
