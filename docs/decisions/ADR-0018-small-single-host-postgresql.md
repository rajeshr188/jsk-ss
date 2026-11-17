# ADR-0018: Cost-bounded single-host PostgreSQL candidate

Date: 15 November 2026
Status: Accepted; owner-approved production cutover and managed-cluster suspension completed 16 November 2026. Permanent deletion deferred for owner review on 23 November.

Production acceptance: frozen history/schema/sequences/liabilities, native Linux
restart, real encrypted R2 recovery and a genuine scheduled backup cycle pass;
STATUS.md/TESTING.md contain evidence. The app artifact is unchanged. Explicit manual
backup reviews apply for the first seven days; external delivery is not claimed.
No on-host build or paid CI ran. The managed source is stale and remains intact,
**Suspended** by separate owner approval with cluster billing halted. Post-suspension
application/financial/timer checks pass. Permanent deletion requires separate owner
approval at the 23 November review. Earlier preapproval paragraphs below record
the decision history; they do not describe the current production authority.

17 November implementation review: `agent/lean-release-workflow` consolidates the
CI-cost candidate and infrastructure source locally. Ordinary app updates use
immutable artifacts, preserve the database/profile/secret settings, serialize
preflight/migrations with web stopped and avoid switching live job source checkouts.
Database/TLS/backup changes need a separate reviewed operations release. The new
read-only comparison and standard runbook implement this boundary; they are not
already installed by source consolidation. A 14-day time-based retention minimum
is proposed in the example; production remains count=2/diff=7 pending approval.

16 November scope clarification: the owner deferred new external monitoring-provider
setup and requested compatibility/cutover review first. The service signup is not
a prerequisite for read-only inventory or rehearsal planning. A temporary local
backup-check/manual-review alternative may be proposed for explicit owner acceptance
of delayed/silent failure detection before cutover. This clarification does not
mark monitoring accepted, waive off-host recovery, authorize migration/deletion or
silently bypass the helper's current fail-closed delivery requirement.

## Context

16 November accepted operating exception: the owner explicitly accepted manual
backup/WAL/disk/failed-job checks at 09:00 and 21:00 IST for seven days after migration,
then reassessment, including delayed detection. Explicit manual mode preserves
failure exits; external delivery remains the default. This does not waive automated
encrypted R2 backups/WAL, independent restore or existing financial alerts. The owner
also approved protected real-source export and isolated restore; that rehearsal now
passes (TESTING.md). Actual cutover and deletion still require separate approval.

JSK is one low-traffic business, not a multi-tenant service. The owner wants to
eliminate the managed database charge if the existing 1 GB Nanode can serve the
application and PostgreSQL reliably. Three managed nodes cost USD 37/month; the
owner has reduced the cluster to one (listed USD 16/month). Application-visible
database size is about 24 MB. Current web working set is about 277 MiB, Caddy
23 MiB; the web cgroup peak since 31 October is about 547 MiB including charged
cache, with zero recorded container OOM events. These are observations, not peak
load or capacity guarantees. The September outage occurred during an on-host
build/preflight sequence, not a demonstrated normal-traffic memory failure.

## Decision

Evaluate PostgreSQL 18, Django and Caddy on the existing host before prescribing a
larger VM. Use separate production containers, a private database network, verified
database TLS, a least-privileged application role and an explicitly named external
data volume. Build/scan images off-host; never run builds or the full test suite
on the serving Nanode. Keep all existing financial services, constraints, audit,
Decimal precision, payment rules and CustomUser unchanged.

The candidate allocates 384 MiB to web (one worker/two threads), 256 MiB to database
including pgBackRest work, and 48 MiB to Caddy. These are testable limits, not RAM
created by configuration. Serial maintenance avoids overlapping extra Django
processes. Scheduled provider checks must retain their safety semantics. A short
deployment maintenance window, with one app generation at a time, is acceptable
for engineering evaluation; the actual owner window must be approved before use.

Use encrypted base backups and WAL archives in a separate private R2 bucket, not
the public CMS-media bucket. Keep encryption/recovery material independently of
the host, restrict repository credentials, monitor backup/archive freshness and
test restoration on a clean replacement. A nightly SQL dump or local Docker
volume alone does not provide off-host point-in-time recovery. RPO/RTO and
retention must be explicitly accepted based on measured behaviour before cutover.

## Acceptance and limits

The local capacity lab uses one Docker cgroup without privileged mode (no Docker socket,
host mounts or external network) with a strict 768 MiB memory limit, no swap and
one CPU. PostgreSQL, Caddy, Gunicorn, synthetic clients, image processing,
financial tests and backup/recovery share the cap. This reserves about 193 MiB of
the observed 961 MiB host RAM. It is not a full VM/host-kernel/Docker-daemon test.
Both the baseline and candidate use the same existing application image and
normal hashing. No production accounts, exports, keys, messages or payments are
used. Record actual versions, OOM counts, memory peaks, latency and exact failures.

Production acceptance also needs the actual separate-container profile, independent
private-R2 restore, verified monitoring, disk/WAL retention bounds, off-host image
security checks, schema/role/extension/financial comparisons and a reviewed cutover.
After accepting writes on the new database, the old managed database is stale:
rollback cannot simply point DATABASE_URL back at it. Preserve and reconcile the
new writes or restore the new source before changing the database authority.
Do not delete the managed service until acceptance and explicit deletion approval.

## Consequences

Potential recurring saving is the managed database fee, less backup costs, if the
1 GB candidate passes. Patching, recovery and alerts become our responsibility.
One host is one failure domain for web and database. Upgrade RAM only if bounded
measurements fail; low traffic is not proof that deployment/backup/image-processing
peaks fit. This ADR does not alter default production Compose, weaken TLS, authorize
paid resources, claim R2 acceptance or schedule a production migration.
