#!/usr/bin/env bash
set -euo pipefail
# A shared lock serializes maintenance Django processes on the small host.
# Existing timers/services remain unchanged until a separately approved rollout.
case "${1:-}" in
  reminders|checkout|backup-full|backup-diff|archive-check) ;;
  *) echo 'Usage: single-host-job.sh reminders|checkout|backup-full|backup-diff|archive-check' >&2; exit 64 ;;
esac
# Per-job deadlines must be independent: a healthy monitor/diff cannot conceal a
# failed weekly full backup. Includes command failure and lock timeout.
job="$1"
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
finish() {
  result=$?
  trap - EXIT
  case "$job" in
    backup-full|backup-diff|archive-check)
      if ! /usr/bin/python3 "$script_dir/check_database_backups.py" --report-job "$job" --job-status "$result"; then
        if [[ $result -eq 0 ]]; then result=69; fi
      fi ;;
  esac
  exit "$result"
}
trap finish EXIT
exec 9>"${JSK_JOB_LOCK_FILE:-/run/jsk-maintenance/jobs.lock}"
flock --wait 180 9 || { echo 'single_host_job status=lock_timeout' >&2; exit 75; }
case "$1" in
  reminders) exec /usr/bin/docker exec jsk-savings-web-1 python manage.py send_scheme_reminders --apply ;;
  checkout) exec bash /opt/jsk/app/deploy/check-expired-checkouts.sh ;;
  backup-full) /usr/bin/docker exec --user postgres jsk-savings-postgres-1 pgbackrest --stanza=jsk --type=full backup >/dev/null 2>&1 ;;
  backup-diff) /usr/bin/docker exec --user postgres jsk-savings-postgres-1 pgbackrest --stanza=jsk --type=diff backup >/dev/null 2>&1 ;;
  archive-check) /usr/bin/docker exec --user postgres jsk-savings-postgres-1 pgbackrest --stanza=jsk check >/dev/null 2>&1 ;;
esac
