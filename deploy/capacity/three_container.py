"""Opt-in workstation rehearsal of the candidate's separate container limits.

No production env is read. Networks stay internal except explicit R2 egress for
PostgreSQL; no host ports are published. An external synthetic client drives
HTTPS. Backups use local POSIX by default, or an opt-in synthetic R2 repository.
"""
import argparse
from copy import deepcopy
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import secrets
import statistics
import subprocess
import sys
from threading import Event, Thread
import time
import uuid

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from deploy.single_host import validate_topology

SECRET_VALUES=()


def redact(value):
    for secret in SECRET_VALUES:
        if secret: value=value.replace(secret,'[REDACTED]')
    return value


def docker(*args, env=None, timeout=120, check=True):
    result = subprocess.run(['docker', *args], text=True, capture_output=True,
        encoding='utf-8', errors='replace', env=env, timeout=timeout)
    result.stdout=redact(result.stdout); result.stderr=redact(result.stderr)
    if check and result.returncode:
        # All inputs are synthetic, but do not echo environment/credential output.
        raise RuntimeError('Docker operation failed: ' + ' '.join(args[:3]) + '\n' + result.stderr[-1600:])
    return result


def isolated_profile(rendered, project, token, root, images, *, r2=False):
    """Derive the runtime from the real candidate; isolate every host resource."""
    validate_topology(rendered)
    profile = deepcopy(rendered)
    profile['name'] = project
    for key, network in profile['networks'].items():
        network['name'] = project + '-' + key
        network['internal'] = True
    if r2:
        profile['networks']['backup_egress']['internal']=False
        if any('backup_egress' in profile['services'][name]['networks'] for name in ('web','caddy')):
            raise ValueError('Only PostgreSQL may reach the backup service')
    for key, volume in profile['volumes'].items():
        volume['name'] = project + '-' + key
    for name, service in profile['services'].items():
        service['image'] = images[name]
        service['pull_policy'] = 'never'
        service['labels'] = {'com.jsk.synthetic-capacity':token}
        service['restart'] = 'no'
        # Conservative fixed quotas total one CPU; real clients run outside it.
        service['cpus'] = {'web':.65, 'postgres':.30, 'caddy':.05}[name]
    web = profile['services']['web']
    web['volumes'] = [
        {'type':'bind','source':str(root/'marker.json'),'target':'/tmp/jsk-capacity.json','read_only':True},
        {'type':'bind','source':str(root/'capacity_site.py'),'target':'/tmp/capacity_site.py','read_only':True},
        {'type':'bind','source':str(REPO/'deploy/capacity/workload.py'),'target':'/tmp/capacity-workload.py','read_only':True}]
    web['environment'].update(PYTHONPATH='/tmp:/app', DJANGO_SETTINGS_MODULE='capacity_site',
        JSK_CAPACITY_THREE_CONTAINER=token)
    from deploy.capacity.workload import synthetic_target_allowed
    if not synthetic_target_allowed(web['environment'], {'synthetic':True,'token':token}):
        raise ValueError('The isolated topology requires synthetic credentials and disabled external delivery')
    caddy = profile['services']['caddy']
    caddy['ports'] = []
    caddy['volumes'] = [volume for volume in caddy['volumes'] if volume['target'] != '/etc/caddy/Caddyfile']
    caddy['volumes'].extend([
        {'type':'bind','source':str(root/'Caddyfile'),'target':'/etc/caddy/Caddyfile','read_only':True},
        {'type':'bind','source':str(root/'postgres_server_certificate'),'target':'/synthetic/cert.pem','read_only':True},
        {'type':'bind','source':str(root/'postgres_server_key'),'target':'/synthetic/key.pem','read_only':True}])
    validate_topology(profile)
    return profile



