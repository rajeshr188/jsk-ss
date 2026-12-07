"""Read-only deployment preflight. Never creates a database, volume or deployment."""
import argparse
from copy import deepcopy
import configparser
import json
import os
from pathlib import Path
import re
import sys
from urllib.parse import parse_qsl, urlsplit


def validate_topology(config):
    services = config['services']
    if set(services) != {'web','postgres','caddy'}:
        raise ValueError('Only the reviewed small-host services are supported')
    total = 0
    for name, service in services.items():
        # Compose's JSON renderer emits byte counts as decimal strings on some
        # versions. Reject unit strings/unbounded values instead of guessing.
        raw_limit = str(service.get('mem_limit', 0))
        raw_swap = str(service.get('memswap_limit', 0))
        if not raw_limit.isdecimal() or not raw_swap.isdecimal():
            raise ValueError('Requires explicit bounded byte counts')
        limit = int(raw_limit)
        if (not 0 < limit <= 384*1024*1024 or int(raw_swap) != limit
                or service.get('privileged') or service.get('network_mode') == 'host'
                or set(service.get('cap_add', [])) - ({'NET_BIND_SERVICE'} if name == 'caddy' else set())
                or service.get('build') or any('docker.sock' in str(v) for v in service.get('volumes',[]))):
            raise ValueError('Requires bounded prebuilt containers without host privileges')
        total += limit
    if total > 768*1024*1024:
        raise ValueError('Container limits leave insufficient host headroom')
    if services['postgres'].get('ports') or services['web'].get('ports'):
        raise ValueError('Only the HTTPS proxy may publish host ports')
    if not config['networks']['database'].get('internal'):
        raise ValueError('The database network must be internal')
    if not config['volumes']['postgres_data'].get('external'):
        raise ValueError('The database data volume must survive Compose cleanup')
    validate_connection(services['web']['environment']['DATABASE_URL'])


def validate_connection(value):
    parsed = urlsplit(value)
    options = parse_qsl(parsed.query, keep_blank_values=True)
    if (parsed.scheme not in {'postgres','postgresql'} or parsed.hostname != 'postgres'
            or parsed.port != 5432 or parsed.username != 'jsk_app' or not parsed.password
            or parsed.path != '/jsk_savings' or parsed.fragment
            or len({key for key,_ in options}) != len(options)):
        raise ValueError('Requires the explicit local jsk_app PostgreSQL connection')
    values = dict(options)
    if (set(values) - {'sslmode','sslrootcert','connect_timeout'}
            or values.get('sslmode') != 'verify-full'
            or values.get('sslrootcert') != '/run/secrets/single_host_ca'
            or not values.get('connect_timeout','5').isdigit()
            or not 1 <= int(values.get('connect_timeout','5')) <= 10):
        raise ValueError('Requires verified database TLS without connection overrides')


def validate_repository(text, *, media_bucket):
    config = configparser.ConfigParser(interpolation=None)
    config.read_string(text)
    values = config['global']
    if (values.get('repo1-type') != 's3' or values.get('repo1-cipher-type') != 'aes-256-cbc'
            or len(values.get('repo1-cipher-pass','')) < 32
            or not re.fullmatch(r'[a-f0-9]{32}\.r2\.cloudflarestorage\.com',values.get('repo1-s3-endpoint',''))
            or values.get('repo1-s3-bucket') == media_bucket or not media_bucket
            or not values.get('repo1-s3-bucket') or not values.get('repo1-s3-key')
            or not values.get('repo1-s3-key-secret')
            or values.get('repo1-storage-verify-tls','y') != 'y'
            or values.get('process-max') != '1'
            or config.get('jsk','pg1-path') != '/var/lib/postgresql/18/docker'):
        raise ValueError('Requires an encrypted separate R2 repository and verified HTTPS')


def validate_image_reference(value):
    # Private docker-save archives can import with a config ImageID but no
    # RepoDigest. Both full forms are immutable; tags and abbreviated IDs are not.
    if not re.fullmatch(r'(?:[^\s@]+@)?sha256:[a-f0-9]{64}', value):
        raise ValueError('Requires a full immutable image digest or local ImageID')


