#!/usr/bin/env bash
set -euo pipefail
test "$POSTGRES_USER" = postgres
test "$POSTGRES_DB" = jsk_savings
app_password=$(cat /run/secrets/postgres_app_password)
test -n "$app_password"
# psql quotes the supplied password as a literal. The application is never superuser.
psql -X -v ON_ERROR_STOP=1 --username postgres --dbname jsk_savings \
  --set=app_password="$app_password" <<'SQL'
CREATE ROLE jsk_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE PASSWORD :'app_password';
ALTER DATABASE jsk_savings OWNER TO jsk_app;
ALTER SCHEMA public OWNER TO jsk_app;
SQL
unset app_password