def main():
    global SECRET_VALUES
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--synthetic-local',action='store_true',required=True)
    parser.add_argument('--output-dir',type=Path,required=True)
    parser.add_argument('--seconds',type=int,default=180)
    parser.add_argument('--r2-config',type=Path,help='Protected real R2 credentials; synthetic evaluation repository only')
    parser.add_argument('--r2-bucket',default='jsk-postgres-backups')
    parser.add_argument('--monitoring',action='store_true',help='Exercise automatic WAL archival and injected failure in the isolated R2 run')
    args = parser.parse_args()
    if args.monitoring and not args.r2_config: raise ValueError('Monitoring rehearsal requires the synthetic R2 mode')
    if not 120 <= args.seconds <= 1800: raise ValueError('Use 120-1800 seconds')
    endpoint = docker('context','inspect','--format','{{.Endpoints.docker.Host}}').stdout.strip()
    if not endpoint.startswith(('npipe://','unix://')) or os.environ.get('DOCKER_HOST','').startswith(('ssh:','tcp:')):
        raise RuntimeError('Only a local workstation Docker endpoint is supported')
    daemon=json.loads(docker('info','--format','{{json .}}').stdout)
    if daemon.get('OSType')!='linux' or daemon.get('MemTotal',0)<2*1024**3:
        raise RuntimeError('Requires a Linux workstation Docker daemon with at least 2 GiB; never the serving Nanode')
    token = secrets.token_hex(24)
    project = 'jsk-capacity-three-' + uuid.uuid4().hex[:10]
    root = args.output_dir.resolve()/project
    if args.r2_config and (root.is_relative_to(REPO) or root.is_relative_to(REPO.parents[1])):
        raise ValueError('Real R2 rehearsal material must be stored outside the Git workspace')
    root.parent.mkdir(parents=True,exist_ok=True)
    root.mkdir(mode=0o700)
    (root/'empty.env').write_text('')
    (root/'marker.json').write_text(json.dumps({'synthetic':True,'token':token,'project':project}))
    (root/'capacity_site.py').write_text('from django_project.settings import *\nMEDIA_ROOT="/tmp/jsk-capacity-media"\n')
    password = secrets.token_urlsafe(24)
    (root/'postgres_admin_password').write_text(secrets.token_urlsafe(24))
    (root/'postgres_app_password').write_text(password)
    if args.r2_config:
        from deploy.capacity.r2_recovery import evaluation_config
        contents,r2_prefix,SECRET_VALUES=evaluation_config(args.r2_config.read_text(encoding='utf-8-sig'),args.r2_bucket,project.rsplit('-',1)[1])
        (root/'pgbackrest_configuration').write_text(contents)
    else:
        (root/'pgbackrest_configuration').write_text('[global]\nrepo1-path=/var/lib/postgresql/backup\nrepo1-retention-full=2\n'
        'repo1-cipher-type=aes-256-cbc\nrepo1-cipher-pass=' + secrets.token_urlsafe(32) +
        '\nprocess-max=1\nlog-level-console=warn\n[jsk]\npg1-path=/var/lib/postgresql/18/docker\npg1-socket-path=/run/postgresql\n')
    database_url = f'postgresql://jsk_app:{password}@postgres:5432/jsk_savings?sslmode=verify-full&sslrootcert=/run/secrets/single_host_ca&connect_timeout=5'
    app_env = dict(DJANGO_SECRET_KEY=secrets.token_urlsafe(48),DJANGO_DEBUG='False',
        ALLOWED_HOSTS='caddy,localhost,127.0.0.1,jaishrikrishnajewellery.com,testserver',TRUST_PROXY_SSL_HEADER='True',
        EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend',DEFAULT_FROM_EMAIL='capacity@example.invalid',
        SERVER_EMAIL='capacity@example.invalid',PAYMENT_GATEWAY='mock',MEDIA_STORAGE_BACKEND='filesystem',
        IN_STORE_CASH_CONTRIBUTIONS_ENABLED='True',CONFIGURED_PLANS_ENABLED='False',
        PUBLIC_CUSTOMER_REGISTRATION_ENABLED='True',CUSTOMER_ENROLMENT_REQUESTS_ENABLED='True',
        SCHEME_REMINDERS_ENABLED='True',SCHEME_REMINDER_BASE_URL='https://localhost:8443',APP_RELEASE=project)
    (root/'app.env').write_text(''.join(f'{k}={v}\n' for k,v in app_env.items()))
    images = {'web':'jsk-savings:ses-a41e727','postgres':'jsk-postgres:single-host-candidate',
        'caddy':'caddy:2.11.4-alpine@sha256:5f5c8640aae01df9654968d946d8f1a56c497f1dd5c5cda4cf95ab7c14d58648'}
    image_ids = {name:docker('image','inspect',image,'--format','{{.Id}}').stdout.strip() for name,image in images.items()}
    docker('run','--rm','--network','none','--entrypoint','openssl','--mount',f'type=bind,src={root},dst=/synthetic',
        'jsk-capacity:single-host','req','-x509','-newkey','rsa:2048','-nodes','-days','30','-subj','/CN=postgres',
        '-addext','subjectAltName=DNS:postgres,DNS:caddy,DNS:localhost,IP:127.0.0.1',
        '-keyout','/synthetic/postgres_server_key','-out','/synthetic/postgres_server_certificate')
    (root/'Caddyfile').write_text('{\nadmin off\nauto_https disable_redirects\n}\nhttps://caddy:8443 {\n'
        'tls /synthetic/cert.pem /synthetic/key.pem\nreverse_proxy web:8000\n}\n')
    env = dict(os.environ) | dict(APP_IMAGE=images['web'],POSTGRES_IMAGE=images['postgres'],APP_RELEASE=project,
        APP_ENV_FILE=str(root/'app.env'),POSTGRES_DATA_VOLUME=project+'-postgres_data',
        SINGLE_HOST_DATABASE_URL=database_url,ACME_EMAIL='capacity@example.invalid')
    for name,file in {'POSTGRES_ADMIN_PASSWORD_FILE':'postgres_admin_password','POSTGRES_APP_PASSWORD_FILE':'postgres_app_password',
            'POSTGRES_SERVER_CERT_FILE':'postgres_server_certificate','POSTGRES_SERVER_KEY_FILE':'postgres_server_key',
            'PGBACKREST_CONFIG_FILE':'pgbackrest_configuration','POSTGRES_CA_FILE':'postgres_server_certificate'}.items():
        env[name] = str(root/file)
    rendered = json.loads(docker('compose','--env-file',str(root/'empty.env'),'-f',str(REPO/'compose.single-host.yml'),
        'config','--format','json',env=env).stdout)
    profile = isolated_profile(rendered,project,token,root,images,r2=bool(args.r2_config))
    profile_path = root/'compose.json'; profile_path.write_text(json.dumps(profile))
    def compose(*items,**kwargs):
        return docker('compose','--env-file',str(root/'empty.env'),'-f',str(profile_path),'-p',project,*items,**kwargs)
    def container(service):
        return compose('ps','-q',service).stdout.strip()
    def workload(action):
        output = docker('exec',container('web'),'python','/tmp/capacity-workload.py',action,timeout=300).stdout
        return json.loads(next(line.split('=',1)[1] for line in reversed(output.splitlines()) if line.startswith('CAPACITY_RESULT=')))
    report = {'synthetic':True,'scope':'three bounded services; internal networks/no host ports; external test client; POSIX encrypted backup',
        'started_utc':datetime.now(timezone.utc).isoformat(),'image_ids':image_ids,'project':project,
        'limits_mib':{name:int(service['mem_limit'])//1024**2 for name,service in profile['services'].items()},
        'cpu_quotas':{name:service['cpus'] for name,service in profile['services'].items()}}
    if args.r2_config:
        report.update(scope='synthetic three-service R2 backup and independent recovery; only PostgreSQL has backup egress',
            r2_bucket=args.r2_bucket,r2_evaluation_prefix=r2_prefix)
    data_volume = profile['volumes']['postgres_data']['name']
    docker('volume','create','--label','com.jsk.synthetic-capacity='+token,data_volume)
    volumes=[data_volume]
    stop = Event(); samples=[]; timings=[]; failures=[]; threads=[]
    client_name=project+'-client'; traffic=None; traffic_log=None
    try:
        compose('up','-d','--no-build','--pull','never','postgres')
        deadline = time.monotonic()+90
        while docker('inspect',container('postgres'),'--format','{{.State.Health.Status}}').stdout.strip() != 'healthy':
            if time.monotonic()>deadline: raise RuntimeError('Synthetic database health timeout')
            time.sleep(.5)
        if args.r2_config:
            listing=json.loads(docker('exec','--user','postgres',container('postgres'),'pgbackrest','--output=json','repo-ls').stdout)
            if set(listing)-{'.'}: raise RuntimeError('Synthetic R2 run prefix is not empty')
        docker('exec','--user','postgres',container('postgres'),'pgbackrest','--stanza=jsk','stanza-create')
        # Migration/seed runs instead of the serving generation, as the runbook requires.
        seed = compose('run','--rm','--no-deps','web','python','/tmp/capacity-workload.py','seed',timeout=600).stdout
        manifest = json.loads(next(line.split('=',1)[1] for line in reversed(seed.splitlines()) if line.startswith('CAPACITY_RESULT=')))
        report['seed'] = {k:v for k,v in manifest.items() if 'cookie' not in k}
        compose('up','-d','--no-build','--pull','never','web','caddy',timeout=120)
        ids = {name:container(name) for name in profile['services']}
        (root/'client.json').write_text(json.dumps(manifest | {'synthetic':True,'seconds':args.seconds,'base':'https://caddy:8443'}))
        # This fourth container is the remote-phone/load-generator analogue, not
        # part of the serving host's three-component memory/CPU budget.
        docker('run','-d','--name',client_name,'--label','com.jsk.synthetic-capacity='+token,
            '--network',project+'-edge','--read-only','--cap-drop','ALL','--memory','128m','--memory-swap','128m',
            '--pids-limit','64','--tmpfs','/tmp:size=16m,mode=1777',
            '--mount',f'type=bind,src={root}/client.json,dst=/synthetic/client.json,readonly',
            '--mount',f'type=bind,src={root}/postgres_server_certificate,dst=/synthetic/cert.pem,readonly',
            '--mount',f'type=bind,src={REPO}/deploy/capacity/client.py,dst=/synthetic/client.py,readonly',
            '--entrypoint','python',images['web'],'-c','import time; time.sleep(3600)')
        def client_action(action):
            if action=='verify':
                deadline=time.monotonic()+90
                while True:
                    try:
                        client_action('ready')
                        break
                    except RuntimeError:
                        if time.monotonic()>deadline: raise
                        time.sleep(.5)
            output=docker('exec',client_name,'python','/synthetic/client.py',action,timeout=120).stdout
            return json.loads(next(line.split('=',1)[1] for line in output.splitlines() if line.startswith('CAPACITY_CLIENT=')))
        client_action('verify')
        baseline = workload('snapshot')
        started=time.monotonic()
        traffic_log=(root/'client-traffic.log').open('w')
        traffic=subprocess.Popen(['docker','exec',client_name,'python','/synthetic/client.py','traffic'],
            stdout=traffic_log,stderr=subprocess.STDOUT,text=True,encoding='utf-8',errors='replace')
        def sample():
            while not stop.is_set():
                try:
                    values={}
                    for name,cid in ids.items():
                        lines=docker('exec',cid,'cat','/sys/fs/cgroup/memory.current','/sys/fs/cgroup/memory.peak',
                            '/sys/fs/cgroup/memory.swap.current','/sys/fs/cgroup/memory.events','/sys/fs/cgroup/memory.stat').stdout.splitlines()
                        counters=dict(line.split() for line in lines[3:])
                        values[name]={'current':int(lines[0]),'peak':int(lines[1]),'swap':int(lines[2]),
                            'events':{key:counters[key] for key in ('low','high','max','oom','oom_kill','oom_group_kill')},
                            'stat':{key:int(counters.get(key,0)) for key in ('anon','file','shmem','inactive_file','slab')}}
                    samples.append({'seconds':round(time.monotonic()-started,3),'containers':values})
                except Exception as error:
                    failures.append('Resource sampling failed: '+type(error).__name__); stop.set()
                stop.wait(3)
        threads=[Thread(target=sample,daemon=True)]
        for thread in threads: thread.start()
        print('THREE_CONTAINER_PHASE=sustained_http',flush=True)
        time.sleep(20)
        print('THREE_CONTAINER_PHASE=serialized_integrity_jobs',flush=True)
        report['jobs']=workload('jobs')
        print('THREE_CONTAINER_PHASE=real_cms_upload',flush=True)
        report['upload']=client_action('upload')
        report['media']=workload('media-summary')
        assert report['media']['images']==1 and report['media']['renditions']>=1
        assert report['media']['dimensions']==[[4000,3000]]
        print('THREE_CONTAINER_PHASE=encrypted_backup',flush=True)
        for operation in [('stanza-create',),('check',),('--type=full','backup')]:
            docker('exec','--user','postgres',ids['postgres'],'pgbackrest','--stanza=jsk',*operation,timeout=900)
        report['jobs_after_upload']=workload('jobs')
        if workload('snapshot')!=baseline: raise AssertionError('Read-only traffic/maintenance changed financial rows')
        if traffic.wait(timeout=args.seconds+60)!=0: raise RuntimeError('Synthetic client failed')
        traffic_log.flush()
        result=json.loads(next(line.split('=',1)[1] for line in (root/'client-traffic.log').read_text().splitlines() if line.startswith('CAPACITY_CLIENT=')))
        timings=result['responses']; failures.extend(result['failures'])
        stop.set()
        for thread in threads: thread.join(timeout=40)
        if failures: raise AssertionError('; '.join(failures[:3]))
        if not samples or not timings: raise AssertionError('No sustained workload evidence')
        for name,cid in ids.items():
            info=json.loads(docker('inspect',cid).stdout)[0]
            assert info['State']['Running'] and not info['State']['OOMKilled'] and info['RestartCount']==0
            assert info['HostConfig']['Memory']==int(profile['services'][name]['mem_limit'])
            assert info['HostConfig']['MemorySwap']==info['HostConfig']['Memory']
            assert not any(info['NetworkSettings']['Ports'].values())
            assert info['Image']==image_ids[name]
            for sample_value in samples:
                state=sample_value['containers'][name]
                assert state['swap']==0 and int(state['events']['oom'])==0 and int(state['events']['oom_kill'])==0
        report.update(financial_hashes_unchanged=True,elapsed_traffic_seconds=round(time.monotonic()-started,3))
        if args.r2_config:
            if args.monitoring:
                from deploy.capacity.backup_monitor import exercise
                exercise(docker=docker,container=container,report=report)
            from deploy.capacity.r2_recovery import recover_from_r2
            recover_from_r2(docker=docker,compose=compose,container=container,profile=profile,
                profile_path=profile_path,token=token,project=project,baseline=baseline,
                workload=workload,client_action=client_action,report=report,volumes=volumes)
        report['status']='passed'
    except Exception as error:
        report.update(status='failed',error=redact(str(error)))
        raise
    finally:
        stop.set()
        for thread in threads: thread.join(timeout=40)
        client_info=docker('inspect',client_name,check=False)
        if client_info.returncode==0:
            if json.loads(client_info.stdout)[0]['Config']['Labels'].get('com.jsk.synthetic-capacity')!=token:
                raise RuntimeError('Refusing unrelated client cleanup')
            docker('rm','-f',client_name)
        if traffic: traffic.wait(timeout=30)
        if traffic_log: traffic_log.close()
        report['requests']=len(timings); report['failures']=failures
        if timings:
            times=sorted(value['seconds'] for value in timings)
            report['latency_seconds']={'median':statistics.median(times),'p95':times[int(.95*(len(times)-1))],'max':max(times)}
        report['samples']=samples
        (root/'report.json').write_text(json.dumps(report,indent=2))
        # This exact generated project only. External database volume has its own label.
        (root/'services.log').write_text(compose('logs','--no-color',check=False).stdout)
        compose('down','--volumes','--remove-orphans',check=False)
        for volume in volumes:
            info=docker('volume','inspect',volume,check=False)
            if info.returncode:
                continue
            metadata=json.loads(info.stdout)[0]
            if metadata['Labels'].get('com.jsk.synthetic-capacity')!=token: raise RuntimeError('Refusing unlabelled volume cleanup')
            docker('volume','rm',volume)
        if args.r2_config and report.get('status')=='passed' and report.get('r2_evaluation_prefix_empty'):
            # The canonical protected config/key remains. Rehearsal evidence
            # needs no extra persistent copy of its real provider credentials.
            (root/'pgbackrest_configuration').unlink()
            report['temporary_provider_config_removed']=True
            (root/'report.json').write_text(json.dumps(report,indent=2))
        print('THREE_CONTAINER_REPORT='+str(root/'report.json'),flush=True)
        print(json.dumps({k:v for k,v in report.items() if k not in {'samples','jobs','jobs_after_upload'}}),flush=True)


if __name__=='__main__': main()
