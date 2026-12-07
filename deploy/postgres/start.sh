#!/usr/bin/env bash
set -euo pipefail
# Compose file-backed secrets do not reliably honour uid/mode overrides. Put only
# temporary, postgres-owned copies in tmpfs; never change the host secret files.
install -d -o postgres -g postgres -m 0750 /run/postgresql
install -o postgres -g postgres -m 0600 /run/secrets/postgres_server_key /run/postgresql/server.key
install -o postgres -g postgres -m 0644 /run/secrets/postgres_server_certificate /run/postgresql/server.crt
install -o postgres -g postgres -m 0600 /run/secrets/pgbackrest_configuration /run/postgresql/pgbackrest.conf
exec docker-entrypoint.sh "$@"
