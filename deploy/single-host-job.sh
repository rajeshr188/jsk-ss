#!/usr/bin/env bash
set -euo pipefail
# A shared lock serializes maintenance Django processes on the small host.
# Existing timers/services remain unchanged until a separately approved rollout.
case "${1:-}" in
  reminders|checkout|backup-full|backup-diff|archive-check) ;;
  *) echo 'Usage: single-host-job.sh reminders|checkout|backup-full|backup-diff|archive-check' >&2; exit 64 ;;
esac
exec 9>"${JSK_JOB_LOCK_FILE:-/run/jsk-maintenance/jobs.lock}"
flock --wait 180 9 || { echo 'single_host_job status=lock_timeout' >&2; exit 75; }
case "$1" in
  reminders) exec /usr/bin/docker exec jsk-savings-web-1 python manage.py send_scheme_reminders --apply ;;
  checkout) exec bash /opt/jsk/app/deploy/check-expired-checkouts.sh ;;
  backup-full) exec /usr/bin/docker exec --user postgres jsk-savings-postgres-1 pgbackrest --stanza=jsk --type=full backup ;;
  backup-diff) exec /usr/bin/docker exec --user postgres jsk-savings-postgres-1 pgbackrest --stanza=jsk --type=diff backup ;;
  archive-check) exec /usr/bin/docker exec --user postgres jsk-savings-postgres-1 pgbackrest --stanza=jsk check ;;
esac