def validate_running_web(config, inspection):
    """Refuse staged on-disk settings silently riding along with an app release."""
    if not isinstance(inspection, list) or len(inspection) != 1:
        raise ValueError('Requires one running JSK web-container inspection')
    running, selected = inspection[0], config['services']['web']
    environment = {}
    for item in running['Config']['Env']:
        key, separator, value = item.partition('=')
        if not separator or key in environment:
            raise ValueError('Invalid running application environment')
        environment[key] = value
    if (running['Name'] != '/jsk-savings-web-1' or not running['State']['Running']
            or running['Config']['Image'] != selected['image']
            or running['Config'].get('Cmd') != selected.get('command')
            or running['Config']['Labels'].get('com.jsk.release') != selected['environment']['APP_RELEASE']
            or running['HostConfig']['Memory'] != int(selected['mem_limit'])
            or running['HostConfig']['MemorySwap'] != int(selected['memswap_limit'])
            or any(value is None or environment.get(key) != str(value)
                   for key, value in selected['environment'].items())):
        raise ValueError('Active profile does not match running web; review pending settings separately')


def validate_app_release(current, candidate, *, revision):
    """Refuse infrastructure/secret/flag drift in an ordinary app-only release.

    Inputs are protected rendered Compose JSON. Never print their contents or a
    structural diff: environment values can include provider credentials. This is
    configuration validation only, not migration or rollback compatibility proof.
    """
    if not re.fullmatch(r'[a-f0-9]{40}', revision):
        raise ValueError('Requires the exact approved application source revision')
    for config in (current, candidate):
        validate_topology(config)
        for name in ('web', 'postgres', 'caddy'):
            validate_image_reference(config['services'][name]['image'])
    normalized = deepcopy(candidate)
    for name in ('web', 'caddy'):
        selected = candidate['services'][name]
        if (selected['environment'].get('APP_RELEASE') != revision
                or selected['labels'].get('com.jsk.release') != revision):
            raise ValueError('Release metadata must match the approved revision')
        normalized['services'][name]['environment']['APP_RELEASE'] = current['services'][name]['environment']['APP_RELEASE']
        normalized['services'][name]['labels']['com.jsk.release'] = current['services'][name]['labels']['com.jsk.release']
    normalized['services']['web']['image'] = current['services']['web']['image']
    if normalized != current:
        raise ValueError('App-only release cannot change infrastructure, secrets or application flags')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--rendered-config', help='Protected docker compose config --format json output')
    parser.add_argument('--repository', help='Protected pgBackRest configuration path')
    parser.add_argument('--media-bucket', help='Existing public media bucket, to refuse reuse')
    parser.add_argument('--compare-app-release', help='Protected candidate Compose JSON; refuses infrastructure/setting drift')
    parser.add_argument('--expected-release', help='Approved full source revision for the app-only comparison')
    parser.add_argument('--running-web', help='Protected docker inspect JSON for the current JSK web container')
    args = parser.parse_args()
    if args.compare_app_release:
        if not args.rendered_config or not args.expected_release or not args.running_web:
            parser.error('Comparison requires --rendered-config, --expected-release and --running-web')
        current = json.loads(Path(args.rendered_config).read_text(encoding='utf-8-sig'))
        validate_running_web(current, json.loads(Path(args.running_web).read_text(encoding='utf-8-sig')))
        validate_app_release(current,
            json.loads(Path(args.compare_app_release).read_text(encoding='utf-8-sig')),
            revision=args.expected_release)
        print('app_release_preflight=pass scope=configuration_only; migration/rollback and image provenance require review')
        return
    values = dict(os.environ)
    rendered = args.rendered_config or values.get('SINGLE_HOST_RENDERED_CONFIG')
    if rendered:
        config = json.loads(Path(rendered).read_text(encoding='utf-8-sig'))
        validate_topology(config)
        values.update(APP_IMAGE=config['services']['web']['image'],
            POSTGRES_IMAGE=config['services']['postgres']['image'],
            POSTGRES_DATA_VOLUME=config['volumes']['postgres_data']['name'],
            SINGLE_HOST_DATABASE_URL=config['services']['web']['environment']['DATABASE_URL'])
    for key in ('APP_IMAGE','POSTGRES_IMAGE'):
        validate_image_reference(values.get(key,''))
    if not re.fullmatch(r'jsk-postgres18-[a-z0-9-]+',values.get('POSTGRES_DATA_VOLUME','')):
        raise ValueError('Use an explicitly named jsk-postgres18 data volume')
    validate_connection(values.get('SINGLE_HOST_DATABASE_URL',''))
    validate_repository(Path(args.repository or values['PGBACKREST_CONFIG_FILE']).read_text(),
        media_bucket=args.media_bucket or values.get('EXISTING_MEDIA_BUCKET',''))
    print('single_host_preflight=pass scope=configuration_only; restore/capacity/provider-access acceptance still required')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, configparser.Error) as error:
        # Parser/URL exceptions can echo protected input. Never put it in a log.
        print('single_host_preflight=failed category=' + type(error).__name__ +
            '; inspect the protected configuration locally', file=sys.stderr)
        raise SystemExit(1) from None
