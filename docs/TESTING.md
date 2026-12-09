# Testing

## December customer workspace and email acceptance — 9 December 2026

Production baseline `be2745f` passed [PR #92 hosted validation](https://github.com/rajeshr188/jsk-ss/actions/runs/48089347197)
and the [main image publication and scan](https://github.com/rajeshr188/jsk-ss/actions/runs/48093860236).
Production migrations 0062/0063 and post-release closure, payment/financial,
Razorpay and graded-rate checks passed.

The local follow-up passed these separate focused PostgreSQL runs. They overlap
and must not be added together as complete-suite coverage.

| Area | Evidence |
| --- | --- |
| Monthly windows and customer/owner workspace | 46 tests for calendar and anniversary dates, final-payment guard and workspace transitions |
| Monthly reminders and approval email | 60 tests for eligible windows, deduplication, paid and pending exclusions and enrolment email |
| Payment updates and signup guide | 29 tests using in-memory email; Django checks and migration drift check passed |
| Savings figures and charts | 35 tests for weighted averages, exact-grade credits, reversals and qualifying counts |
| Customer settlement display | 25 tests for open, final, refund and corrected records; normal statement and owner paths retained |

The final combined PostgreSQL regression passed 64 tests, Django system
checks and migration drift checks. Browser automation against synthetic
owner and customer accounts passed at 390px and 1440px, including the compact
header, mobile menu, agreement directory and expandable accumulation chart.
Full hosted CI, exact-image migration rehearsal and controlled inbox acceptance
are still needed. Never treat SMTP acceptance as proof of inbox delivery.

## Final CI rollout acceptance — 7 December 2026

PR #85 full run **47794341954** passed **1,605 cases / four reports / no omissions
or duplicates**, required checks and image scan. Independent receipt verification
binds tested merge `732be44823552657768f993c2c962d51085fab07`, head `1c3a755`, base
`3ccab98`, tree `1fe0665c41bad73caa117f6a7fdb889483b327b7` and exact workflow blob.
Suites: **785.481 / 904.893 / 655.668 / 905.081s** (longest 15.1 min; 3,251.123s
total excluding database/job/build overhead). Do not present forecasts or totals
as controlled same-workload invoice savings.

Protected main `7921d90c679146ae7e38b04908f1804606506f24` has the identical tree.
Main **47797462008** is successful: scope logs reuse of run 47794341954 / 1,605 cases,
duplicate checks/tests skipped, actual image build/push/digest-based critical scan
passed, and final gate says runtime image build/scan/publication passed. Publisher
and scanner agree on `sha256:f414b5b51ff0daf44dbdc2d68ccf162a35edcdd379adeb1434280533616bca44`.
This completes positive ADR-0019 hosted acceptance; local negative cases still
reject missing/mismatched/expired proof and skipped/failed runtime publication.

Original failed/interrupted local diagnostics remain under ignored `.uv-cache/ci-audit/`.
Their six media-mount errors were qualified by 14 + four passing writable-media
tests; a duplicate local shard was stopped after its exact hosted shard passed.
No green local full-run receipt was fabricated. No production deployment, host-unit
activation or financial mutation occurred. This Markdown-only evidence PR exercises
the documentation path; its required checks record that hosted result.

## Full #84 acceptance and publication follow-up — 7 December 2026

Run 47789580074 completed successfully on head `1ac4772`, tested merge `bdd82f7`:
**1,601 cases / four reports, no omissions or duplicates**, required `django` and
`container` plus vulnerability scan pass. Independent downloaded-report verification
passes; receipt tree/parents/run/head/test count match GitHub's tested commit. The
Node checkout failure/cancellation behavior case ran and passed (not skipped).
Suite seconds: **117.484 / 767.515 / 983.384 / 885.471**, total 2,753.854s. Longest
is 16.4 minutes; totals exclude DB setup/teardown and job/build overhead, so do not
describe them as billed time or a controlled same-workload invoice comparison.

Protected merge `3ccab98` has that identical tree. Main run 47793130423 logs actual
reuse of run 47789580074 / 1,601 cases and a passing `django` with duplicate jobs
skipped. Its publisher was also skipped by implicit status propagation. Treat this
as partial integration acceptance, never as a published image. Follow-up explicitly
checks upstream success with `always()` and adds an independent main publication
gate. Tests cover the observed skipped-image failure, failed/cancelled validation,
unknown contexts and deliberate docs/manual validation-only runs, including the CLI.

Follow-up: **23 direct tests, 2.515s; 34 Linux CI policy/runner tests, 0.182s, no
skips**; actionlint and whitespace checks pass. Complete discovery is **1,605**,
394/371/411/429. Refreshed hints use only the verified complete green run's 244
classes; 678.33s projected class work each for the prior inventory is a placement
estimate, not a new measured run. First correct main publication remains required.

The diagnostic local full attempt retained six read-only-media errors; affected
classes pass with writable ephemeral media (14 / 6.706s and four / 0.333s). Its
remaining duplicate shard was stopped only after the exact hosted shard passed.
Original failed/interrupted reports remain unchanged; hosted complete acceptance
supersedes them. Disposable DBs/networks are removed. No production settings/data
or host units were changed. Evidence is ignored under `.uv-cache/ci-audit/`.

## JIT timeout diagnosis — 7 December 2026

Run 47764461114 (`feed242`): checks and shards 0/1/2 passed; shard 3 hit the
explicit 60-minute limit, with no complete report. No full pass, merge or production
change is claimed. Successful suites were 79.02/822.93/1,465.87s. Keep the original
reports and GitHub timeout annotation; weighted projections alone are insufficient.

Disposable local slow-query logging found repeated 14-join closure-history SELECTs
around 1.25–1.7s. A sampled EXPLAIN on an empty visible result measured planning
6.113ms/execution 33.638ms/JIT 101 functions; with JIT off, planning 4.883ms/execution
0.491ms. A representative test profile measured password hashing at 0.798s; hashing
is unchanged. The original reproduction was intentionally interrupted for a fresh,
constant-settings full run and must not be represented as a completed pass.

CI-only libpq `PGOPTIONS=-c jit=off` avoids compilation of short synthetic OLTP
queries. A live disposable-DB check asserts normal `session_replication_role`,
`fsync`, `full_page_writes` and `synchronous_commit`, then compares exact Decimal
results with JIT off/on. The same full test/migration/concurrency/inventory gates
remain. Per-test verbose output identifies future slow cases; no timeout increase.
See [PostgreSQL 18 JIT guidance](https://www.postgresql.org/docs/18/jit-decision.html).
Production query latency/tuning requires its own evidence and is unchanged here.
The scope job alone adds pull-requests-read and actions-read for proof lookup;
other jobs do not inherit those additional reads. GitHub documents pull-request
read permission for the commit-associated-PR endpoint. Main's real proof reuse
must still be observed after protected merge, rather than inferred from fixtures.
Read-only transport check against run 47764461114 confirms artifact-name filtering
returns only `ci-plan` and its downloaded ZIP SHA-256 equals GitHub's digest.

Local harness qualification: the complete attempt's shard 1 executed 513 cases
but two catalogue rendition cases could not write `/work/media` because the source
mount was read-only. Preserve that failed report; it is not a green complete-suite
receipt. With an empty ignored mount target and writable ephemeral media, both
affected classes pass: **14 tests, 6.706s**, including both failed identities. No
application/storage code or assertion was changed. Remaining shards are still
running; hosted CI must independently pass all 1,601 cases in its normal writable
checkout. Do not manufacture a successful report by replacing failed rows.

## PR #84 timeout and combined recovery — 7 December 2026

Run 47754207964: scope/checks/image and shards 0/1/2 passed; shard 3 was cancelled
after 60m16s. GitHub annotation explicitly reports maximum execution time 1h0m0s,
and no complete shard-3 report was produced. Required `django` failed as intended.
This is not complete-suite acceptance and was not merged. The combined local head
preserves all #84 source plus the measured CI optimization for one owner-approved
hosted rerun. Only dated Markdown conflicted; no financial/application-code conflict
was resolved by dropping source or changing a guard. Keep the original run/logs.

Final combined regression: **114 tests pass in 14.333s**, one Git-only case skipped
in the production image and independently covered by **19 passing direct tests
in 1.746s** on Windows. Coverage includes owner plan detail/handbook, audited
registration expiry, retirement, housekeeping locks/file semantics, backup/release
guards and CI inventory/reuse. Django checks, migration drift, actionlint 1.7.12
and complete whitespace checks pass. Full discovery finds **1,601 tests**, assigned
2/513/511/575 by whole-class duration (not equal case count). No real customer
messages, provider calls or production database access. Isolated PostgreSQL 18.6
containers/networks were removed. Hosted full execution remains required.

## CI efficiency preparation — 7 December 2026

Live metadata is public; current standard Ubuntu compute is free under GitHub's
documented policy. Read-only audit found 39 cache entries / 918,271,734 bytes and
1,610,331 bytes of unexpired artifacts. This does not reconcile account invoices or
attribute historical charges. No new hosted workflow or billing-setting change.

Downloaded the four successful main-run 47752086997 reports and authoritative plan;
`verify_reports` confirms all 1,550 cases once at exact `6e08a86`. Suite times are
1,132.90/605.10/2,184.40/3,470.25s, sum 7,392.649s. Checked-in hints aggregate 237
whole classes, never individual test splitting. For that baseline, deterministic
new placement projects 31.22/30.41/30.41/30.41 minutes of measured class work. Setup,
fresh migration, host variability and future case changes remain outside that estimate.

Local policy tests cover identical tree/base/head/workflow/repository/run binding,
successful full required gates, receipt expiry/ZIP/digest/size boundaries, independent
tested-commit parents, original-token removal on signed download redirects and
failure fallback. Receipt creation independently rechecks all executed reports.
Weighted-plan checks retain full identities/whole classes, reject invalid hints and
reject omitted reports. No password-hasher, financial-source or migration-test
relaxation was introduced. First real proof-backed hosted promotion remains pending
ADR-0019 acceptance; current historical receipts cannot be invented retroactively.

Final direct policy/scope/profile regression: **19 pass, 1.630s**, including actual
depth-two Git clone/merge-parent/tree evidence. Isolated network-disabled Django
runner regression: **24 tests, 0.059s, one Git-binary case skipped in the minimal
app image and independently passed in the direct Windows run**. No test database
was accessed. actionlint 1.7.12 and whitespace checks pass; ShellCheck is unavailable
locally. Scope and receipt jobs use depth-two checkouts; an unavailable old baseline
conservatively requests full CI rather than inferring a prose-only pass. No new
GitHub run, push, PR, account budget change or production deployment was performed.

Regenerate hints only after downloading a complete green run's `ci-*` artifacts:

```powershell
python -m django_project.ci_timing_profile .uv-cache/downloaded-complete-run `
  --revision EXACT_TESTED_SHA --run-id VERIFIED_RUN_ID `
  --output django_project/ci_timings.json
```

The command refuses incomplete/failed execution and malformed per-test timing.
Review the JSON change normally; weights affect placement only. Keep all migration,
transaction/concurrency and full inventory checks. Do not rerun the suite for a
prose-only evidence change or push it into a ready runtime PR while CI is running.
## Exact remote cleanup acceptance — 7 December 2026

Owner explicitly approved the 29-branch manifest after automatic approval review
had refused the earlier nonspecific deletion scope. No rejected action was bypassed.
Fresh fetch/remote-tip checks, main ancestry and exact bundle coverage passed for
all 29 before a single atomic push with expected-tip leases. A second remote listing
confirms all 29 absent, main and the four open-PR heads still present (five total).
Ignored before/result manifests and both verified Git bundles remain under root
`.uv-cache`; no app deployment or production-resource deletion was involved.

The exact housekeeping source `5ff640b` was separately exercised in native host
dry-run: zero eligible images, valid 2 GiB scratch reserve plus free-space floor,
systemd unit/calendar verification exit zero with no warnings. Backup settings
still report time/14 retention, one worker and file logging off. No helper/unit
installation, schedule enablement or image removal occurred during that preview.

## December continuation and disk safeguards — 7 December 2026

Source integration retains #80/#81 ancestry and the main #83 infrastructure/SES
changes; only dated documentation conflicted. On a disposable internal-only local
Docker network/PostgreSQL 18.6, **80 affected tests pass in 14.801s**, including
native Linux image-retention/maintenance-lock/mode/symlink tests, existing backup
monitor/wrapper, release guards, owner plan workspace, catalogue retirement and
registration expiry/migration. Six real-Git scope tests pass on Windows in 0.666s.
Django checks and migration drift pass against that synthetic database. Temporary
containers/network were removed; production credentials/messages were not involved.
The updated edition also passes all ten existing handbook privacy/access/markup/
image/anchor tests in 0.429s, inside a network-disabled container without a database.
The first 86-case run failed on a missing Git binary in the production app image
and a noexec scratch fixture. Its log is retained; Linux rerun used an executable
scratch mount, while Git-dependent cases used actual Windows Git. No product guard
or test was weakened to turn the run green. Logs: ignored `.uv-cache/affected-regression*.log`.

Image tests cover default read-only planning, current/rollback/candidate/extra pins,
stopped/other-project containers, unknown/database/proxy images, shared aliases,
age/batch limits, rechecking changes immediately before removal, non-force Docker
refusal, reserve/floor/inode checks, atomic private pin writes and native shared-lock
failure/release. Full hosted validation and actual systemd/deletion behaviour remain
separate release/operations evidence, not inferred from these focused tests.

Production retirement used existing audited services in one transaction, not direct
flag updates. Plans 1/2 are inactive/unlisted with RETIRE_PLAN records 1/2. Fingerprints
of the other 49 scheme models, including all agreement/financial rows, match within
the transaction; their 14 existing agreements remain unchanged. New intake reads
exclude both. The owner reports managed cluster 513047 permanently deleted; this
is owner evidence, not an independent provider inspection or another restore drill.

## Approved image/retention operations acceptance — 17 November 2026

Publication: owner approved `afd070d` history to the existing public repository,
fast-forwarding PR #83's head, updating its metadata and marking it ready. Latest
full run **44034765632** completed successfully on `afd070d`. Scope, migration/
deployment checks, image scan, all four test shards and required `django` gate
pass. Final job `133891245305` verified **1,550 tests, four isolated shards, no
omissions or duplicates**, at 13:04:43 IST. `publish-container` was correctly skipped
on this PR; this does not prove a published main release image. Preceding draft
run **44034705738** hit expected draft refusal, not a failed full-suite execution.
Main merge and
application deployment remain unauthorized. Evidence is kept on a separate docs
branch to avoid needlessly repeating full runtime CI.

Separate owner approval: the exact 24-image removal and retention configuration
change. Native non-force image removal rechecked container/reference ownership
before every candidate. All 24 removed, zero skipped, five protected images remain;
no container/volume/recovery-file removal. Actual free disk increased by
**8,112,812,032 bytes**, images 10.53 → 2.422 GB. Three volumes remain 130.9 MB.
The two protected unused app snapshots are provisional, not newly tested rollback
targets. Source/schema ancestry alone was not used as compatibility acceptance.

Retention transform self-test passes: only full-type/full/diff retention fields
can differ; unexpected baseline is refused; all other sections/credentials/cipher
values remain invariant. Under the shared maintenance lock, host file inode was
preserved for the mounted secret and runtime tmpfs config replaced atomically.
Protected before-copies were saved; runtime/host equality, unchanged invariant hash,
R2 access, AES256CBC and preservation of the initial full pass. Both protected
off-host production configs were synchronized; original evaluation config untouched.
Actual pgBackRest `expire --dry-run` passes; no explicit backup deletion was run.
Normal future chain-aware expiry follows the approved time-based minimum 14 days.

The existing serialized service completed fresh encrypted differential
**`20261115-222404F_20261117-070309D`** at **12:33:13 IST**, current system ID
`7708526908057501741`; every earlier accepted backup label remains. Archive check
and monitor services have successful exit status zero after adoption. Six timers
active. Public apex/www live/ready return unchanged `a41e727`; all six financial
exception counters zero. All three containers healthy/running, no recorded OOM,
start timestamps unchanged from the previous cutover. There was no app/DB restart,
new deployment, customer mutation, manual reminder or provider payment call.

The first final-web probe was mistakenly attempted from the deliberately network-none
administrative helper and failed there. Native host-network reads then passed
without changing network/TLS/WAF settings or taking another backup. Recovery was
not repeated or claimed for this retention-only configuration change.
Protected result: `/opt/jsk/single-host/migration/retention-acceptance-20261117.json`;
ignored local manifests/results: `.uv-cache/production-image-cleanup-*.json`,
`production-retention-*.json`. No raw configuration/keys or database export enters Git.

## Consolidated CI/lean-release review — 17 November 2026

Source branch `agent/lean-release-workflow` retains both infrastructure and CI-cost
histories. Documentation conflicts preserve both sets of evidence. No main merge,
hosted workflow, on-host build or production mutation was used for this verification.

- Local scope + new read-only release-comparison guards: **10 tests pass, 0.720s**.
  App image/release metadata may change; database/proxy images, command, volume,
  secret path, flags/provider values, TLS and resource drift are refused. Rejected
  protected JSON does not leak synthetic credentials. No deployment is performed.
- Existing checksum-reviewed actionlint **v1.7.12** passes the workflow; ShellCheck
  is unavailable locally and explicitly disabled. Required gate names, conservative
  unknown/runtime scope, draft refusal and main-only publication remain intact.
- Linux offline Django checks: no issues. **Nine CI inventory guards pass, 0.027s**.
  Initial discovery finds **1,548 tests**, assigned **387/387/387/387**. No complete
  execution or coverage claim is made from that plan-only run.
- Synthetic internal-network PostgreSQL 18.6 run
  `jsk-workflow-review-894f36c31b79`: **94 tests, 624.429s suite / 672.575s surrounding
  operation**, initially **93 passed, one failure**. Modules cover configuration
  CHECK/error/NULL/unique parity, independent fields and migration/reverse guards,
  plan configuration, metal settlement, INR/metal replacement chains, concurrent
  retries and all five families/both denominations/channels, plus infrastructure.
  No production data, provider credentials, exposed ports or external messages.
- The sole failure was `test_linux_job_wrapper_retains_command_lock_and_delivery_failures`,
  exit **126**. A separate offline probe confirmed `/tmp` was `noexec`, so its
  chmod-700 generated fake Docker command could not run. The corrected test-only
  scratch mount allows execution; **all 31 infrastructure/release tests pass in
  1.730s**, including the unchanged wrapper assertions for command/lock/delivery
  failures and output redaction. No production tmpfs/capability/security changes.
  This targeted rerun resolves the fixture failure; the initial full log is retained
  as failed rather than rewritten as a green 94-test run.
- Slowest regression cases: all-family activation **311.416s**, award/replacement
  reuse **97.486s**, independent-policy migration/reverse **41.705s / 40.026s**.
  These workstation numbers are not hosted/billed times or normal traffic capacity.
  Disposable resources were label-checked and removed; other project containers
  and all production resources were preserved.

Ignored evidence: `.uv-cache/workflow-regression.{log,json}`,
`workflow-infrastructure-recheck.log`, `workflow-checks/{checks.log,plan.json}`,
`backup-policy-review-20261117.json`, `repository-footprint-20261117.json` and
`server-footprint-review-20261117.json`. The latter probes are metadata-only SSH /
pgBackRest reads. Ordinary nightly backup, repository sizes and effective retention
are recorded in the production guide. No retention/expiry/object/image cleanup ran.
The proposed example changes full retention to a time-based 14-day minimum; the
active protected configuration and off-host recovery copy are unchanged count=2.

Final running-baseline follow-up adds protection against on-disk provider/flag
changes that are not yet running: the checker now requires protected `docker inspect`
evidence for the current JSK web container and compares its image, command, release,
memory and declared environment before assessing the candidate. Wrong/stopped
containers, staged secrets and worker-command drift are refused. Final offline
infrastructure run: **33 pass in 1.590s**; scope/release checks after the final
command-drift case: **12 pass in 0.790s**. Nine inventory guards pass in 0.015s,
Django checks remain clean, and final complete discovery/partition is **1,550**
(**388/388/387/387**), without omissions or duplicates. This remains discovery,
not execution of the complete release suite. Offline evidence is retained in
`workflow-checks/final-checks.log`; the final 12-case follow-up is also in the tool
record. No financial source changed after its larger regression run.

Required before release: one budgeted complete ready-PR run and normal merged-main
validation/publication, source/artifact provenance, operator approval and sequential
deployment acceptance. These focused checks do not replace those release gates.

## Production single-host cutover and recovery acceptance — 16 November 2026

The owner explicitly approved the maintenance cutover and sensitive database/R2
recovery data flow. Actual production evidence is protected outside Git under
`migration-rehearsals/20261116-single-host/production-cutover`; independent recovery
report: `production-recovery-7334837955/report.json`. No paid CI or serving-host build
was run. Application code and all feature/provider settings were preserved.

- Exact unchanged application: release `a41e7277ac125e86f5a3aae258b26dc52a7d3bfc`,
  source image `jsk-savings@sha256:52ff796c8f54ff9d24d5a406b91cb7d4f0f57de0ef17d7bbc8a280aad3a325c9`;
  workstation config ID `sha256:d8257f6ac5927324b0f584f31239236d1eb29e053beb474c77d9a8bae6305771`.
- Corrected PostgreSQL 18.6 source image
  `jsk-postgres@sha256:d71a683674690a040ffdd1cddd01add1f56d504534d3cc688ab26e40b822599a`;
  workstation config ID `sha256:314993b01af3fbd149388e684dc15907b9ca231d336d536e99713aa08e7f40c5`.
  These identity representations were reconciled; no on-host rebuild occurred.
- All writers froze at **03:49:23 IST**, intake resumed **04:07:56 IST**:
  **18m 33s** maintenance. Final logical export: 844,401 bytes. Restored all
  **133 tables, 1,803 constraints, 636 indexes and 117 exact sequence values**.
  Canonical liability/read checks and eleven integrity commands passed, migration
  plan empty. Native Linux database restart and app TLS/least privilege passed.
- Frozen history: 14 agreements, 33 contributions, 21 allocations, no redemptions.
  Gold 22K 3.833892g, gold 24K 0.329272g, silver zero. Legacy cash/bonus and INR
  purchase-credit principal zero. No pending Razorpay orders. These are timestamped
  baselines, not claims that later live counts must stay unchanged.
- Production external volume: `jsk-postgres18-production`, system identifier
  `7708526908057501741`. Only Caddy 80/443 published. Web/PostgreSQL/Caddy caps
  384/256/48 MiB, no recorded container OOM, healthy public apex/www HTTPS.
- Encrypted R2 full **`20261115-222404F`**, completed **04:02:11 IST** (487s).
  Labels use UTC. Initial private configuration omitted bundling; corrected future
  configuration enables 4 MiB bundles / 1 MiB limit with the same keys/path and one
  production backup process. Successful subsequent differential took three seconds.
- Independent R2 recovery **`jsk-production-recovery-7334837955`** pinned that full
  set with immediate promotion. Verified system ID, every table/schema hash, exact
  sequence values, liabilities, eleven checks, least privilege/TLS and restart.
  Workstation database had archival off/read-only default; app helpers had internal
  networking, no serving ports or customer/provider credentials. Physical restore
  and promotion **106.989s** excludes surrounding work and is not whole-host RTO.
  Owned workstation containers/volume were removed; production backups untouched.
- A genuine one-time systemd timer fired the existing differential service at
  **04:12:27 IST**; completed backup **`20261115-222404F_20261115-224227D`** at
  **04:12:30 IST**. Repository status zero, AES256CBC and current system ID match.
  Retained journal proves timer invocation; empty state after transient-unit garbage
  collection is not acceptance evidence. Normal nightly/weekly timers remain active;
  this does not claim that the next ordinary nightly run has happened already.
- Original reminder and checkout services passed after cutover; existing financial
  heartbeat requirements preserved. Database monitor passed and remains scheduled.
  Manual mode logs `unattended_alerts=false`; failures retain nonzero status. Owner
  checks 09:00/21:00 IST for seven days, reassessment 23 November. External backup
  delivery and full replacement-host RTO are explicitly unproven.
- Public R2 rendition GET/decode passed: WebP 480x360, 22,336 bytes. Response uses
  `application/octet-stream`; the strict MIME assertion failed but Pillow fully
  decoded the image. Record metadata correction as follow-up, not as a failed DB
  restore. R2 media objects were not changed and pre-migration MIME was not measured.
- Linux file-secret ownership differed from Windows rehearsal: fixed scoped host
  ownership/read modes under root-only secret parents, then verified native init,
  restart and application access. A transient SSH reset during the first full backup
  did not cause a duplicate backup; process/repository state confirmed completion.

Before suspension, UI selection confirmed JSK cluster 513047: one-node Nanode 1 GB,
Chennai, PostgreSQL 18.6; catalog-only
inventory shows `jsk_savings`, empty `defaultdb` and provider `_aiven`, with zero
remaining app-role connections. No unrelated database rows or credentials were
inspected. Provider backup controls are available; exact latest recovery point
remains owner-attested (**16 November 02:00 AM IST**).

The owner subsequently explicitly chose **suspension now; deletion review on
23 November**. Cloud Manager's database list shows `postgres-jsk` **Suspended**,
with its settings link identifying cluster 513047. Permanent deletion was not
performed. Protected records: `managed-suspension.json`, `post-suspension-health.json`.
After suspension, apex/www HTTPS live/ready return the same release, the app confirms
local PostgreSQL/verified TLS, financial exceptions are zero, all three containers
run without recorded OOM, and all six timers are active with successful job results.
Python urllib's public health probe received HTTP 403; the runbook's curl probes
passed without disabling certificate checks or changing access controls.

An initial combined cleanup/recording command was rejected by automatic approval
review before execution. The owner then specifically approved the exact file cleanup,
protected recovery copy and host acceptance-record update. Eleven credential/config
copies were removed from only the two known disposable recovery folders after
confirming their containers/volumes absent; reports, real backups and recovery keys
remain. The newly generated local recovery configuration initially duplicated a
setting because of whitespace; it was normalized and strictly parsed. The active
production configuration was untouched by this local-copy correction.
The resulting off-host `pgbackrest-production.conf` then passed an actual read-only
pgBackRest `info` against R2 as the non-root postgres user: repository status zero,
current system ID and both accepted full/differential labels present. No repository
write or database connection was used for that configuration check.

Earlier rehearsal/preapproval sections below are historical evidence; their claims
that production remained managed describe those earlier runs only.

## Approved actual-source restore — 16 November 2026

The owner approved a full database export to the protected directory
`C:\Users\rajes\.config\jsk-database-backups\migration-rehearsals\20261116-single-host`
and isolated local restore. Dumps, private archives and diagnostics stay outside
Git; the compressed custom dump is 844,401 bytes, not an encrypted recovery backup.
Production remained on the managed database throughout.

- Source PostgreSQL 18.6 and a matching 18.6 client used verified TLS and a
  read-only exported repeatable-read snapshot. All table hashes and canonical
  liability totals used that same snapshot. Source transactions rolled back.
- Exact app release `a41e7277ac125e86f5a3aae258b26dc52a7d3bfc` was copied privately.
  Source RepoDigest is `jsk-savings@sha256:52ff796c8f54ff9d24d5a406b91cb7d4f0f57de0ef17d7bbc8a280aad3a325c9`;
  its local import has config digest `sha256:d8257f6ac5927324b0f584f31239236d1eb29e053beb474c77d9a8bae6305771`.
  Runtime configuration and RootFS layer hashes match. These are different Docker
  identity representations of the same artifact, not different app builds.
- Candidate PostgreSQL local config digest `sha256:74e247094bd5bcf722bbee395c4fca4f6e78919f9722a09e65056dff3be98bae`
  was delivered prebuilt; source-host RepoDigest is
  `jsk-postgres@sha256:696aba4cc462c8fd20b7a72e69943f9ea169f2023e461a89212163a7ff3148ec`.
  Configuration/layer identity match. No on-host build or public upload occurred.
- **jsk-migration-real-4fc2e10b21** passes clean-volume logical restore in **1.194s**,
  all **133 table multiset hashes**, **117 sequence floors**, **1,803 constraints**,
  **636 indexes**, liabilities and restart persistence. Source sequences were live:
  final cutover must freeze writers and compare exact values, not just floors.
- Logical restore rebuilt indexes under target libc 2.36, versus source 2.42.
  Initial raw schema hashes differed for 46 constraints / eight partial indexes.
  Every difference was equivalent rendering of constant varchar-array-to-text-array
  coercion versus per-element text coercion. Comparison canonicalizes only that
  exact literal-array form, preserving values/order/types and every other definition.
  Fresh source catalog hashes matched the original snapshot hashes first; no source
  DDL changed. No general cast removal or collation-version refresh was used.
- Eleven read-only checks pass: Django checks, auth email integrity, financial
  exceptions, grades, in-store cash, configurations, agreements, INR principal,
  closures, benefit reapplications and instalment schedules. Migration plan is
  empty. Local feature/provider flags are deliberately disabled; this proves
  retained-data integrity, not provider readiness or feature activation.
- Canonical totals match: 22K gold **3.833892 g**, 24K gold **0.329272 g**, silver
  **0.000000 g**. INR purchase principal, legacy cash principal, earned/projected
  cash bonuses are all **0.00**. Re-capture totals during the final writer freeze.
- Internal networks only, no published ports, no mail/payment credentials, read-only
  sessions, verified TLS and non-superuser/no-createdb/no-createrole app role.
  Checks did not change table hashes. Owned containers/networks/volumes were cleaned.

Earlier attempts exposed a metadata SQL syntax error, missing settings initialization
and strict raw schema-rendering differences; none was accepted as success. The final
protected report is `restore-4fc2e10b21/report.json`. The 1.194s excludes provisioning,
export, recovery and operator time. Production cutover, fresh production R2 recovery,
scheduled-cycle acceptance and explicit managed-cluster deletion approval remain.

## Explicit manual backup operating mode — 16 November 2026

The owner accepted review at **09:00/21:00 IST for seven days after migration**,
then reassessment, including delayed detection between checks. Explicit
`DATABASE_BACKUP_ALERT_MODE=manual` preserves nonzero job/check failures and fixed
logs state `delivery=manual_review unattended_alerts=false`. External remains the
default; unknown modes fail. Three added tests cover healthy/failed monitoring,
all backup-job failures and unknown modes; **26 focused Linux tests pass**, retaining
loopback TLS and shell locking tests. This is not external alert receipt. Automated
encrypted backup/WAL and independent recovery remain required; existing financial
heartbeats remain separate. No paid hosted CI was run.

Final focused rerun passes **26 tests in 2.567s** under Linux. An initial rerun used
a no-exec tmpfs and its executable shell fixture returned 126; repeating with an
executable test-only temporary directory passes. This does not change production
tmpfs settings. Actual Ubuntu `systemd-analyze verify` caught the unsupported
wrapping `Sun..Fri` calendar range. Explicit `Sun,Mon,Tue,Wed,Thu,Fri` now passes,
as do all four database timer expressions and service unit syntax. Candidate units
were written only to a temporary directory and removed; none was installed.

Private archive recovery exposed Docker's manifest-versus-config ImageID
representation difference. Preflight now accepts either a full repository digest
or full immutable local ImageID, with tags/short IDs still refused. This does not
skip private archive/config/layer verification. The added recovery guard and all
previous focused checks pass: **27 Linux tests in 2.012s**, no skips.

## Off-host image security review — 16 November 2026

The unchanged exact production app archive passes a fresh local fixable-critical
Trivy scan (zero findings). No paid Actions or serving-host build ran. The scanner
was pinned to `aquasec/trivy@sha256:8f6bb947dbc528902e11f2f5be52f7b519f6a39d5d148f41166f2040499768fb`.
Archives/reports remained private; only public vulnerability metadata was downloaded.

Initial PostgreSQL candidate scanning reported CVE-2025-68121 in `gosu`'s embedded
Go 1.24.6 version. Official `govulncheck v1.9.0` binary/symbol analysis confirmed the
advisory exists in its database but its TLS symbols are absent from that executable.
It separately found reachable symbols for GO-2026-6686 in gosu 1.19's user parser.
The candidate Dockerfile now installs official **gosu 1.20**, checksummed
`b1892636c281590f34bc63c1118f058cd9de66c4ea463772e3909672d8b302ac`, and verifies
privilege switching at build time. This is explicitly the reviewed **amd64** target;
an incompatible architecture fails that build check. PostgreSQL remains 18.6.

The exact updated binary matches the upstream checksum. Repeated official binary
analysis reports **zero affected-symbol findings**; neither TLS nor user-parser
affected symbols remain. This is an artifact-specific applicability assessment,
not a global CVE suppression, a claim that version-only scanning is empty, or a
change to hosted CI gates. Retain raw scan and reachability reports privately and
repeat the assessment when the binary/image changes. Upstream explains this
method in [gosu's security policy](https://github.com/tianon/gosu/blob/1.20/SECURITY.md);
see the [Go TLS advisory](https://pkg.go.dev/vuln/GO-2026-4337) and
[gosu 1.20 release](https://github.com/tianon/gosu/releases/tag/1.20).

Corrected image config ID is
`sha256:314993b01af3fbd149388e684dc15907b9ca231d336d536e99713aa08e7f40c5`;
private delivery maps to source-host RepoDigest
`jsk-postgres@sha256:d71a683674690a040ffdd1cddd01add1f56d504534d3cc688ab26e40b822599a`.
Its raw fixable-critical scan reports only the same investigated TLS advisory;
the exact 1.20 helper has no affected-symbol findings. No global ignore was added.
The approved real-source restore was repeated with this corrected image as
**jsk-migration-real-cd757996a6**: all 133 table hashes, schema, 117 sequence floors,
liabilities, eleven checks, empty migration plan and restart pass again. Logical
restore took **1.725s**, with the same scope limits as the first run. It did not
re-export or alter production. Final R2/capacity evidence is recorded separately.

### Corrected-image R2/capacity acceptance

Run **jsk-capacity-three-457d80cd0f** uses the corrected image and passes **323 HTTPS
responses**, zero failures, a real 12 MP CMS upload/rendition and unchanged synthetic
financial hashes under the actual 384/256/48 MiB limits. The load phase took 194.992s;
median/p95/max response times were 0.0606/0.3931/1.7569s. Automatic R2 WAL archival
took **45.820s**, with retrieval, deliberate failure detection and healthy recovery.
Observed web peak was 233.93 MiB. PostgreSQL/Caddy reached their caps (reported
peaks 256.01/48.01 MiB, 333/75 max-limit reclaim events), without observed
OOM/kill/swap. Those pressure events remain an operational follow-up; this does not
claim spare whole-host capacity or prove arbitrary traffic/image bursts fit.

After deleting its labelled synthetic source volume, fresh-volume R2 PITR passes
the before-only marker, financial hashes, integrity/role/HTTPS checks and restart.
Restore/checks took **56.571s**. The run's R2 stanza was deleted and its evaluation
prefix confirmed empty; copied provider configuration and owned containers/volumes
were removed. The canonical key/configuration and prepared protected cutover files
remain. No production rows, emails or payment APIs were used. This remains a local
bounded lab, not whole-host RTO, delivered backup alerts or production recovery.

## Actual-source compatibility inventory - 16 November 2026

Scope: authorized read-only SSH inspection of JSK `deploy@172.235.9.77` and local
candidate image metadata. No dump/export, customer rows, source mutation, service
change, application build, account creation or paid resource was involved.

The metadata probe used psycopg already present in the running web container,
`default_transaction_read_only=on`, a 10-second statement limit and three-second
lock limit. It asserted `transaction_read_only=on`, queried catalog/aggregate
counts and explicitly rolled back. It did not start another Django generation.
Connection details/passwords were never printed; only aggregate metadata follows.

| Source check | Observed result |
| --- | --- |
| App release | a41e7277ac125e86f5a3aae258b26dc52a7d3bfc; web healthy |
| Exact source image | sha256:52ff796c8f54ff9d24d5a406b91cb7d4f0f57de0ef17d7bbc8a280aad3a325c9; absent from local lab |
| Host | 961 MiB RAM, 387 MiB available; 7.2 GiB disk free; existing reminder/checkout timers active |
| Database | PostgreSQL 18.6; 24,762,047 bytes; UTF8; en_US.UTF-8; libc collation recorded/actual 2.42 |
| TLS | verify-full with configured CA; active TLS 1.3 |
| Extensions/schema | plpgsql 1.0 only; public only beyond system schemas |
| Objects | 133 permanent public tables, 117 sequences, 636 indexes, all owned by jsk_app |
| Constraints/storage | No public unvalidated constraints, unlogged relations, RLS or non-default tablespaces found |
| Financial aggregate counts | 14 agreements, 33 contributions, 21 allocations, zero redemptions; no per-customer data or liability reconciliation |
| Migration evidence | accounts 0009; schemes 0057 name with 59 applied entries; full per-app counts/heads read without schema changes |
| Source dump client | Absent inside app; host pg_dump/pg_restore 16.15 |
| Local candidate | PostgreSQL and dump client 18.6, glibc 2.36, en_US.utf8 available |

The 16.x source-host client is unsuitable for exporting an 18.6 server. Source and
target collation libraries also differ: logical restore/index/constraint validation
must be exercised, not replaced with a collation-version refresh. Inventory alone
does not certify compatibility. Protected real-source export/restore, exact app
image reconciliation, sequences/rows and canonical grade/INR liability checks are
the next execution step. The one-off probe resides only in ignored local scratch;
it contains no credentials or customer record values. Source remains authoritative.

## Budget-aware heartbeat compatibility - 16 November 2026

**23 focused tests pass in 1.834s under isolated Linux**, combining
`test_database_backup_monitor` and `test_single_host`, with no skips. The new
transport cases use synthetic responses; the existing real loopback HTTPS, shell
lock/failure and credential-redaction guards are retained. No actual Healthchecks
account, ping, email or customer/provider payment operation was used.

The previously uncommitted provider-interval fix now sends both weekly-full and
daily-backup results after a full job; differential sends daily only. Tests verify
success and failure on each route, preserving independent weekly failure, and
ensure both notifications are attempted even when the first delivery fails.
This permits daily protection on the Sunday full-backup day without widening the
daily period or allowing a later differential to mask a weekly failure.

Healthchecks' documented HTTP-200 `OK (not found)`/`OK (rate limited)` responses
are rejected; only a bounded literal `OK` acknowledgement counts on its canonical
and legacy ping hosts. Malformed HTTP exceptions produce fixed delivery failure
without printing protected URLs. Other compatible HTTPS heartbeat destinations
retain their existing response semantics. See
[provider ping API](https://healthchecks.io/docs/http_api/).

This does not accept external alert delivery or production operation. The owner
ruled out a Better Stack upgrade. The alternative free-hosted service is proposed,
with its commercial-use caveat recorded in the production guide; signup/provider
acceptance and actual failure/missed-run/recovery receipt remain pending. Backup,
archival, accounting and recovery execution are unchanged, so the completed R2
rehearsals were not repeated. No full hosted CI or production action ran.

## Backup monitoring foundation - 16 November 2026

The `FW-PROD-010` candidate now includes a stdlib-only host monitor, shared-lock
backup job delivery, separate full/diff/archive deadlines and uninstalled systemd
templates. No application/domain mutation or migration was added.

- **21 focused tests pass in 1.571s under Linux**, using existing local images,
  no external network, no Docker socket and no real provider credentials.
  This combines `test_database_backup_monitor` with `test_single_host`.
- Coverage includes idle versus stale WAL queues, real archiver/configuration
  errors, WAL growth, completed/current-cluster/encrypted backup identity, old full
  chains hidden by recent differentials, future timestamps, both filesystems and
  inode pressure, unhealthy/OOM containers, certificate expiry and malformed or
  unavailable probes. No test fills a disk or creates an actual OOM.
- A real loopback HTTPS receiver accepts empty-body success and `/fail` POSTs;
  a redirect is rejected. TLS is validated against only that synthetic test CA.
  No external operator or customer was contacted. Command errors cannot print
  provider exceptions/secret URLs, and delivery failure returns nonzero.
- Linux shell tests exercise command failure, notification failure, combined
  failure and a contended lock; original job failure remains nonzero. Each backup
  purpose has a distinct notification URL, and monitor health cannot mask it.
- Windows runs 21 tests with two Linux/openssl fixture skips; the Linux run has
  no skips. An initial Linux mount used `/subject/tests` instead of the real
  `django_project/tests` hierarchy, causing the older relative-path CLI fixture
  to fail; the corrected directory-layout run above passes all 21.
- Exact shipped `single-host-job.sh` passes Linux `bash -n`. Django `manage.py
  check` passes with synthetic settings; no live database/provider connection is
  used by that check. No hosted CI ran.

### Automatic R2 archive and monitor integration

Run **jsk-capacity-three-8c8346a527** started at **15 November 20:20:57 UTC /
16 November 01:50:57 IST**, with `--r2-config ... --monitoring`. It used the same
application/PostgreSQL/Caddy image IDs recorded in the preceding R2 recovery
evidence, exclusively synthetic data and a fresh child of the evaluation prefix.
The certificate fixture is now valid for 30 days so the healthy-path monitor does
not intentionally encounter its seven-day certificate-expiry alarm.

| Check | Accepted result |
| --- | --- |
| Fixture | 15 customers, 14 agreements, 33 service-created contributions |
| Sustained load | 325 successful HTTPS responses over 186.117s; no failures |
| Latency | Median 0.0539s, p95 0.3940s, maximum 1.2912s |
| CMS upload | 12 MP image plus rendition; 189,512 bytes; 0.956s |
| Automatic archive | New committed probe WAL archived in 45.196s via `archive_timeout`, then retrieved from R2; no manual switch for this measurement |
| Healthy monitor | Actual pgBackRest info, current database system identity, archiver statistics, filesystem/cgroup/certificate probes accepted |
| Injected failure | Only this isolated stanza was stopped; PostgreSQL recorded failure, monitor raised `archive_failure`, then healthy after `start` and archive retry |
| Independent recovery | Source volume deleted; fresh-volume named PITR excludes later marker; all retained financial hashes, integrity checks and owner/customer access match |
| Restore/checks | 54.356s, excluding replacement-host provisioning; restart persistence passes |
| Cleanup | Trial stanza deleted and R2 prefix empty; no synthetic Docker containers, networks or volumes remain; copied provider config removed |

Forty-five load-stage samples at the actual 384/256/48 MiB limits recorded web
peak **238.2 MiB**, PostgreSQL **256.0 MiB** and Caddy **48.0 MiB**, with zero
observed OOM/kill/swap and a peak sampled combined current usage of **523.9 MiB**.
PostgreSQL/Caddy recorded **972/84 max events**: do not describe this as zero
pressure. Their independent file/anonymous maxima were **199.4/79.5 MiB** and
**35.0/12.4 MiB**, respectively; sampled `current - inactive_file` maxima were
**215.1/29.7 MiB**. These are independent observations, not additive working sets.
The monitor correctly distinguishes reclaim events from OOM; real host pressure
and burst capacity still need observation. Recovery-phase memory was not separately
sampled in this run. No automated memory increase or cleanup was triggered.

Both filesystem inputs in the workstation integration refer to the actual Linux
Docker data filesystem; they do **not** verify the production host's root mount.
Threshold/failure tests use synthetic facts rather than filling disks or killing
services. The active archive-failure injection occurs only in the guarded lab.
The subsequent independent PITR uses a manual switch as before; the 45.196s
measurement precedes it and separately establishes automatic archival in this run.

Protected evidence:
`C:\Users\rajes\.config\jsk-database-backups\rehearsals\jsk-capacity-three-8c8346a527\report.json`.
Canonical credentials/encryption key were preserved, and no production data was
backed up or changed. This repeats recovery mechanisms, not real-source migration
acceptance or an achieved whole-host RPO/RTO. No real notification was sent.

Systemd unit loading, actual Ubuntu host disk/resource limits, external failure/
missed-run/recovery delivery and replacement-host RPO/RTO remain acceptance work.
The timers are templates, not installed services. The external heartbeat URLs must
be configured securely and actual operator receipt verified before production
recovery is accepted. See the candidate monitoring section in the production guide.

## Independent encrypted R2 recovery - 15 November 2026

Accepted run **jsk-capacity-three-6c9b065ea8**, starting **18:15:23 UTC / 23:45:23
IST**, used real R2 bucket **jsk-postgres-backups** with exclusively synthetic
database data. This closes the engineering R2 recovery step of `FW-PROD-010`, not
production migration or operational sign-off. The existing application image and
Caddy are unchanged. The PostgreSQL candidate is now
`sha256:74e247094bd5bcf722bbee395c4fca4f6e78919f9722a09e65056dff3be98bae`.

The filled protected configuration's `https://` endpoint prefix was removed, with
all secret values preserved. The first Linux check found that the original
PostgreSQL image lacked public CA certificates; `ca-certificates` is now an explicit
runtime dependency. The server certificate was issued by Google Trust Services.
After rebuilding off-host, verified-TLS pgBackRest repository listing succeeded.
No TLS/certificate-verification bypass or custom unverified root was used.

The opt-in `--r2-config` mode of the existing separate-container harness:

- Rejects production repository roots, wrong buckets, provider placeholders and
  output directories inside the Git workspace. The canonical config/key is kept
  outside Git; each run derives a fresh child below its evaluation prefix without
  changing the encryption key. Only serving PostgreSQL has backup egress and
  credentials. Web/Caddy remain internal, with mock payment configuration and
  locmem email; no host ports are published.
- Uses AES-256-CBC and one worker. Small files are bundled into 4 MiB targets with
  a 1 MiB file limit, following [pgBackRest's object-store guidance](https://pgbackrest.org/configuration.html#section-repository/option-repo-bundle).
  This bounds object overhead; no monthly price or provider-free-tier guarantee is
  inferred from one test.
- Serves sustained owner/customer HTTPS, uploads a 12 MP image through the actual
  CMS form, runs the existing integrity commands/reminders and takes an encrypted
  full backup to R2. Source financial row hashes remain unchanged.
- Commits a marker before a named restore point and a second marker afterward,
  switches WAL and verifies archive retrieval. It then stops/removes the source
  generation and **deletes its labelled database volume**. Recovery cannot reuse
  that source disk or a local POSIX backup cache.
- Restores from R2 onto a new empty volume, waits for actual target promotion,
  verifies the earlier marker is present and later committed marker absent,
  compares every retained schemes-model row hash, runs integrity checks, verifies
  both role journeys and repeats them after app/database restart.
- Stops pgBackRest before deleting only the run's synthetic stanza, verifies the
  R2 prefix is empty and removes local containers/volumes. Temporary copied provider
  configurations are removed after remote cleanup; canonical credentials/key and
  non-secret evidence are preserved. No real customer/payment/message operation
  or production change is involved.

Results:

| Check | Observed result |
| --- | --- |
| Fixture | 15 customers, 14 agreements, 33 service-created cash contributions |
| Sustained HTTPS | 326 successful responses, 180.907s, no unexpected auth redirects/failures |
| Latency | Median 0.0561s; p95 0.3376s; maximum 1.3416s |
| CMS image | 4,000x3,000, 189,512-byte multipart request, image plus rendition, 0.992s |
| Remote backup | One full encrypted R2 backup; archived WAL retrieved and hashed |
| Independent PITR | Source volume absent; earlier marker only; financial hashes and checks pass |
| Restore/application checks | 58.169s, excluding VM provisioning and later restart/cleanup |
| Restart | Financial hashes and owner/customer access still pass |
| Cleanup | Both synthetic run prefixes verified empty; no test Docker volumes remain |

Resource limits stayed web **384 MiB**, PostgreSQL **256 MiB**, Caddy **48 MiB**,
all without swap. The artificial serving CPU quotas total one CPU. Forty-five
source samples recorded web/Caddy peaks **234.8/21.1 MiB**, PostgreSQL approximately
**256 MiB** and a maximum sampled sum of current service usage **431.9 MiB**.
PostgreSQL recorded **357 max events during load**, increasing to **541 before
source removal**; OOM/kill and swap stayed zero. `memory.stat` now records the
split: source PostgreSQL maxima were anonymous 79.5 MiB, file 179.5 MiB, shared
memory 26.6 MiB and inactive file 112.1 MiB. These independent maxima are not
simultaneous/additive; the sampled `current - inactive_file` estimate peaked at
205.3 MiB. Cache pressure is present and must be monitored; successful reclamation
is not an OOM nor a reason by itself to prescribe a larger instance.

A separate read-only observer captured 65 recovery-phase observations. The clean
restore worker peaked at **71.8 MiB**; the fresh restored PostgreSQL service peaked
at **150.9 MiB**, with zero observed max/OOM/kill/swap events. The observation covers
recovery/restart and supplements the source-stage sampler. Whole-host Docker/kernel
overhead and arbitrary bursts/uploads remain outside this bounded workstation test.

Additional read-only probes returned **200** for the approved backup bucket and
**403** for the existing media bucket with the backup credentials. Anonymous S3
HEAD returned **400**, not a verified authorization-specific 403; this alone cannot
establish public development/custom-domain settings. A separate wrong-encryption-key
read was rejected with `FormatError`, while correct-key recovery passed. Only
flags/error categories were printed; keys and malformed secret lines are redacted.

An earlier startup attempt reached R2 but its HTTPS probe raced Caddy startup.
The client now waits for readiness while retaining strict status/redirect checks.
That run remains a failed report; its synthetic stanza was separately stopped,
deleted and verified empty. The corrected complete run above is the acceptance.
Windows-client connection-reset and missing-CA diagnostics are not successful
provider checks. Linux verified-TLS access with the corrected image is the evidence.

Evidence is in the protected local rehearsal directory
`C:\Users\rajes\.config\jsk-database-backups\rehearsals\jsk-capacity-three-6c9b065ea8`
(`report.json`, service/client logs), plus ignored `r2-recovery-observer.json` on
the workstation. Reports retain no provider key values. Nine guard tests, Python
compilation and the actual Docker/R2 exercise pass. No hosted CI was triggered.
Normal source auto-archive delay, failure/staleness/WAL/disk alert delivery, accepted
RPO/RTO remain before production sign-off. On 16 November the owner confirmed the
bucket's Public Development URL disabled, Custom Domains empty and an independent
protected encryption-key copy saved. These attestations supplement the technical
checks; no secret was recorded. WAL was manually switched in this test; 58.169s is not a
replacement-host RTO or proof of automatic five-minute RPO. The managed database
remains authoritative and the R2 bucket contains no production database backup yet.

## Separate-container sustained capacity follow-up - 15 November 2026

`FW-PROD-010` now has a successful local run of the actual separate runtime
budgets: **web 384 MiB, PostgreSQL 256 MiB, Caddy 48 MiB**, with swap disabled for
each. `deploy/capacity/three_container.py` renders the candidate Compose profile,
reuses the exact existing serving images, gives all networks/volumes a unique
synthetic project and enforces internal networks with no published host ports.
A fourth, separately limited container is the external-phone/load-client analogue;
its resources are not claimed to be part of the serving host's budget. Artificial
CPU quotas across the three services total one CPU (0.65/0.30/0.05). Docker Desktop
and host-kernel overhead are outside these limits: this is not a whole-VM test.

The existing app image is unchanged. A read-only synthetic settings module supplies
filesystem media in tmpfs. Only the disposable owner fixture has CMS superuser
permission so the existing Wagtail form can be exercised. No new production route,
CSRF exemption or financial bypass was added. Normal password hashing remains.
Initialization/migration runs before the serving generation; maintenance Django
processes run one at a time inside web's same memory cap. All data is fictional;
SMTP stays in memory and no payment/provider credentials are loaded.

Reproduce on the workstation with the reviewed local images from the earlier
section, using an existing ignored scratch directory:

```powershell
python deploy/capacity/three_container.py --synthetic-local --output-dir PATH_TO_IGNORED_SCRATCH --seconds 180
```

The helper requires a local Linux Docker endpoint with at least 2 GiB daemon RAM
(therefore refuses the 1 GB serving host), creates fresh named/labelled resources,
keeps protected configuration/reports in that scratch directory, and cleans up
only its own Docker project/client/label-verified data volume. No image build,
registry upload, paid resource or production action is performed.

Accepted run **jsk-capacity-three-66536a78a2**, started **17:23:25 UTC / 22:53:25 IST**:

| Component | Hard limit | Observed cgroup peak | OOM / swap |
| --- | --- | --- | --- |
| Web, one worker / two threads | 384 MiB | 247.8 MiB | 0 / 0 |
| PostgreSQL, including backup work/cache | 256 MiB | approximately 256 MiB | 0 / 0 |
| Caddy | 48 MiB | 21.1 MiB | 0 / 0 |

- 331 HTTPS page responses during 181.780 seconds; no HTTP failures or unexpected
  authentication redirects. Median 0.0452s, p95 0.2349s, maximum 2.9002s. This is
  bounded local synthetic evidence, not production latency or an endurance SLA.
- Exercised actual owner/customer pages and the existing CSRF-protected CMS
  multipart upload. The 4,000x3,000 JPEG request was 189,512 bytes; one image and one
  rendition were verified. Upload/response took 1.085s. Larger/noisier files and
  simultaneous uploads are not covered by that result.
- Both sets of integrity commands and enabled reminders passed; reminder delivery
  candidates were zero. Encrypted pgBackRest full backup completed to local POSIX
  storage while traffic continued. Every retained schemes-model row hash matched
  before/after; the fixture retained 15 customers, 14 agreements and 33 contributions.
- All three serving containers stayed running without restart or OOM. Across 46
  sequential component samples, the maximum sum of current usage was approximately
  430.6 MiB; this is sampled rather than a simultaneous whole-host peak. Individual
  kernel high-water values in the table include cache and are not additive timings.
- PostgreSQL reported **455 memory.max events** (its enforced limit was reached),
  zero OOM/kill events and zero swap. Web/Caddy max-event counters were zero. Do not
  describe this as zero memory pressure or infer an upgrade from cache occupancy
  alone. A spot `docker stats` reading was about 137.8 MiB, while sampled cgroup
  current usage reached 252.8 MiB; Docker's Linux CLI subtracts inactive file cache.
  The run did not retain `memory.stat`, so the peak's exact cache/anonymous split
  is not proven. Recheck that split/pressure with the actual R2 backup path before
  cutover; local POSIX backup is not the same workload as remote S3. See
  [Docker memory reporting](https://docs.docker.com/reference/cli/docker/container/stats/).

Raw report and service/client logs remain under ignored protected scratch
`jsk-capacity-three-66536a78a2`. Image IDs are recorded in its report; web and
PostgreSQL match the earlier evaluation, and Caddy is
`sha256:af555904a0961945f16bb323a501457b13a4f7e9bde969b145b97da80b38ecbe`.
Seven focused guard tests and Python compilation pass. The earlier five financial
transaction/concurrency cases were not needlessly repeated for this deployment-only
follow-up; the new run preserves financial hashes and uses existing services/forms.

Two setup attempts are retained as failed harness evidence: dropping every Caddy
capability prevented the official file-capability binary from executing, and host
port mapping on the fully internal topology was unavailable. The candidate now
drops other capabilities but explicitly retains **NET_BIND_SERVICE**; the separate
client solves lab access without opening egress. The final run above is the pass.
All synthetic containers/networks/data volumes were removed; unrelated workloads
were preserved. Production remains on managed PostgreSQL and hosted CI is deferred.
Private-R2 independent recovery is **pending**: the owner confirms its separate
bucket and credentials have not yet been created. Follow the production guide's
private-R2 setup, then perform that distinct rehearsal and monitoring/cutover review.

## Local small-host capacity and recovery evaluation - 15 November 2026

This evaluates `FW-PROD-010`; it does not deploy self-hosted PostgreSQL. The runtime
baseline is the existing SES application `a41e727`, local image
`sha256:d8257f6ac5927324b0f584f31239236d1eb29e053beb474c77d9a8bae6305771`.
Lab PostgreSQL is 18.6/bookworm, base digest
`f1ea2a1a4fb7b68d4836be1fdcb8a6466a89b072158bf9d97663600538c294c5`;
Caddy is the existing pinned 2.11.4. All builds run on the workstation.

The all-in-one **instrumentation image is not the production architecture**.
One cgroup shares 768 MiB/no swap/one CPU across PostgreSQL, Caddy, Gunicorn, two
synthetic HTTPS clients, maintenance, image processing, transaction tests and
backup/recovery. No host mounts, published ports, Docker socket or external network
are allowed. Random local credentials and fictional customers are generated;
no developer/production `.env` is read. SMTP is locmem, payment APIs cannot leave
the network namespace, and no production snapshot/customer export is used.

Reproduce on a development machine with Docker; choose fresh names, never an
existing production container. Use an approved local app image matching the tests.
Do not run this, image builds or the full test suite on the serving Nanode.

```bash
docker build -f deploy/capacity/Dockerfile \
  --build-arg APP_IMAGE=YOUR_APPROVED_LOCAL_APP_IMAGE -t jsk-capacity:single-host .
docker run --name jsk-capacity-candidate-FRESH_SUFFIX \
  --label com.jsk.synthetic-capacity=true --network none \
  --memory 768m --memory-swap 768m --cpus 1 --pids-limit 256 \
  jsk-capacity:single-host --synthetic-local --workers 1
docker cp jsk-capacity-candidate-FRESH_SUFFIX:/capacity/report.json ./candidate-report.json
```

Repeat sequentially with another fresh name and `--workers 2`; keep the app/lab
images, workload and resource limits fixed. Retain structured reports and logs
outside Git. Inspect the synthetic label before removing only those exact stopped
containers; do not prune unrelated images, containers or volumes. Reports contain
synthetic operational data but omit login cookies/provider credentials.

The seed has 15 customers, 14 agreements and 33 genuine service-created synthetic
cash contributions. The HTTP paths include owner dashboard/contributions/customers/
exceptions and customer documents/statement. Jobs run eight existing integrity
commands plus the enabled reminder command (zero delivery candidates). Financial
tests use a **second disposable test database**, normal hashing and the original
BuilderActivation and BenefitReplacementTransaction assertions, including actual
transaction/concurrency and migration round-trip checks. Only established external
API/time mocks remain. Test-only CREATEDB permission is not the production app role.
Each HTTP phase is a short 27-request/two-client burst, not continuous endurance
traffic throughout the longer job/test operation. Sustained traffic under the
actual three-container caps remains a separate acceptance check.

The remaining phases process a 12-megapixel JPEG into an 800x600 Wagtail rendition,
take an encrypted pgBackRest full backup while serving HTTPS, archive/retrieve WAL,
restore to a named recovery point (earlier committed marker present; later committed
marker absent), compare every retained schemes-model row hash and restart the
restored server. The repository here is **local encrypted POSIX storage**, not R2.
It verifies mechanisms, not off-host durability, bucket privacy or achieved host-loss
RPO/RTO. Filesystem rendition creation is not a production R2 upload test.

Separately, `deploy/capacity/postgres_smoke.py --synthetic-local --output-dir
IGNORED_SCRATCH_DIRECTORY` verifies the custom PostgreSQL wrapper under a read-only
root, 256 MiB/no swap, no published ports/external network, a separate least-privileged
TLS app role, encrypted backup and replacement using the same named data volume.
First build `deploy/postgres/Dockerfile` with `POSTGRES_BASE` set to the exact reviewed
PostgreSQL digest and tag `jsk-postgres:single-host-candidate`. The helper creates and
removes only its own randomly named labelled container/volume; no existing database
is used. It retains its report and synthetic recovery material in the scratch path.

Local guard verification: `python -m unittest django_project.tests.test_single_host -v`
passes all five tests, including promotion-aware recovery readiness, secret-safe CLI errors, TLS/role isolation, backup/media separation,
Compose numeric/string byte limits, public-port refusal and durable external volume.
Actual Compose JSON renders successfully and its current limits sum to 688 MiB.
The PostgreSQL wrapper smoke passes verified TLS/least privilege, encrypted backup
and container-replacement persistence. Completed bounded results follow.

Corrected candidate run `jsk-capacity-candidate-v3-20261115` passed, with lab image
`sha256:06a0025292b8b586858294004dcbe31da8e4af8582aa31d75283006791d85aa9`.
Elapsed 421.905s, shared peak 644,976,640 bytes (**615.1 MiB**), no swap and zero
`memory.events` max/OOM/kill events. Five tests passed; total test-runner operation
260.604s including test-database setup/teardown. Four HTTP bursts totalled 108
successful responses; maximum observed response 0.0722s. These are local synthetic
latencies, not end-user or production performance. Image rendition took 0.429s,
encrypted full backup 25.769s, named PITR plus restored integrity checks 35.769s.
All retained schemes-model hashes matched and restored-server restart persisted.
Raw report is retained in ignored workstation scratch as
`jsk-capacity-candidate-report.json`; retain it before deleting that synthetic lab.

Development attempts are not acceptance: an initial seed omitted new historical
identity fields, a second lacked the local reminder-base URL, and a third passed
its five financial tests but failed JSON serialization of the runner method.
Those harness defects were corrected without weakening the original assertions.
Only the complete corrected one-worker run above is accepted as a full end-to-end
pass; the split two-worker results follow.

Same-image two-worker comparison `jsk-capacity-baseline-v2-20261115` passed its five
financial tests (309.004s including setup/teardown), 108 HTTP responses (maximum
0.076s), 12 MP rendition (0.419s) and encrypted backup (23.158s). Shared peak was
763,441,152 bytes (**728.1 MiB**), with zero swap/limit hits/OOM events. Its initial
PITR verification failed because `pg_isready` accepted read-only connections before
WAL replay reached the named target; the marker table was not yet present. This
was a readiness race, not an OOM or failed financial assertion. Keep its original
failed report as `jsk-capacity-baseline-initial-report.json`.

The probe now waits for `NOT pg_is_in_recovery()` before reading restored rows;
a dedicated guard test covers repeated read-only responses followed by promotion.
To avoid repeating the already-passed expensive tests, a **separate recovery-only
continuation** copied the stopped synthetic source/repository to a fresh network-none,
768 MiB/no-swap/one-CPU container. It verified both markers on the source, restored
again to the named target, verified only the earlier marker, compared financial
hashes, ran integrity/reminder checks and restarted successfully. Recovery plus
checks took 24.036s; continuation peak 297,377,792 bytes (283.6 MiB), no swap/OOM.
This is retained as `jsk-capacity-recovery-report.json`, not substituted for the
original baseline report. No single clean rerun of the entire final two-worker
harness is claimed. The workload memory comparison uses the same original image;
the recovery continuation uses the corrected probe. It is a single-run observation,
not a statistically controlled throughput or speedup result.

After collecting reports/logs, all six stopped synthetic lab containers were label-
verified and removed. The wrapper helper removed its own temporary database volumes.
Unrelated Docker workloads/volumes were preserved. Reusable local images remain;
no registry upload, hosted CI, cloud resources or production changes occurred.

At this initial checkpoint, actual three-container limits were still pending;
the follow-up above now covers bounded synthetic traffic and the real CMS form.
Before production acceptance, test private-R2 backup and clean replacement restore,
alerts, proposed RPO/RTO, source
roles/extensions and final cutover/forward recovery. This bounded local run does
not replace full release CI; the owner's hosted-CI spend deferral remains intact.

## CI cost controls and configuration CHECK parity - 31 October 2026

Read existing PR #81 artifacts/logs without triggering a workflow: 1,528 test IDs
verified exactly once; shard suites 3,587.032/2,069.390/1,510.975/817.749s. Their
sum is 133.086 execution minutes before setup/build, not measured billable usage.
The slowest single test was the owner benefit-review matrix (1,013.316s hosted).

The unchanged case passed under an isolated loopback PostgreSQL/cProfile run in
283.700s: 59,890 SELECTs, 25,544 savepoint pairs, 68.980s within SQL execution and
208 million function calls. Repeated configuration `full_clean()` constraint
evaluation dominates. Different host/profiling overhead prevents treating this
as a direct hosted comparison. The candidate evaluates the same CHECK conjunction
in one SQL query; every validation call remains fresh, field/clean/unique checks
remain and invalid/excluded cases use stock Django errors. Database constraints
and financial rules are unchanged; no migration is required.

The identical matrix case passed after batching in **222.892s**, with 38,638
SELECTs and 4,292 savepoint pairs. Same-host profiled elapsed time is 21.4% lower,
SELECT count 35.5% lower and savepoint count 83.2% lower. Both runs record exactly
113 INSERTs, 36 UPDATEs and one DELETE, with all original assertions passing.
This single local pair is not a whole-suite, hosted-runtime or bill reduction claim.

Constraint/query/error/NULL/uniqueness parity and policy regression passed **25
tests in 8.085s**. Initial CI infrastructure tests passed 14 cases before adding
the real temporary-Git rename/prose case; final scope-only tests pass **6 cases**.
After adding the SQL-error fallback guard, **23 final focused tests passed in
196.234s**, including the original benefit-review workflow, concurrent replacement
settlements, exact stock-Django error/uniqueness/NULL parity, repeated fresh reads
and an injected batch SQL error that must not hide an invalid individual check.
This uses Django 6's expression-map hook; the parity tests must also pass on future
dependency updates. No Django or test password-hasher setting was weakened.

Complete discovery on current main plus this candidate finds **1,517 tests**,
partitioned 380/379/379/379. This differs from #81's 1,528-case feature head because
its unmerged application features are not on this main-based branch. No existing
test was removed; the six scope and four constraint-parity cases are added. This
is inventory discovery only, not a claim that all 1,517 cases have executed locally.

Official checksum-verified actionlint v1.7.12 reports no workflow errors (ShellCheck
is unavailable locally and explicitly disabled). Broader financial/policy/migration/
concurrency regression passed **134 tests in 1,633.997s**, including configuration
and independent-policy storage/schedules/ledgers, benefit review/replacement,
owner query budgets and all-family builder activation. It loaded the batching
candidate before the final SQL-error guard; the 23-case final run above verifies
that guard and repeated fresh evaluation. Both disposable databases were destroyed.
Owner chose a draft PR and deferred full
hosted CI to conserve the remaining budget; do not mark it ready, merge or deploy
without the later complete validation. Draft scope/gate jobs are lightweight and
the runtime release gates deliberately refuse approval while the suite is deferred.
Ignored local evidence: `.uv-cache/ci-cost-*.{log,json,pstats}` and retained CI class
timing artifacts. No production configuration, budget, payment or privacy decision
changed; PRs #80/#81 and their green heads remain untouched.

## SES source publication scope - 31 October 2026

The publication branch has the same three changed runtime string constants and
existing preview assertions as deployed `a41e727`; only canonical documentation is
added to reconcile GitHub with the completed rollout. The 199-test local result and
private-image/live checks below apply to that unchanged runtime patch. Hosted CI
acceptance must be established for the actual PR head and is recorded by GitHub's
checks and merge history; this text does not claim a pending run passed.

## Approved private SES cutover - 31 October 2026

The owner explicitly approved private archive transfer and use of the locally tested
image instead of a CI-published image, keeping both source commits unpublished at
that cutover checkpoint. Subsequent source reconciliation is described above. The
archive's SHA-256 matched on the existing host. Preserved base layers/platform and
runtime defaults, full local revision and both changed-file hashes were verified
again after load; no serving-host build occurred. The deploy user's sudo required a
password, so the existing application flag held reminder dispatch during the change.

The first hold was automatically restored because the Cloudflare edge rejected the
server's homepage probe with 403; the exact original environment, SMTP values,
reminder flag and healthy Postmark release were verified restored. Origin TLS was
200. Corrected checks use certificate-validated origin requests plus separate browser
verification, with no WAF, TLS or auth control changed. The subsequent hold, SES
switch and reminder restoration recreated only web, leaving Caddy unchanged.

Production now runs `a41e727` using actual configured Mumbai SES SMTP. Controlled
message `c89f65b8358f` was accepted once by the default backend and verified in the
admin Inbox with the direct login link. All unreviewed environment fields matched
the baseline hash; only the reminder switch changed when dispatch was restored.
Origin home/login/live/readiness return 200, private owner/customer routes 302 and
webhook GET 405. Deployment checks pass at ERROR level with the existing two HSTS
warnings. All six financial-exception counters remain zero.

The 11:50:59 IST audit confirms healthy/read-only web, exact release/image, SES
587/STARTTLS/timeout 10, unchanged sender, reminder enablement and unchanged Caddy.
Both timers have future runs scheduled; reminder dry-run is enabled with zero
candidates, failures and invalid recipients. Protected rollback/state files are
0600, and Postmark still authenticates (235) over validated TLS without a send.
The final public browser/session check initially encountered a minimized window and
user-input detection. A fresh restored-window observation resolved that interruption.
Unique post-cutover requests to the public homepage and owner dashboard rendered
normally, with the existing owner session retained and no new authentication flow.
The final 11:57:54 IST host audit confirms the expected release/image, healthy SES
SMTP, enabled reminders/active timers, unchanged other settings/Caddy and six zero
financial-exception counters. No dispatcher is left paused. No database migration,
financial write, customer test record, GitHub push or PR occurred. Migration acceptance
is complete; retain Postmark rollback until later owner delivery/retention review.

## SES candidate and transport revalidation - 31 October 2026

Local commit `a41e727` adapts only the three provider-review strings and the existing
read-only preview assertion to production base `b20241a`. All **199 accounts,
reminder and enrolment-notification tests passed in 307.315s**, with normal hashing
and logging, locmem delivery and mock providers on unique disposable localhost
PostgreSQL. The database was destroyed. Runtime AST comparison proves that the two
runtime files differ only in those three string constants; scoped whitespace passes.

The private candidate preserves every production image base layer and platform,
and image/source SHA-256 file hashes match. Network-disabled, read-only container
deployment checks passed at ERROR level with the expected synthetic loopback DB
TLS warning. This is local evidence, not hosted CI. At that preparation checkpoint,
the original and adapted commits were unpublished; private transfer/deployment awaited the owner's decision after
automatic approval review rejected the full image/source upload.

Current production Compose/deployment checks pass at ERROR level with the two
existing HSTS warnings. All six financial-exception counters are zero. Postmark
outbound suppressions are zero, SES authentication is 235 over validated TLS 1.3,
and a fresh SMTP-only rollback snapshot is protected mode 0600 outside the repo.

Explicit candidate SMTP connections sent only synthetic admin/simulator tests,
marker `9aa30b08f1f8`. Gmail confirms admin Inbox delivery in two seconds, SPF,
own-domain DKIM and DMARC pass, custom MAIL FROM Return-Path, a direct HTTPS login
link and no tracking image in the complete received multipart message. Both SNS
Bounce and Complaint events reached the admin Inbox with the exact transactional
configuration set and restricted IAM identity in synthetic metadata. The first
probe failed before SMTP because its settings module was missing; it sent nothing.
The corrected probe accepted each of the three test messages once. No customer or
financial record, production SMTP setting, schema or running image was changed.

Fresh console inspection confirms enabled bounce/complaint suppression with zero
SES entries; the configuration set inherits account settings. Sending is enabled,
archiving and Auto Validation disabled, with no redirect domain. The only enabled
event destination targets the expected SNS topic for hard bounces, complaints,
delays, rejects and rendering failures, excluding opens/clicks. VDM SES deliverability
is unenabled. The current mail builders retain no-track Postmark headers for rollback;
SES privacy is verified independently through console settings and the received HTML.
## Audited standalone-registration expiry - 30 October 2026

Local isolated PostgreSQL regression passed **123 tests in 153.977s** across the
new expiry module, public registration, independent/coordinated plan applications,
account-deletion containment and deletion completion. Django checks and migration
drift checks pass. The initial 32-test run found one stale in-memory fixture after
an explicit test-only status reset; refreshing that fixture corrected it. No
production invariant was relaxed.

Eleven new cases cover explicit owner/reason/confirmation, stale-form/replacement
refusal, verified/linked-journey refusal, retry preservation, fresh reapplication,
unchanged users/all scheme-model rows, no outbound email, attention/recorded counts,
owner-only GET/POST, CSRF/no-store, invalid methods and bounded return navigation.
Real PostgreSQL threads serialize replacement and expiry without closing a fresh
verification. An actual migration roundtrip preserves old rows and refuses reverse
migration after a reviewed decision; the database rejects partial audit or verified
EXPIRED records while accepting existing blank-review automatic expiry.

After correcting the recorded-decision detail copy to distinguish owner expiry
from automatic supersession, **36 expiry/inbox/workspace tests passed in 17.047s**.
Hosted CI, migration/deployment and the actual three production expiry decisions
remain pending. No live applicant status, privacy disposition or review date changed.
Ignored logs: `.uv-cache/registration-expiry-{regression,workspace}.log`.

## Requested unpublished offer range - 30 October 2026

Before production preparation, the exact payload was exercised against a disposable
loopback PostgreSQL database using mock payments and in-memory email. **One
integration case passed in 2.110s**, preparing the three new families, checking
amount bounds and benefit arithmetic/cap, retaining zero agreements/liability,
and repeating the operation without duplicate plans/configurations. The existing
flexible gold draft was reused. No source code, migration or financial workflow
was changed; this is validation of configuration preparation, not a new live
enrolment-to-settlement acceptance claim. Ignored log: `.uv-cache/offer-range-rehearsal.log`.

Production services saved plans 5/6/7 and configurations 3/4/5 with the same
definitions, explicitly inactive/unlisted and without publication revisions or
agreements. Their policy/full-clean/amount/grade/publication-readiness validation
passes. The proposed 5% INR purchase-only benefit on INR 60,000 illustrates INR
3,000; a larger base remains capped at INR 3,000. No award or entitlement is created.
All existing rows across 53 scheme models, original public plan IDs and liabilities
compare unchanged. Only preparation/audit/revision/offering records were appended.
Configuration, agreement, financial and INR integrity checks pass, and all four
review drafts are excluded from public selectors. Production evidence remains
host-only as recorded in PRODUCTION_DEPLOYMENT.md. Commercial approval, individual
publication, later customer enrolment and legacy retirement were not performed.

## Owner plan workspace and approved names - 30 October 2026

Feature `agent/owner-plan-details` adds only private reads/routes/templates and
documentation. Local isolated PostgreSQL regression passed **51 tests in 69.734s**:
owner workspace, plan governance, catalogue retirement and public offer modules.
After refining draft/withdrawn and last-publication wording, **20 focused workspace
and handbook tests passed in 4.611s**. Django checks and migration-drift checks pass.
The first focused run exposed a duplicate mobile in synthetic application fixtures;
unique fixture numbers corrected it before the green regression. No production
validation was relaxed.

Coverage includes owner-only access and staff/customer refusal, GET-only/no-store,
missing IDs, safe section fallback, scoped/distinct customer counts, accepted
agreement names after rename, retired-history access, no-write snapshots for all
five sections, exact-grade/INR draft and release-state rendering, both scoped intake
sources without private tokens, history pagination and one-query list projections.
Logs remain ignored `.uv-cache/owner-plan-workspace-regression.log` and
`.uv-cache/owner-plan-workspace-final.log`.

Native Chrome reviewed synthetic static snapshots at desktop 1600px in light/dark
and emulated 390x844 in light mode: overview actions/counts, wrapping section
navigation, agreement table overflow and distinct enrolled-customer rows. Fixture
grade/name wording was made generic rather than suggesting 22K for a 24K legacy
fixture. Application/history sections are covered by rendered tests, not claimed
as a separate visual audit. A stale preview-helper catalogue digest was fixed by
reloading its edited plan; successful export took 4.290s. The disposable preview
database was removed (verified zero matching databases), the loopback static server
was stopped and the separate Chrome tab closed, preserving the production tab.
No real data, external payment, outbound message or browser security change was used.
This is not a physical Android or owner acceptance result. Hosted CI is still required.

The owner separately approved both real display names. Existing production services
updated the unpublished flexible draft and transactionally withdrew/renamed/
republished the monthly offer. Economic/final visibility terms and 49 other scheme
models match, including existing agreement snapshots. No pending monthly application
existed. Configuration/agreement checks and public listing/detail name probes pass.
No plan was retired; production data evidence is in PRODUCTION_DEPLOYMENT.md.

## FW-UX-006 exact-image and production verification - 29 October 2026

Main run `40884955268` succeeded, including all four test shards, inventory gate
and publication/security scan of digest
`c8f60b76ef601889b9ee10d440b00721556451a6194acc21a9f98a8f7f3cd86b` for
`b20241ab961b24a6d7ca98e94cbf1c6ed1e67c3e`. The image label matches that revision.

An isolated local PostgreSQL 18.6 container used `--network none`, no published
ports and a synthetic-only database; the exact app image shared that network
namespace, used mock payments and in-memory email, and received no production
environment. Applied migrations to the empty database and ran Django checks.
Created synthetic exact-metal and INR offers through the existing services.
Public/health routes returned 200, the metal example displayed 0.227 g, INR
retained principal/source-refund wording, and both detail routes refused POST.
All scheme records compared equal before/after the examples; no agreement,
contribution, allocation or SchemeRate existed. The initial rehearsal helper's
import path and policy URL were corrected before this successful run; production
code was unchanged. Container/volume cleanup passed. Log remains ignored at
`.uv-cache/offer-exact-image-smoke.log`.

Production preflight verified zero pending orders/migrations, existing flags,
capacity, candidate identity and equivalent read-only financial snapshots. The
first post-Caddy-recreation connection probe refused TCP before startup completed;
the automatic compatible rollback was healthy. Retried with bounded
`--retry-connrefused` checks, preserving TLS validation; the rollout then passed.

Origin/public live and ready return the new release. Home, plans, plan 3 detail,
how-it-works, terms and refunds return 200. Fourteen integrity commands pass for
configuration, agreements, schedules, payment ledger, financial exceptions, live
Razorpay, graded rates, in-store cash, INR principal, benefits/reapplications,
closures, optional orders and enrolment requests. All 50 compared scheme-model
snapshots/counts and liabilities match the prior image. Timer/service checks pass.
Host-only evidence is recorded in PRODUCTION_DEPLOYMENT.md; no live payment,
customer email or new offer was used as a test. This is not new physical-device
acceptance or owner approval to launch an additional offer.

## PR #78 full hosted acceptance and merge - 29 October 2026

[Run 40875176430](https://github.com/rajeshr188/jsk-ss/actions/runs/40875176430)
passed on exact head `216ba565b2a5bba0e9c6b6e665d861ef6919f33d`: all four
test shards, application checks, required `django` inventory gate and container
build/security job. Image publication was correctly skipped for the PR event.
No unresolved review thread or change-request review was present at final review.

[PR #78](https://github.com/rajeshr188/jsk-ss/pull/78) merged as
`b20241ab961b24a6d7ca98e94cbf1c6ed1e67c3e`. Fetching main and comparing its tree
with the tested PR head returned no differences. Main release run `40884955268`
started; its completion and published digest remain separate deployment evidence.
This records engineering CI/merge acceptance, not production or commercial approval.

## PR #78 hosted CI policy-copy fix - 29 October 2026

Run `40865018323` on `25f0b3b` reported one failing governance assertion in
shard 3 (376 tests). The other three shards, checks and container job passed;
the required `django` aggregate failed because shard 3 failed. The exact test
was reproduced on isolated local PostgreSQL before editing: **1 test, 1 failure
in 1.232s**. The earlier 99-test presentation selection did not include this
governance module.

The assertion required "before its recorded eligibility date", although the
approved presentation now covers duration, qualifying count, both and anytime
eligibility. Updated the test to require "before its normal eligibility conditions
are met" on both terms and refund pages, explicitly cover agreements longer
than twelve months, and reject date-only wording and "within 12 months".
No production template, financial service, test inventory or CI workflow changed.

Post-fix local regression passed **62 tests in 36.429s** across
`schemes.tests.test_plan_governance`, `pages.test_offers` and `pages.tests`.
Django checks passed and no migration drift was detected. The runner used a
disposable loopback PostgreSQL database, mock payments and in-memory email.
Ignored logs: `.uv-cache/offer-ci-failure-repro.log` and
`.uv-cache/offer-ci-governance-fix.log`. A fresh full hosted run is still required
on the pushed fix; local success does not approve merging or deployment.

## FW-UX-006 visual review follow-up - 29 October 2026

The user authorized the local review. In-app browser host was unavailable; fresh
native Chrome state established the URL and allowed the existing Computer Use
workflow. A separate loopback tab preserved the production edit form. No safety
configuration, production record, payment provider or outbound mail was touched.
The earlier safety interruption below is historical, not the current QA state.

Inspected desktop comparison and detail pages at a 1600px browser width, mobile
390px including 390x844, and narrow 320px. Verified light/dark surfaces, opaque
mode menu, mobile navigation, field wrapping, focus visibility, Tab/Enter form
submission, error text, stacked results and application/compare links. Corrected
the observed dark outline-button states, 320px brand overlap, grade specificity,
card action alignment and detail-summary duration/missed-payment visibility.
Retested those views after refreshing assets/restarting the disposable preview.

Observed examples: INR 5,000.25 stays INR principal, with a separate hypothetical
5% capped benefit of INR 250.01; INR 3,333.33 at assumed 14,667/g displays 0.227 g
with explicit rounding/assumption boundaries. Zero INR gives a readable error and
no result. The local database read after UI requests confirmed zero agreements,
contributions, allocations, rates, INR receipts and webhooks. Four preview offers
are fictional and do not approve or publish any new production product.

Combined local run of the six regression modules and owner handbook passed **99
tests in 76.500s**. Django checks passed; no migration drift. Final **15 focused
offer tests passed in 7.421s**, covering exact silver labels and duration/missed-payment
facts before the collapsed policy. The preview tab/server were closed and the
disposable database was removed after review. Raw logs remain ignored `.uv-cache/denomination-offers-visual-fixes.log`
and `.uv-cache/denomination-offers-final-summary.log`.

This completes engineering browser/copy review, not owner commercial-copy/CMS
acceptance, physical Android verification, a formal accessibility audit, hosted CI
or production acceptance. Keep those distinctions when recording release status.

## FW-UX-006 local offer presentation - 29 October 2026

On `agent/denomination-aware-offers`, an isolated local PostgreSQL 17 test database
(random name, never the production URL) passed **89 tests in 63.132s**:
`pages.test_offers`, `pages.tests`, `pages.test_funnel`, `pages.test_business`,
`schemes.tests.test_independent_publication`, `accounts.test_independent_applications`.
The **10** `schemes.tests.test_plan_manual` access/response tests passed separately
in **0.197s**. Django checks passed and `makemigrations --check --dry-run` found no
changes. Both test databases were disposed of by the runner; SMTP was in-memory,
media filesystem-only and production/provider credentials were excluded.
After adding the stored metal-quantity upper-bound guard and finishing the handbook,
all **25** offer/handbook tests passed again, including zero and out-of-range
allocation examples. This supplement does not replace hosted full CI.

Coverage includes metal/INR/legacy facts; duration/count/both/anytime/benefit-linked
families; fixed versus chosen amounts and increments; forbidden grades, malformed,
non-finite, out-of-range and markup inputs; capped purchase bonus; charges-based
VA discount distinct from gold-value waiver; six-decimal arithmetic/three-decimal
display including sub-0.001g and zero-allocation assumptions; silver separation;
role/intake/publication/withdrawal visibility; one application CTA; clean canonical
URL; and read-only GETs with unchanged scheme-model rows/no application analytics.
Existing application, funnel privacy, business metadata and publication/enrolment
integration regressions pass. No financial calculation/contract service was changed.

The first 72-case run found one stale fixture used for withdrawal. Reloading the
published plan fixed the fixture; the intermediate 87-case run and final expanded
89-case run passed. This was not a bypass of stale-offer protection.

A disposable four-offer synthetic preview reached `127.0.0.1:8771`, with writes
blocked and real mail/payment credentials excluded. **No visual acceptance is
claimed:** Computer Use stopped because it could not confidently determine Chrome's
current URL for policy enforcement. No further app input or alternate browser
automation was attempted. The loopback preview was stopped and its database removed.
Mobile/desktop, keyboard and light/dark visual checks, owner copy/CMS review,
hosted CI and reviewed deployment remain pending. This is local evidence only;
the previously accepted production enrolment/release remains unchanged.

## Green optimized CI and final merge review - 29 October 2026

Run [40799459905](https://github.com/rajeshr188/jsk-ss/actions/runs/40799459905)
passed on application head `46c7fd83c672d10a587a6c0cc5401f35866b6814`.
All four test jobs, checks, aggregate required Django gate and container build/
critical scan succeeded. PR-only image publication was correctly skipped.
The downloaded authoritative plan and reports were independently verified through
`verify_reports`: **1,492 tests, each exactly once, no missing/duplicate IDs, every
report successful**. Plan fingerprint: `0ef47b82d9688bebc052d08b0eef0f109637e6b1c77917ae5c116e5b31ab3fcd`.
Downloaded plan-file SHA-256: `c1a7f9b7acb9b9d751b231f94c8582ca18726dc2a7d3f4a6112ed811a759b6f2`.
Raw local artifacts are ignored `.uv-cache/ci-run-40799459905`; the source inventory
can be reconstructed from the recorded commit and CI runner. No business data or
credentials are part of these reports.

| Shard | Tests | Suite seconds | Result |
| --- | ---: | ---: | --- |
| 0 | 373 | 2,440.372 | Passed |
| 1 | 373 | 1,804.285 | Passed |
| 2 | 373 | 1,278.436 | Passed |
| 3 | 373 | 3,636.609 | Passed |

The successful hosted run spanned 62m39s, 29 October 2026 06:46:57-07:49:36 IST.
The earlier serial base run used 14,359.871s for 1,473 tests. The new source has
1,492 tests and different runner conditions; this is useful observed feedback-time
improvement, not an isolated performance benchmark. Remaining uneven class costs
are visible in artifacts and may be tuned later without changing coverage or
transaction semantics. FW-CI-001's first successful optimized-run acceptance is met.

Release review verified default-off configured intake and separate existing rights,
owner/customer scope, immutable contract/source evidence, full-only settlements,
original-source refund/fulfilment requirements and retained-history recovery guards.
No new merge-blocking finding was identified in that scope. Existing laptop operator,
four-email and representative Android acceptance remain recorded; this is not an
independent human review or a new production/payment test. Required protected checks
`django` and `container` passed, base was current and no review thread was unresolved.
PR #77 was marked ready and merged with expected-head protection into
`8f3ba5ad0000a3645f69eddf63607436f91720a8`. A local full-tree diff against `46c7fd8`
was empty. The tested application tree was preserved.

Main CI [40818256991](https://github.com/rajeshr188/jsk-ss/actions/runs/40818256991)
passed all four test shards, aggregate inventory verification, checks, publication
and published-image critical scan. Its exact image was then rehearsed independently
as recorded below. This evidence-only branch does not change the application image.

### Published-image rehearsal - 29 October 2026

- Release: `8f3ba5ad0000a3645f69eddf63607436f91720a8`.
- Image: `ghcr.io/rajeshr188/jsk-savings@sha256:e9c126344938846b0e991644958265804317417636305447e364d99d10b75834`.
- Local image ID: `sha256:af607c9271371aabf8baf253b2895a61070614bc1e83538b0209dfe42535b134`;
  created `2026-10-29T05:21:38.011912959Z`; OCI revision matches the release.
- PostgreSQL 18.6, isolated network namespace without external connectivity or
  published ports; synthetic data and locmem email only. App CPU limit one,
  memory limit 768 MB; database limit 512 MB. No build on the serving Linode.
- Committed tests mounted read-only into the production image; application code
  remained the published image. Test files matched the merge commit.

`builder_restore_rehearsal.py` seeded six synthetic agreements: INR and exact-grade
financial histories with benefit invoice return/reapplication/replacement chains,
four never-credited payment-refund/order histories, and retained catalogue closures.
`pg_dump -Fc` and `pg_restore --exit-on-error` restored to a separate database.
All ordered scheme-model row/column hashes matched; separate outstanding liabilities
remained **INR 500.00** and **22K gold 0.050000 g**. Other four accounts remained zero.
Returned benefit awards intentionally stayed held for review: the diagnostic
`benefit_awards status=error` is expected fixture evidence, not a hidden passing
financial condition. Principal, closures, reapplications, financial exceptions and
graded-metal checks passed with the expected retained states.

The graph downgrade refused at 0056. Independent guards for 0047/0048/0049/0050/
0052/0053/0054/0056 refused history loss. Reapplying current graph leaves preserved
all hashes and liabilities. The separate deployed-checkout-to-builder regression
passed **one test in 60.027s**, including unchanged legacy paid contribution,
allocation, checkout and webhook evidence. After the drills, Gunicorn booted from
the image against the restored database with read-only filesystem, dropped
capabilities and no-new-privileges; live/ready both returned HTTP 200 and exact
release. A final retained-history verification passed. Temporary app/database
containers and the synthetic database volume were removed.

Read-only retained-history profiling used three samples per case, with fixed delay
injected per SQL query. This is bounded synthetic evidence, not a production SLA.

| Liability/history | Queries per read | No delay median | 1.5 ms/query median | 10 ms/query median |
| --- | ---: | ---: | ---: | ---: |
| INR, two returns | 482 | 0.906 s | 1.799 s | 6.158 s |
| Gold, two returns | 266 | 0.394 s | 0.995 s | 3.348 s |

The high retained-history query counts remain a performance limitation; larger
histories/concurrency need monitoring and future profiling. Profiling caused no
financial writes. Harness SHA-256:
`9066e754d9b6d02a824f6f81bd9200769e36e707589c5937b5c6097aa251b0e5`.
Synthetic manifest SHA-256:
`366c0a5687c2de8c1473562cc0aa7d06e81453cb6ec04379c57c5744f60f6f54`.
Ignored local evidence: `.uv-cache/builder-image-rehearsal/final-8f3ba5a`.

Production was inspected read-only: PostgreSQL 18.6; release `d0e5dd1`; 15 customers,
13 agreements, no pending Razorpay or paid-unallocated records, passing financial
and live-readiness checks, healthy web and 8.7 GB free disk. These counts are a
preparation snapshot; capture fresh separate liabilities under pause at rollout.
The owner subsequently confirmed recovery point **29 October 2026 10:00 AM IST**
and approved this exact deployment. Production rollout passed all 39 migrations,
20-model original-field hash comparison, unchanged separate liabilities, current
application integrity and public HTTPS health; see PRODUCTION_DEPLOYMENT.md for
the complete record. Configured intake remains false and both timers were restored.
The only failing diagnostic was three overdue deletion reviews, reproduced by the
previous image with all structural counters zero; this remains owner operational work.
Recover forward with compatible code; do not run the old pre-builder image over
new configured histories or reverse migrations to discard records.

## First optimized CI failure repair - 29 October 2026

Hosted run `40786013227` (`fb59370`) executed 373 tests per isolated shard:

| Shard | Suite seconds | Outcome |
| --- | ---: | --- |
| 0 | 1,315.415 | Passed |
| 1 | 2,448.431 | One INR recovery assertion failure |
| 2 | 658.642 | Seven missing-table setup/service errors |
| 3 | 2,196.834 | Passed |

Application/migration/drift/deployment/static validation and container build/critical
scan passed. Every one of 1,492 discovered IDs started exactly once, verified against
the retained authoritative artifact; failures remain failures. The aggregate Django
gate refused approval and publication was skipped. This failed first run is timing
information, not a successful full-suite benchmark; shard 2 did not execute the seven
errored bodies successfully. Do not claim a complete optimized release acceptance.

Local reproduction selected the obsolete recovery assertion, the preceding draft
rollback-refusal test and both affected request/correction TransactionTestCase
classes. It reproduced **9 tests in 52.070s, one failure/seven errors**, in the same
order as the hosted execution report. The disposable database was destroyed.

Root causes and retained checks:
- `IndependentDraftMigrationTests.test_reverse_refuses_independent_drafts_without_discarding_evidence`
  correctly hits 0050's retained-draft refusal, after newer empty additive tables
  have already reversed. It lacked restoration, leaking missing catalogue/refund-
  resolution tables into subsequent classes. Register current-leaf cleanup before
  the attempt, restore immediately after expected refusal, assert the complete
  table set and unchanged draft/revision. Keep the actual history-loss refusal.
  Do not silently remigrate between all CI tests or weaken a production guard.
- The old INR integration assertion expected missing principal to imply permanent
  manual review. Implemented owner API recovery intentionally permits a pending
  exact captured source to be previewed and then credited atomically. The revised
  case starts from REVIEW_REQUIRED: pure classification/preview creates no principal
  or processed event; injected receipt failure rolls confirmation/API evidence/event
  status back; a successful retry and replay retain exactly one principal/API record.
  Provider inspection is synthetic; no live request or money is involved.

The exact failing-order regression now passes **9 tests in 168.798s**
(206.720s including database setup/cleanup); the broader API/integration regression
passes **31 tests in 49.649s** (96.559s total). Native CI-runner profiles verify
complete planned/executed identity and successful results. Django system and
migration-drift checks passed; disposable databases were removed.
The existing nine-case and broader API regressions use fresh unique loopback-only
PostgreSQL databases and scrubbed ambient provider/SMTP settings. Financial services
and migrations are unchanged. Require new-head full CI; successful shards from the
old revision cannot substitute for its new complete inventory reports.

## CI optimization and complete inventory gate - 29 October 2026

The owner prioritized FW-CI-001 before the next release run. Both `e27f820` runs
(PR `40783890107`, push `40783885495`) were intentionally cancelled. CI now starts
for PRs, main pushes or an explicit workflow dispatch; feature pushes no longer run
a second copy alongside the PR. Superseded PR revisions cancel; active main image
publication is not interrupted by a later push.

The opt-in `django_project.ci_runner.CiRunner` uses normal Django discovery/order,
fixtures, PostgreSQL, hashing, constraints and transaction handling. Four jobs each
have their own PostgreSQL 18.6 service and run serially (`--parallel 1`). Entire
classes stay together, including schema-mutating and internally concurrent tests.
The production/default TEST_RUNNER setting is unchanged; CI-only runner/verifier
modules and generated reports are excluded from production images. No test list, tag filter,
SQLite substitution, fast hasher, skipped migration or fail-fast coverage shortcut
is introduced. Initial balancing spreads transactional classes first, then fills by class sizes;
this is a bootstrap heuristic, not an unverified timing claim.

A discovery-only checks step writes an authoritative revision-bound plan. Each job
records planned IDs, IDs actually started, result/count and all unittest durations.
The existing required `django` status requires checks plus every shard to succeed,
then rejects missing/duplicate/stale/failed/incomplete reports and verifies that
all discovered IDs executed exactly once. The separate required `container` build/
critical scan and main publication dependency remain unchanged. Artifacts retain
only IDs/status/timings for seven days, not customer records or database contents.

Local discovery: **1,492 tests = all 1,483 pre-existing tests + nine infrastructure
cases**, assigned 373/373/373/373, with class boundaries intact. Nine pure checks
passed in 0.103s, exercising deterministic coverage, class grouping, missing/extra/
duplicate/error/stale report refusal, actual-ID recording, failure/skip propagation,
forbidden filters/parallelism and discovery-only planning without database setup.
A native manage.py CLI smoke test exposed the empty-tuple label shape; validation
now accepts the CLI's empty inventory request without permitting narrowed labels,
and the regression case uses that actual shape. Actionlint 1.7.12 syntax/expression validation passed (optional ShellCheck and
Pyflakes are unavailable locally) after
checking the official download checksum. Artifact actions are pinned to their
verified v7.0.2/v8.0.2 commits. Native CLI validation passed **12 tests in 75.701s** (115.862s total,
including 39.459s database setup), exercising a real migration round trip, threaded
checkout race, exact-grade metric and infrastructure cases. The complete profile
matched all executed/planned IDs. The migration took 65.135s, metric case 1.546s
and concurrency case 0.968s; this is representative local profiling, not a full
suite speed claim. The extended four-shard execution/gate test passed in the
final nine-case native-CLI infrastructure rerun (0.096s).

Reports show the 30 slowest unittest executions, suite times and execution totals;
Django's `--timing` logs retain database setup/teardown cost. Unittest case durations
include setUp/tearDown but exclude Django outer fixtures/class setup and database
creation; do not confuse these with total job wall time. Use the first full optimized
hosted result to measure speed/imbalance and compare with the 14,359.871s base run.
This optimization changes CI infrastructure only and supplies no production release
approval. Official references: [Django runner hooks](https://docs.djangoproject.com/en/6.0/topics/testing/advanced/),
[GitHub matrix jobs](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/run-job-variations),
[workflow concurrency](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency).

## Bounded readiness activation regression - 29 October 2026

The approved compatible schema-2 matrix now passes actual runtime readiness.
Schema-1 projections remain unchanged/restricted, and payment permission checks
configuration encoding and denomination. New publication/enrolment stays default
off. Existing collection, full settlement and evidence-based notices are independent
of that intake flag; no financial authority comes from a diagnostic status or GET.
Migration 0057 changes the INR display label only. An absent principal receipt in a
cash correction is now a validation failure with outer transaction rollback.

Local validation uses ignored `run_builder_activation_tests.py`, which asserts a
loopback database host, strips ambient provider/storage/SMTP secrets, uses synthetic
keys and locmem email, and assigns a unique disposable database to each run. It
runs application checks and migration-drift checks first. Runtime is local Python
3.13 / Django 6.0.4; normal CI and production images use the pinned project workflow.
No live API, real message, production database or host build is used.

- Main affected batch: **156 tests in 899.413s, OK**. Includes typed enumeration of
  all 268 categorical shapes, legacy evidence/projection preservation, actual
  publication/consent/role/intake controls, independent schedule/review paths,
  customer entry, collection matrix, acquisition metric and manual access.
- Unmocked integration within that batch: **20 complete journeys**, five families
  x INR/exact-metal x cash/online. Only clock and external order creation are
  simulated. Actual publication/enrolment and locked source/capture/eligibility
  checks run; captured webhook replay is idempotent. Intake is then paused while
  existing rights continue. Full INR disposition refuses premature completion,
  requires each jewellery/original-source refund portion, and completes idempotently;
  metal settles the full exact quantity. Final entitlement is zero.
- Final proof batch: **47 tests in 315.044s, OK**. Rechecks independent eligibility,
  malformed encoding/denomination, current event revalidation, exact-grade historical
  acquisition cost, independent policy projection and principal diagnostics.
- Updated handbook: **10 checks in 0.188s, OK**, no database access.
- Final boundary/reminder regression: **64 tests in 679.930s, OK**, including
migration round trips, retained-notification guards and concurrent dispatch checks.
Django system checks, migration drift and syntax/diff checks passed; each disposable
test database was destroyed.

The initial 139-case activation run found 14 failures/one error: tests still expected
foundation-only readiness refusals, and an outage fixture supplied acknowledgement
later than the frozen clock. The first 13-case boundary audit exposed the same old
assumptions (15 subtest failures/one legacy-schedule error). The subsequent 15-case
audit had two remaining expectations that a terminal confirmation replay and locking
account lookup must refuse; neither creates new principal or settles anything.
Those assertions now verify idempotent/non-financial behaviour, while changed frozen
terms still refuse actual writes. Boundary cases use real invalid terms, source
exposure, wrong actors, missing principal/fulfilment, stale signatures and premature
closure instead of treating an enabled intake switch as financial permission.

No late/duplicate capture, original-method refund, mandatory period, full-only
settlement, retained-history or concurrency guard was removed. Base-candidate full
CI 40670193738 and its image rehearsal do not attest to this later change. Require
current-head normal CI and final image/recovery approval before production activation.

## Historical metal acquisition cost - 29 October 2026

The new selector uses one aggregate query for a single agreement/exact grade and
the balance's PAID allocation basis. Customer detail displays paid INR / recorded
grams, rounded only at the final two-decimal INR/g step. All seven new cases passed
with the owner-manual and existing cash suite: **31 tests in 70.949s**. Checks and
migration drift passed; the unique disposable database was destroyed. Coverage:
weighted 4000 / 0.300000 = 13333.33 instead of a mean of quoted rates; cash corrections
exclude amount and quantity while retaining original rows; pending/failed/unallocated
attempts and empty history have no average; account/22K/24K/silver isolation; completed
redemption changes remaining entitlement but preserves historical average; tiny
six-decimal allocations use full precision; customer HTTP rendering and cross-customer/
anonymous denial; non-metal accounts return no metric without querying. A read-only
snapshot assertion preserves Contribution/MetalAllocation/Redemption rows.
The initial 31-case run had one fixture error: a paid-source factory was incorrectly
used for PENDING, and the confirmation constraint rejected it. The correction creates
proper unconfirmed pending/failed fixtures and retains the paid-unallocated helper.
After the successful run, fixture classes were referenced through their modules so
Django does not re-collect their existing tests as new tests. No original cases were
removed from their own modules. This is local regression evidence, not current-head
full CI or production activation. No new metric table or stored cost basis is added.

## Android acceptance result and dropdown follow-up - 29 October 2026

The owner explicitly answered **"All checked and usable"** to the physical customer
check below. Acceptance covers its agreed readability/units/status/history,
receipt/statement, navigation/back, theme and logout scope on Android 16 / Chrome
156.0.8078.47, model 24090RA29I. This is physical browser evidence for the `6c5034b`
runtime, not a desktop viewport substitute, production TWA re-verification or real
payment/refund. The harness logged `ANDROID_FINAL_RETAINED_HISTORY_PASS`, removed
`test_jsk_owner_review_229a5b586f58` and exited 0. A separate loopback catalogue query
verified that exact database absent. USB tcp:8767 forwarding was removed.

The subsequent light-mode dropdown report exposed the mobile navbar's RGBA
background/pale-text override. The shared navbar menu now has an explicit solid
theme surface and text; mobile no longer overrides them with translucency. The
active Appearance choice also shares the readable hover/focus palette. No new
behavioural test was added for this reversible CSS correction. A local static preview
rendered the actual customer header and used the current application styles and
Bootstrap 5.3.3. Chrome inspection at 390/1280 px verified light background
RGB(255,253,249), text RGB(36,25,20), opacity 1; keyboard focus used RGB(246,234,208)
with text RGB(45,24,17). Dark background/text remained RGB(37,33,29) / RGB(243,236,226).
Menus were visually opaque over content; keyboard arrow selection/focus worked.
Screenshots are ignored local artifacts `.uv-cache/dropdown-light-mobile-account.png`,
`dropdown-light-mobile-appearance.png` and `dropdown-light-desktop.png`.
The viewport and original preview theme were restored; the preview tab/server were
closed. These are targeted local visual checks, not a new physical-device sign-off
or full accessibility audit. No financial data or production setting changed.

## Physical Android customer smoke test prepared - 29 October 2026

The owner connected and authorized the USB device, model 24090RA29I, Android 16,
Chrome 156.0.8078.47. The `6c5034b` application runtime is served from the local
validation worktree; subsequent changes are excluded tests/Markdown. The ignored
helper `.uv-cache/builder_android_review.py` has SHA-256
`7ebd8544682f0e9578e69655ab196490c1b791147c599ce3c384ea10cc5f0747`.
It created fresh disposable database `test_jsk_owner_review_229a5b586f58`, blocks
external provider/storage/SMTP requests, uses locmem email/storage and exposes only
host loopback. `adb reverse tcp:8767 tcp:8767` forwards that site to phone localhost;
no LAN firewall exception or production change is used. The phone opened `/review/`
successfully. This browser review is not a production TWA/payment verification.

Real services seeded a completed cash-origin INR 500 disposition, pending INR 1000
disposition, active 22K metal account with 0.050000 g, and held provider exceptions.
Eight customer pages (list, gold detail/receipt/statement, completed INR detail,
pending INR detail, uncertain-order detail and documents) returned private 200s.
The customer was denied the owner exception route; the retained schemes snapshot
was unchanged after these reads. Only login/logout POSTs are allowed while the
owner reviews; financial/publication/enrolment writes are blocked independently of
application readiness. Existing test helpers simulate unreleased readiness for
seeding, not source/contract validation or a real transfer.

The requested physical observations are amounts/units, pending versus completed
status/history, receipt/statement readability, navigation/back, light/dark mode and
logout without clipped content or inaccessible controls. **Owner result pending**;
the technical checks above do not establish physical-device acceptance. State is
in ignored `.uv-cache/builder-android-review-state.json`; the explicit stop marker
is `.uv-cache/builder-android-review.stop`, with a three-hour automatic cleanup lease.
Record final retained-history verification and database/USB-forward cleanup after
the owner finishes. Runtime and production activation remain closed.

## Full combined CI passed - 28 October 2026

[Run 40670193738](https://github.com/rajeshr188/jsk-ss/actions/runs/40670193738)
passed on `6c5034bb50d5097d8e4dad1817999a239b3e77b5` (PR #77's current head).
Django job `122754704916` reported **1,473 tests in 14,359.871s: OK**, with no
failures/errors. Migrations, migration drift, application checks, deployment
checks and collectstatic passed; 231 static files were copied and 665 post-processed.
Container job `122754704285` passed its production build and fixable-critical scan.
The deployment check's sole warning was `jsk.W002` for CI's explicitly non-TLS
loopback PostgreSQL service. Managed production TLS requirements remain unchanged.
Image publication was skipped for this PR event; no published digest is inferred.

The normal combined-CI requirement for this application candidate is complete.
Local evidence follow-up `182a1fe` changes only the excluded harness/Markdown and
was not this run's head. Any later runtime activation change requires its own checks;
do not transfer this result to an arbitrary later application commit. The accepted
laptop operator procedure and current local-image recovery evidence remain valid
within their stated scope. Deferred physical Android customer acceptance, coherent
readiness activation and final release/recovery approval are still pending.

## Current candidate image restore and catalogue history - 28 October 2026

Application source `6c5034bb50d5097d8e4dad1817999a239b3e77b5` was built locally
with the normal Dockerfile as `jsk-builder-validation:6c5034b`, immutable local ID
`sha256:282eaac8cee2d2ab18a852b515c07af9d12808f3d36eb7684216dcb83e1dcec3`.
This is not a published GHCR digest or an approved production recovery image.
The extended test harness was mounted read-only; application modules came from
the image. Tests and these Markdown evidence files are excluded from that image.
Harness SHA-256:
`8c8842d1ac2bfc0fed48aab4d09f31d4908b2301979f4be4dd8ec820f9d2d141`.

The dedicated PostgreSQL 18.6 container had no external network or published port;
application containers shared only its loopback network. Fresh source and restore
databases, locmem email, synthetic settings and a closed configured-plan gate were
used. The first seed stopped because the new synthetic legacy-plan fixture omitted
required fields. Using the established valid plan factory corrected the harness;
only the two identified disposable databases were reset before the successful run.
No application financial behavior or production data was changed.

The successful seed/dump/restore compared every schemes model's ordered rows and
all columns against the source manifest. It retained six accounts/contributions,
four invoices/full returns/reapplication decisions, four payment refund resolutions,
eight refund observations, four refunded-order retirements, and **three catalogue
closure records**: archived draft, archived configuration and retired exposed plan.
The catalogue cases use the actual preparation/closure services. Separate outstanding
liabilities stayed **INR 500.00** and **GOLD_22K_916 0.050000 g**; the four never-credited
refunded orders retained zero entitlement. Principal, closure, refund disposition,
reapplication and grade diagnostics passed. The two returned original benefit awards
correctly remained in review, rather than reopening spending automatically.

Whole-graph downgrade toward 0055 refused at 0056's retained catalogue guard. Direct
retention checks also refused history loss at 0047/0048/0049/0050/0052/0053/0054/0056.
Returning to the current graph preserved the complete snapshot and liabilities.
The deployed-checkout-to-builder migration test also passed inside this image:
**1 test in 67.801s**, with Django system checks passing and its separate test database
destroyed. A final read-only snapshot/liability comparison after the latency and
upgrade phases passed. The identified disposable PostgreSQL container, both drill
databases, dump and anonymous volume were removed; the local image and ignored
evidence logs remain. No other container or volume was removed.
Manifest SHA-256:
`629edf94f416c27661f0daaf4eba6124823c5a9147ad9610ce48b30557e9cf55`.
Ignored local logs and manifest are under
`.uv-cache/builder-image-rehearsal/current-6c5034b-r2-2fa3e3a5/`.

With one CPU/768 MB for the application, three samples per two-return owner page gave:

| Page | Queries | No added latency, median | +1.5 ms/query, median | +10 ms/query, median |
| --- | ---: | ---: | ---: | ---: |
| INR purchase bonus | 481 | 0.849s | 1.742s | 5.854s |
| Exact-grade metal VA | 265 | 0.390s | 0.860s | 3.168s |

The private 200 GETs rejected SQL writes and preserved retained row hashes. These
injected sleeps measure round-trip sensitivity, not managed-database query plans,
concurrent production load, a final activated UI or a latency SLA. High read counts
and the slower high-latency case remain limitations. No history was truncated.
Normal full CI on `6c5034b` subsequently passed in run `40670193738`, as recorded above.
The accepted laptop operator procedure is unchanged. Physical Android customer
acceptance, coherent readiness activation and approved published release/recovery
digests remain separate requirements before production activation.

## CI failure reproduction and schema cleanup - 28 October 2026

The six-case diagnostic (the reminder reverse-guard predecessor plus all five CI
cases) reproduced **one failure and four errors in 48.259s**, matching run
`40650621396`. The predecessor removed later tables before the retained INR reminder
guard correctly refused 0051 reversal, and did not restore migration leaves. Later
current-model fixtures then encountered missing catalogue/refund-resolution tables.
The guard test now restores latest leaves immediately after the expected refusal,
asserts that the complete original table set is restored, and registers recovery
cleanup; the legacy roundtrip also registers cleanup before downgrading. No production
migration or financial guard is relaxed. The bonus regression keeps its `5.00%`
assertion; the owner plan cell again displays that legacy policy with a historical-only
label. Eight table cells per row are retained. Django checks and migration drift passed.
The broader four-module run then passed **53 tests in 287.446s**, including all five
original cases, legacy reminder identity/delivery roundtrip, retained notification/
correction reverse guards, transaction/concurrency cases, historical bonus display
and the eight-cell catalogue rows. The disposable test database was destroyed.
This is focused correction evidence; a fresh normal full-CI pass is still required.

## Completed full CI on b2a9d62 - 28 October 2026

Run `40650621396`, Django job `122689575385`: **1,473 tests in 6,829.483s;
one failure, four errors**. Initial migrations, drift/application checks and the
separate container build/critical scan passed. Deployment checks/collectstatic and
image publication were skipped. Logs were read after the laptop acceptance session.

- `LegacyReminderMigrationTests.test_old_reminder_identity_and_delivery_survive_roundtrip`:
  missing `schemes_plancatalogueclosure` while its setup calls current enrolment code.
- `InrCorrectionTransactionTests.test_concurrent_resolution_records_one_return_set`,
  `test_original_proposal_survives_independent_agreement_rollback_refusal`, and
  `test_reverse_migration_refuses_to_discard_corrections`: missing
  `schemes_paymenterrorrefundresolution` while setting up a proposal.
- `CashBonusTests.test_customer_owner_and_plan_views_show_bonus_breakdown`:
  owner plan-list response did not contain the expected `5.00%` bonus.

Root causes and corrective changes still require isolated reproduction; do not infer
that production tables are missing or weaken financial guards from these test traces.
The next engineering step is fixing these cases and rerunning normal combined CI.
The separately accepted laptop operator procedure does not replace this requirement.

## Lean operational acceptance session - 28 October 2026

**Operator outcome: accepted for the agreed laptop scope.** Following the guided
read-only walkthrough on source `b2a9d62ef8e169fa1f0d432d53174ae33a660acc`, the owner
explicitly confirmed "Yes—the operator can follow these decisions" for containment/
escalation, original-source refunds, completion/customer receipt evidence and final
zero-outstanding/no-unresolved-issues closure. This closes the earlier pending
operator-understanding observation below. It relies on the owner's confirmation and
the bounded technical evidence; no real financial transaction was used as a test.
The physical Android customer smoke test remains deferred and **not passed**. It is
still required before activation. Full CI and final-image/recovery approval remain
separate. Revisit acceptance if the operator's material workflow changes.

Follow-up: the owner requested a guided laptop explanation and deferred the physical
Android customer check until later, before activation. The same real queue, completed
cash case and online case owing INR 500 were revisited read-only in Chrome. The agent
explained principal versus outstanding, original-source routes, evidence and the final
closure decision. Operator understanding is awaiting the owner's explicit response;
this explanation alone does not mark acceptance complete. No new payment, refund,
fulfilment, closure or external message was performed in this follow-up.

Scope accepted by the owner: the handbook `#short-acceptance` four-case laptop
procedure, operator recognition/containment/escalation, one physical Android customer
smoke test and basic keyboard/critical-screen usability. Advanced independent recovery
training, every device/browser combination, formal specialist audit and automated
refunds are deferred. Critical financial/usability failures still block activation.
Previously confirmed email readability and Android premature-completion refusal are
retained, without repeating them solely for this session.

Source `b2a9d62ef8e169fa1f0d432d53174ae33a660acc`: **24 tests passed in 65.086s**
across owner manual, capture-recovery workspace, payment-refund workspace and the
new-source-exposure INR settlement guard. Django checks passed; the test database
was destroyed. Provider responses/readiness were simulated in these existing test
fixtures; real roles, confirmation expiry, source identity, refund completeness,
reinspection and financial guards remained enforced. No production/external calls.

The ignored temporary review helper was restarted on the host's IPv4 loopback using
`test_jsk_owner_review_f73937f82439`, separate credentials/cookies, in-memory mail and
storage, blocked external HTTP/SMTP and a three-hour database cleanup lease. An initial
sandbox listener could not replace the host's older page; both were stopped cleanly,
the sandbox test database was removed, and the current helper was started on host
loopback. Browser verification then confirmed the new Short operational acceptance
page. Startup assertions verified: unbound lost-response order has no principal;
late monthly capture retains timing review; a distinct duplicate capture on a paid
order creates no second principal. Publication/enrolment/provider-investigation POSTs
remain disallowed by the helper; the two synthetic settlement routes are permitted.

Chrome reviewed the queue's unresolved identity/different-duplicate cases and the
disabled Apply recovery action. Keyboard Tab reached confirmation and Check provider.
The cash settlement began with INR 500 principal, INR 360 invoice application and
INR 140 cash return. Simulated handover left INR 140 outstanding and completion
disabled. The simulated cash return reduced outstanding to zero; explicit closure
then showed Full INR settlement completed with both records retained. The online
case retained INR 1,000 principal; simulated INR 500 jewellery handover leaves an
INR 500 manual original-source provider refund owed and completion disabled. It is
intentionally left pending for operator inspection. No real funds or goods moved.
Screenshots are retained in ignored local `.uv-cache/acceptance-*.png` artifacts.

Operator understanding and the physical Android customer smoke test are **pending**;
the assistant has requested those observations and has not recorded acceptance on
the operator's behalf. No device appeared in the local ADB inventory at preparation
time. Basic keyboard reachability is bounded evidence, not a full accessibility audit.
Current full CI and final-image/recovery acceptance remain separate release criteria.

## Independent customer entry, checkout and status - 28 October 2026

**137 tests passed in 242.760s** across independent customer workflows, presentation,
agreement storage, policy fields, legacy/date/monthly eligibility, plan configuration
and Razorpay. Django checks and migration-drift checks passed; no migration is needed.
The isolated local PostgreSQL database was destroyed. External payment I/O was
forbidden in the new tests; only order responses and future operational readiness
were simulated. Financial services, contract validation and database evidence ran.

New cases cover all five families in both denominations; read-only customer GETs;
INR HTTP order creation, checked checkout continuation and stale-form duplicate
refusal; expired/uncertain orders; pauses, hours and INR without a metal rate; missing
webhook credentials/test mode; contained/closed/stale/damaged accounts; anytime/count
eligibility without stored status mutation; calendar ceiling/duration boundary;
and an explicit independent-policy rejection from the legacy preview. Actual runtime
readiness still rejects entry and POST with either new-intake flag value. The first
focused run exposed an incorrect test expectation that stale-form resubmission should
redirect: the existing form deliberately returns the recorded-payment link without
creating another order. The regression now asserts that behavior and separately
verifies the authorized checkout link. No creation/form guard was weakened.

These checks are local integration evidence, not full-suite acceptance or production
activation. Prior-head CI `40648920451` on `321c32e` is still running normal tests;
its container build/scan passed. Current-head CI and final-image rehearsal remain.

## Publication denomination and blocker review - 28 October 2026

**46 tests passed in 86.496s** across independent publication, existing publication,
independent draft services and catalogue lifecycle. Django checks passed; the isolated
local PostgreSQL test database was destroyed. No migration is introduced.

All five families were exercised for exact metal and INR through real draft,
publication and enrolment services, yielding ten snapshotted agreements and no
contributions. Those cases explicitly simulate future operational acceptance in the
test context while still validating the typed policy; they are not evidence that the
application's current runtime readiness gates are open. Separate tests prove those
gates still block publication with either release-flag value. Coverage also includes
incorrect or later-corrupted grade offerings, actual blocker presentation, service
revalidation after a previously ready page, withdrawal with the flag disabled,
retirement and atomic rollback on audit failure. No external messages or payments.

Full CI on `698dff1` is run `40647586082`: container build and critical-vulnerability
scan passed; normal Django tests remain in progress. That run does not cover this
subsequent publication integration; a new current-head run remains necessary.

## Owner handbook policy matrix - 28 October 2026

The owner confirms reviewing configuration and inactive draft creation. Added the
five-family settlement table, compatible accumulation/amount/schedule/benefit choices
and configuration-versus-offer explanation. A no-database enumeration of the current
typed validator confirms 104 exact-metal and 164 INR categorical shapes: 268 total,
with numeric values fixed. Numeric variants and grades are excluded; this is neither
a plan-count limit nor activation evidence. All 22 policy/manual tests passed in
0.192s, including the enumeration; Django checks passed.

## Catalogue archive/retirement and aligned plan table - 28 October 2026

On `agent/plan-archive-retirement`, **84 tests passed in 144.706s** across catalogue
lifecycle, independent editor/draft preparation, plan governance/configuration,
publication and the owner manual. Coverage includes stale confirmation, duplicate
concurrent submissions, owner authorization/CSRF, audit rollback, database constraints,
retained history, intake/publication guards and existing agreement preservation.
Django checks, migration drift and `git diff --check` passed. The disposable test
database was destroyed. Migration 0056 refuses reversal after catalogue evidence exists.

The separate loopback review harness permits inactive/unlisted draft creation and
catalogue archive/retirement. Its startup check verified draft creation with no financial
record changes, while publication remains blocked. Chrome then created and archived a
synthetic unused draft, verified its disappearance from the current list and its retained
history row. Each row has eight cells. At 390px viewport width the document measured
375px and the 351px table region contained 909px of horizontally scrollable content;
no page-level horizontal overflow. Desktop and mobile layouts were visually inspected,
and the temporary viewport override was reset. No external email/payment calls or
production writes occurred. These checks do not replace full CI on the eventual
integrated feature commit or remaining operator acceptance.

## Inbox acceptance - 28 October 2026

The owner confirms arrival and readability of all four previously authorized
`[TEST - NO ACTION]` messages: request acknowledgement, agreement approval,
eligibility reminder and final settlement. The previous SMTP-acceptance-only evidence
is now supplemented by recipient observation. No new messages were sent; this is not
blanket operator, physical-device or activation acceptance.

The disposable laptop review harness was restarted from `8f18263` on loopback after
cleanly removing its previous synthetic database. Added only independent-policy
preview/save to its existing login/two-settlement POST allowlist. Direct requests
through the harness and real CSRF middleware passed: preview 200/no saved version,
save 302/one saved preparation version, configured-plan POST 403, and unchanged
plan/account/contribution/allocation/INR receipt counts. External provider/mail calls
remain blocked. Laptop review index and login HTTP checks passed. This helper is an
ignored local artifact, not a production permission or release-gate change.

## Six full-CI failures: environment-independent fixtures - 28 October 2026

Reproduced all six failures from run `40511542243` with the six exact test labels
in a disposable localhost PostgreSQL database: **6 failures in 37.268s**.
Before Django setup, every ambient `RAZORPAY_*` variable was removed and the default
gateway set to `mock`, matching the CI credential boundary. Both affected classes
overrode fake API credentials but omitted `RAZORPAY_WEBHOOK_SECRET`; the real gateway
guard correctly returned `UNCONFIGURED` or checkout 404 before the intended assertions.
The class fixtures now include a synthetic webhook secret. Added explicit blank-secret
regressions for payment availability and HTTP checkout, without weakening the guards
or adding credentials to the CI test environment. Provider operations remain mocked.

Final verification under the same environment isolation: **63 tests passed in
140.134s**, covering `MonthlyEligibilityTests`, `SchemeClosureTests`,
`RazorpayGatewayTests` and `test_deployment_checks`. Django system checks passed;
the random test database was destroyed. The first verification attempt caught a
wrong mock-factory name in the new checkout negative test; it was corrected before
this complete rerun. All six original failures and both new guard regressions pass.
This focused batch is not a substitute for the fresh normal full-CI run on the PR.

## Owner handbook Edition 4 and settlement wording - 28 October 2026

Ran `schemes.tests.test_plan_manual`,
`schemes.tests.test_owner_inr_settlement_workspace.SettlementStatusPresentationTests`
and `OwnerInrSettlementWorkspaceTests.test_fresh_form_offers_only_pending_portions_without_breaking_exact_retries`.
All **14 tests passed in 11.080s** with clean Django checks; the random localhost
test database was destroyed. Coverage includes owner-only manual/asset privacy,
internal anchors, completed INR vs metal status, non-completed states, and the real
partial-fulfilment HTTP flow (pending portion choices, retry safety, zero outstanding
without premature completion). Stored financial status/event values are unchanged.

Chrome served Edition 4 through the authenticated manual route in the isolated
review. At 390/320 CSS pixel widths, document widths were 375/305 respectively
(vertical scrollbar excluded), with no page-wide horizontal overflow. The INR
worked example was changed from cramped columns to stacked explanatory steps and
visually checked. Existing 23 October screenshots remain explicitly historical;
new flow diagrams and current prose distinguish the independent builder and its
remaining activation boundary. This is not physical-device/operator sign-off.

Remote CI run `40511542243` finished with six failures in 1438 tests (8870.990s):
four monthly-eligibility payment availability cases and two scheme-closure payment
availability/checkout cases. This evidence supersedes earlier "running" observations;
diagnosis and a clean current-head full run remain required.

## Agent-led isolated settlement review - 28 October 2026

The owner confirmed on Android that completion before fulfilment was refused, then
requested an agent-led review and workflow explanation. This is one confirmed device
observation, not complete owner/operator acceptance.

Chrome reviewed the real forms for source `1705199` against the disposable
`test_jsk_owner_review_1ce8c48a16fb` database, with external HTTP/provider/SMTP blocked.
The cash-origin proposal retained INR 500 principal. Simulated jewellery fulfilment
of INR 360 left INR 140 outstanding and the closure button disabled. Simulated cash
return of INR 140 reduced outstanding to zero; explicit completion then displayed
completed closure and retained both receipt records. No real goods, money or customer
messages were involved. The online-origin case retained its original-method refund
route: after simulated INR 500 jewellery fulfilment, INR 500 remained outstanding
and closure was disabled. A mistakenly future-dated simulated refund was rejected
without reducing the outstanding INR 500; the timestamp was corrected to elapsed time.
The corrected simulated original-method refund reduced outstanding to zero; explicit
completion then succeeded, retained both portions and removed the completion control.
Both prepared cash/online cases therefore passed this narrow browser walkthrough.

Usability follow-up: the INR completed-closure heading currently says "Full jewellery
settlement completed" even when the settlement includes a principal refund. The
amounts and retained records distinguish both portions, but the generic heading
should be clarified before operator acceptance. The prepared review starts after
proposal authorization; it does not by itself rehearse plan creation, enrolment,
real payment capture, actual refund receipt or the customer's full journey.
Start owner training from the full lifecycle before using these mid-workflow fixtures:
offer and frozen agreement, contribution, customer-authorized closure, agreed full
split, actual source-specific fulfilment evidence, zero outstanding, final completion.
Agent testing is engineering evidence and does not stand in for the operator's
understanding or actual customer authorization and fulfilment.

## Candidate inbox-review preparation - 27 October 2026

Source `1705199`: three existing workflow tests were reused to capture four real
rendered messages from a disposable database: customer enrolment acknowledgement,
approved agreement, duration eligibility reminder and completed INR disposition.
All **3 tests passed in 23.797s** and the database was destroyed. The completion
case also checks that a proposal/partial fulfilment cannot send a completion notice,
that retries do not duplicate delivery, and that receipt/benefit records stay intact.
Review copies add a TEST banner and disable links; original destinations are not
used for delivery. The ignored local capture contains synthetic data only.
The owner explicitly authorized delivery of these four TEST messages to the named
developer inbox. They were sent once through the existing production Postmark SMTP
connection with TLS, link/open tracking disabled, disabled sample links and unique
message IDs. **SMTP accepted: 4/4**, each returning 1; the local one-shot receipt log
is retained with the review artifacts. No application financial records, reminder
records, configuration or services changed. Production rendered no candidate data:
only the synthetic candidate message content was supplied to its mail connection.
Actual inbox arrival, spam placement and Android email rendering still require the
recipient's observations. SMTP acceptance alone does not establish delivery.

## Current-candidate visual acceptance preparation - 27 October 2026

The subsequent approved-refund manual update passed all 10 existing
`schemes.tests.test_plan_manual` HTTP/privacy/markup tests in **0.110s**, with clean
Django system checks. No financial services, provider calls or customer mail were
involved; this does not constitute the owner fulfilment rehearsal.

Source `6038277` plus the subsequent stylesheet correction was reviewed using 16
real rendered owner/customer responses and two locally captured completion emails.
The isolated synthetic export test passed in **32.436s**, destroyed its database,
used the in-memory email backend and made no customer/provider transmissions.
Screens include the independent builder, INR proposal/partial fulfilment/completion/
return, INR and metal benefit review/error/preview, metal settlement/confirmation,
customer dashboard and partial/completed INR statements. Static review copies have
no working application POST endpoint; browser inspection is not a financial mutation
journey or owner authorization. Synthetic email destinations are fixture values.

Chrome checks at **320, 390 and 1280 CSS pixels** found no page-level horizontal
overflow across all 18 documents. Application screens each have one main heading;
sampled controls have associated labels, and both authorization-error responses
connect the invalid field to its help/error text. Light/dark selection persists
across these pages. Customer statements distinguish pending refund principal from
fulfilled jewellery and separate the non-refundable benefit. Captured completion
emails state that the recorded handover/refund is showroom evidence, not an API
refund or proof of inbox delivery.

The review caught Bootstrap overriding the generic keyboard outline and dark
outline-button contrast of **3.55:1** (primary) / **3.41:1** (secondary), plus a
secondary badge at **1.90:1**. Light-mode Bootstrap RGB link defaults and validation
text also fell below 4.5:1 on the cream surfaces. The correction gives buttons a
specific **3px** keyboard outline, preserves a light outline on the dark header,
aligns link/button colors with the showroom palette, and supplies contrasting dark
secondary-badge and light validation colors. Repeated rendered-text sampling across
the 16 application pages found no below-threshold solid-background text samples in
either theme. Keyboard focus was rechecked on the review action in both modes.
Django system checks and the existing three-header presentation test passed.

This sampling is not an automated WCAG audit: gradients, every hover/disabled state,
screen-reader behavior, actual Android/TWA rendering and real email clients are not
certified. Owner acceptance of the financial procedures, physical-device and actual
inbox evidence remain pending. Current-head CI must include the style follow-up;
earlier running CI is not represented as validation of these later changes.

## Ordered release validation - 27 October 2026

Candidate code **232284fa1514619ca515cac054d6a778a369e282** built as local image
`sha256:2ee8c8c3ee3ad6970e2f3406221ec8e59c69bffb170d921ef543cac0573c9425`.
On isolated PostgreSQL **18.6**, the configured-history dump/restore, complete
row/hash/liability comparison, expected returned-award holds, whole-graph 0054
refusal, six earlier retained-evidence guards and forward recovery all passed.
The deployed-checkout-to-builder upgrade test also passed inside this Python 3.12
image: **1 test, 67.426s**. The earlier `fcc5cd7` image read the same restored history
and passed its diagnostics without downgrading schema. This is local compatibility
evidence; neither image is yet an approved published production recovery digest.
Both disposable rehearsal containers and their anonymous volumes were removed.

The committed harness now has a `latency` phase (same isolated restore database,
manifest and default-off gate requirements as `verify`). Under a one-CPU/768 MB
application limit, three samples per case produced:

| Two-return owner page | Queries | No added latency, median | +1.5 ms/query, median | +10 ms/query, median |
| --- | ---: | ---: | ---: | ---: |
| INR purchase bonus | 481 | 0.787s | 1.868s | 5.787s |
| Exact-grade metal VA | 265 | 0.378s | 0.811s | 3.143s |

Every GET returned a private 200 response, rejected writes during rendering, and
left all retained financial row hashes unchanged. Added sleeps model round-trip
sensitivity; they do not simulate production query plans, concurrent load or a
complete activated UI. The higher-latency case remains noticeably slower. Four-return
local fixtures measured 1,101 INR queries / 1.293s and 713 metal queries / 0.779s;
the new query ceilings preserve this improvement without truncating history.
Current closure/source validation and mutation authority remain fresh. The broader
31-case history, benefit, concurrency and migration run passed in **1253.741s**.
It includes fresh-current-state checks after a historical read, changed principal
proof, superseding holds, original closure damage, source drift, concurrent retries
and retained migration guards. The initial six-case optimization trial exceeded two
query ceilings; preserving historical traversal for return validation corrected that
regression without dropping the separate fresh current-state checks. Query ceilings
were then tightened to the observed improved counts; normal current-head CI remains
required. System and migration-drift checks passed.

The approved families map to these synthetic service/HTTP regressions; test presence
and separate earlier passes do not replace the pending consolidated CI result:

| Release journey | Existing regression coverage |
| --- | --- |
| All five families; both denominations; valid amount/basis/channel choices | `schemes.tests.test_collection_matrix` (120 collection combinations) |
| Registration-first and existing-customer request-to-agreement | `accounts.test_independent_applications`, `schemes.tests.test_independent_requests`, `test_independent_enrolment` |
| Duration, count, both, anytime, benefit-only monthly schedule | `test_independent_eligibility`, `test_independent_agreement_schedules`, `test_independent_instalment_ledger`, `test_independent_instalment_reviews` |
| Normal/early full disposition, unused cancellation and retained rights | `test_independent_inr_settlement`, `test_independent_metal_settlement`, `test_scheme_closures`, `test_closure_acceptance` |
| Full returns, approved replacement, stale/duplicate/concurrent attempts | `test_benefit_reapplications`, `test_benefit_replacement_integration`, `test_owner_history_queries`, `test_owner_workflow_queries` |
| Frozen terms, date/count wording and notification revalidation | `test_independent_presentation`, request/application HTTP email tests, `test_event_reminder_revalidation`, `test_inr_completion_reminders` |

Provider responses and future readiness are simulated only in test fixtures. Real
owner/device/assistive-technology and inbox acceptance remain separate. On 27 October
the owner subsequently confirmed product terms/accounting/provider suitability and
approved cash-origin cash returns plus original-method manual Razorpay dashboard
refunds (ADR-0017). This is a business decision, not a new test pass. Operational
fulfilment acceptance, publication and combined activation remain outstanding.

For the INR owner acceptance session, use isolated synthetic source records to review:
cash-return evidence; original-payment dashboard refund evidence; a pending refund
that leaves liability outstanding; an unavailable route that retains a hold; and a
mixed invoice/refund settlement that closes only after every portion is fulfilled.
Record the exact candidate, reviewer, result and retained evidence references. Do not
initiate a real payment/refund or email a real customer merely to manufacture test
evidence. Keep the settlement procedure distinct from provider-exception resolution.

The diagnostic continuation completed **703 tests in 5090.036s**, with nine failure
events and three errors across 11 unique tests (the Account-button test has two
failing subcases). The remaining 692 tests passed. Every affected case corresponds
to the migration fixtures/guard expectations or Account-button fixes documented
below and already covered by focused passing reruns. This does not replace a clean
current-head full-suite result; draft PR #77 remains under normal CI.

Exact source `fcc5cd7113fc633a27a455e53c4b76b84586177a` built locally as image
`sha256:6c8faf0801294292b9a608fb566c180859f492b10dc7be2e894f60cda61e2b85`.
The committed synthetic harness passed seed, PostgreSQL 16 dump/restore, complete
schemes-row hashes/counts, separate liabilities, diagnostics and retained-history
downgrade refusals. Outstanding principal stayed INR 500.00 and GOLD_22K_916
0.050000 g. Returned awards correctly remained under review. Two-return owner GETs
used 654 INR queries / 2.362s and 339 metal queries / 0.377s in that local run.
Image collection included the new color-mode assets. This is a local image, not a
published GHCR release or deployment acceptance.

Read-only production verification found release `d0e5dd1897debb054d99647d6ea16575d08b1a48`
on PostgreSQL **18.6**. Thirty warmed `SELECT 1` calls from its running web container
measured median **0.422 ms**, p95 **1.292 ms**. These queries changed no business data,
settings or services; this point-in-time round-trip sample excludes application query
cost and is not a load test. CI was aligned from PostgreSQL 16 to 18.6. Final recovery
evidence must use this production major version; the earlier 16 drill alone is insufficient.

## Consolidated migration-test follow-up - 27 October 2026

Targeted deployed-checkout upgrade plus independent-storage tests initially returned
two passes, one error and one failure (4 tests, 159.301s). Both storage failures were
caused by 0050's newer retained-draft refusal. A current draft was being created before
downgrading to a historical schema; another assertion expected the older 0040 guard.

Corrected focused runs on disposable localhost PostgreSQL databases passed:
- Independent agreement migration class: **3 tests, 165.051s**.
- Independent request historical refusal/roundtrip and benefit reapplication
  empty-roundtrip/original-proof/refusal: **3 tests, 180.140s**.
- INR contract/principal retained-history reversal protection: **1 test, 60.863s**.

Current services now execute only against the complete schema. Deliberately invalid
historical fixtures are created at their historical state, with cleanup restoring
the graph. Whole-graph 0050 refusal and direct earlier guards are both asserted;
unchanged principal and benefit proof remain checked. The benefit test now accurately
names its empty-schema roundtrip and retained-original-proof checks; it does not claim
that retained independent plan history can be downgraded through 0050. Application
services, constraints and migration guards are unchanged.

The earlier 703-case continuation and remote normal CI were started before these
corrections. They remain diagnostic runs, not current-head release acceptance.

## Color-mode selector - 27 October 2026

Reviewed locally rendered public homepage, owner policy editor and customer sample
cards/forms/alerts/table in Chrome, with desktop and a 390px requested mobile viewport
(375px content width with scrollbar; no horizontal page overflow on the customer
sample). Dark selection persisted across reload and navigation. Keyboard activation
of Light updated the selected accessible state and restored light surfaces. Navigation
uses 44px controls; the system choice is the default and requires no login.

An isolated Node VM check passed system/manual selection, live OS preference changes,
cross-tab storage events, invalid saved values and denied storage reads/writes. Django
`check` and `git diff --check` passed. No framework/dependency/migration was introduced.
The preview used synthetic rendered data, no database or outgoing email. This is
not a complete accessibility audit or physical Android/TWA acceptance; print has
explicit light CSS overrides but a physical print rehearsal was not performed.

Follow-up: `pages.tests.AccountMenuPresentationTests` passed (one test, three header
subcases) after restoring the solid Account button to the integration candidate.
Use development static storage for this source-only test. An initial invocation
with production manifest storage correctly refused the uncollected new JS asset;
production packaging must run `collectstatic` as usual.

## Consolidated builder / deployed checkout integration - 27 October 2026

Candidate preparation is isolated on `integration/builder-release-validation` from
builder `261424c` and the prepared merge containing `main` `d0e5dd1`. Migration 0055
joins checkout-prevention and builder history without data operations. Django checks
and migration-drift checks passed. With normal logging/password hashing, the first
serial run stopped after **735 tests in 2400.082s: 734 passed, one failed**. The INR
recovery test supplied no webhook; the newer exact-event guard correctly refused it
before the intended readiness check. Its corrected fixture now uses matching retained
capture evidence, with separate missing/mismatched-event protection coverage.

A focused payment/API/checkout run completed **70 tests in 369.380s: 68 passed, two
failed**. Both expected older 0041/0044 downgrade errors, while 0050 now protects
schema-2 plan/revision evidence first. The tests now assert that whole-graph refusal
and directly exercise the earlier guards using the actually applied migration state.
The same stale expectation in two settlement tests was aligned with 0050 while
retaining direct 0040/0038 refusal and unchanged-evidence checks. No application
guard or release gate was relaxed. The four-guard run completed in **230.148s**:
three passed; the settlement test's final runtime balance lookup errored because the
refused downgrade had already removed later empty tables. After restoring the full
graph before that runtime selector, its focused rerun passed (**1 test, 33.139s**).
The earlier historical-state guard and unchanged-proposal assertions were retained.
A continuation over the remaining **703 cases** completed as detailed above; these
separate results are not a passing full-suite result.
All use fresh randomly named localhost test databases. The additional
`test_builder_checkout_merge_migration` regression upgrades the deployed checkout
schema and compares original financial and retained checkout fields, legacy contract
identity and outstanding entitlement. It passed on localhost PostgreSQL (**1 test in
84.532s**) and inside the built Linux/Python 3.12 candidate (**1 test in 75.106s**).
The fixture explicitly returns both lateral branches to their common ancestor before
installing deployed checkout; selecting a lateral migration alone would leave the
other branch applied and would not prove this upgrade.

Draft PR [#77](https://github.com/rajeshr188/jsk-ss/pull/77) targets `main` with source
commit `14af2f23d65aea059e1595dfd8336dde271bb050`. PR workflow run `40489106027` has
passed container build/critical scan, initial migration, drift and application checks;
the Django suite is still pending. Duplicate push run `40489034519` was cancelled
to avoid redundant CI usage, not because a failure was waived.

### Candidate-image synthetic restore checkpoint

Local Docker image `jsk-builder-validation:14af2f2` has immutable image ID
`sha256:cd2b579f63a2a2527b8dd81d7e99fe3cf7de464d0ba0af845b20c76ad21e8db3`.
The production Dockerfile built committed candidate sources; this is a local image,
not a published GHCR deployment digest. No build ran on the serving Linode.

The isolated PostgreSQL 16 container had no external network or published port. The
application shared only that container's loopback network. No production credentials,
database content or provider/SMTP connection were supplied. A fresh synthetic source
was migrated to accounts 0008, pages 0002 and schemes 0021_checkout_idempotency, with
the unchanged other-app leaves. Historical models seeded three legacy agreements,
paid Razorpay gold/silver allocations, submission/request/webhook evidence and a
legacy mock cash contribution. New model columns were absent before seeding.

PostgreSQL custom-format dump/restore created a separate target. The exact image
applied **37 forward migrations**, comparing every original fixture column before
and after. Legacy contracts stayed schema 1 with no configured revision; outstanding
liabilities remained **INR 500.00**, **gold 0.100000 g** and **silver 10.000000 g**.
An attempted downgrade to schemes 0020 refused removal of retained checkout evidence.
Reapplying the **two pending merge migrations** restored the latest graph; all original
fixture values still matched. Final Django and financial-exception checks passed.

Both synthetic databases and dump were removed with their dedicated container/volume.
The ignored artifact `.uv-cache/builder-image-rehearsal/drill.py` has SHA-256
`7b0dbdd091d9073dc8efc1894fc54e1ee08d767cac8b48f886db2f07592c7d50`.
Its manifest contains synthetic values only. The committed migration regression
provides the repeatable schema/history check; the artifact records this bounded drill.

Limits: this fixture does not contain every legacy correction or new configured
benefit/refund/settlement chain. Its refusal checks retained checkout evidence, not
all new-history downgrade guards. It is not a managed-cluster restore drill, a
production-size latency measurement, a compatible rollback-image approval or full
configured-family release acceptance. Those remaining evidence items stay open.

This bounded drill does not complete release acceptance. `rehearse_workflow_release.py` is the older UI
rehearsal: its old migration targets and current-model fixture creation must be
reconciled with the actual deployed schema before using it for builder upgrade proof.
Normal CI, remaining image-based recovery/latency evidence and the operator/device/business
acceptances in MVP_PLAN.md remain open. Production and normal local application data
are not targets of these runs.

### Configured-history dump/restore and retained-evidence refusal

The next image was built from committed application source `6f6e5f6` with the normal
Dockerfile: `jsk-builder-validation:6f6e5f6`, immutable local image ID
`sha256:20a6b730b71702a769d005af5de2971d8c589c3d746c5864bba6f3a7ea918768`.
`schemes/tests/builder_restore_rehearsal.py` and the existing synthetic fixture helpers
were mounted read-only at `/app/schemes/tests`; application modules came from the image.
Tests are excluded from production images. This is not a published GHCR digest.

The harness requires `SYNTHETIC_BUILDER_DRILL=1`, loopback PostgreSQL, locmem email,
`CONFIGURED_PLANS_ENABLED=False`, and exact disposable database names:
`jsk_builder_configured_source` for `seed`, `jsk_builder_configured_restore` otherwise.
Use a dedicated PostgreSQL 16 container with `--network none`, no published ports,
and application containers sharing only its loopback network. Supply only synthetic
settings; the helpers simulate unreleased readiness and provider replies, not contract
validation or financial calculations. Do not point the harness at an existing database.

Reproduction sequence: run `python -m schemes.tests.builder_restore_rehearsal seed
/rehearsal/configured_manifest.json` against the fresh source; `pg_dump --format=custom`
and `pg_restore --exit-on-error` into the separate fresh target; run the same module
with `verify`, then `reverse`, against target. The manifest directory is the only
writable host mount. Remove only that identified disposable database container and
its volume after recording results. The manifest contains synthetic row hashes/counts
and separate liabilities, not production data. Harness SHA-256 for this run:
`306fb0fd217b674eec0fc043d73ac8a311c9df9ae25974454815fbea5f1d220c`.

Observed results:
- Six configured agreements, six contributions, two original awards, four benefit
  invoices/full reversals, four reapplication decisions, two completed/returned INR
  proposals and two metal settlements/reversals survived. Four exact refund
  resolutions, eight observations and four order retirements survived, including
  optional order bindings and monthly release decisions.
- Every schemes model's ordered rows/all columns matched its source SHA-256 and
  count. Liabilities remained **INR 500.00** and **GOLD_22K_916 0.050000 g**; the four
  retired never-credited orders retained zero entitlement.
- Principal, reapplication, closure, financial and grade diagnostics passed. The
  award command intentionally reported `review_required=2`: a fully returned invoice
  never automatically reopens benefit spending. Both complete application histories
  and latest reversals validated independently; review states were two `CONSUMED`
  and two `APPROVED_REVIEW`, with zero invalid/stale records. This expected hold is
  explicitly asserted, not described as a clean award diagnostic.
- Whole-graph downgrade toward 0053 refused at 0054's retained refunded-order guard.
  Reapplying the latest graph preserved the full snapshot and liabilities. Direct
  historical-state checks also exercised the 0047/0048/0049/0050/0052/0053 refusals.
- Authenticated private owner GETs after two full returns made **654 queries in
  4.234s (INR)** and **339 in 0.473s (metal)**. SQL mutation checks and unchanged
  financial snapshots passed. These single local samples are not a production-size,
  managed-database RTT or concurrent-load benchmark; performance acceptance remains
  open. Their fixture/environment differs from the earlier four-return profiles.

The dedicated database container, both databases, dump and anonymous volume were
removed after the successful drill. An earlier harness assertion expected the award
diagnostic to be green; it was corrected to verify the intentional returned-award hold.
No financial application behavior was changed. Normal CI on the consolidated
candidate, all-family/operator/device acceptance and compatible deployment recovery
remain required; this does not authorize activation or destructive downgrade.

## Refund workspace browser review (27 October 2026)

The `bf16ca6` screens were exported through real owner HTTP/service calls using
synthetic provider replies and a unique disposable localhost PostgreSQL database.
The database was destroyed before browser review. A loopback static server served
only the exported HTML/assets; it had no financial POST handler. Synthetic form
review/CSRF tokens were replaced by an inert marker. No provider or SMTP call,
ordinary local database migration, production access or real customer action occurred.

Local Chrome covered ten states: no inspection, payment ready, missing confirmation,
partial refund, already-credited payment, resolved payment, order ready, order blocked,
order retired and retained history. The first review found important answers hidden
behind a horizontally scrolling comparison table. Payment checks and each order
attempt now use Bootstrap definition lists; nested order-list gutters were removed.

At 320x844, 390x844 and 1440x1000, sampled document widths matched the available
305/375/1425px widths (scrollbar excluded). All ten states had labelled visible
controls and resolved ARIA descriptions. Final order comparisons had no internal
horizontal overflow at any width; payment answers remain visible without scrolling
sideways. No duplicate application IDs were found; occasional injected
`PING_CONTENT_PUSH_NOTIFICATION` IDs were outside the application markup.

Keyboard checks observed Audit reason -> confirmation checkbox -> Inspect -> Confirm,
with a visible final-button focus ring. The missing-confirmation response focuses
its invalid checkbox with a resolved error description; an inconsistent-order response
focuses the explanatory alert. Partial refunds and already-credited payments disable
resolution, and an incomplete order disables retirement. These are synthetic browser
observations, not a showroom-owner sign-off or full assistive-technology audit.

Seven tests passed in **63.336s** (the six-case owner refund workspace suite plus the
temporary response-export journey); Django checks and migration-drift checks passed.
After the final gutter adjustment the response-export journey passed again
(**1 test in 9.665s**); the disposable database was destroyed. The loopback server
was stopped, viewport reset and review tab closed.
Local artifacts are in `.uv-cache/refund-review/`, including `layout-evidence.json`
and `payment-mobile.png`. They are synthetic, ignored review artifacts, not published
assets. As in the earlier owner review, existing account-menu/CSS working-tree edits
were visible but excluded from this checkpoint. No extra dependency or migration.

The next engineering step is consolidated normal CI on the candidate, then exact-image
upgrade/recovery and latency rehearsal. Physical Android/TWA, assistive-technology,
showroom-owner, actual inbox and INR publication approvals remain pending. No family
or production gate is activated by this review.

## Private owner refund comparison and confirmation (27 October 2026)

The new `test_payment_refund_workspace` exercises real services and templates through
owner HTTP requests, with synthetic adapter responses on disposable localhost
PostgreSQL. Both INR/metal and monthly/optional cases require separate payment and
order confirmations. Coverage includes no-write/no-network GET, private access,
CSRF/method enforcement, missing confirmation, actor/route binding, tampered/stale
reviews, changed/partial refund evidence, credited-principal refusal, masked provider
errors, retained history and idempotent resolution/retirement. No new migration.

Passing verification: **15 tests in 115.979s** (`test_payment_refund_workspace`
and `test_payment_refund_resolutions`), plus **33 tests in 132.499s**
(`test_refunded_order_retirement`, `test_capture_recovery_workspace`,
`test_optional_order_workspace`, `test_audit_exceptions`). Each unique disposable
localhost database was destroyed. Django checks and `makemigrations --check --dry-run`
passed; staged whitespace checks passed. The first UI run found an unclear
already-credited message, corrected before the passing run. An intermediate combined
command included a nonexistent test-module name; the clean 15-test command above
replaces that failed invocation. No real provider or SMTP call was made.

Pending operator acceptance on the exact candidate (isolated synthetic evidence only):

1. From a captured-payment investigation, inspect the manual refund. Compare exact
   IDs, amount, processed refund totals and historical entitlement; the pending order
   and monthly reservation must remain unchanged after payment resolution alone.
2. Inspect all order attempts and confirm retirement separately. Verify retained
   ABANDONED/release evidence, unchanged balances and no new qualifying instalment.
3. Review partial/non-terminal, mismatched, expired and already-credited cases.
   They must retain their holds with a clear explanation and no override.
4. Reopen the resolved case from history; distinguish original webhook status from
   the current exact-event resolution. Other or contradictory captures remain held.
5. Check the comparison, error messages and confirmation with keyboard and a narrow
   Android/TWA viewport. The actual refund is an external authorized operation;
   provider processed evidence is not independent proof of customer bank receipt.

This step does not claim real-provider, stakeholder, physical-device, inbox or
production acceptance. The ordinary local application database was not migrated.

## Refunded-order lifecycle and common hold interpretation (27 October 2026)

The focused lifecycle/provider run passed **11 tests in 104.278s** on a unique
disposable localhost PostgreSQL database, destroyed afterward. Real services and
adapter parsers use synthetic provider replies; no real provider request is made.
The earlier nine resolution regressions also passed in 60.796s with the updated
expectation: exact event hold resolved, pending order still held. The first lifecycle
run had one test-only result-object indexing error, corrected before the passing run.

Coverage includes complete stable order/attempt evidence, malformed or non-terminal
provider states, owner-bound fresh reviews, expiry, revocation, contradictory evidence
during inspection, idempotency and concurrent retirement. Both INR and exact-metal,
optional and monthly paths preserve financial sources while allowing a legitimate
replacement only after explicit retirement. Refunding an abandoned late capture
preserves an already-qualified replacement; exact replay does not reopen its released
reservation, while a new payment does. PostgreSQL refuses proof update/delete and
0054 reversal with retained evidence. Existing resolution migration tests exercise
empty 0054 reversal/forward application as part of their preservation rehearsal.

An additional **18 tests passed in 50.492s**: corruption/wrong-event-link refusal,
`test_audit_exceptions`, `test_optional_order_workspace`, and the three account-deletion
disposition tests for identifier-matched webhooks, blank identifiers and pending orders.
The unique disposable localhost database was destroyed afterward.

The broader run passed **76 tests in 669.563s**: the then-nine-case retirement suite,
`test_payment_refund_resolutions`, `test_instalment_capture_boundaries`,
`test_independent_payment_entry`, `test_independent_inr_settlement` and
`test_independent_metal_settlement`. The expanded retirement suite subsequently
passed **12 tests in 107.760s**, including wrong-link and corrupted-projection refusal
and the final separation of service mutations from selector reads. Disposable local
PostgreSQL databases were destroyed. Django and migration-drift checks passed.

After strengthening retained monthly release-source/sequence validation, the three
affected replacement, abandoned-late-capture and concurrent-retirement cases passed
again in **37.698s** on a unique disposable localhost database, destroyed afterward.

Shared predicates are tested in ordinary queries and nested correlated Exists queries.
Order, payload, payment, mode, event type and invalid proof remain distinct. New INR
and metal settlement evidence records retirement separately from credited principal.
This is local integration evidence, not candidate CI, owner-screen acceptance, provider
bank-credit verification, production performance or activation approval.

## Exact-payment refund resolution and replay guard (27 October 2026)

The focused `test_payment_refund_resolutions` run passed **9 tests in 65.332s**
on a unique disposable localhost PostgreSQL database, destroyed afterward.
Real confirmation/principal services and the new resolution service are exercised
with synthetic agreements, simulated provider responses and readiness only patched
for fixtures. No actual provider operation or ordinary application data is involved.

Coverage includes owner-bound signed review, explicit confirmation, ten-minute age,
newer inspections, changed refund identity, partial/unavailable fresh results,
owner revocation and capture during network inspection. A concurrent callback and
resolution cannot both win. Resolution retries retain one row; an additional refunded
payment leaves a legitimate first receipt unchanged. Subsequent callback, direct
confirmation and signed webhook cannot create principal from the resolved payment.
Signed delivery remains in review, preserving the retained event and payment state.

Database update/delete protection and 0053 reversal refusal preserve resolution
evidence. Contribution status, pending counts and closure holds remain unchanged;
these tests do not claim operational agreement/order clearance. Shared predicates,
attempt/reservation transitions and owner UI must still be integrated together.
Django checks and migration-drift checks passed.

The broader run passed **80 tests in 331.447s**: both new refund modules,
`test_razorpay.RazorpayServiceTests`, `test_razorpay.RazorpayWebhookRecoveryTests`,
`test_inr_api_payments.InrApiPaymentsTests` and `test_instalment_capture_boundaries`.
The unique disposable localhost PostgreSQL database was destroyed afterward.
This is affected regression evidence, not normal CI or a production/provider rehearsal.

## Payment-error refund observation foundation (27 October 2026)

The combined run passed **57 tests in 198.088s** on a unique disposable localhost
PostgreSQL database, destroyed afterward: `test_payment_refund_observations`
(16 cases), `test_razorpay.RazorpayGatewayTests`,
`test_inr_api_payments.InrApiPaymentsTests` and
`test_instalment_capture_boundaries`. Normal hashing/logging were retained. Real
adapter parsers and financial services ran against synthetic records with simulated
provider responses; no provider account or ordinary local/production data was touched.

Provider coverage includes GET-only exact identity, complete bounded pagination,
duplicate IDs, type/currency/amount validation, stable pre/post payment state,
partial/pending/failed refunds, timeout, response minimization and malformed stored
snapshots. Service cases cover persisted owner access/revocation, cross-linked events,
changed facts or capture during network inspection, both monthly/optional INR sources,
metal allocation/grade preservation and a separate duplicate payment on a credited
order. Provider calls are refused inside an existing database transaction.

Observations leave payment status, event history, principal/grams and hold counters
unchanged. ORM and database update/delete attempts are refused. Empty 0052 reversal
and reapplication preserve existing contribution rows; reversal with observations
refuses evidence loss. Repeated inspections append observations, not financial credit.
The first 14-case run had one fixture error (wrong payment identity rejected earlier
than the intended wrong-order validation); the corrected and expanded run above passed.

Django checks passed and `makemigrations --check --dry-run` found no drift. This is
inspection/storage evidence only. Atomic resolution, consistent hold interpretation,
late replay protection, lifecycle transitions and owner confirmation remain to be
implemented/tested together before any hold-clear action. Normal release CI,
exact-image rehearsal and physical owner/device/provider acceptance are still pending.

## Captured-payment owner confirmation (27 October 2026)

`test_capture_recovery_workspace` passed **7 tests in 22.176s** on a unique
disposable localhost PostgreSQL database, destroyed afterward. Real recovery and
principal/allocation services are exercised with synthetic contracts and simulated
provider I/O/readiness. GET is write-free/private, CSRF/access/method checks hold,
and the comparison exposes only retained provider fields and local payment facts.

The web Apply step requires an explicit checkbox and a signed review bound to the
owner, event, latest attempt and local contribution facts. The original inspection
expires after ten minutes even after page reload. Missing/tampered, cross-owner,
cross-event, expired and changed-state reviews cannot call the provider or credit.
A newer mismatch/provider failure invalidates a prior safe review. Raw new provider
errors are suppressed from the page and attempt detail. Apply still fetches current
provider evidence; fresh uncaptured results retain the exception with no principal.

Optional and required INR recovery produces one API-backed principal source without
grams or invented qualifying timing. A repeated old web submission cannot double
credit. Metal recovery retains its original rate lock. Persisted owner revocation
before/during I/O and cross-linked metal events fail closed. Existing service-level
idempotency remains independent of the stricter web confirmation.

The broader affected run passed **55 tests in 135.068s**: the new workspace,
`test_razorpay.RazorpayWebhookRecoveryTests`, `test_inr_api_payments.InrApiPaymentsTests`,
`test_instalment_capture_boundaries` (including the capture race), the owner INR
original-source refund form case and `test_plan_manual`. Django checks reported no
issues; `makemigrations --check --dry-run` found no changes. The unique disposable
localhost PostgreSQL database was destroyed. Normal hashing/logging were retained;
ordinary application/production data and actual provider accounts were untouched.

Physical-device/operator acceptance and
verified payment-error refund clearance remain separate release gaps; the existing
manual INR disposition is not a general provider-exception clear operation.

## Owner optional-order investigation (27 October 2026)

The optional-order exception entry and private recovery screen use the existing
durable request and authenticated identity service. No order is created by recovery,
no expiry/rate is renewed, and no principal or metal is credited. GET performs no
provider call or mutation. An unresolved request remains visible before expiry and
after a local FAILED status; queue and diagnostic totals avoid counting it twice
when it also expires. Original monthly-instalment recovery remains separate.

`test_optional_order_workspace` exercises owner/customer/staff access, CSRF,
no-store/Cookie variation, read-only GET, form help associations, exact retries,
both denominations, provider mismatch/unavailability, suppressed raw error payloads,
cross-request misuse, changed retry data and persisted owner revocation before or
during I/O. Successful identity recovery links to existing expired-checkout/provider
exception handling without granting payment or settlement authority. Tests use
synthetic contracts, simulated readiness and provider I/O; no real funds or messages.

The initial workspace/service run passed **23 tests in 95.678s**. The broader
**65-test run (213.076s)** passed 64 tests, including updated counts, existing
expired-checkout reconciliation, financial diagnostics, queue pagination and the
private owner manual. Its one failure was an outdated rollback expectation:
0050 correctly refuses reversal of the current-schema fixture before 0043 runs.
The corrected test asserts that newer refusal, independently invokes 0043's
retained-order guard, and checks request/binding evidence is unchanged. No production
migration or guard was altered. The targeted transactional rerun passed **3 tests
in 36.486s**, including concurrent creation, durable-transaction refusal and both
rollback guards with retained evidence comparison. Django checks found no issues;
`makemigrations --check --dry-run` found no changes. Each run used a unique disposable
localhost PostgreSQL database which was destroyed afterward. Normal hashing/logging
were retained; ordinary application and production data were untouched. This records
64 passing broader cases plus the corrected targeted rerun, not a new full-CI claim.

Remaining acceptance: actual candidate/mobile/keyboard review of the new screen,
usable late/duplicate capture and original-source refund procedures, consolidated
CI and exact-image rehearsal. This is local interface coverage, not activation.

## Invocation-local owner history validation (27 October 2026)

The owner returned-benefit workspace now builds a private agreement/database-scoped
read object. A decision history is retained only after every row and its predecessor
return basis validate successfully. Recursive reads of that same history within this
workspace reuse those validated rows; circular traversal and foreign agreements fail.
The object is created inside the workspace and is never returned or stored on models,
in a session, in global state or in a cross-request cache. Errors are not memoized.

Award, invoice, original source, principal, closure and current-state checks remain.
Standalone selectors and mutation services keep fresh default validation. In addition,
`current=True` binding/fulfilment/reversal checks explicitly discard any supplied
historical read object. The optimization is presentation evidence, never authority
to approve, fulfil, return or close an agreement. Existing transaction/lock boundaries,
immutable proof serialization, amounts, gates and migrations are unchanged.

The four-generation real-service profile still verifies write-free private GETs,
complete predecessor rows, latest-only review selection and failure after tampering
with original SETTLE consent. New regressions reuse the same Python account after
retained-decision damage and require a fresh workspace to show investigation; a
current binding supplied an old read after a superseding HOLD must still fail and
create no fulfilment. Existing source-drift, approval/hold, signed preview, concurrency
and migration-retention regressions are included in the affected run.

| Owner review depth | INR before | INR after | Metal before | Metal after |
| --- | ---: | ---: | ---: | ---: |
| One full return | 627 | 627 | 267 | 267 |
| Two full returns | 1,732 | 990 | 779 | 474 |
| Three full returns | 3,573 | 1,393 | 1,643 | 703 |
| Four full returns | 6,278 | 1,840 | 2,931 | 958 |

Fourth-return observed local page time was 2.407s INR / 1.385s metal, versus the
previous 7.662s / 2.773s. Timing includes the Django test client and concurrent local
test load; query counts are the more reliable comparison. Regression ceilings now
reject the earlier repeated-traversal counts at depths two through four. No history
cap, serialized-proof change or weaker source check was introduced. These still-high
counts require representative exact-image latency review, not an inferred SLA.

The initial profile plus existing one-return/source-drift cases passed **4 tests
in 248.050s**. The final tightened four-generation profile passed **2 tests in
186.577s**, reproducing every query count above and rejecting original-consent
tampering. Both unique disposable localhost PostgreSQL databases were destroyed.
The broader affected run passed **35 tests in 1213.854s** across
`test_owner_workflow_queries`, `test_owner_benefit_reapplication`,
`test_benefit_reapplications` and `test_benefit_replacement_integration`.
Its unique disposable localhost PostgreSQL database was destroyed. Django system
checks reported no issues and `makemigrations --check --dry-run` found no changes.

## Builder-v1 release acceptance map (27 October 2026)

The current remaining-work list is in MVP_PLAN.md under "Remaining release
evidence". The map below identifies executable coverage; it does not claim that
all suites passed together on the current HEAD or that patched synthetic contracts
are operationally enabled. The earlier dated sections record their actual runs.

| Acceptance boundary | Primary executable coverage | Remaining evidence |
| --- | --- | --- |
| Compatibility, frozen terms and preparation | `test_plan_policies`, `test_independent_policy_fields`, `test_independent_agreement_terms`, `test_independent_configuration_editor`, `test_independent_plan_drafts` | Owner approval of actual candidate offer/disclosure presentation; real gates still reject activation |
| Enrolment and both application journeys | `test_independent_enrolment`, `test_independent_requests`, `accounts.test_independent_applications` | Complete candidate journey with frozen amount/count/duration/grade or INR terms and actual delivered messages |
| Collection, periods and outage handling | `test_collection_matrix`, `test_independent_payment_entry`, `test_independent_instalment_ledger`, `test_independent_instalment_reviews` | Candidate operator runbook for ordinary, delayed, missed, duplicate, ambiguous and corrected payments; no synthetic Live charges |
| Provider source and recovery | `test_inr_payment_integration`, `test_inr_api_payments`; legacy webhook/recovery/reconciliation suites in full CI | Usable exact-identity recovery and original-source refund procedure; unknown provider state must remain held |
| Eligibility and benefits | `test_independent_eligibility`, `test_benefit_qualification`, `test_benefit_awards`, `test_benefit_fulfilments` | Candidate matrix results for no/count/date/both requirements, benefit-only misses and unchanged earned rights |
| Full settlement, unused cancellation and corrections | `test_independent_inr_settlement`, `test_independent_metal_settlement`, `test_closure_acceptance`, `test_inr_corrections`, `test_replacement_settlements`, `test_benefit_reapplications`, `test_benefit_replacement_integration` | Combined operational acceptance; real-source financial integrity and complete legacy regression, not just happy-path fixtures |
| Statements, privacy and notices | `test_settlement_documents`, `test_independent_presentation`, `test_inr_completion_reminders`, `test_event_reminder_revalidation` | Delivered inbox and real Android/TWA review; no principal/benefit/gram conflation or notice before actual completion |
| Owner experience and read cost | Owner workspace suites, `test_owner_workflow_queries`, `test_owner_history_queries`; invocation-local validation reduces repeated-history reads | Measure representative exact-image latency; physical-device/accessibility acceptance remains separate from local Chrome snapshots |

Unqualified module names above are under `schemes.tests`. The release candidate must
pass the repository's normal `.github/workflows/ci.yml`: frozen dependencies,
migrations, migration-drift check, Django checks, the full discovered test suite,
deployment checks, static collection and image security checks. Selected local runs
do not replace those jobs. Keep normal hashing/logging; exercise transaction and
migration tests on a disposable PostgreSQL database, never the application database.

Exact-image rehearsal must then start from the actual deployed schema and compare
legacy contract/financial baselines before and after the accumulated migration
chain. Test refusal of unsafe downgrades with retained new evidence and compatible
forward recovery. Record commit, image digest, PostgreSQL version, migration plan,
results and remaining exceptions. Existing per-migration tests and older release
rehearsals do not approve the current builder image. No normal database, production
flag, provider state or public offer is changed by this acceptance map.

## Four-generation owner history regression (27 October 2026)

`test_owner_history_queries` now retains four actual full settlement/return
generations for INR purchase bonus and exact-metal VA, using real services and
fresh owner/customer authority for each replacement. At each depth the private
owner GET must perform no writes, retain every earlier review, and offer only the
latest full return. After the fourth return, changing original SETTLE authorization
must fail fresh history validation and leave no return available for approval.

An initial two-test run passed functionally (158.060s), but the accumulated Django
query log truncated the fourth INR sample. Its apparent 3,068 queries is invalid
and must not be used as performance evidence. The measurement now calls
`reset_queries()` immediately before capture and fails if a page fills the bounded
log. This changes only test instrumentation, not application caching or validation.

Corrected INR query counts at depths one through four are 627, 1,732, 3,573 and
6,278; corresponding fixture ceilings are 680, 1,900, 3,900 and 7,000. The fourth
page took 7.662 seconds locally (test client, localhost PostgreSQL). This is a
performance blocker, not permission to deploy. Metal query counts are 267, 779,
1,643 and 2,931 against ceilings of 300, 850, 1,800 and 3,300. The fourth metal
page took 2.773 seconds locally. These timings are observations, not Linode SLAs.

The corrected run passed **2 tests in 168.407s**, including all eight measured
pages and original-evidence drift rejection after both fourth-generation returns.
No capture reached the query-log limit. Django checks passed and
`makemigrations --check --dry-run` found no changes. Normal hashing/logging were
retained; both runs used unique disposable localhost PostgreSQL databases, destroyed
afterward. No ordinary database, runtime validation or release gate changed.
The fixture ceilings are regression alarms, not acceptable production query budgets,
latency SLAs or a limit on how much financial history may be retained. The source
of repeated work includes review-decision validation re-entering the prior
return/fulfilment and disposition/closure validators. The next optimization must
preserve every historical proof and fresh mutable-state check; no cross-request
authorization cache, discarded predecessor or financial mutation shortcut is allowed.

## Owner responsive and keyboard review (27 October 2026)

A temporary harness generated actual Django HTTP responses using real synthetic
settlement/return services in unique disposable localhost PostgreSQL databases.
Only release-readiness gates were simulated in the fixture; no normal database,
provider credentials or production flags were changed. Email used the in-memory
backend. The database was destroyed after export; a loopback static server exposed
read-only HTML for browser inspection, with no financial POST handler.

Chrome inspection covered independent policy preparation, INR proposal/partly
fulfilled/completed/returned screens, INR/metal returned-benefit review and decision
preview/error states, and customer/owner INR completion messages. At 320x844 and
390x844 the sampled document widths matched their available content width (305/375px
for app pages with a scrollbar, 320/390px for messages). Visible form controls had
labels and all sampled `aria-describedby` references resolved. Desktop checks used
1440x1000. These are sampled rendering checks, not a full accessibility audit.

Keyboard checks observed error autofocus on missing customer authorization,
Tab progression to the preview button with a visible focus ring, builder name to
accumulation order, and mobile-menu open/close using Enter/Escape with focus restored
to Menu. No final financial submission was made through the browser.

The review found a fresh partly fulfilled INR form still offering the completed
jewellery handover as its selected action. Fresh choices now contain only pending
portions, matching the outstanding list. A bound submitted completed portion is
labelled as retry-only so exact idempotent replays remain possible; all financial
checks still run in the service. Unknown/foreign portions remain invalid. Display
labels replace internal route codes, and confirmation follows the other proposal,
fulfilment and correction-action fields. Final affected-page checks at all three widths found no
horizontal overflow, duplicate IDs or unlabelled visible controls.

The captured customer/owner completion messages distinguish INR 500 paid principal,
INR 360 applied to jewellery and INR 140 refunded, separately from benefit/top-up.
They state that the notice records fulfilment and does not initiate a refund.
Browser rendering of captured HTML/plain text is not delivered-inbox acceptance.

Local inspection artifacts are under `.uv-cache/owner-review-20261027/`, including
`layout-evidence.json`, `inr-refund-mobile.jpg`, `builder-desktop.jpg` and
`completion-email-mobile.jpg`. They contain synthetic fixtures only and are not
published assets. The working-tree preview also included the pre-existing
account-menu styling edits; those unrelated edits are excluded from this checkpoint.

The exact-metal confirmation was additionally inspected at 390px and 1440px:
all six decimals remain explicit, the invoice benefit stays separate from grams,
and keyboard progression reaches customer authorization after the invoice field.

All 12 tests in `test_owner_inr_settlement_workspace` and
`test_owner_workflow_queries` passed (255.903s), including the five-family
settlement/return loop and pending-only choices with exact retries. Django checks
passed and `makemigrations --check --dry-run` found no changes. The final temporary
response-export test passed (29.907s). Both disposable databases were destroyed;
the loopback server was stopped, browser viewport restored and review tab closed.
Stakeholder acceptance, real Android/TWA and assistive-technology checks, delivered
messages, deeper-history performance, normal CI and exact-image rehearsal remain
open. No configured family is activated by this review.

## Repeated-return owner history loading (27 October 2026)

`test_owner_history_queries` creates an original full settlement/return, approves
replacement, completes and fully returns that replacement, then approves review
again. Both INR purchase bonus and exact-metal VA benefit fixtures use the real
financial services. The resulting owner GET must retain the consumed predecessor,
offer only the latest return for review, remain private and issue no writes.
Changing the original SETTLE event authorization after both returns must fail a
fresh history validation on the same closure object and leave no reviewable return.

Measurements compare the same fixtures before/after eager loading immutable
closure sources, INR return fulfilment relationships and metal reversal links:

| Approved owner review | Before queries | After queries | Fixture ceiling |
| --- | ---: | ---: | ---: |
| INR, one return | 711 | 627 | 680 |
| INR, two returns | 2,194 | 1,732 | 1,900 |
| Metal, one return | 285 | 267 | 300 |
| Metal, two returns | 883 | 779 | 850 |

Local two-return observations were 1.939/1.678 seconds for INR and 0.726/0.697
seconds for metal before/after. Single-return timings varied in the opposite
direction, so this establishes fewer queries, not a reliable latency improvement.
All figures include Django's test client on disposable localhost PostgreSQL; they
are not measurements on Linode. The two-return ceilings reject the original
measured query counts. No cross-request cache, trusted caller proof, removed source
validation, lock change or history-depth cap was added.

The baseline passed **2 tests in 41.579s**. The initial eager-loading profile plus
existing one-return/three-decision freshness tests passed **4 tests in 77.375s**.
Both disposable databases were destroyed. The final budget/historical-drift tests
passed **2 tests in 49.753s**, including a successful history validation before
altering original evidence and a failed fresh validation afterward on the same
closure object. That disposable database was also destroyed.

The affected regression passed **50 tests in 863.027s** across the history profile,
complete benefit-replacement integration, INR corrections, closure acceptance and
INR completion-notice cases. It includes repeated original/replacement returns,
source/evidence tampering, injected rollback, concurrent duplicate/competing
settlements and returns, legacy closure behavior, notification suppression and
migration round-trip/retention guards. The final focused run above additionally
asserts successful history validation immediately before the tamper. Django checks
passed and `makemigrations --check --dry-run` found no changes. The regression's
disposable localhost database was destroyed; the ordinary database was not migrated.

This covers two returned dispositions, not arbitrary history depth. Query counts
remain high. Deeper histories, production latency, browser/mobile/keyboard,
delivered-message acceptance, normal CI and exact-image rehearsal remain open.

## Owner workflow query review and combined lifecycle regression (27 October 2026)

`test_owner_workflow_queries` profiles real owner HTTP GETs after real full
settlement/return and benefit-review services on disposable PostgreSQL fixtures.
GET profiling rejects INSERT/UPDATE/DELETE and checks private responses. Query
counts are regression budgets for these fixtures, not production latency SLAs.
Local wall-clock observations include the test client and are not browser/network
or Linode measurements.

The same one-return fixtures measured:

| Owner page | Before queries | After queries | Before / after local seconds |
| --- | ---: | ---: | ---: |
| INR unreviewed benefit | 457 | 456 | 0.901 / 0.393 |
| INR approved benefit | 1,402 | 711 | 1.719 / 0.783 |
| Returned INR settlement | 383 | 238 | 0.418 / 0.233 |
| Metal unreviewed benefit | 206 | 205 | 0.230 / 0.198 |
| Metal approved benefit | 543 | 285 | 0.694 / 0.255 |

Wall-clock variation includes warm-up and concurrent local regression load; query
counts are the reliable comparison. Three INR review decisions measured 1,219
queries / 1.047s after the change. Conservative fixture ceilings are 500/1,100/340/
240/450 for the rows above, and 3,000 for the three-decision case. These prevent
regression, not declare these still-high counts acceptable for all production data.

Repeated complete decision/history validation was identified in the page builders.
A workspace now reuses only its own freshly validated history and
current review basis; the INR read returns paired history and balance from one
validation. Public status/balance calls still start fresh, and mutations retain
their existing locks and independent checks. No cross-request cache or
caller-supplied trusted proof was introduced.

The combined affected run covers owner benefit/INR workspaces, retained review
decisions, the contribution family matrix, INR callback/recovery/source-refund
paths, and unused/early/full-return closure journeys. Additional profiling checks
three review decisions and fresh detection of source drift using the same Python
agreement objects. No production performance or full normal-CI acceptance is
claimed. Longer disposition chains, remaining read amplification, browser/mobile/
keyboard, delivered-message and exact-image rollout acceptance remain open.

The baseline profile passed **1 test in 28.698s**. The final budget/freshness profile
passed **2 tests in 37.555s**, with write-free GETs and no cross-request stale result.
Django checks passed; `makemigrations --check --dry-run` found no changes. Both
profiles used disposable localhost PostgreSQL databases, destroyed after the runs.
The combined affected lifecycle run passed **62 tests in 725.223s** across the
profile, owner benefit/INR workspaces, retained reapplication decisions, collection
matrix, INR API payment/recovery and closure acceptance suites. It reproduced the
same query counts. Its disposable database was also destroyed. This is broader
affected regression, not the complete repository CI/concurrency/migration suite.

## INR final-completion notices (27 October 2026)

Migration `0051_inr_completion_reminders` adds a protected optional completion
reference, a distinct reminder kind and target-shape constraints. Existing keys and
records are unchanged. Reverse migration refuses retained INR notification evidence.

`test_inr_completion_reminders` exercises real proposal, handover, source-specific
refund, completion and full-return services. Proposals, one fulfilled leg and even
all fulfilled legs without the final closure event produce no notice. The five
approved families use the completion event date, not a guessed maturity date;
early all-refund closure remains distinct from a jewellery purchase/benefit award.
Source/benefit/closure validation, account scope, recipient privacy, switches and
real operational gates are rechecked before dispatch. Failed-email retry after a
full return retains the old attempt and sends nothing. The command and delivery
service retain idempotency and do not change financial rows.

Migration tests cover empty INR-link rollback/reapply, existing legacy reminder
identity and delivery preservation, target-shape database constraints, immutability
and refusal to roll back retained INR-linked reminders. Message assertions cover
plain text, HTML, exact principal splits, tracking headers and authenticated links.
Production SMTP/inbox, browser/mobile rendering and exact-image rehearsal remain
separate acceptance work; this checkpoint does not activate configured families.

Validation: the combined INR/event/legacy/independent-presentation run passed
**32 tests in 132.047s**. The final INR suite, including legacy migration preservation,
passed **7 tests in 83.001s**. Unique disposable localhost PostgreSQL databases were
destroyed after both runs. Django checks passed and `makemigrations --check --dry-run`
reported no changes. Migration 0051 was exercised only on these disposable databases.

## Cross-family notification acceptance review (27 October 2026)

The acceptance review maps the existing service suites rather than treating one
successful plan as proof of every family. Release/readiness gates remain closed.

| Boundary | Existing executable coverage | Outstanding acceptance |
| --- | --- | --- |
| Request and conversion | `test_independent_requests`: five families, both denominations, frozen email terms, browser conversion, no financial side effects | Browser/mobile and delivered-message review |
| Collection and provider exceptions | `test_collection_matrix`, `test_independent_payment_entry`, `test_inr_api_payments`: real-source collection, capture timing, uncertain orders, callback/webhook replay, manual recovery and original-source refund proof | Consolidated normal CI and exact-image rehearsal |
| Eligibility notices | `test_independent_presentation`: duration/count distinction, no forecast for count-only/anytime, separate benefit qualification, current-source and lifecycle revalidation | Mobile/email rendering and query budgets |
| Full disposition and correction | `test_independent_metal_settlement`, `test_independent_inr_settlement`, replacement/reapplication suites: full closure, return, retained rights and atomic corrections | Combined owner/customer operational acceptance |
| Event notice dispatch | `test_event_reminder_revalidation` and `test_inr_completion_reminders`: current sources, full return, audience settings, event/account/date shape, completion and retained delivery history | Consolidated CI, delivered-message and browser acceptance |

Queued allocation-exception and completed-redemption notices now re-read the event
under the existing account lock before creating a reminder or attempting SMTP.
Resolved exceptions, reversed redemptions, disabled audiences, changed detection
dates, cross-account events and unsupported event kinds are skipped. Messages use
the refreshed event. This does not change any entitlement, add financial mutations
or promise atomic/exactly-once SMTP delivery.

**Identified boundary, now implemented above:** the completed-redemption selector
reads `Redemption`; INR uses a separate completion-linked selector. An INR proposal
or a single fulfilment leg must never be described as completed full settlement.
Both paths recheck current evidence and preserve delivery history.
No new count-only/anytime maturity date, benefit-award email or automatic closure
is implied by this review.

Validation: the initial event/legacy/independent presentation run passed **25 tests
in 49.769s**. The final seven event cases (including failed-SMTP retry after source
resolution) and fourteen monthly reminder regressions passed **21 tests in
118.471s**. Both runs used unique disposable localhost PostgreSQL databases, which
were destroyed. Django checks passed and `makemigrations --check --dry-run`
reported no changes. Normal CI, production dispatch and browser acceptance were
not performed by this checkpoint.

## Owner returned-benefit review workspace (27 October 2026)

Seven new HTTP cases exercise the actual review services for INR purchase bonus,
INR VA and exact-metal VA returns. They cover no-write preview, approval/hold/fresh
approval, historical idempotent replay without overriding a hold, unchanged principal
and original award, and later replacement consumption through the existing services.
A hold after an unconsumed INR proposal blocks handover; evidenced void and fresh
review restore the valid path. Used approvals disappear from selectable returns.

Owner/account scope, CSRF, private GETs, fresh authorization, token tampering/expiry,
missing confirmation, stale closure history and both values of the real release flag
are covered. Source drift remains blocked and now displays Investigation required,
not an unreviewed/approved status. No financial services or readiness gates were
replaced in production code; tests simulate operational readiness only for synthetic
contracts in unique disposable localhost PostgreSQL databases.

The initial seven-case run found the source-drift label issue and a duplicate owner
username in a test fixture. After correction, both affected cases plus the five
existing metal-settlement workspace tests passed **7 tests in 55.365s**; the other
five new HTTP cases had passed the initial run. The user-facing owner manual now
explains decision statuses, fresh approval, retained history and invoice consumption.

The existing reapplication/replacement-integration and manual regression passed
**34 tests in 720.373s**, including competing/retried decisions, one-time invoice
consumption, rollback on failure and actual migration retention/round trips. The
migration tests now recognize 0050's earlier draft-policy guard and explicitly
exercise 0048/0049 guards; the original-proof round trip starts at 0049 before the
protected fixture is created. No production migration or guard was weakened.

Django system checks, migration-drift and whitespace checks pass. No new migration,
normal database mutation, real email, provider action or production change is part
of this checkpoint. Functional HTTP checks do not imply browser/mobile/keyboard,
performance or complete-builder release acceptance.

## Owner INR settlement workspace (27 October 2026)

`test_owner_inr_settlement_workspace` covers the real signed preview, proposal,
actual fulfilment, completion and void/full-return services through the owner route.
The final workspace run passed **9 tests in 178.457s**, including read-only handling
of older foundation proofs even on schema-2 accounts. Posted cash-route/amount
overrides cannot replace a retained provider refund leg. The ten existing manual
checks also passed in the earlier combined **17-test run (187.127s)**.
The HTTP matrix exercises five independent families with both purchase bonus and
VA benefits. Proposal/preview reduce no principal; incomplete refunds block closure;
full returns restore discharged principal and reverse the consumed benefit together.

Coverage includes actual-receipt/top-up evidence, pure-refund/equal-invoice/external-
top-up splits without an earned benefit, void and fresh replacement, idempotent
proposal/fulfilment replay, missing/changed return evidence, owner-only access, CSRF,
private GETs, cross-closure IDs, invalid amounts, tampered/expired previews and real
readiness rejection with either release-flag value. These are synthetic agreements
with only operational readiness simulated; financial services remain real. No
provider API or real email is invoked. Existing five metal-workspace tests passed in
the initial combined run. Its two INR failures were duplicate `confirmed` keyword
overrides in test helpers; corrected helpers passed the subsequent run above.

The independent INR/correction/document regression ran **47 tests in 407.482s**:
45 passed; two migration tests expected the older 0040 guard even though 0050 now
stops rollback first. Updated tests assert that earlier refusal, explicitly call
0040's protection, and still verify retained proposals/corrections and 0039's guard.
The affected three-test transaction class then passed **3 tests in 51.482s**.
No migration or financial guard was changed to make the assertions pass.

Django system checks, migration-drift checks and whitespace checks pass. No migration
was added or applied to a normal database. Every financial test uses a unique
disposable localhost PostgreSQL database and destroys it afterward. These results
are functional HTTP acceptance, not browser/mobile/keyboard or complete builder
release approval. Benefit reapplication approval UI, broader operational acceptance
and coherent release rehearsal remain pending; activation and production are unchanged.

## Owner metal settlement/benefit workspace (27 October 2026)

`test_owner_settlement_workspace` passed **5 tests in 37.652s**. Its HTTP matrix
uses real cash, closure, signed preview, full-settlement and full-return services
for the five independent families, simulating only operational readiness in the
disposable database. It proves preview creates no award/redemption, the signed
server-derived quantity/discount defeats forged POST amounts, replay is idempotent,
and missing return evidence cannot reverse principal alone. Full return restores
the entitlement while retaining benefit reversal and payment containment.

Invalid invoice precision/NaN, missing receipt, tampered/expired/unconfirmed tokens,
early versus qualified benefits, CSRF, owner-only access, unknown operations and
private responses are covered. Actual readiness rejects previews/apply with either
release-flag value. INR GET shows the separate boundary; POST cannot call metal
services. Initial failures were test fixtures: an unsupported duration-only monthly
policy and a clock jump past login expiry. The corrected fixture uses an optional
duration policy and signs the owner in at the simulated review time.

The configured/independent metal settlement and settlement-document regression
passed **50 tests in 298.753s**, including financial history and concurrency cases.
The revised owner's manual passed **10 tests in 0.085s**. Django system and
migration-drift checks pass; no migration was created. Financial tests use unique
disposable localhost PostgreSQL databases, destroyed afterward. No normal local or
production database, provider, release gate or real email is changed.

This is functional HTTP acceptance, not browser/mobile/keyboard acceptance or
complete builder release approval. INR fulfilment and benefit reapplication owner
interfaces remain pending, along with the remaining lifecycle/notification review.

## Independent draft-offer preparation (0050; 26 October 2026)

`test_independent_plan_drafts` checks the five accepted families in both denominations
and period bases, exact duration/null projections, independent payment ceilings,
grade rules and immutable actor/reason/revision evidence. Preview/GETs and invalid
inputs create no financial records. Audit failure rolls back the entire draft;
stale identity edits, forged policy/activation fields, customer access and missing
CSRF fail. Database tests retain the unconfigured twelve-month rule, reject mixed
null duration shapes and block unaudited activation. The diagnostic detects an
unaudited independent-plan change without repairing it.

The initial **8 tests passed in 20.461s**, including migration forward/reverse
preservation of legacy rows/revisions and refusal to reverse over independent drafts.
The existing configuration/governance/publication, configured-agreement, independent
policy/editor/enrolment and owner-manual regression passed **104 tests in 146.334s**.
The final draft functional run passed **7 tests in 14.948s**, adding fixed-amount
purchase-benefit preservation, grade-edit history and owner publication-screen checks.
After retaining the earlier form's twelve-month minimum and frequency choices,
the governance/editor/manual regression passed **26 tests in 29.819s**.
Django checks and migration-drift checks pass. Tests use unique disposable localhost
PostgreSQL databases, destroyed afterward; normal local/production databases and
external providers are untouched. Migration 0050 has not been applied to the normal
database. Existing historical rows and revision JSON are not rewritten.

Public offer readiness, enrolment and financial gates remain closed for schema 2,
including when CONFIGURED_PLANS_ENABLED is true. This is preparation acceptance,
not complete lifecycle/provider, browser/mobile/keyboard, full CI or release acceptance.

## Independent owner preparation editor (26 October 2026)

The separate schema-2 editor tests cover both accumulation types, compatible amount
policies, both period bases, independent duration/count and conditional benefits.
Preview creates no records. Explicit save uses the existing owner service; subsequent
versions preserve earlier evidence and reject an already-replaced predecessor.
Invalid combinations, forged schema/provenance/settlement controls, changed preview
input and missing save actions cannot write. Owner permissions, CSRF, allowed methods,
private responses and the earlier editor are covered. Offer creation remains blocked
even with the configured-plan flag enabled; no financial records are created.

The focused editor and independent-policy run passed **16 tests in 15.812s**.
The final editor, earlier configuration, independent-policy, calendar/anniversary
schedule and owner-manual regression passed **69 tests in 191.104s**, including
historical migration round trips and competing-version/schedule transactions.
An earlier regression expectation still assumed schema-2 new-version forms were
blocked and used superseded presentation wording; it now requires the preparation
form while retaining the offer-creation block. Empty POSTs remain bound forms and
display validation errors. Django system checks and migration-drift checks pass;
there is no new migration. Database tests use unique disposable localhost PostgreSQL
databases, destroyed afterward. Normal databases and external providers are untouched.

Full normal CI, browser/mobile/keyboard acceptance and coherent release rehearsal
remain pending. This editor prepares immutable policy versions; it does not enable
schema-2 offers, enrolment or financial execution.

## Independent family presentation and gated reminders (26 October 2026)

`test_independent_presentation` renders all five accepted policy families in both
denominations against frozen synthetic contracts. It checks that duration and
required count remain separate, current offer edits cannot replace accepted terms,
invalid contracts show reconciliation, policy text is escaped, and reads issue no
INSERT/UPDATE/DELETE. Customer agreement/dashboard and owner cards avoid invented
maturity dates, metal rates and zero-gram INR balances. Existing payment gates stay
closed, including the owner cash-entry link for independent agreements.

Reminder fixtures use real verified principal/attribution, simulating only future
operational readiness. Selection and locked dispatch retain actual count, later
duration/period boundaries, separate benefit qualification and current server time.
Closed/gated/stale candidates and a new pending payment after selection are skipped;
successful sends retain idempotency. Count-only/anytime and incomplete count have no
maturity forecast. No real email provider is contacted.

The first run passed **27 tests in 89.472s**, including the existing independent
eligibility class. The affected presentation, legacy/monthly reminders, document and
settlement/privacy regression passed **54 tests in 322.740s**. Application-request,
customer-page and owner-manual regressions passed **27 tests in 107.688s**. The added
pending-payment dispatch race passed **1 test in 2.936s**. The revised manual's
permissions, private responses, links and assets passed **10 tests in 0.078s**.
The final customer/dashboard/owner-page path passed **1 test in 2.401s** after
adding the owner link guard.
Django system checks and migration-drift checks pass; there is no new migration.
Database tests use unique disposable localhost PostgreSQL databases, destroyed
afterward. Normal local/production databases, provider calls and activation are untouched.

These are affected functional checks, not full normal CI, production latency testing,
mobile/keyboard owner acceptance or the cross-family release rehearsal. Count-only
and anytime currently expose progress in the account rather than scheduled date
notices; complete notification coverage and operational-screen review remain in the
coherent builder acceptance checklist.

## Settlement documents and privacy disposition (26 October 2026; no migration)

`schemes.tests.test_settlement_documents` uses real gated principal, settlement,
return and replacement services on disposable future agreements. It checks that
proposals discharge nothing, actual jewellery/refund handovers discharge principal,
full returns restore it and replacement history retains gross movements and net
liability. INR purchase benefits and exact-grade VA rights remain separate from
principal and grams. Read selectors run under an SQL execution wrapper rejecting
INSERT/UPDATE/DELETE; customer documents omit private authority/reason evidence.

Customer/owner access, stranger rejection, non-cacheable invalid-document responses,
cash correction, unknown-principal handling, invalid benefit proof, identity retention
for open rights and completed-profile minimization are covered. Financial source and
invoice/return records remain unchanged and readable after permitted minimization.

The final module passed **8 tests in 97.261s**. An initial cash-correction fixture
used the real field-default clock against a frozen service clock; aligning the test
timestamp fixed the fixture without weakening production time checks. The affected
legacy document/closure, INR principal and account deletion/completion regression
passed **82 tests in 289.740s**. Django system checks and migration-drift checks pass.
Tests used unique disposable localhost PostgreSQL databases, destroyed afterward;
the normal local/production databases and operational gates were not changed.

Full normal CI, long-history query/latency profiling and mobile/keyboard acceptance
remain part of the coherent release review. These functional tests do not establish
production performance or visual/accessibility acceptance.

## Atomic approved-benefit replacement (0049; 26 October 2026)

`test_benefit_replacement_integration` exercises the real gated review, replacement,
handover and return services for INR bonus/VA and exact-grade metal VA. It retains
the original award and tests multiple complete return/reapplication generations,
the new invoice's actual VA charge base/cap, explicit approval consumption, stale
previews, holds after proposals, void/full-return recovery and new review afterward.
A refund before jewellery handover does not consume the approval. Original contribution,
principal receipt, metal allocation and award records remain unchanged.

Injected post-invoice failure must roll back principal handover and approval use;
concurrent INR retries and competing metal replacements must consume at most once.
PostgreSQL constraints protect the root and predecessor/approval shape. Diagnostic
checks detect damaged decision evidence. Actual migration round trips preserve
original version-1 invoice proofs; reverse migration refuses even an unconsumed
replacement proposal bound to an approval, as well as consumed replacement invoices.

Historical validation reloads mutable closure/account state when a caller retains
an earlier return object across later settlements. It still validates original
invoice/return proofs and sources; no financial check is bypassed to accommodate
new closure states. Only disposable localhost PostgreSQL databases are migrated.
The normal local database, production and release gates remain untouched.

The initial five-module regression ran **69 tests in 708.429s**: 66 passed and
three original invoice-status checks exposed cached pre-settlement account state.
After correcting the mutable-state reload, the complete benefit fulfilment and
reapplication modules passed **26 tests in 350.939s**. The additional refund-before-
handover/hold/return scenario passed **1 test in 61.090s**. The final integration
module, including that scenario and deduplicated historical validation, passed
**10 tests in 549.279s**, including both concurrency cases and actual migration
forward/reverse/retention checks. Django system checks, migration-drift checks and
staged whitespace checks pass. Full normal CI remains part of release acceptance,
rather than being implied by these affected checks.

## Returned-benefit review decisions (0048; 26 October 2026)

`test_benefit_reapplications` creates actual INR bonus/VA and exact-grade VA
settlements, full principal/benefit returns and owner review decisions on disposable
future agreements. Only unreleased readiness/provider boundaries are simulated.
Approval, hold and renewed approval retain every decision and leave principal,
contributions, allocations, awards, original invoices and reversals unchanged.

Coverage includes fresh customer authority, actor reloading, cross-account refusal,
signed-preview tampering/expiry, idempotency conflicts, superseded approval retries,
new closure notes, changed source amounts and incomplete principal returns. Missing
or changed evidence blocks recording rather than removing a financial safeguard.
The model is append-only; sequence/root/predecessor uniqueness and decision-shape
constraints are exercised alongside injected rollback and concurrent retry/race tests.
Migration tests verify empty forward/reverse application and refusal to discard
recorded decisions. The existing one-invoice-per-award constraint is preserved.

The initial 13-test run exposed a recording-time inconsistency under the fixture
clock (fixed by assigning the service timestamp explicitly) and a corruption fixture
which attempted a cash status prohibited by PostgreSQL. The fixture now alters a
source amount to test reconciliation; no financial constraint was weakened.
The corrected focused run passed **13 tests in 208.158s**, including both concurrency
cases and actual migration forward/reverse/retention checks.
An additional targeted run passed **2 tests in 32.478s**: the new multi-void predecessor
case and the extended refusal of reused original-handover authorization references.
The combined reapplication, original benefit-invoice and replacement-settlement
regression run passed **39 tests in 395.474s**. It started before the added multi-void
case; the separate targeted run covers that final test. This is affected regression
coverage rather than the full normal CI suite.
Django system checks, migration-drift checks and whitespace checks pass.

`check_benefit_reapplications` distinguishes unreviewed, approved-review, held, stale
and invalid histories and explicitly reports `spending_enabled=false`. Approval does
not bypass the consumed-benefit replacement barrier. Atomic review consumption with
a replacement invoice and full normal CI remain pending. No normal local/production
database migration, activation or financial mutation is performed during verification.

## Independent replacement dispositions (26 October 2026; no migration)

`test_replacement_settlements` exercises actual closure, proposal, handover, refund,
return and replacement services on disposable future contracts. Readiness/provider
I/O alone are simulated; original-source validation, eligibility snapshots, customer
authority and financial mutations remain real. The final focused run, including the
selector-module rename, passed **14 tests in 127.541s**. Django system checks,
migration-drift checks and whitespace checks also pass.

The broader six-module regression run passed **101 tests in 675.304s** across
replacement, independent INR/metal settlement, original INR settlement/correction
and benefit fulfilment tests. That run started before the final malformed-root
guard/test and selector rename; the final focused 14-test run verifies those changes.
This is affected regression coverage, not the full normal CI suite.

Coverage includes multiple INR void generations retaining one unconsumed bonus/VA
award, refund-only returns before jewellery handover, principal-only returns before
and after completion, and repeated exact-grade metal full returns/replacements.
Fresh authorization/invoice references, signed-token expiry, ownership and real gates
are enforced. Original normal/early qualification is retained across later dates;
late/new sources, malformed root evidence or changed predecessor links are held.
Provider refund capacity remains cumulative even after refunded money is received
back; a full jewellery-only replacement cannot create another principal receipt.
Injected replacement-insert failure rolls back without damaging the retired original
or award. Concurrent retries and distinct competing requests yield one successor.
Consumed/reversed benefits remain held in both denominations; no reapplication is
implemented or implied by these tests. Diagnostics check the retained chains.

The initial run accidentally discovered an imported collection test class, running
20 tests (19 passed). One replacement fixture tried a second payment on a plan that
forbids contributions after anytime eligibility. The fixture now explicitly selects
the allowed variant; no production restriction was relaxed. Importing the collection
module instead of its TestCase class keeps focused discovery scoped correctly.

All verification uses unique disposable localhost PostgreSQL databases. No normal
local/production migration or financial mutation is performed. Operational/publication
gates stay closed; full normal CI and coherent release acceptance remain pending.

## Independent INR disposition and benefit integration (26 October 2026; no migration)

`test_independent_inr_settlement` exercises real request/review, source attribution,
eligibility, retained award, net-invoice proposal, actual jewellery/refund fulfilment,
completion and linked full-return services on synthetic future agreements. Only
future readiness and provider I/O are simulated; no production gate is opened.

The five approved families are covered with both INR purchase bonus and VA discount.
Coverage also includes count/anytime without benefits, early full-principal refunds,
calendar/anniversary benefit misses without principal forfeiture, existing award reuse,
mixed cash/live source-first refunds, refund-first ordering, external invoice top-ups,
insufficient invoice/net mismatch refusal, stale sources, owner/token/expiry checks and
real gate refusal on proposal/fulfilment/completion/correction. Missing benefit invoice
evidence prevents closure and fails INR/closure diagnostics. Injected failures after
actual award/proposal, handover/invoice and return/reversal writes prove atomic rollback.
Concurrent proposal, handover, completion and full-return retries each retain one lifecycle.
Voids retain unconsumed rights; no automatic replacement or benefit re-spending is allowed.

The final focused run passed **15 tests in 227.632s**. Earlier runs exposed a synthetic
online-source fixture that omitted durable optional-order evidence, then a fixture clock
which read a capture as being in the future. The fixture now uses actual durable order
and capture services with consistent timestamps; financial validation was not weakened.

The seven-module regression run executed **115 tests in 795.232s**: 110 passed and five
errored. It loaded the earlier capture fixture before its correction (one error). Four
later benefit concurrency tests encountered missing tables because the existing INR
correction reverse-migration test stopped at the intentional 0040 refusal without
restoring later migrations. That test now restores captured leaf migrations immediately
and registers cleanup. No application migration or financial rule was changed for this
test-isolation repair. The subsequent combined run passed **20 tests in 275.350s**:
all 15 new integration tests, the repaired migration test, and the four affected
benefit concurrency tests, with the migration test preceding those benefit tests.
The complete 115-test group was not rerun after these test-only repairs; full CI remains
pending. The other 110 tests in that group passed, including independent metal and
the remaining original INR settlement/correction/benefit regressions.

Django system checks, migration-drift checks and whitespace checks pass. Only unique
disposable localhost PostgreSQL databases are used; the normal local and production
databases are untouched. Full normal CI and coherent builder release acceptance remain
pending; this checkpoint does not activate owner/public INR offers.

## Independent metal settlement integration (26 October 2026; no migration)

`test_independent_metal_settlement` exercises real closure request/review, independent
eligibility, retained award, exact-grade redemption, invoice fulfilment and linked
full-return services on synthetic future contracts. Operational readiness alone is
simulated; source validation, customer/owner authority, calculations and transactional
mutations remain real. Public progress remains closure-pending throughout preparation.

Coverage includes all five eligibility families with VA, count/anytime without benefits,
early full-principal closure, calendar/anniversary benefit misses without principal
forfeiture, reuse of an existing immutable award, invoice/authority/token validation,
stale outage and pending-provider evidence, and refusal of the separate INR path.
Customer-requested 22K closure and authorized owner-assisted 24K/silver closure retain
the exact grade and six-decimal entitlement through settlement and complete return.
Injected failures after actual invoice/reversal insertion prove rollback of principal,
benefit, audit and closure together. Concurrent settlement and full-return retries must
produce one lifecycle/restoration. Missing linked benefit evidence fails diagnostics.
Real gates remain closed with CONFIGURED_PLANS_ENABLED either off or on; returned
histories cannot authorize an automatic replacement settlement or benefit re-spend.

The final focused run passed **14 tests in 93.048s**. Its first expanded run exposed
a test expectation error (the unused metal column is NULL, not zero); correcting the
assertion required no application change. Django checks and
`makemigrations --check --dry-run` pass; no schema changes are needed.

The broader nine-module run executed **173 tests in 777.350s**: 172 passed and one
old closure migration test errored because it used current runtime models against
the 0030/0031 schema. That test now uses MigrationExecutor historical app registries
on both sides of the migration while still comparing every historical financial
field and requiring zero invented closure requests/events. No migration or runtime
financial rule was changed for that repair. The repaired historical migration test
and all 14 integration tests then passed together: **15 tests in 108.428s**. The full
173-test group was not repeated after that test-only repair; full CI remains pending.

Only disposable localhost PostgreSQL databases are used. Independent INR orchestration,
replacement handling, owner UI and complete lifecycle/release acceptance remain pending.

## Invoice benefit fulfilment and full-return evidence (26 October 2026; 0047)

`test_benefit_fulfilments` exercises INR purchase bonus, INR VA discount and exact-grade
metal VA discount against real retained principal-disposition validators. Future
principal handovers/returns are explicitly synthetic fixtures; only the operational
readiness gate is simulated for the new services. These are primitive-level tests,
not claims that current settlement entry points accept benefit-bearing agreements.

Coverage includes invoice/net-principal consistency, eligible-charge proof, original
payment/allocation identity, insufficient invoice refusal, zero rounded VA, signed
preview expiry/authority, source drift, duplicate/conflicting requests, concurrent
fulfilment/reversal retries, insert-failure rollback, database shape/uniqueness,
immutability and migration reverse retention. Full returns require actual linked
principal correction evidence; neither original awards nor principal/metal sources
are rewritten. Returned benefits stay review-only rather than automatically spendable.
Diagnostics are read-only; tampered/missing lifecycle evidence is flagged. Real gates
stay closed with CONFIGURED_PLANS_ENABLED off or on.

The combined invoice/award/qualification, independent eligibility, INR settlement/
correction and configured metal-settlement regression run passed **128 tests in
563.040s**. The final focused run passed **12 tests in 75.620s**, including the final
same-agreement handover lookup hardening. Django system checks and
`makemigrations --check --dry-run` passed.

All runs use unique disposable localhost PostgreSQL databases. No migration is applied
to the normal local or production database. Atomic principal/benefit settlement and
replacement-disposition integration, owner UI and complete lifecycle acceptance remain
pending; these checks do not approve builder activation.
## Isolated checkout/builder integration (26 October 2026)

The local integration joins production release `d0e5dd1` with builder checkpoint
`372580e` through the empty `0047_merge_checkout_prevention` migration. It preserves
configured reservation workflows and closed activation gates, routes legacy forms
through durable checkout identity, and uses one strict provider identity adapter for
legacy, optional and monthly request receipts. The legacy service explicitly rejects
configured reservations. Historical migration tests restore every current schema
leaf; invalid-payment fixture alternatives use separate rolled-back transactions.

Five correction/migration cases passed in **74.774 seconds with normal hashing**.
The full **1,226-case run completed in 2221.301s**, initially reporting four failed
assertions and six errors. Corrections preserve configured monthly status actions and
accepted-closure errors, isolate invalid pending fixtures, use historical models for
historical tables, construct model state from actual applied migrations, and restore
all current schema leaves after a reverse guard refuses a downgrade.

The combined **231-case payment run completed in 351.953s**: 230 passed, with one
historical closure-model error subsequently corrected and passing alone in **43.288s**
with normal hashing. The final **six schema/concurrency cases passed in 190.256s**
with normal hashing, including reverse-refusal cleanup immediately before concurrent
INR crediting, configuration/governance history, closure and unused cancellation.
The invalid-mode/late-capture fixture passed in **1.992s**, and both configured-boundary
checks passed in **5.189s**, also with normal hashing. No entire full-suite repeat is
claimed after these corrections.

Two account-menu style subtest failures belong to the unchanged builder snapshot
(`AccountMenuPresentationTests`); an isolated repeat confirms them. Their matching
template edit remains uncommitted in the active worktree and is not imported into
this checkout change. The whole builder release is therefore not claimed green.

Test databases have unique disposable names on localhost. Broad runs use a
test-process-only fast password hasher, following the existing regression convention;
application password settings and the normal local database are unchanged. JavaScript
syntax and Django/migration consistency checks pass. This verifies local checkout
compatibility, not activation of the unfinished builder release.

## Checkout prevention and identity recovery (26 October 2026)

`schemes.tests.test_checkout_idempotency` covers retained submission replay and
concurrent-tab aliases; signed account/mode/history context; stale unsubmitted forms;
monthly versus sequential flexible payments; one unresolved source across modes and
months; immutable original terms; durable request commit before provider I/O; timeout,
malformed response and interrupted binding holds; legacy missing identity; provider
receipt/token adapters; owner/CSRF/preview/fresh-apply recovery; reconciliation-only
recovered checkout and idempotent capture. Migration tests exercise overlapping-history
preflight refusal, preservation through upgrade and retained-evidence reverse refusal.
All fixtures are synthetic; provider responses are mocked. No real order is created.

Protocol references: [Create an order](https://razorpay.com/docs/api/orders/create/)
and [Fetch an order](https://razorpay.com/docs/api/orders/fetch-with-id/).
The receipt and request token correlate a single durable application request; they
are not treated as a provider idempotency API. Final combined release verification
and production/monitoring acceptance are recorded in STATUS.md as completed.

## Retained benefit awards (26 October 2026; migration 0046)

`test_benefit_awards` exercises the five-family, three benefit/denomination matrix
using real cash/principal/allocation services on synthetic future contracts. The
operational gate alone is simulated; qualification, source validation, owner authority,
calculation and database constraints remain real. Signed previews bind actor/account,
expire and reject changed sources; retries do not duplicate or replace awards.
Database constraints retain the separate monetary-bonus versus unvalued-VA-right shape.

Tests cover immutable records, current-offer edits, source correction, incomplete/
held/early-closure refusal, closed-history review, rollback on insertion failure and
reverse-migration refusal over retained awards. Reads/diagnostics do not write or
alter principal. Concurrent retries and simultaneous new cash/award recording use
the agreement lock. Real gates remain closed with CONFIGURED_PLANS_ENABLED off/on,
including direct model creation. No invoice fulfilment or benefit correction is
claimed by these foundation tests; those are the next integration dependency.

The combined award/qualification, independent eligibility, INR settlement/correction
and configured metal-settlement regression run passed **120 tests in 570.392s**.
The final focused award run passed **12 tests in 76.902s**, including pending-provider
exposure after preview and both concurrency cases. Django system checks and migration
consistency passed. Migration 0046 was exercised in unique disposable localhost
PostgreSQL databases only; no normal local or production database was migrated.

## Purchase-benefit qualification and arithmetic (26 October 2026; no migration)

`test_benefit_qualification` covers the five approved families across INR purchase
bonus, INR VA discount and exact-metal VA discount (15 matrix cases). Actual verified
cash/capture fixtures exercise required counts versus duration, preserve-on-completion
versus disqualify-unearned, calendar/anniversary misses, outage review, genuine paid
compensation, source corrections, missing timing, pending payments and source drift.
Completion of the overall count with an unpaid compensating benefit window is held
for review, never a request for extra payment or an automatic benefit grant.

Pure calculations test caps, half-paise rounding, zero/max bases, low ambient Decimal
precision, invalid types/non-finite/negative/excess-precision inputs and eligible
charges exceeding an invoice. No real percentages/caps are set by test examples.
Read tests retain the accepted configuration despite a changed current offer, issue
no SQL writes, preserve source history, avoid treating accepted/closed agreements as
fresh awards and retain operational gates with the flag off/on. These are unawarded
progress/calculation tests, not evidence that award/fulfilment/reversal is complete.

The combined benefit, independent eligibility/policy, owner-review/outage and legacy
cash-bonus regression run passed **70 tests in 288.422s**. The final focused run passed
**15 tests in 56.990s**, including exhausted replacement-window review. Both used unique
disposable localhost PostgreSQL databases. Django system checks and migration-consistency
checks passed; no normal-database migration or production change was performed.

## Independent eligibility progress (26 October 2026; no migration)

`test_independent_eligibility` exercises all five families in INR/exact-metal variants
using actual cash/capture services on disposable synthetic contracts. Twelve timing
subcases distinguish immediate count-only completion from duration-AND-count with
both calendar and anniversary windows and independent short/long duration floors.
India-midnight boundaries, zero entitlement, cash corrections, replacements,
exhaustion, delayed/missing verification, uncertain orders, source/contract drift,
future evidence, accepted closure and retained terminal history are covered.

Benefit-only misses preserve principal maturity and leave benefit review explicit;
an outage can still hold financial readiness without changing that maturity. Reads
are SQL-write-free, reload frozen facts, reject non-current as-of dates and never
award benefits or activate payment/settlement workflows. Schema-2 agreements are
excluded from legacy reminder wording while family-specific integration is pending.
Release gates are tested with the flag both off and on. No normal-database migration,
production change or global password-hasher override is required.

The combined eligibility/storage, legacy monthly eligibility/reminders, independent
review/outage, INR settlement and configured full-settlement run passed **125 tests
in 575.090s**. The final focused run passed **19 tests in 81.311s**, including acknowledged
compensation requiring a real payment, future-evidence refusal and accepted-closure
containment. Django system checks and migration-consistency checks passed.

## Independent owner review and outage amendments (26 October 2026; no migration)

`test_independent_instalment_reviews` covers COUNT, duration-AND-count and benefit-only
duration schedules, each in INR/exact-metal and calendar/anniversary variants. The
12 amendment combinations preserve account snapshots, original periods and financial
records while appending one acknowledged future period after only the applicable
ordinary replacements. Tests retain the separate three-period cap, reject duplicate
affected periods, completed counts, stale proposals, invalid acknowledgement and
already-started windows. Benefit-only compensation cannot override a disallowed
post-duration contribution boundary or move principal maturity.

Actual cash/online service tests verify current-rate compensation payments, separate
INR principal, signed-timing acceptance without double credit, missing/conflicting
timing and unresolved webhook containment, current-window restoration, principal
source-drift refusal and atomic rollback of amendment insertion. Concurrent retries
produce one amendment; a simultaneous INR cash receipt is serialized against hold
resolution. Owner UI renders required count rather than duration, retains authorization,
CSRF and no-store checks, and describes zero ordinary replacements for benefit-only
schedules. Existing form-label/help/error accessibility tests also pass.

The combined independent entry/ledger/review, legacy review/outage and calendar run
passed **80 tests in 287.759s**. The final focused independent-review and form-accessibility
run passed **19 tests in 62.422s**, including the new duration cutoff, completed-count,
release-gate and cash-race cases. Unique disposable localhost PostgreSQL databases
were destroyed afterward; no global fast-hasher override was added. Django checks,
migration consistency and whitespace checks pass. Schema-2 review mutations remain
rejected with the release flag either off or on; only future-path tests mock readiness.
No normal-database migration, deployment, benefit award or activation occurred. This
is not full normal CI, eligibility implementation or complete lifecycle acceptance.

## Independent registration-first applications (accounts 0009, 26 October 2026)

`accounts.test_independent_applications` exercises all five approved families in
both denominations through contact, verification, completion and atomic identity/
agreement approval. It covers frozen revisions and confirmation history, no-duration
preferences, plan-fixed amounts, strict owner attestations, stale offers/consent,
changed-denomination reconfirmation, expired private grants, disabled updates,
tampered provenance, audit rollback and concurrent/idempotent approval. A browser
journey verifies forms, owner review and invitation delivery; the progress email
retains independent terms with link/open tracking disabled. Contact/verification/
completion never create an agreement, contribution, principal receipt or allocation.
Migration tests preserve legacy rows/JSON, refuse invented independent consent and
refuse reversal over schema-2 evidence. Readiness mocks are confined to future-path
fixtures; unpatched gates still reject schema 2 with the release flag off and on.

The combined registration-first, legacy application, public registration, activation
continuation and independent-request run passed **103 tests in 111.077s**. The final
**15-test focused rerun passed in 38.138s**, including the additional offer-change
and forward-migration guards. Unique disposable localhost PostgreSQL databases were
destroyed after testing. New tests use normal hashing; older modules retain their
own overrides. Django checks/migration consistency pass. No normal-database migration,
production change or activation; full normal CI and visual/mobile acceptance remain
release requirements. An initial browser fixture incorrectly expected the plan entry
redirect to render a form; it was corrected to exercise the actual registration URL.

## Independent existing-customer requests (0045, 26 October 2026)

`test_independent_requests` exercises the five accepted families with both exact-metal
and INR denomination through non-financial submission and exact owner conversion.
It covers separate duration/count, signed stale-offer/disclosure rejection, exact
confirmation and owner authority, snapshot substitution, null-grade pending uniqueness,
idempotent retries, concurrent submission/conversion, audit-failure rollback (including
the final conversion audit), frozen text/HTML email facts and escaping, and a browser
request/review/approval/email journey. The migrated legacy row round-trips unchanged;
forward migration refuses unversioned schema-2 requests and reversal refuses to erase
new confirmed evidence. Readiness is mocked only in synthetic future-path fixtures;
unpatched gate tests still reject schema 2 with the release flag off and on.

The combined request, existing request, independent owner-enrolment, publication,
plan-governance, configured-agreement and owner-workspace suites passed **111 tests
in 176.352s**. The final **16-test focused rerun passed in 56.571s**, covering explicit
non-null row-lock preservation and the added forward-guard regression. Tests ran in unique disposable
localhost PostgreSQL databases. Existing test modules retain their own hasher overrides;
no global fast-hasher override was introduced. Django checks/migration consistency
and whitespace checks pass. This is not full normal CI, visual/mobile acceptance,
registration-first PlanApplication integration or permission to activate the builder.
No normal-database migration or production mutation was performed.

## Independent collection matrix (26 October 2026; no migration)

`test_collection_matrix` adds eight tests. Its 120 first-payment subcases span all
five approved rule families, both principal denominations (22K exact-metal fixture
and INR purchase credit), permitted fixed/variable amount policies, flexible or
calendar/anniversary ceilings, and actual cash/online creation services. Optional
ceilings create no obligations; required schedules retain their independent count.
Additional cases exercise INR bonus/VA terms without awarding benefits, missing a
benefit-only month without extending maturity, count replacement windows, full cash
correction and retained history, duplicate capture delivery, and delayed delivery
across India-local boundaries. The last whole provider second remains ambiguous and
requires review; paid principal is preserved even when timing cannot qualify.

Fixtures simulate readiness and provider responses, not principal/attribution writes.
Webhook cases enter the post-authentication service; signature validation is covered
separately by adapter/view tests. Unpatched readiness tests reject every family with
the release flag both off and on. Benefit percentages/caps here are synthetic test
parameters, not published business promises. No runtime guards were changed.

The combined run of `test_collection_matrix`, `test_independent_payment_entry`,
`test_independent_instalment_ledger`, `test_independent_enrolment` and
`test_inr_api_payments` passed all **70 tests in 231.179s**, including concurrency
and migration cases, with normal hashing and a unique disposable localhost PostgreSQL
database, subsequently destroyed. Initial fixture mistakes used a nonexistent snapshot
attribute and moved the clock backwards after recording future payments; both were
corrected. A subsequent eight-test run (110.731s) passed the 120-case matrix but failed
two boundary expectations that incorrectly treated last-second provider precision as
conclusive. Corrected tests explicitly retain that review safeguard; the final combined
run is clean. Django checks, migration consistency and whitespace checks also passed.
This is a local collection checkpoint, not full normal CI, benefit lifecycle acceptance
or permission to activate configured plans. No normal database migration was run.

## INR callback/API capture evidence (0044, 26 October 2026)

`test_inr_api_payments` exercises the real HMAC/API adapter with synthetic responses:
exact Live payment/order/amount/currency/captured matching; malformed or uncaptured
responses; provider failure; callback/webhook ordering; concurrent deliveries;
owner preview/fresh apply; cross-linked events; verified sources missing principal;
interrupted confirmation/evidence/principal/schedule writes; immutable/database
source shapes; evidence drift; source-first refund proof; late-disposition holds;
runtime rejection with either release flag; and empty migration roundtrip/retained
evidence reversal refusal. API observation alone must leave monthly timing awaiting;
original signed timing can qualify it or require review without erasing principal.
No browser fields, provider creation timestamp or owner checkbox can qualify timing.

Protocol reference: [Razorpay Fetch a Payment](https://razorpay.com/docs/api/payments/fetch-with-id/).
Only minimal capture identity/state is retained, not the full response containing
contact or instrument data. Tests use no real provider calls. Fixtures were corrected
for cached relations, capture/receipt chronology and bound model-default clocks;
financial timing checks were not relaxed. Actual optional/required order entry and
capture during a new-payment pause are covered. The 23-test focused suite passed
(103.439s), followed by the final 34-test focused/adapter rerun (100.303s).

Combined financial regression: 292 tests (932.275s), 290 passes and two test-harness
errors. The new full-disposition test needed its model-default clock aligned; it
passed in the focused reruns. The existing principal rollback test needed to restore
the migration leaf before current-model reads, because an expected earlier refusal
can follow reversal of empty later migrations. All four principal migration/concurrency
tests passed after that correction (89.865s). Suites overlap; do not report the combined
run as clean or add their counts together. No full normal CI or activation acceptance
is claimed. Django checks, migration consistency and whitespace checks passed.
All test databases were disposable localhost PostgreSQL and were destroyed.

## Optional independent online order evidence (0043, 26 October 2026)

`test_optional_orders` exercises actual creation/resumption and exact recovery on
synthetic optional contracts, simulating only runtime readiness and provider I/O.
Cover INR/exact-grade separation; no artificial periods/reservations; period-capped
deadlines; fixed amount/rate on resume; concurrent starts; timeout/provider/local-write
failure; malformed/duplicate order responses; exact UUID/receipt/amount/currency/time
recovery; owner and Live-mode checks; stale evidence; pause/expiry/containment during
I/O; reconciliation-only recovered checkout; evidenced abandonment before replacement;
captured principal idempotency; model/database evidence guards and reverse-migration
refusal. Outer application transactions must refuse provider I/O before sending an
order. Diagnostic checks distinguish uncertain/unstarted attempts from integrity errors.
An untracked FAILED source cannot authorize another payment merely by its status.

The existing 19 entry tests passed (101.623s); after fixture corrections the expanded
19-case optional suite passed (87.814s). The final 39-test optional/entry suite,
including the added untracked-source guard, passed (186.933s). All 269 combined
financial regression tests passed (916.401s). Suites overlap, not 308 unique tests;
the final 39-case rerun covers the last added admission guard. Django checks,
migration consistency and whitespace checks passed. Disposable localhost PostgreSQL
databases were destroyed; no normal database was migrated. Full normal CI,
owner/customer acceptance and exact-image release rehearsal remain separate gates.

## Independent payment admission/entry (0042, 25 October 2026)

`test_independent_payment_entry` exercises actual cash preview/record/correction and
required-monthly online creation/resumption/capture on synthetic accepted contracts.
Only runtime readiness is simulated; normal paths must reject schema 2 with either
release-flag value. Cover both denominations, exact units, amount/step bounds, frozen
snapshot drift, no backdating, duration/count separation, optional short-calendar and
original-anniversary boundaries, explicit anytime continued payments, server receipt
time versus insertion time, principal failure rollback, duplicate submissions and
concurrent optional ceiling enforcement. INR must respect global/kill/schedule controls
without needing a metal rate. Mock/Test sources and optional independent online
creation remain rejected. Run existing payment operations, contribution, instalment,
INR source integration, cash and Razorpay regressions. Focused runs exposed a stale
related-object assertion and an invalid February fixture date; both were corrected.
All 249 combined entry/principal/settlement/correction/instalment/Razorpay/cash/
operations/contribution/storage tests passed (553.975s). The additional missing
principal/allocation admission test passed separately (1 test, 2.254s), covering
all 19 new entry tests across these runs. Django checks, migration consistency and
whitespace checks passed. Disposable localhost PostgreSQL only; no normal database
migration, CI claim or release activation. Optional online and callback/API-recovery
acceptance remain explicitly outstanding.

## INR verified-source integration (0041, 25 October 2026)

`test_inr_payment_integration` covers processed Live source-to-principal integration,
optional/required schedules, truthful system provenance, same/different-event retries,
concurrent consumers, body/amount/mode mismatch rejection, late timing with retained
principal, and atomic rollback of confirmation/credit/qualification. Cash tests cover
owner receipt linkage, full source-correction service integration and rollback of
source/instalment reversal if the principal correction fails. Database constraints
reject unattributed cash and wrong system labels. Empty 0041 reversal/reapply works;
retained system principal refuses reversal before schema changes. Test-only clocks
must include bound model defaults, not only timezone.now calls. Runtime collection
gates remain closed and INR API recovery explicitly requires review.

Verification: after correcting the focused fixture clock mismatch, the initial
68-test regression passed (146.676s). A fresh combined run passed all 200 tests
(368.179s), including the 12 integration tests, principal, settlement/correction,
independent ledger, legacy instalment, order recovery, Razorpay and in-store cash
modules. Suites overlap; disposable localhost PostgreSQL databases were destroyed.
Django checks, migration consistency and whitespace checks passed. No normal local
or production migration was performed; this is not normal CI or activation acceptance.

## Gated independent owner enrolment (25 October 2026)

`test_independent_enrolment` exercises the existing owner service with synthetic
published offers and test-only simulation of the two operational-readiness lookups.
Do not patch model save/validation, publication evidence, release gate, transaction,
snapshot or audit services in successful-path tests. Separately verify unpatched
runtime rejects every new denomination with either release-flag value. The matrix
covers exact metal/INR, calendar/anniversary, count-only and independent count/duration,
optional anytime, fixed benefit-only schedule without extension, null maturity,
variable preference, and no principal/allocation/payment created by enrolment.
Assert current digest/configuration/boolean consent, owner authority, exact duration,
denomination, pinned publication revision, and rollback of account plus periods on
schedule/audit failure. Existing legacy/configured/publication/governance and customer
enrolment-request regressions must remain green. No production gate is patched.

Verification: after correcting the synthetic publication fixture to respect the
active-offer/revision database constraint, all ten focused tests passed (5.403s).
All 98 combined independent enrolment, configured agreements, publication, governance,
enrolment requests, independent storage and ledger tests then passed (132.966s).
These suites overlap; disposable localhost PostgreSQL databases were destroyed.
Django checks, migration consistency and whitespace checks passed; no new migration
is needed. This is not public schema-2 form/request/email
or payment-flow acceptance, and is not normal CI or permission to activate.

## Independent schedule persistence and attribution (25 October 2026)

`test_independent_instalment_ledger` uses synthetic version-2 accounts and upstream
source records only in disposable local PostgreSQL. Check metal/INR and both period
bases, count separate from duration, exact idempotent schedule reads, concurrent
initial preparation, atomic insertion rollback, pinned-revision independence, owner
permissions, no optional obligations/backfill/non-active initial preparation, and
refusal of corrupted schedules. Verify source-bound cash and processed-live-capture
attribution, delayed receipt versus original evidenced payment time, deadline review,
duplicate delivery, body-integrity refusal, Test exclusion, full cash correction and
replacement count capacity. Attribution must not create principal/allocations or
change agreement status. Normal payment/model gates remain closed with either flag
value. All owner-review actions and outage-resolution outcomes refuse schema 2 without
adding decisions or periods; those services require separate integration.

Run alongside independent schedule/storage/terms, existing payment/integration,
calendar/anniversary schedule, owner-review and outage suites. The initial 85-test
run passed 84 with one invalid February-date test fixture. After correction and the
additional owner-review/outage guard test, all 86 schedule/storage/terms/payment
regressions passed in 192.320s. The separate 42-test ledger/review/outage suite passed
in 116.031s. These suites overlap; do not add them as distinct tests. Both unique
disposable localhost PostgreSQL databases were destroyed. Django checks, migration
consistency and whitespace checks passed. No new
migration is needed. This is not full normal CI or owner-builder activation acceptance.

## Independent schedule construction (24 October 2026)

`test_independent_agreement_schedules` covers the metal/INR, plan-fixed/customer-fixed,
calendar/anniversary and count/both matrix using ten required periods independently
of an eighteen-month duration. Assert exactly three ordinary replacements, no
replacements for duration-only benefit schedules, and no obligations for optional
ceilings. Check the short first calendar month, India-midnight half-open boundaries,
leap-year original-anchor clamping, finite fixed amounts, invalid dates/overflow and
the required-count bound plus its three replacements (32770 total periods fit the
existing PositiveInteger period-number field). The resolver is read-only and its result is
immutable; account/period/payment/principal/allocation/audit records remain unchanged.
Existing runtime gates reject schema 2 with either release-flag value. The shared
timestamp mapping does not itself verify a provider timestamp or qualify an instalment.

Verification: all 17 schedule/contract tests passed in 7.442s on a unique disposable
localhost PostgreSQL database, subsequently destroyed. Separate combined checkpoint
regression passed all 179 tests in 708.807s, including the corrected historical reminder
migration test; its disposable database was destroyed. The suites overlap, so do not
add their counts as unique tests. Django checks, migration consistency and whitespace
checks passed. No normal database migration or real
payment occurred; this is not full builder or normal CI acceptance.

## Independent agreement storage (0040, 24 October 2026)

`schemes.tests.test_independent_agreement_storage` exercises synthetic persisted
contracts for both denominations: duration, count-only, both, anytime and required
schedule solely for a defined benefit. Verify independent duration/count, no fabricated
date, short duration, calendar/anniversary ceilings, pinned-policy drift detection,
immutability and SQL shape constraints. Legacy rows must retain all values through
migration roundtrip and reject short/null durations and new frequency semantics.
Forward migration refuses unversioned schema-2 rows; rollback refuses even an unused
independent agreement or a forged legacy storage tag on a schema-2 policy.
Explicitly test that payment availability, model writes and old monthly evaluation
stay blocked for v2, even with the release flag enabled. As of 25 October, expected
required schedules can be read; optional ceilings still refuse required-period construction.

Existing INR migration tests now assert the earlier 0040 chain refusal and also invoke
the original 0037/0038/0039 preservation guards directly, retaining their coverage.
An older empty-settlement/correction roundtrip over a version-2 agreement is no longer
permitted; tests assert preserved evidence and refusal instead. Run the INR suites,
schema-1 configured agreements, monthly eligibility/reminders, calendar/anniversary
schedules, liability and policy-persistence regression suites together. Use unique
disposable local PostgreSQL only; synthetic account insertion is not a runtime bypass.

Verification: the combined 179-test run finished in 794.761s with 178 passing and one
error in the existing monthly-reminder migration test: it queried the runtime account
model while the database was at 0029. That test now uses historical migration-state
models on both sides of 0030. A focused rerun of that test plus all seven independent
storage tests passed (8 tests, 58.183s). The broad run had already loaded the old test;
the full combined suite was not rerun after the test-only correction. Earlier runs
also exposed a missing seeded MetalGrade after TransactionTestCase flush; the synthetic
fixture now creates its own exact grade. No production constraint was relaxed.
Django checks, migration consistency and whitespace checks passed. These overlapping
runs used unique disposable localhost databases, which were destroyed afterwards;
they are not a claim of full builder acceptance or clean normal CI.

## Independent agreement-term integration (24 October 2026)

`schemes.tests.test_independent_agreement_terms` covers read-only resolution across
metal/INR, fixed/customer-fixed/variable amounts and flexible/calendar/anniversary
limits. Duration and count remain independent; count-only/anytime have no fabricated
duration floor. Cover month-end clamping, date overflow, invalid amounts/grades,
immutable resolved terms, no implicit benefits, unchanged records and release gates.
Frozen account checks cover current-plan/new-version independence, cached-object and
persisted evidence drift, amount/frequency/date mismatches, atomic rejection before
principal recording, and matching read-only diagnostics. Synthetic INR fixtures now
include the exact pinned maximum amount, not an incomplete snapshot. They remain
disposable-test fixtures, not a runtime enrolment bypass.

Run alongside `test_inr_principal`, `test_inr_settlements`, `test_inr_corrections`,
`test_configured_agreements` and `test_independent_policy_fields`. All use unique
disposable localhost PostgreSQL databases with normal hashing/logging. This does
not replace the remaining full builder acceptance matrix or production rehearsal.

Verification: all 105 tests across those six modules passed in 274.002s after fixing
the new plan-fixed fixture's min/max/fixed shape. The initial run's six failing
subcases were fixture errors; no database constraint was relaxed. Django checks,
migration consistency and scoped whitespace checks passed. Databases were destroyed.

## Controlled INR disposition corrections (24 October 2026)

`schemes.tests.test_inr_corrections` covers unfulfilled voids, pending and completed
full-return resolutions, exact restoration of principal, no top-up credit, mixed
cash/live source retention, repeated full replacement, fresh authorization/previews,
atomic rollback, duplicate/concurrent requests, owner permissions, timestamp/IST
normalization, immutable history, projection/source tampering, SQL finite-value and
single-current/root constraints, migration roundtrip and reversal-history refusal.
Also verify that restored principal does not reset the original provider refund cap.
All fixtures are synthetic future contracts in disposable localhost PostgreSQL; no
normal enrolment bypass, real refund or production mutation. Partial/staged returns
are deliberately rejected. A fresh corrected invoice/transaction reference is needed
for replacement; old fulfilments/completions remain historical evidence.

Verification: 174 cross-workflow tests passed in 587.309s, including timestamp,
atomicity, repeated-return, closure, liability, policy and privacy completion cases.
After the final provider-cap safeguard, 46 focused correction/settlement tests passed
in 166.628s; an additional cumulative-cap/exact-boundary test passed in 11.957s.
Earlier 19-case (91.935s) and 43-case (142.631s) runs also passed. These suites overlap;
do not sum them as distinct tests. All used normal hashing/logging and destroyed their
unique disposable databases. Django checks, migration consistency and scoped whitespace
checks passed. Normal CI and full builder release acceptance remain open.

## Manual INR final-disposition foundation (24 October 2026)

`schemes.tests.test_inr_settlements` uses synthetic future contracts/accepted closures
in disposable localhost PostgreSQL, never a runtime enrolment bypass or real provider
payment. Cover invoice below/equal/above principal, all-refund closure, source-specific
cash/live refunds, pending liability after either leg, external top-ups, full completion,
unchanged contribution/metal/legacy-redemption records, signed-preview staleness/expiry,
owner/customer boundaries, evidence reuse, duplicate/concurrent requests, finite Decimal
SQL constraints, late/source-drift holds and migration-history preservation. Runtime
schema-2 creation remains gated. The 135-case broader regression passed in 563.311s;
the final 48-case settlement/contribution/cash run passed in 121.892s. These overlapping
suites used normal hashing/logging and unique disposable PostgreSQL databases,
destroyed afterwards. Django checks, migration consistency and scoped whitespace
checks passed. Normal CI and complete release acceptance remain open; see STATUS.md
for the initial fixture corrections and the exact implementation boundary.

## INR principal foundation (24 October 2026)

`schemes.tests.test_inr_principal` tests real-source-only receipts, source/contract
matching, immutable amounts, replay/conflict handling, reloaded owner permissions,
source drift and missing credits, separate liabilities, append-only full cash-entry
corrections, SQL constraints (including NaN), concurrent receipts/corrections, ordinary
workflow refusal even with the release flag enabled, no false settlement on late funds,
full principal invoice/refund/top-up arithmetic, and preservation/reversal guards.
The initial 19-case run passed in 34.124s. The broader 145-case regression passed in
492.196s; 65 Razorpay/policy tests passed in 80.086s; the final 41-case principal and
deletion-completion run passed in 78.744s. These suites overlap and are not a full-CI
run. They used disposable localhost PostgreSQL databases with normal logging/hashing,
destroyed afterwards. Django checks and migration consistency passed; ordinary
local/production data was not used or migrated by these tests.

Tests explicitly bulk-create synthetic future contracts in a disposable localhost
PostgreSQL database: the normal agreement service/model save intentionally cannot
enrol schema-2 contracts yet. Sources are synthetic retained payment evidence, not real
provider charges/refunds. Test fixture creation is not a runtime bypass or deployment
instruction. Source-correction fixtures likewise simulate completed upstream evidence;
the new service records it but does not perform or verify a physical refund.
Regression must cover existing contributions, cash receipts, instalment capture,
liability reporting, configured settlements/closure and the older migration chain.

## Independent policy persistence (24 October 2026)

`schemes.tests.test_independent_policy_fields` covers schema-2 family round trips,
independent duration/count, Decimal benefit parameters, owner-only preparation,
append-only versioning/no schema downgrade, invalid/null/NaN SQL bypasses, legacy
form required fields/forged dimensions, correct read-only owner presentation and
runtime refusal even with the release flag on. Migration tests verify exact preservation
of schema-1 rows/evidence and refusal to reverse 0036 with schema-2 contracts present.
Configuration creation produces no plan, agreement, contribution or allocation.
Run alongside configuration/publication/agreement/settlement/calendar/eligibility/
schedule/manual regressions on disposable localhost PostgreSQL, preserving normal
logging and hashing. No ordinary database migration or production write is required.

Evidence: 159 cases across eleven affected modules ran in 486.383s; 158 passed and
one historical migration fixture errored because it used the current serializer on
a pre-0036 model lacking `policy_schema_version`. The fixture now uses a frozen 0023
calendar-evidence serializer while historical, and compares the current serializer
after upgrading to the latest schema. The final 24-case rerun (independent fields,
typed policies and the corrected migration chain) passed in 38.291s, also covering
the final read-only template. Both temporary databases were destroyed. Django checks,
migration consistency and scoped whitespace passed. This is affected regression and
corrected-test evidence, not a clean full-suite/CI run or production acceptance.

## Builder-v1 typed compatibility foundation (24 October 2026)

`schemes.tests.test_plan_policies` validates the approved optional/required, amount,
denomination, calendar/anniversary, duration/count/both/anytime combinations; named
benefit parameters and strict Decimal inputs; rejected contradictory policies; immutable
objects; unchanged historical evidence; and operational blockers with the release flag
both on and off. The 11 tests use SimpleTestCase: no database or financial mutations.
Manual refund fulfilment and external INR approval remain publication blockers after
the remainder-policy decision. Design-valid policies
are not a claim of implemented financial workflows or legal/provider approval.

Regression must include configuration creation/reuse, configured agreements, calendar
instalments, publication/enrolment, configured settlement, monthly eligibility and
instalment schedules on disposable localhost PostgreSQL. Do not migrate the ordinary
database or enable future families for a validation-only change. This step adds no
database migration and does not change immutable serialized revision evidence.

Evidence: the combined eight-module affected run passed **136 tests in 362.111s**,
using normal logging/hashing configuration and a uniquely named disposable localhost
PostgreSQL database, destroyed after the run. An initial test-runner setup overwrote
Django's TEST defaults and failed on missing MIRROR before creating a database;
preserving those defaults and changing only NAME corrected the runner. Django system
checks, makemigrations --check --dry-run and scoped whitespace checks passed. No new
migration, ordinary database changes or production activation; full CI remains required.

## Calendar-month compulsory instalments (24 October 2026)

`schemes.tests.test_calendar_instalments` covers the short enrolment month, Jan 30/31,
leap-day/year-end boundaries, enrolment-day cash qualification, cross-channel timing,
late-delivered versus month-crossing provider evidence, minimum-duration forecasts,
completion reminders, normal versus early full settlement, calendar-aligned outage
compensation, explicit owner controls, publication/enrolment and immutable 0035 upgrade.
All provider activity is synthetic; no production funds, SMTP or ordinary database
migrations are involved. Existing anniversary regression remains required.

Evidence: 844 of 845 broad schemes/accounts/pages cases passed (657.641 seconds,
process-only MD5 hasher). The only failure was the funnel warning-log assertion,
caused by globally disabling logging in that test invocation, not an application
change. Final calendar/funnel/manual/accessibility verification passed all 35 tests
in 32.026 seconds with normal logging and password hashing. System, migration-
consistency and whitespace checks passed. Run normal CI before release; do not
record the earlier broad invocation as an entirely green run.

Owner acceptance must review a 30 January / twelve-month calendar configuration:
first window ends before 1 February, twelve original payments finish by December,
but normal completion waits until 30 January next year. One missed original month
replaced in January moves normal completion to 1 February. Inspect the separate
controls and the short-month disclosure on mobile and customer offers before release.

## Illustrated owner learning guide

[Plan configuration — illustrated owner guide](guides/plan-configuration/index.html)
is the browser-readable, print-styled handbook for the current local P4 builder.
It covers the actual field labels, supported recipes, read-only previews, publication,
individual enrolment, monthly timing, versioning and unused/funded full closure.
Its four screenshots use the isolated synthetic review, not production customer data.
Keep its adjacent `assets` folder when copying it. This is training documentation,
not owner acceptance or permission to enable `CONFIGURED_PLANS_ENABLED` in production.
The executable review protocol and evidence remain below.

The same source is also served at `/scheme/owner/plan-manual/`, reachable through
**Plan reference manual** on the owner Scheme plans/catalogue/detail screens.
Only active owners/superusers can read its HTML or allowlisted JPEG illustrations.
Reading is available with `CONFIGURED_PLANS_ENABLED=False` and does not activate intake.
The endpoint is GET/HEAD-only, private/no-store and noindex; it does not expose arbitrary
repository documents or public static copies. The image build includes only the manual
and four explicitly allowlisted illustrations from `docs/`.

`schemes.tests.test_plan_manual` runs without database access and covers role boundaries,
anonymous redirects, inactive users, safe methods, all asset signatures/headers,
traversal/unknown-file rejection, intact anchors/authenticated links and both gate states.
Together with existing owner-form accessibility tests, 15 tests passed in 0.339 seconds;
Django checks passed. On the next planned review-server restart/release rehearsal,
verify the navigation, authenticated image loading, mobile/print layout and anonymous/
customer rejection in the browser/exact image. Do not restart a user's unfinished
synthetic journey merely to load this documentation route.

## P4 controlled publication and enrolment (23 October 2026)

`schemes.tests.test_plan_publication` exercises owner-only, CSRF-protected audited
publication/withdrawal, the default-off release gate, stale offer forms and confirmations,
immutable revision provenance, confirmed individual amounts, atomic monthly schedules,
customer registration/application approval, existing-customer request conversion,
publication/withdrawal races and cash/simulated-live-provider full-settlement journeys.
The journey fixture replaces synthetic account insertion with the actual publication
and enrolment services. Provider calls remain fake; no real payment/email is sent.
The migration rehearsal verifies 0034 leaves legacy terms, accounts and contributions
unchanged. The integrity command rejects agreements referencing unpublished draft terms.

Evidence: initial 14 focused tests passed (22.912 seconds). After correcting the
draft-agreement diagnostic, a 797-test schemes/accounts/pages run had four migration-
fixture errors, not application assertion failures. Current-model factory setup now
precedes historical-schema downgrade, and checkout-expiry fixtures reuse the seeded
grade with denomination/fineness assertions. All 20 P4 tests plus those four fixtures,
the configuration/publication upgrade and draft-agreement diagnostic passed together:
26 tests, 183.184 seconds. The broad run used a process-only fast hasher; the final run
used normal defaults apart from existing application-fixture overrides. Full clean CI
remains required; do not describe the 797-test run as passed.

Subsequent clean checkpoint: the complete Django discovery run passed **839 tests in
725.719 seconds** on a new disposable localhost PostgreSQL database, with a process-only
fast password hasher. This includes the corrected migration fixtures and new walkthrough
tests. It does not establish hosted CI/container/production acceptance. A later
reporting-only change replaces hard-coded activation-disabled labels in the closure
and instalment checks with the actual `configured_intake_enabled` flag; targeted
on/off reporting and walkthrough tests verified that correction separately: eight
tests passed with normal hashing in 13.779 seconds. No financial logic changed after
the 839-test run. Django system, migration-consistency and whitespace checks passed.

Owner acceptance still required: review a calendar and a monthly offer on mobile and
keyboard; publish in an isolated test environment; submit/confirm/approve a customer
application; verify the exact fixed amount and schedule; withdraw/edit/republish and
verify old agreements unchanged; complete unused cancellation and funded full closure.
Disabling the release gate must hide new offers without disabling existing payments or
settlement. This is not permission to enable the ordinary local or production environment.

### Isolated P4 publication-to-closure walkthrough

Use the existing review helper's separate P4 mode:

```powershell
uv --cache-dir .uv-cache run --no-sync --env-file .env python -m schemes.review_closure_locally --synthetic-local --publication-journey
```

This creates a fresh random `jsk_p4_review_*` localhost database and enables configured
offers/enrolment requests **only in that review process**. It does not edit `.env`,
migrate the ordinary database, publish production offers or enable online payments.
It starts on `http://127.0.0.1:8767/accounts/login/`, separate from B4's port/cookies.
The printed owner/customer credentials are temporary synthetic identities. Both start
with working passwords; public identity verification/email delivery is not simulated
in this browser review (its service regression coverage is described above).

Seeded state: one calendar-only and one monthly-completion draft, GOLD_22K_916,
customer-fixed amount bounded INR 500–10,000 in steps of INR 100, and a clearly
synthetic INR 10,000/g rate for today. No agreement, enrolment request, contribution,
allocation or redemption is seeded. Both configurations have no benefits and full-only
settlement. Browser/static/CDN access and server isolation/cleanup follow the B4 rules
below; emails stay in process memory and no external SMTP or payment API is available.

Review in this order, using separate browser profiles/private windows for the two roles:

1. **Owner:** open the printed monthly publication link. Review its policy and publish
   with confirmation/reason. Also review the calendar draft; its eligibility must be
   date-based, not dependent on twelve paid instalments.
2. **Customer:** open Savings Plans, choose the published monthly offer, select INR
   1,000 and 12 months, confirm its disclosures and submit. Submission must create
   only a request, with no agreement or payment yet.
3. **Owner:** open the printed request queue and approve/enrol with today's start date,
   the customer's confirmed amount/duration and an audit reason. Inspect the accepted
   agreement: fixed INR 1,000, GOLD_22K_916, twelve required anniversary instalments
   and at most three ordinary extension periods. No money or metal is created yet.
4. **Owner:** record one **synthetic** showroom-cash contribution of INR 1,000 using
   the seeded current-day rate. Expect 0.100000 g internally (0.100 g customer display).
   Do not use real money or customer information. If reviewing on a later date,
   restart this disposable review or explicitly publish a new synthetic current-day rate.
5. **Customer:** request closure. **Owner:** accept, inspect the EARLY/full quantity
   preview and simulate fulfilment with `DEMO-P4-INVOICE` / `DEMO-P4-FULFILMENT`.
   Expect the entire 0.100000 g settled, agreement REDEEMED, zero remaining entitlement,
   no maturity benefit, and the customer login intact. These consent/fulfilment
   confirmations may be simulated only in this disposable review.
6. Review withdrawal/edit/republish: old agreement snapshots and settlement evidence
   must remain unchanged; new customer submissions must see the new offer revision.
   Use a second enrolled-but-never-funded agreement for unused cancellation if desired.

Inspect desktop and 390px responsive layout, Tab/focus/form errors and statement print
preview. Record results rather than inferring viewport/accessibility acceptance from
automated tests. An actual browser close/reopen, stale form or rejected owner action
must not create duplicate records. Provider exceptions, production activation and
exact-image CI/release acceptance remain separate gates.

Append `--check-only` to migrate, seed, check role boundaries/integrity and clean up
without serving. That check deliberately leaves offers unpublished; automated helper
tests separately exercise both seeded offers through actual publication, request,
enrolment, cash contribution and full settlement. Ctrl+C/four-hour timeout drops only
this run's exact generated database; the same abrupt-termination caution as B4 applies.

Local smoke evidence (23 October 2026): six helper tests passed with normal hashing
(13.108 seconds); standalone check-only seed/role/integrity checks and exact-database
cleanup passed. Chrome owner login and the unpublished monthly offer rendered. At the
390px viewport override, document client/scroll widths both measured 375px (scrollbar
excluded), with no horizontal overflow. Tab moves from confirmation to reason to
publication button. The viewport was reset and the draft left unpublished for the owner.
This is a limited rendering/keyboard smoke check, not full customer journey, focus-style,
screen-reader, print, exception or user-acceptance evidence.

## B4 closure acceptance checkpoint (23 October 2026)

`schemes.tests.test_closure_acceptance` exercises customer request and owner acceptance,
unused cancellation, early full settlement after three of twelve actual instalments,
invoice/basis/exact quantity on the customer statement, reversal/restoration and old
submission replay through CSRF-protected Django forms. It also checks cross-customer
isolation, form IDs/labels, escaped references, same-payment webhook redelivery,
unexpected second capture after settlement and duplicate settlement/reversal races.
Fake providers and synthetic configured contracts only; activation is not bypassed.
The nine focused tests passed with normal password hashing in 30.945 seconds on a
disposable local PostgreSQL test database. All 201 affected regression tests passed in
225.996 seconds with a test-process-only fast password hasher. This is not a new
full-suite run; the earlier 803-test full regression belongs to the B3 checkpoint.
Django check, migration consistency and whitespace checks passed.

Owner acceptance recorded on 23 October 2026: the user reviewed the three supplied
local cases (unused cancellation, three-of-twelve early full settlement/closure,
and settlement correction) and confirmed they are acceptable. This is user-reported
scenario acceptance. No specific mobile viewport, keyboard, print, exception-case
or production coverage was confirmed. Remaining release checks stay open.

Manual B4 acceptance matrix (the three cases above accepted; remaining coverage open):

| Scenario | Expected owner/customer result |
| --- | --- |
| Never-used agreement | Request → accept → separately confirm cancellation; CANCELLED, no fabricated financial event, login and other agreements unchanged |
| Three paid instalments of twelve | Request → accept → resolve exposure → confirm full exact quantity/invoice/customer fulfilment; EARLY settlement, zero remaining entitlement, REDEEMED |
| Failed/abandoned or unresolved attempt | Held for disposition; neither “unused” nor silently settleable, no delete/status-edit workaround |
| Settlement correction | Original retained, exact entitlement restored, closure remains accepted and payments blocked; new settlement needs fresh preview/confirmation |
| Duplicate/stale submission | No duplicate liability mutation; changed evidence requires reload and confirmation |
| Late unexpected capture | Retained provider exception and investigation, no duplicate allocation or silent financial rewrite |

Use 390px and desktop layouts, keyboard-only focus and print view on isolated synthetic
data. Check invoice and six-decimal quantities, long references, readable labels/errors,
absence of horizontal page overflow, and no customer access to owner-only evidence.
HTML response tests are not a real viewport or screen-reader acceptance claim. Exact
image/migration rehearsal and production rollout require separate approval and evidence.

### Run the isolated owner walkthrough

Helper validation: 15 closure/helper/isolation tests passed with normal password
hashing in 29.140 seconds. Check-only migration/seed/private-page/integrity/cleanup
passed, and Chrome owner login plus the unused-agreement screen were verified on
the threaded review server. The owner subsequently accepted the three scenarios above;
this does not establish complete mobile/accessibility or release acceptance.

From the repository in a local terminal:

```powershell
uv --cache-dir .uv-cache run --no-sync --env-file .env python -m schemes.review_closure_locally --synthetic-local
```

This is a standalone opt-in review helper, not a production management command. It
requires explicit loopback PostgreSQL with no connection-option overrides and database
creation permission. It creates/migrates only a fresh random `jsk_b4_review_*` database;
it does not migrate or seed the database named in `.env`. Do not enable configured
plans in your ordinary database to perform this review. Existing activation guards
remain unchanged; the helper creates explicitly synthetic agreement fixtures.

Open the printed `http://127.0.0.1:8766/accounts/login/` URL. Use
`owner@example.invalid` or `customer@example.invalid` with the temporary password
printed for this run (do not reuse a real password or save it in the browser). Every
HTML page has a synthetic-review banner. The server binds to loopback only, uses
separate session/CSRF cookies, memory-only email, disabled online checkout/Google
login/PWA/reminders and local temporary media. Outbound Python socket connections
other than local PostgreSQL are rejected. Browser static assets can still use the
application's existing public CDNs. No real money, jewellery delivery or email occurs.

The three printed agreement links belong to one synthetic customer:

| Link label | Starting state | Owner walkthrough |
| --- | --- | --- |
| `unused` | Active, no payment or financial history | Create an owner-assisted closure request with `DEMO-CONSENT-001`, accept it, then separately confirm unused cancellation. Expect CANCELLED, no redemption and customer login unchanged. |
| `three-paid` | Three payments of INR 1,000 out of twelve; 0.300000 g GOLD_22K_916 at a **synthetic** INR 10,000/g rate | Request/accept closure, follow the full-settlement link, review EARLY and the whole quantity, use `DEMO-INVOICE-002` / `DEMO-FULFILMENT-002`, and confirm the simulated fulfilment. Expect REDEEMED, zero remaining metal, no unpaid-instalment credit or benefit. |
| `correction` | Already settled for 0.300000 g with DEMO-INVOICE-001 | Open the printed settlement URL, record `DEMO-CORRECTION-001` and confirm reversal. Expect the original retained, 0.300000 g restored, CLOSURE_PENDING and payments still blocked. A new full settlement needs a fresh preview and confirmation. |

Only in this disposable demonstration may you simulate the consent/delivery checks.
In production those checkboxes require actual retained evidence. To review the direct
customer journey instead, sign in as the sample customer first and submit the closure
request, then switch to the owner to accept it. Use a separate private browser window
for the customer, or explicitly log out between roles. Inspect statements and verify
that closing one agreement leaves the other agreements and login intact.

Check desktop and 390px browser responsive mode (a physical phone cannot reach the
PC's loopback address; do not expose this server on the LAN). Tab through forms and
errors, inspect print preview and long invoice references. Report each scenario as
pass/fail with the screen and wording that needs correction. This review cannot prove
publication/enrolment activation, real-provider disposition, legacy cutover or release
readiness.

The server automatically stops after four hours; Ctrl+C in the launching terminal
normally stops it earlier and removes its synthetic database/temp media. Each run is
fresh and has new links/password. Abrupt process termination may leave its random
database behind: use the exact printed name and a separate read-only target check
before approved cleanup, never a wildcard or the ordinary application database.
`--synthetic-local --check-only` seeds, runs integrity/private-page checks and cleans
up immediately without starting a server. The helper does not reset an existing run.

## B3 configured full settlement (23 October 2026)

`schemes.tests.test_configured_settlements` uses synthetic gated contracts and actual
financial services with local fake provider events. It covers full gold/silver precision,
calendar/monthly normal versus early eligibility, customer/owner/CSRF boundaries,
required invoice/confirmation, stale/expired/altered signed previews, duplicate requests,
pending/abandoned/Test-mode/timing/outage holds, correction and re-settlement without
reopening, source immutability/integrity and a PostgreSQL concurrent-settlement race.
A disposable-database 0032–0033 rehearsal preserves existing financial sources.
No ordinary/production migration, real payment or email is part of these tests.
**28 focused tests passed with normal password hashing in 109.561 seconds.** The final
**803-test full regression passed in 644.246 seconds**, using a test-process-only fast
password hasher. Initial fixture errors were corrected without relaxing settlement
rules. Django check, migration consistency and whitespace checks passed. Owner/mobile,
legacy-cutover and exact-image acceptance remain open; configured activation stays blocked.

## B2 unused-agreement cancellation (23 October 2026)

`schemes.tests.test_unused_agreement_cancellation` adds 15 synthetic configured-agreement
tests. Coverage includes monthly/calendar cancellation, retained terms/periods/login,
no fabricated financial rows, role/ownership/active-user checks, accepted-only/stale and
idempotent decisions, required owner confirmation and CSRF, zero-balance reversed and
failed/abandoned histories, instalment investigations, direct-model/legacy database
guards, terminal integrity checks and exclusion from active/payment/eligibility displays.
PostgreSQL races cover duplicate cancellation and cancellation competing with cash after
acceptance. A real disposable-database 0031-to-0032 migration preserves legacy records
without creating cancellation evidence. No ordinary or production database is migrated.

The 42 combined B1/B2 tests passed with normal password hashing in **133.518 seconds**.
The first run's sole error was a duplicated customer email in the legacy-guard fixture;
reuse of the fixture customer corrected it. The owner workspace now uses distinct HTML
field IDs for review and cancellation forms; a regression assertion covers that detail.
The final **775-test full regression passed in 624.048 seconds**, using only a
test-process fast password hasher (no production hashing/configuration change).
It includes the final form-ID, terminal next-action and review-queue presentation
updates. Django check, migration consistency and whitespace checks passed.
These automated checks do not replace owner/mobile review, legacy cutover or release
acceptance. All providers are fake and no real email is sent. Full-only settlement and
configured-plan activation are deliberately not enabled.

## B1 configured-agreement closure lifecycle (23 October 2026)

`schemes.tests.test_scheme_closures` uses synthetic configured monthly/calendar
agreements and local fake providers. Coverage: direct/owner-assisted authorization,
active customer/owner scoping, request/decision idempotency and stale sequences,
one-open-request and action-shape constraints, append-only history, pending-only
withdrawal/rejection, accepted payment/resumption guards, unaffected other agreements,
cash retry/correction, in-flight capture/allocation recovery, integrity reporting,
CSRF/private UI, legacy exclusion and no automatic unused cancellation.

PostgreSQL races cover duplicate creation, accept versus withdraw, acceptance winning
the account lock before cash, and concurrent accepted closure/captured payment. A
0030-to-0031 rehearsal preserves existing agreement/contribution values and creates
no closure requests/events. All schema work is in disposable local test databases.
**26 tests passed with normal hashing** in 73.388 seconds. Initial fast checks exposed
a duplicated fixture plan code and a test expecting the closure error while an older
pending-order guard fired first; fixture reuse and the explicit post-idempotency cash
closure guard resolved these. The final normal run was green. An additional test
uses a genuinely count-complete reminder candidate, then accepts closure and verifies
selection/locked-delivery suppression with no SMTP attempt. The final **760-test full
regression passed** in 630.569 seconds with a test-process-only fast password hasher,
including this additional test and all existing migration/financial/race coverage.
Django checks, migration consistency and whitespace checks passed. This is not
production, owner/mobile or release acceptance.

## P3 local checkpoint corrections (23 October 2026)

**79 focused tests passed** in 172.663 seconds across `test_monthly_eligibility`,
`test_configured_agreements`, `test_owner_workspace`, `test_redemptions` and
`test_eligibility`, against disposable local PostgreSQL. No new password-hasher
override was added (existing per-class test settings remain). New coverage checks
that monthly original dates and completed configured contracts never enter the
legacy Today settlement count, and that configured calendar/monthly GET and POST
requests cannot open the partial-redemption form. Legacy date boundaries remain,
with wording that requests eligibility review rather than promising settlement.
Extension copy and configured-calendar payment/status messages are asserted too.

The initial run's two failures were expired test sessions after a year-forward clock
jump, corrected by logging in inside the simulated date. The complete focused rerun
includes the final calendar status/action changes. Django checks, migration consistency
and whitespace checks pass; no new migration or ordinary database changes. The previous
729-test full regression below predates these checkpoint corrections. This is not
owner/mobile/email approval, CI evidence or permission to activate configured plans.

## P3 monthly completion reminders (23 October 2026, local and gated)

`schemes.tests.test_monthly_reminders` covers count-complete versus forecast-only
selection, extensions/original-date distinction, text/HTML and tracking headers,
no financial changes, reversal/outage/allocation suppression, refreshed recipients
and switches, date rollover, no monthly historical replay, forged candidates,
retry revalidation, changed completion identities, immutable previous evidence,
database/model shape checks and dry-run/apply idempotency. PostgreSQL concurrency
tests prove one accepted attempt for two dispatchers and suppression when a committed
cash reversal wins the account lock. A 0029-to-0030 rehearsal preserves legacy
reminders, attempts and agreements. Legacy reminder tests also cover closure and
recipient changes after planning. Mail uses the in-memory backend, never Postmark.
The final focused suite also treats a deliberately corrupted PAID row with no metal
allocation as unresolved, preserving its qualification count but suppressing mail.

**27 focused reminder tests passed with normal hashing** (138.207 seconds), using
disposable local PostgreSQL test databases. An initial full run found an isolation
error: an earlier migration rehearsal left the accounts schema historical. The new
0030 preservation test now restores all migration leaves before downgrading only
the schemes app to 0029, and restores leaves again on exit. No application workaround
or ordinary database migration was needed. Django checks, migration consistency and
whitespace checks passed.
The final complete rerun passed **729 tests** in 544.258 seconds with a process-only
fast password hasher, including the corrected migration setup and final corruption
case. The earlier 728-test run had one test-isolation error; it is superseded by this
green rerun. No production database, Postmark or real payment provider was contacted.

These tests do not prove exactly-once SMTP delivery across a crash, owner approval,
mobile/email-client visual acceptance, or production deployment readiness.

## P3 monthly eligibility projection (23 October 2026, local and gated)

`schemes.tests.test_monthly_eligibility` uses synthetic configured agreements and
the existing cash/provider-fixture services, never a real provider. Coverage includes
12 qualifying payments plus the final India-time period boundary, missed-period
extension payment/forecast, count completion blocking further initiation, exhaustion
without forfeiture, acknowledged compensation, cash reversal, resumable/expired
checkout, ambiguous creation, duplicate capture, missing timing, allocation failure,
corrupt/partial schedules, Test Mode rejection, read-only evaluation, template wording
and suppression of misleading original-date reminders. Legacy eligibility tests
remain separate. The shared projection is current evidence, not historical replay.

Full regression: **708 tests passed** with a process-only fast password hasher on
disposable local PostgreSQL test databases. A subsequent focused run passed all
**18 monthly-eligibility tests with normal password hashing** (60.283 seconds),
including the two ambiguous-order/duplicate-capture cases added after full-suite
discovery; the 708-test count does not include those two additions. Django checks, migration consistency
and whitespace checks passed. No ordinary/production database migrations were run.

No configured publication/enrolment or settlement gate is removed. At this earlier
checkpoint reminder integration remained pending; see the subsequent checkpoint above.

## Owner exception-form accessibility correction (23 October 2026)

`schemes.tests.test_instalment_form_accessibility`: five database-free tests first
failed against the missing help IDs and passed after the three template corrections.
Coverage includes unbound/invalid forms, default and period/claim-specific IDs,
multiple forms on one page, help/error target existence, unique IDs, label targets,
checkbox labeling, non-field errors and escaping. No service or policy change.

Combined regression: **53 tests passed with normal password hashing** across the
new rendering tests and existing owner-review, outage and order-recovery suites.
Database-backed cases used disposable local PostgreSQL test databases. Django checks,
migration consistency and whitespace checks passed; no full-suite rerun in this step.

A transient read-only localhost preview rendered synthetic objects with database
execution explicitly prohibited and no POST action available. Chrome inspection
at 390x844 and 1440x1000 covered period review, recovery and outage forms, invalid
input/help presentation and keyboard field traversal. Mobile document width was
375 CSS pixels within the 390-pixel viewport (scrollbar accounted for); help/error
references resolved. The server/tab were closed and viewport reset afterwards.
This limited form-rendering smoke did not exercise a real customer, a provider,
the complete owner queue/decision journey, or a screen reader. Those acceptance
items remain pending; do not describe the entire P2 owner workflow as approved.

## Accumulated P2 checkpoint review (23 October 2026)

Code review covered configured activation gates, migrations 0021–0029, account-locked
payment attribution/recovery, outage evidence and owner exception rendering. This
does not replace CI, exact-image rehearsal or owner/mobile acceptance.

Checkpoint rerun: **149 tests passed** across plan governance/configuration (including
migration tests), configured agreements, schedules, payment ledger/integration,
owner reviews, outage amendments, order recovery and capture containment. This used
a test-process-only fast password hasher and disposable local PostgreSQL test
databases. Django checks and `makemigrations --check --dry-run` passed. The previous
687-test full regression and 26-test normal-hashing run were not rerun in this review.

Historical finding, subsequently fixed by the correction above: render the three owner
forms with synthetic objects and parse each widget's `aria-describedby` ID references
against the rendered IDs. Period review is missing `period_reason_helptext`;
order recovery is missing `id_order_id_helptext`; outage resolution is missing
`id_reason_helptext`, `id_incident_started_at_helptext`,
`id_service_restored_at_helptext`, `id_customer_acknowledged_at_helptext` and
`id_acknowledgement_reference_helptext`. The custom help-text wrappers need matching
IDs. Add regression coverage for unbound and invalid forms, unique IDs when multiple
claim forms appear, and links to actual help/error elements. These HTML-only probes
made no database writes or provider requests; they are not a visual browser test.

The next owner rehearsal must use an isolated synthetic database, not enable drafts
or manufacture duplicate payments in production. Check desktop/narrow mobile widths,
keyboard focus, labels/help/errors, long provider/evidence references, empty and
review states, stale submissions and unchanged financial evidence. Owner acceptance
is still pending. P3 must separately reconcile customer payment prompts and reminders
with monthly ledger/hold/count/extension state before configured activation.

## Late/duplicate-capture containment (P2b.3b, gated)

`schemes.tests.test_instalment_capture_boundaries` tests same-payment redelivery versus
different-payment capture, retained original credit/rate/allocation, account-scoped
online/cash/timing guards, delayed on-time delivery, expired timing review, late capture
after cash replacement, confirmation of an in-flight replacement during review/pause,
transient-event retry, mode/order isolation, owner queue/provider links and customer
availability. A two-capture race must yield one credit and one retained provider review.
The order-recovery suite also checks the hold/owner queue for captures that arrived
before their order identity was linked. These use synthetic gated agreements and no
provider network. Schema remains at 0029; no historical backfill or real refund.

See STATUS.md for final validation evidence. Tests establish local containment, not
owner/mobile approval, verified refund completion, configured activation, CI or release
acceptance. Unresolved captures and structural integrity are separate checks.

Owner acceptance, using synthetic fixtures in an isolated rehearsal database only:

- Confirm the period queue/detail shows retained additional-payment identity and the
  existing provider-reconciliation link on desktop and narrow mobile widths.
- Confirm original receipt/rate/allocation is unchanged; the customer sees a review
  hold, not a new payment prompt or a second instalment credit.
- Confirm an investigation note cannot clear a capture exception or assert a refund;
  late abandoned-order evidence remains separate from any legitimate replacement.
- Confirm ordinary same-payment redelivery is not displayed as an additional debit.

Do not create duplicate real payments, edit event status or enable configured plans
in production to rehearse these scenarios. CI and exact-image PostgreSQL 18.6
rehearsal still follow the accumulated checkpoint review.

23 October 2026: **687 full serial regression tests passed** using a test-process-only
fast password hasher; **26 focused capture/recovery tests passed with normal hashing**.
Django checks, migration consistency and whitespace checks passed. No new migration
was generated; existing migrations were exercised only in disposable local PostgreSQL
test databases. No normal local/production migration, environment edit, commit, push
or deployment was performed.

## Exact ambiguous-order identity recovery (P2b.3b partial, gated)

`schemes.tests.test_instalment_order_recovery` covers durable provider receipt/UUID
correlation, authenticated fixed-endpoint reads, mismatched/absent/provider-error
evidence, historical uncorrelated requests, response/write failures, stale evidence,
idempotent and concurrent binding, immutable/database guards and integrity checks.
Owner-only CSRF-protected UI does not expose a resumable customer checkout. Tests
distinguish identity binding from verified capture/qualification, including a capture
received before binding, explicit payment reconciliation, signed timing redelivery,
expired untouched-order abandonment and late-capture review. No provider network or
real funds are used. Forward migration preservation now extends through 0029 without
financial backfill; configured publication/enrolment remains blocked.

See STATUS.md for current validation results. Owner/mobile review, CI, exact-image
PostgreSQL 18.6 rehearsal and remaining exception acceptance are still required.

23 October 2026: **677 full serial regression tests passed** with a test-process-only
fast password hasher. **27 final focused tests passed with normal hashing** across
order recovery, payment presentation and customer contribution views, including final
desktop/mobile history link suppression and malformed provider-status handling.
Django checks, migration consistency and whitespace checks passed. Migration 0029
was exercised only on disposable local PostgreSQL test databases; no ordinary local
or production database, environment, commit, push or deployment changed.

## Bounded outage amendments (P2b.3b partial, gated)

`schemes.tests.test_instalment_outages` covers separate three-month compensation caps,
one grant per affected period, original-anchor month-end dates, preservation of original
agreements/periods/finances, current-rate payment in an appended window, strict evidence/
acknowledgement timestamps, stale submissions, idempotency, immutable/database guards,
restored/qualified-only closure and rejection of uncertain orders, missing timing,
unresolved webhooks or allocation failure. Private owner UI retains CSRF protection.
Race tests cover same-submission replay, competing proposals requiring refreshed
acknowledgement, and capture versus compensation without invented payment credit.
Actual forward-migration preservation extends through 0028, with no legacy amendment
or configuration-evidence hash change. Configured enrolment/publication remains blocked.
See STATUS.md for final run results; owner mobile/visual review and exact-image
PostgreSQL 18.6 acceptance remain pending.

23 October 2026: **661 full serial tests passed** with a test-process-only fast
password hasher; **49 final focused tests passed with normal hashing**, including the
latest selector/UI edits, outage/review/integration races and actual forward migration
through 0028. Django checks, migration consistency and whitespace checks passed.
Only disposable local PostgreSQL test databases were migrated; no ordinary local or
production database, environment, commit or push changed.

## Owner instalment investigation (P2b.3a, gated)

`schemes.tests.test_instalment_reviews` covers owner-only review, required references,
append-only/stale/idempotent evidence, stored signed timing acceptance, rejection of
conflicting/expired/missing or cross-account evidence, no financial mutation, outage
initiation holds with continued in-flight capture handling, uncertain-order notes
without release, database constraints, integrity corruption detection, private/CSRF
UI routes, duplicate owner races and outage-versus-cash serialization. Configuration
migration preservation now rehearses through 0029 without historical qualification.
No provider network or production mutation is used. Owner mobile/visual acceptance
and final exception acceptance remain pending; bounded outage remedies and exact
ambiguous-order identity recovery are now covered by the sections above.

23 October 2026: 643 full serial regression tests passed with a test-process-only fast
password hasher. The final 32-test review/integration/migration run passed with normal
hashing, including the added India-time boundary and malformed reservation-input
checks. Django checks, migration consistency and diff checks passed. Migrations ran
only on disposable local PostgreSQL databases, not the ordinary local or production DB.

## Monthly payment-service integration (P2b.2, gated)

`schemes.tests.test_instalment_payment_integration` exercises the existing service
entry points with synthetic agreements and a fake provider: reserve-before-order,
same-order resume, expired claims, callback awaiting timing, delayed webhook during
pause, duplicates, missing timing review, paid-unallocated, cash idempotency/correction/
replacement and rollback, provider-backed abandonment and late-capture review, ambiguous
order errors, interruption after a provider response, Test/mock/backdate rejection, extension-period payment and owner API
recovery followed by signed-payload replay. Separate-connection tests cover simultaneous
online requests and online-versus-showroom-cash creation. No provider network requests
or production mutations are used. An HTTP test verifies a signed captured webhook and
rejects an invalid signature without creating an event. The migration rehearsal also covers 0025-to-0026
without assigning new historical payment qualification.

Configured enrolment/publication gates remain. Outage/review-resolution UI and final
exception acceptance belong to P2b.3; policy eligibility and full settlement are not
claimed by these payment-service tests.

23 October 2026 validation: all 629 serial regression tests passed with a
test-process-only fast password hasher. A final 18-test run with normal hashing
passed the integration/race module, historical configuration migration rehearsal
through 0026 and the legacy signed-webhook transient-failure retry test. Django
system checks, migration consistency and whitespace checks passed. Only disposable
local PostgreSQL test databases were migrated; exact-image PostgreSQL 18.6 release
acceptance and production rollout remain pending.

## Instalment payment ledger foundation (P2b.1, gated)

`schemes.tests.test_instalment_payments` tests current-period reservation exclusivity
across online/cash, separate-connection races, idempotence, India-boundary deadline
capping, delayed captured-event evidence, malformed/unverified payload rejection,
missing/contradictory timing review, Test/mock exclusion, cash reversal/replacement,
database constraints, immutable model writes and projection-corruption detection.
Synthetic agreements/payments exercise internal primitives only. No real payment or
enabled configured enrolment is used. Qualification neither allocates metal nor grants
eligibility; paid-unallocated is reported separately. The configuration migration
rehearsal now also applies 0024 to 0025, preserving old agreements/contributions and
proving empty new tables. The read-only check is `check_instalment_payments`.

At the P2b.1 checkpoint, payment-path integration and exception acceptance remained
open. P2b.2 service coverage is now recorded above; P2b.3 outage/review resolution
remains open. These are separate from internal-ledger acceptance.

23 October 2026 validation: 611 full serial regression tests passed with a test-process-only
fast password hasher; 13 final focused tests passed with normal hashing, including two
additional timestamp/backfill tests and the actual schema preservation rehearsal.
The initial combined ledger/schedule run passed 24 tests. Django checks, migration-drift
and diff checks passed. All migration execution was on disposable local PostgreSQL
test databases; no ordinary local/production migration or exact-image PG18.6 acceptance.

## Monthly schedule foundation (P2a, gated)

`schemes.tests.test_instalment_schedules` covers approved policy compatibility and DB
NULL guards, anniversary/month-end/leap-day boundaries, fixed India-time half-open
windows, no-miss/two-miss/extension-limit scenarios, read-only owner previews, frozen
periods, idempotent concurrent preparation, corruption detection and preserved gates.
Fixtures create synthetic agreements directly; no real enrolment gate is patched and
no payment is sent. `check_instalment_schedules` is read-only and checks definitions
against snapshots, not payment compliance. The configuration migration test rehearses
0023→0024 preserving all old fields and calendar-configuration evidence, with no
period backfill. Monetary/metal ledgers remain unchanged by previews/preparation.

P2b.1 internal-ledger coverage is recorded above; payment integration and outage tests
remain pending. Never treat successful schedule tests as a released monthly-payment
journey or full-settlement acceptance. Browser/mobile visual acceptance is separate.

23 October 2026 evidence: 601 full serial tests passed with a test-process-only fast
password hasher; 15 final focused schedule/migration tests passed with normal hashing.
Django system, migration-drift and diff checks passed. No ordinary local or production
database migration was run. Exact-image PostgreSQL 18.6 and CI acceptance remain open.

## Configured individual terms (P1b, gated)

Run `schemes.tests.test_configured_agreements`, the configuration/governance migration
tests, `accounts.test_plan_applications` and `schemes.tests.test_enrolment_requests`,
then the full serial suite. Tests create synthetic configured accounts directly on the
disposable test database without patching publication/enrolment gates. This is not an
enabled end-to-end offer/approval test. Cover different customer-selected amounts under
one version, exact fixed/variable/step validation, every payment channel, locked reloads,
no provider order on invalid input, snapshot immutability, corrupted-term checks,
legacy-preference preservation and configured redemption refusal. Approval tests assert
the reviewed selection is passed onward without altering legacy variable agreements.
The configuration migration test also runs 0022→0023 and compares all old agreement/
plan fields, with null new references/steps. Existing financial rows are not rewritten.

P4 now adds actual publication/confirmation/enrolment/settlement service tests and
migration 0034 replaces the unconditional preparation constraint with publication proof.
Normal production/local databases and external gateways are not used by these tests.

## Preparation-only configuration foundation (P1a)

Run `schemes.tests.test_plan_configuration` and
`schemes.tests.test_plan_configuration_migration` alongside the governance tests, then
the full serial suite. Coverage includes owner/CSRF boundaries, immutable version reuse,
two-connection successor races, unknown/incompatible policies, Decimal bounds/steps,
fixed-versus-variable previews, no financial writes from previews, transactional draft
audit failure, server and database activation blocks and legacy enrolment preservation.
The actual 0021-to-0022 upgrade test compares all existing plan and agreement fields,
leaves the plan unconfigured and creates no configuration versions automatically.
`check_plan_configurations` is read-only and fails on invalid definitions, projection or
revision-evidence drift. P4 permits valid publication and agreements while still rejecting
configured agreements linked to unpublished draft terms.

These P1 tests are **not** tests of a live customer-fixed plan. Subsequent B/P4 tests
cover full-only settlement and controlled enrolment, with fake external providers.
The default-off release gate never substitutes for owner publication evidence. Before release, visually
review catalogue/create/version/preview/reuse and pinned-plan edit screens on mobile,
desktop and keyboard, and rehearse the exact image on production's PostgreSQL major.

## Owner plan builder / full-only settlement acceptance (planned)

The approved ADR-0017 policy catalogue is not implemented by current Phase A tests.
Each slice in MVP_PLAN.md must add relevant service, database, permission, template
and migration coverage before publication; these are acceptance requirements, not
claims of existing passing tests:

- Validate each permitted configuration and reject incompatible combinations in the
  service, not just the owner UI. Unknown enums/unsupported policies, incomplete numeric
  rules, cross-grade/cash conversion and a forged partial option fail closed.
- Owner-created/reused versions are immutable; no-op edits, concurrent edits, changed
  pending offers and historical snapshots remain correct. A customer cannot create or
  publish a configuration by direct POST. Deferred proposal features are absent.
- Two customers can select different bounded monthly amounts under one customer-fixed
  plan; enforce each frozen selection for Razorpay and cash. Plan-fixed and variable
  behaviour remain distinct. Test out-of-range/step/precision values and attempted edits.
- Scheduled periods cover month ends/leap years, agreed timezone, exact due/grace
  boundaries, missed periods, catch-up and extension limits. Include fully on-time,
  skipped middle month, fewer payments than required, retries, duplicate webhooks,
  late captures, reversals, paid-unallocated recovery and Test/Live separation.
- Calendar/count/both results match across selectors, payment permission, reminders,
  statements and settlement; original dates never shift silently. Required extension
  payments remain possible after the original calendar date. No accidental twelve-
  payments-in-one-week completion. Showroom pauses/outages follow approved exception rules.
- Benefits without an approved policy remain unavailable. Test qualification separately
  from redemption, caps/exclusions/rounding, projection versus earned/fulfilled amounts,
  duplicate fulfilment, reversals and missed-payment loss of an unearned benefit. No
  invented gold grams, cash refund or principal forfeiture.
- Reject every smaller/larger settlement request server-side. Full six-decimal gram
  entitlement settles despite three-decimal presentation; no residual dust. Lock and
  revalidate previews; test concurrent cash entry, provider capture, duplicate settlement
  and late payment after apparent abandonment. A full settlement closes only its agreement.
- Full-only cutover preserves prior partial-redemption records and remaining liabilities;
  contractual conflicts are identified, not silently amended. Unused cancellation is
  not a zero-quantity redemption; a zero balance after financial activity is not unused.
- Exact-image migration/rollback rehearsal and separate owner release approval remain
  necessary. Current local test totals must not be reused as acceptance for these rules.

## Plan governance and agreement provenance (A)

Run `schemes.tests.test_plan_governance` and
`schemes.tests.test_plan_governance_migration`, then the complete serial suite.
The migration test actually moves a disposable PostgreSQL test database from schemes
0020 to 0021 and compares every pre-existing agreement field, including deliberately
different historic/offer amounts; only observed display identity is added and no
accepted revision is invented. A separate-connection test serializes enrolment with
an audited edit. Verify stale-form rejection, creation audit, immutable snapshots,
admin restrictions, atomic audit failure, no-op edits, legacy labels and exact decimal
normalization. `check_plan_agreements` is a read-only rollout integrity check.

Before release, visually inspect owner plan list/add/edit and customer agreement,
statement and approved-application screens on desktop/mobile. Confirm current-offer
changes cannot rewrite old agreement names or amounts, and legacy identity is not
presented as original customer consent. Rehearse the exact CI image on the production
PostgreSQL major version; local PostgreSQL 16.1 tests are not that image rehearsal.
Early discontinuation/unused cancellation (B) still require separate implementation
and their own race, authorization, settlement and correction acceptance.

## Release rehearsal and stakeholder task protocol (22 October 2026)

Run the opt-in synthetic local drill described in PRODUCTION_DEPLOYMENT.md:

```powershell
uv --cache-dir .uv-cache run --no-sync --env-file .env python -m schemes.rehearse_workflow_release --synthetic-local
```

The drill creates a pre-conversion synthetic baseline at accounts.0006 / the current
schemes leaf / pages.0001, dumps it, restores a fresh database and applies the current
pending accounts/pages migrations. The accepted 22 October release used schemes.0020;
with configured-agreement code the seed uses schemes.0023. This older conversion drill is
not evidence of a schemes.0020-to-0021 upgrade; use the governance migration test and
an exact-image upgrade rehearsal for that change.
It compares every legacy identity/registration/enrolment and financial row before/after the
upgrade, checks INR/gold/silver separately, reads restored owner/customer/history pages and
four owner fragments, and verifies permissions/no financial writes on reads. It then exercises
changed-term rejection, renewed confirmation, idempotent coordinated approval, failed-mail
recovery, replacement invitation, activation and continuation without inventing first payment.
Five existing integrity commands must pass. CLI guards reject non-local/option-overridden
connections and unsupported arguments before creating any database. Run the guards and relevant
application/activation/audit regressions with schemes.tests.test_release_rehearsal.

This is a synthetic schema-upgrade rehearsal, not a restored production-backup exercise. It
uses Django HTTPS test-client requests with DEBUG=False and local static storage; it does not
prove the built production image, collected manifest, Caddy/edge/log-sink behavior, delivery
through Postmark, Google OAuth, sandbox capture, JS-disabled browser use or participant usability.
The earlier responsive browser evidence remains in STATUS.md; no UI changed in this drill.

A preliminary local feedback session is prepared at http://127.0.0.1:8100/ on the owner's
computer, with fictional owner/customer accounts supplied in the session hand-off. It uses the
current uncommitted source, not a released image. Record preliminary observations separately
from exact-image staging acceptance. Source fingerprint and lifecycle details are in the ignored
.uv-cache/usability-session.json, with no credentials added to canonical documentation. The
preview remains active for participant review until its stop file or eight-hour limit; emails
stay in memory, server-side external connections are blocked and Google sign-in is disabled.
Use the existing customer tasks first, then sign out and use the owner tasks. Record completed /
help needed / not completed plus confusion. On 22 October 2026 the owner reported testing
both owner and customer roles locally and being satisfied. Task-level timings, device details,
wrong-turn counts and independent customer/Tamil observations were not supplied and are not
inferred. This records local stakeholder acceptance; external staging/provider checks remain open.

To stop this session and allow its normal cleanup, run from the project directory:

```powershell
.\.venv\Scripts\python.exe -c "import json; from pathlib import Path; s=json.loads(Path('.uv-cache/usability-session.json').read_text(encoding='utf-8')); Path(s['stop_file']).write_text('stop',encoding='utf-8')"
```

Confirm PREVIEW_DATABASE_REMOVED in .uv-cache/usability-preview.log before considering cleanup
complete. This local exploratory session does not close external staging/provider acceptance.

Before participant testing, record the staging hostname, exact candidate revision/image digest,
approved sanitized backup origin/time, migration baseline/result, reviewer/date, device/browser,
feature flags and Test/provider isolation. Use synthetic accounts and fixture receipts. Do not
use live money, real identity details, or send private tokens to notes/analytics. Keep any setup
credential hand-off outside shared notes. The owner supplies approved business copy and any
Tamil reviewer; no response window, benefit or unreviewed translation may be invented.

Give these tasks without describing the menu path. Observe rather than coach; record help
needed and confusion even when the final task is completed. Sandbox workflow steps requiring
terms, credentials or financial actions are performed by the participant under the applicable
confirmation policy, not automatically by a browser agent.

| Role | Task | Acceptance evidence to record |
| --- | --- | --- |
| Prospective customer | Compare plans on a phone and choose one | Explains amount rule, exact grade and duration from the shown offer; understands application versus approval; selected preferences survive continuation. |
| Applicant | Verify email, resume progress and finish required details | Finds the current stage, next action and supplied support details; explains renewed confirmation after a material offer change. |
| Approved customer | Activate, sign in and find the approved plan | Continues to that plan; distinguishes Test checkout, future/paused availability and pending confirmation from received payment. Uses recovery guidance for expired setup access. |
| Existing customer | Find a receipt/statement, return to the plan and apply again | Finds recorded evidence and Test/practice labels; navigates back without losing customer context; held profile details are reused appropriately. |
| Customer | Explain one unresolved payment | Finds recorded status/support and understands why another payment must not be assumed necessary while confirmation is pending. |
| Owner | Start the day and find a customer/application | Uses Today readiness/exceptions, scoped search and stage counts; can return from review with the same search/filter context. |
| Owner | Review an application and changed terms | Identifies contact verification, identity evidence, agreement snapshot and need for renewed confirmation; sees one coordinated action without losing separate audit evidence. |
| Owner | Inspect financial exceptions and export payment records | Distinguishes exception records from unique payments; selected customer/method/mode/date and exported scope agree; separates real received, Test/practice and corrections. |
| Owner | Review customer privacy and documents | Finds exact-customer privacy history, review and return; understands that viewing does not contain/delete an account or change financial history. |
| Both | Recover from empty/invalid filters, a failed read and expired session | Retains usable controls and correct scope; sees readable guidance; normal navigation works with JavaScript disabled on staging. |

Use one row per observed task in the acceptance record: scenario code, role, device/browser,
completed / completed with help / not completed, elapsed time if observed, wrong turns,
misunderstanding, severity, follow-up issue and retest result. Use aggregate counts and scenario
codes, not names, emails, customer IDs, private links or payment references. Do not fill these
fields with automated-test results. Customer/owner tasks and staging-specific checks remain
unaccepted until actual observations are recorded and material confusion is resolved.

## Exact local image verification (22 October 2026)

Release CI exposed dependencies that the local environment had not scanned and one flag-
dependent fallback display assertion. The release branch fixes only certifi/Pillow/PyJWT via
uv constraints/lockfile, then reruns media/CMS/Google-auth/storage regressions (116 passed in
64.247 seconds) and funnel/public-registration/plan-application regressions (64 passed in
17.688 seconds). The funnel case explicitly runs enrolment requests off/on; the legacy access
form shares INR grouping with the plan-first form. Keep CI's full 536-test and fixable-critical
scan gates intact; use the current PR head's checks, not an earlier local result, for release.

After the owner accepted both local roles, the unchanged production Dockerfile/lockfile built
from the accepted source fingerprint. The local candidate passed the synthetic predecessor
schema seed, actual PostgreSQL dump/restore and pending upgrade in containers. The app used
its default app user with read-only root, dropped capabilities, no-new-privileges and a /tmp
tmpfs. The network was internal-only and no ports were published; all resources were removed.
Existing rehearsal selectors/services checked historical rows, independent cash/gold/silver
liabilities, old customer access, owner fragment/permission behavior, new application terms,
retry-safe approval and recoverable activation/continuation. Production static manifest lookup,
Gunicorn health/ready, health/live and hashed static HTTP responses passed. Provider journeys
used in-memory mail; a separate dummy SMTP/R2 config check is not external-provider acceptance.
See STATUS.md for source/image identity and the final full-suite result. No customer/owner UI
changed after the accepted preview, and no additional participant results are inferred.

## Workflow refinement and HTMX acceptance (22 October 2026)

Run the serial full suite, schemes.tests.test_workflow_refinement and
schemes.tests.test_audit_completion. Relevant existing
coverage includes owner_workspace, payment_presentation, in_store_cash_contributions,
metal_only_boundary, metal_views, redemptions, documents, views, reminders and accounts
activation_continuation / plan_applications / public registration and logging protections.
New regressions verify shared list/CSV scope and export exclusions, fail-closed invalid
filters, separate Live/Test totals, exact-payment/customer intersection, pending cash GET
without financial/provider effects, combined applicant search, allowlisted review return,
fragment authorization/cache/history-restore/login behavior, customer document/application
isolation, bounded histories, one primary pending-payment action and private-query redaction.
INR grouping retains two-place money/four-place rates and stored financial precision.
Remaining-audit tests cover stage counts with search/customer/type scope and linked-record
deduplication; application/payment/exception full-page/fragment parity and fallback; CSV/totals/
errors; category/order and fixed-page exceptions; scoped privacy history/review context; six
milestones, changed terms, approved snapshots, Test/live separation and a showroom-cash
correction through financial services; role-aware print navigation and Test/practice labels.
Provider/audit/financial writes are checked absent on reads.

Inspect desktop 1440x1000/mobile 390x844 in an isolated synthetic preview. Check drawer,
role links, customer sections/documents, applicant filters/review return, clear payment scope,
blocked cash entry, contact tel/autofill/month units, optional message, error focus, protected
progress, Home vs Plans, receipts/statements and status check time vs payment receipt time.
Use invalid empty forms for error inspection; do not submit terms/approvals/payments or
new credentials/Google connections. Normal full-page/GET regression requests verify fallback
without executing JavaScript. Browser checks cover partial search/pagination, focus after
replacement and status refresh. A preview-only 503 responder verifies prior-result retention
and visible retry guidance, without changing application production code or contacting a
provider. Full login recovery must replace the page, not appear inside a results panel.

Node syntax checks and Django checks/migration consistency/static dry-run are required.
The official HTMX 2.0.11 SHA-384 matches the vendored bytes and the script SRI; license is
included. Caddy validation runs locally with networking disabled, then the exact prepared
filters are exercised with a loopback responder and synthetic query/Referer/HX-Current-URL.
The accepted access record retains a masked IP, /scheme/owner/customers/?[REDACTED] and
status 200, with no fixture query/header values. Production/external-sink validation still
belongs to approved staging/release. See STATUS.md for the final counts and screenshot proof.
No claim of actual screen-reader certification, participant testing or conversion lift.
Synthetic fixture full/fragment HTML sizes: Applications 12,058/5,422 bytes; Payments
12,782/6,152 bytes; Exceptions 8,266/1,634 bytes. This measures HTML transfer size, not latency
or task completion. See STATUS.md for final regression results.

## Customer conversion Phase 2

Run `schemes.tests.test_owner_workspace`, `schemes.tests.test_views`,
`schemes.tests.test_enrolment_requests`, `schemes.tests.test_audit_exceptions` and
`accounts.test_public_registration`, followed by the serial full suite. Workspace
tests cover guest/customer/CMS denial, explicit inactive-owner denial, no-store/read-only
Today, stage ordering, failed/expired verification, unresolved request expiry,
8-item Today bounds, mixed-source 25-item pagination, fixed customer search/pagination,
all supported search identifiers, duplicate-free agreement joins, approved-identity
linkage and customer-scoped payment context. Review tests retain CSRF and changed-offer
guards, historical decisions and inactive-login wording; exception tests cover exact
payment links, context on failed retry, supported recovery links and safe unsupported
event presentation. Queue GETs must create no agreement, payment, allocation or notice.
Shared identity-screen reason fields have distinct labels/IDs; pending request reviews
hide conversion when the customer login is no longer eligible and surface that next
action instead. Existing conversion POST services retain their independent rechecks.

Inspect owner landing, Today, inbox/filtering, both review types, search/page navigation,
customer-scoped payments, recovery and related documents at 390px and desktop. Inspect
the customer dashboard/document journey to confirm owner controls do not appear. Use
fictional fixtures in a separately named local preview test database with in-memory
email and no real provider operations. Keep visual financial forms unsubmitted;
service/POST behavior is covered by regression tests. Stop the preview and remove its
database after inspection. Phase 2 adds no migration.

## Customer conversion Phase 1

Relevant suites: `pages`, `accounts.test_public_registration`,
`schemes.tests.test_payment_presentation`, `schemes.tests.test_payment_operations`
and `schemes.tests.test_razorpay`; run the full suite before handoff. New tests cover
validated/disabled selected-plan entry, private offerings, exact decimal display,
removal of unreviewed description copy, anonymous allowlisted counter contents,
HEAD/owner exclusions, disabled/failing measurement, source-record verification and
full-history first Live payment counting. Payment presentation tests cover pause,
missing rates, monthly payment/expiry, abandoned desktop/mobile history, customer
isolation, no-store/read-only status, confirmed and paid-unallocated outcomes.
Node is used by one behavior test to execute the rendered checkout JavaScript with
fake DOM/provider/network objects for lost/rejected confirmation, cancellation,
provider failure and expiry. It adds no application runtime dependency. This test
skips if Node is unavailable; require its successful local execution for Phase 1.

Inspect home/plans/application entry at 390px and desktop, including details disclosure
and disabled features. Use fictional isolated local PostgreSQL fixtures for customer
pause/history/status and owner context inspection; never create real payments just
for visual QA. The normal `.env` application database and production data are not
preview fixtures.

Use the default serial runner for release verification. A Windows `--parallel 4`
run hit duplicate seeded metal-grade data in the existing
`CheckoutExpiryMigrationTests` fixture and then could not serialize its traceback;
that attempt is not a successful full-suite result. Do not change production
settings or financial migration behavior to work around test-runner isolation.

All commands require the environment variables documented in the README and a PostgreSQL role able to create a test database.

```powershell
uv run --env-file .env python manage.py test
uv run --env-file .env python manage.py test schemes
uv run --env-file .env python manage.py check
uv run --env-file .env python manage.py makemigrations --check --dry-run
```

Authentication regressions cover closed public signup, owner-only digest-backed
customer invitations, bounded expiry and one-time acceptance, resend supersession,
provider failure/retry, direct untracked email links, token-response privacy headers,
edge/access-log exclusion, Django warning/error token redaction, case-insensitive
login-email uniqueness, login/enrolment separation, closed social signup, exact-email
customer-initiated Google linking, privileged/inactive-user rejection, no email-based
auto-linking, feature-switch containment, password fallback, callback log exclusion,
zero provider-token retention, deletion-request enumeration resistance, digest-only
one-time deletion verification, CSRF/cache/referrer/log protection, session and Google
credential revocation, owner-only review, financial-record preservation, disabled-
flag hiding, and aggregate deletion-integrity reporting.

Current regressions cover amount/frequency enforcement, failed-payment entitlement, confirmation/allocation idempotency, Razorpay mode/key matching, mode history migration, cross-mode order/callback/webhook rejection, Live checkout disclosure, readiness blocking, order/API/HMAC boundaries, duplicate callbacks and webhooks, owner-only Scheme Rate publication, publication validation/warnings, GOLD/SILVER no-rate payment blocking with unaffected CASH orders, pre-order rate locking, durable verified-metal-payment recovery, exact metal calculation, historical-rate stability, paid-unallocated recovery from the original lock, production-shaped `schemes.0009` to `0010` history backfill and blocker behavior, customer isolation, owner liability reconciliation, current-exposure rounding, India-local activity periods, eligibility status and exact 30/60/90-day boundaries, versioned cash-bonus snapshots, projection-versus-earned boundaries, eligibility cutoff, half-up bonus rounding, principal/bonus redemption allocation, redemption idempotency and precision, partial/full settlement, over-redemption prevention, denomination separation, immutable audit/reversal history, exception classification, reversal liability restoration, stable receipt numbering, unallocated-document disclosure, statement source filtering, document/export access control, CSV denomination/formula safety, and database constraints.

Mock financial tests use `override_settings` only for payment configuration. For manual testing, put `DJANGO_DEBUG=True` and `PAYMENT_GATEWAY=mock` in the ignored `.env`, sign in as the owner, and publish gold and silver rates before testing metal payments.

Razorpay tests likewise replace the HTTPS boundary with deterministic order and payment responses. They verify raw-body webhook HMAC, invalid-callback rejection, captured-payment matching, duplicate callback/webhook idempotency, mode isolation, one metal allocation, customer isolation, snapshotted Checkout expiry, expired-resume blocking, captured-after-expiry confirmation, provider order inspection, dry-run/apply abandonment, flexible-attempt isolation, replacement resume, and late-capture exception routing without using provider credentials. Keep normal development and CI on `RAZORPAY_MODE=test`. Before a controlled production cutover, run `check_razorpay_live_readiness` with mode-matched synthetic or privately injected Live configuration; the command performs no provider request and prints no secret. For an external test-mode smoke, use private test keys, expose the webhook endpoint over HTTPS, subscribe to `payment.captured`, and confirm one test payment produces one contribution benefit and one processed webhook event. Use Razorpay's documented Test Mode instruments: select Netbanking and choose **Success**, enter `success@razorpay` for UPI, or use a documented domestic test card and complete the simulated OTP page. A payment left at provider status `created` has not been authorized and must not create entitlement. The abandoned-order command does call Razorpay: run it without `--apply` first, and never treat application-side abandonment as provider cancellation.

PWA regressions verify the disabled-by-default routes, installable manifest fields,
declared PNG dimensions, worker update headers, three-item static cache allowlist,
network-only navigation behavior, non-interception of mutations/subresources, absence
of runtime response caching/background sync/IndexedDB, generic dependency-free offline
copy, and enabled/disabled document wiring. Run the focused suite with:

```powershell
uv run --env-file .env python manage.py test pages.test_pwa
```

The same suite proves that Android Digital Asset Links is 404 while disabled and,
when enabled, returns a read-only JSON statement containing only the permanent
package and reviewed Play App Signing certificate keyset at the exact well-known
path. It rejects accidental inclusion of the separately controlled upload-key
certificate.

## Manual smoke test

- With `PWA_ENABLED=False`, confirm the manifest, worker, and offline routes return 404
  and an already-installed worker/cache is removed after one successful online load
- With `PWA_ENABLED=True` over HTTPS, inspect the manifest and maskable safe area in
  browser developer tools and confirm the app is installable with the reviewed name/icon
- Inspect Cache Storage and confirm only `/offline/` and the 192/512 app icons exist
- Take the browser offline, navigate to customer/auth/payment/owner URLs, and confirm
  only the generic connection-required page appears with no cached customer data
- Attempt a form submission while offline, restore connectivity, and prove no request,
  order, contribution, rate lock, allocation, redemption, or approval was created
- Restore connectivity and confirm current server state loads; exercise worker update
  and disable/re-enable behavior without stale pages
- With `ANDROID_TWA_ASSET_LINKS_ENABLED=False`, confirm
  `/.well-known/assetlinks.json` returns 404; when enabled, confirm a direct 200 JSON
  response with no redirect and compare the package and every fingerprint byte with
  Play Console before testing a Play-signed build

- Owner login and logout
- Password-reset request renders and sends through the configured backend
- With Google disabled, confirm no social action appears and password login still works
- With a controlled Google client, connect only from an approved customer session,
  then prove Google login and the original password/reset fallbacks independently
- Attempt an unconnected/mismatched Google identity and confirm no user is created or
  disclosed; run `check_customer_google_login` and confirm zero stored social tokens
- Create a customer as owner, verify the customer chooses their own password from the
  direct owned-domain invitation link, and confirm no scheme account was created
- Resend an unused invitation, verify the old link is unavailable, and confirm an
  activated customer is directed to password reset instead
- Admin opens for a superuser
- Create a plan and customer
- Enrol the customer
- Customer login shows only that customer's schemes
- Make a cash mock contribution and confirm the cash principal/history update
- Confirm a second monthly contribution is rejected while flexible contributions can repeat
- Confirm the owner contribution list shows the payment
- Publish gold and silver Scheme Rates as the owner and confirm the append-only history and audit entry
- Attempt a large rate change and confirm the extra warning/confirmation is required
- Make gold and silver contributions and confirm gram balances/history use their locked Scheme Rates
- Start a metal checkout, publish a new rate, complete the original payment, and confirm it uses the old lock while a new checkout uses the new rate
- Confirm the owner dashboard reconciles cash principal, gold grams, and silver grams separately
- Confirm current gold/silver Scheme Rates and indicative exposures update without changing historical allocations
- Confirm contribution-today/month counts include successful payments only
- Remove all applicable rates in a disposable database and confirm metal payment/order creation is blocked while cash remains available
- Simulate an unexpected allocation exception and confirm owner retry reuses the original locked rate
- Switch to private Razorpay test credentials, create an order, complete Standard Checkout, and confirm the callback and `payment.captured` webhook still produce exactly one benefit
- Repeat the same signed webhook and confirm the contribution, balance, and allocation counts remain unchanged
- Confirm the owner eligibility view groups accounts into eligible now, days 1–30, 31–60, 61–90, later, and redeemed without overlap
- Confirm an eligible customer sees the new status while the underlying account remains open
- Record a partial cash redemption and confirm the customer and owner balances decrease while the account remains redemption eligible
- Complete the remaining cash redemption and confirm the account becomes redeemed while all contribution/redemption history remains visible
- Record gold and silver redemptions and confirm only the matching gram liability decreases
- Confirm jewellery-purchase settlement requires an invoice/reference and records the supplied notes
- Repeat a redemption submission with the same idempotency key and confirm it creates no duplicate event
- Confirm customers cannot access owner redemption actions
- Create a cash-bonus plan and confirm enrolment snapshots its policy version, percentage, and minimum duration
- Before eligibility, confirm projected bonus is visible but excluded from redeemable amount and owner liability
- At eligibility, confirm earned bonus includes only principal paid by the cutoff and post-eligibility contributions do not alter it
- Redeem cash partially and fully; confirm principal is consumed before bonus and both immutable components reconcile
- Edit a plan with an audit reason and confirm existing enrolment snapshots remain unchanged
- Confirm owner enrolment, redemption, and allocation retry actions appear with actor, timestamp, and reason in the audit log
- Create a paid-unallocated contribution or failed webhook event and confirm the owner exception queue classifies it without changing entitlement
- Reverse a redemption and confirm the original remains visible, the restored liability reconciles, and the account reopens when necessary
- Print cash and metal receipts and confirm stable references, payment references, captured rates, and six-decimal allocations
- Confirm pending/failed attempts have no receipt and paid-unallocated receipts show no invented rate or quantity
- Print each customer scheme statement and reconcile its remaining entitlement with the customer detail view
- Download owner contribution/redemption CSV exports and confirm INR, gold grams, and silver grams remain separate

The complete checklist through owner liability reconciliation was exercised over live HTTP for the MVP Alpha checkpoint. The checkpoint created its plan, customer, three enrolments, and three payments through authenticated application forms, compared liability deltas against the pre-run dashboard, and removed all disposable records afterward.

Historical Milestone 5 testing exercised the former provider-recovery path. ADR-0003
supersedes that architecture; current tests instead cover owner publication,
pre-payment locking, no-rate blocking, and retry from an existing lock.

Milestone 7 exercised owner and customer sessions over live HTTP: the owner dashboard and grouped eligibility view showed the tagged account in eligible-now, the customer saw redemption-eligible guidance, and a direct database check confirmed the account remained stored as `ACTIVE`. The temporary server and tagged records were removed afterward.

Milestone 8 exercised authenticated owner and customer request flows with CSRF enforcement against the configured PostgreSQL database. The owner recorded a partial cash settlement followed by final jewellery-purchase settlement; the account moved from eligible/open to redeemed only at zero outstanding, the customer retained contribution and redemption history with no further payment action, owner cash liability returned to its baseline, and all tagged records were removed.

The MVP Beta checkpoint exercised a real Razorpay Test Mode order over a temporary public HTTPS endpoint. Razorpay reported the ₹100 payment as captured, the signed `payment.captured` webhook was stored and processed once, and Django created one paid cash contribution. The same eligible account was then fully redeemed through the CSRF-protected owner form; its outstanding cash and the owner cash-principal liability both returned to zero. Temporary quick tunnels are development-only and their URL and webhook secret must be synchronized in the Razorpay Test Mode dashboard for each run.

Milestone 9 exercised authenticated owner/customer forms inside a rollback-only PostgreSQL transaction. The owner created a 5%/12-month plan and enrolment, the customer completed a ₹100 mock payment before eligibility, the account aged into eligibility with ₹5 earned bonus, and the owner redeemed ₹105. The immutable redemption stored ₹100 principal plus ₹5 bonus, closed the account, and returned owner cash liability exactly to its baseline; no smoke records persisted.

Milestone 10 exercised an owner workflow inside a rollback-only PostgreSQL transaction. Audited enrolment, a ₹100 completed cash redemption, and its compensating reversal produced exactly three immutable audit events; the original redemption remained, the account reopened, and the ₹100 entitlement was restored. Authenticated owner audit and exception pages returned successfully, and no tagged smoke records persisted.

Milestone 11 exercised authenticated customer and owner document reads inside a rollback-only PostgreSQL transaction. A ₹1,000 mock gold contribution produced a stable printable receipt and a scheme statement showing the captured ₹12,500/g rate and 0.080000 g entitlement; owner contribution/redemption CSV exports returned successfully with separated denomination fields. No tagged smoke records persisted.


## Customer conversion Phase 3 regression and responsive acceptance

Local acceptance on 5 October 2026 passed 494 serial full-suite tests in 444.595
seconds, then 136 focused regressions in 104.440 seconds after final refinements.
Django checks and migration consistency checks passed. The responsive inspection
below was completed and its disposable preview database/server removed.

Use local/restored PostgreSQL and run tests serially. `accounts.test_plan_applications`
covers contact-first persisted preferences, digest-bound current offer confirmation,
separate one-use verification and resumable session-gated progress, CSRF/no-cache/log
redaction, owner permissions, changed/closed offers and policies, missed start dates,
identity conflicts, database expiry, distinct audit evidence, immutable linkage and
confirmations, rollback and recorded after-commit email failures. Its PostgreSQL threads
prove two simultaneous approvals create one identity/invitation/agreement/audit and
return the same agreement. An outer rollback proves activation is not delivered.
Existing customer request tests also reject substituted duration and changed disclosure.
Privacy regressions cover the retained identity/financial graph; containment now revokes
plan progress and completion minimizes the optional application message.

Run the migration regression before the application concurrency tests. The older
invitation migration test now restores all current leaf migrations at teardown, so it
cannot leave later transactional tests using its deliberately old schema. This is test
isolation, not a production migration change. Keep the known parallel migration-fixture
limitation in mind; full regression remains serial.

Desktop (1440x1000) and mobile (390x844) acceptance uses an isolated disposable preview
PostgreSQL database, synthetic customers and in-memory email. Inspect record-driven
intake, validation preserving values, email confirmation and retained preferences,
remaining address/consent form, private-link confirmation, completed showroom-review
stage/support, owner queue waiting/attention filters, coordinated identity/plan review
and confirmation history, and the existing customer's second-plan form without contact
or address fields. Inspect approval/rejection label targets and document width/long-text
wrapping. Do not submit financial approval/payment or change credentials through browser
inspection; service/HTTP regressions verify these outcomes. Remove the preview database
and close/reset the temporary browser surfaces after acceptance.

## Customer conversion Phase 4 acceptance

Local acceptance on 5 October 2026 passed all 514 serial full-suite tests in 469.374
seconds, then all 130 focused regressions in 72.856 seconds after final refinements.
Django checks, migration consistency and whitespace checks passed. The responsive
journeys below were inspected and the isolated preview database/server removed.

Run `accounts.test_activation_continuation` with invitation/social/application,
payment-presentation/operations, owner-workspace, existing-request and privacy
regressions, then the complete serial suite. Cover linked activation to a scoped
agreement through password login, no auto-login/financial write, external destination
rejection, legacy invitations, saved variable amount with fixed-amount compatibility,
non-cacheable dashboard and agreement pages, protected expired-token recovery/CSRF,
generic unknown/ineligible results, repeated help requests, owner resend failure,
latest-only recovery queue and customer isolation. Recorded Test/practice, pending,
unallocated, closed attempts, future dates and operational pauses must produce truthful
next actions. Simulate providers; never use live transactions for these regressions.

Responsive inspection uses isolated synthetic PostgreSQL and in-memory email. Inspect
valid setup (without entering new credentials), expired setup/help, password login with
the approved agreement destination, dashboard stages/next actions, first-payment form,
pending status and owner recovery queue/detail at 390x844 and 1440x1000. Verify document
width, long text and label targets. HTTP tests verify setup/financial outcomes; do not
submit a financial transaction or new password in browser inspection. Remove the
preview database/server, reset viewport and close temporary tabs.

### Prepared Tamil customer testing (English protocol; not published translations)

Dependencies: owner-reviewed Tamil terminology and translations of plan disclosures,
consent, identity/setup instructions, support copy and payment states; a Tamil-speaking
reviewer; synthetic accounts and sandbox payments. Keep amount/grade/duration/date and
policy versions synchronized with recorded offers. Do not infer benefits or an SLA.

Ask Tamil-speaking prospective and existing customers to complete these scenarios on
their phones using a reviewed prototype/staging build, without coaching:

1. Compare offers; explain the contribution amount, exact grade, duration and what the
   application does. Choose a plan and provide contact details.
2. Verify email, resume the private link, complete remaining details and explain the
   showroom review/next action. Reconfirm a changed offer without mistaking it for an
   approved agreement.
3. Set up an approved login and find that plan's first-payment action. Explain future
   start, paused payment, Test checkout and pending confirmation/allocation correctly.
4. Recover an expired setup link; explain that the showroom issues replacement access.
   Existing customers apply again without repeating held profile details.
5. Explain why an unconnected Google identity cannot sign in, and how to connect the
   matching verified email after password login.

Record task completion, wrong turns, misunderstood terms and requested help separately
from public funnel counters. Use no contact details, private URLs, passwords, payment
references or identifiable session recordings in analytics/test notes. Acceptance:
participants can identify stage/next action and distinguish application, approved
agreement, login and verified payment; the reviewer confirms accurate financial and
consent language, mobile fit and no untranslated essential steps. Resolve observed
confusion and obtain owner language review before any translation rollout. This phase
prepares the protocol; participant testing and translation publication remain follow-up.

## Customer and owner workflow audit — 22 October 2026

Qualitative browser inspection of the committed local candidate used Chrome at
1440x1000 and 390x844 with isolated synthetic PostgreSQL, in-memory email and dummy
Razorpay Test configuration. Scope/findings, proposed organization and the optional
HTMX pilot are recorded in
[Future work](FUTURE_WORK.md#browser-workflow-audit--22-october-2026), `FW-UX-004`/`005`.
Thirty customer fixtures exercised the existing 25-record pagination: search returned
26 matching records and page two retained the query. Recorded mobile document widths
for intake, customer dashboard and owner Today were 375/375px; long stacked content
remains a usability finding. No provider/browser timing is presented as performance
evidence and no participant or conversion results are claimed.

Inspection used existing synthetic password login, GET forms/navigation/search and
the existing protected progress-access POST. It did not submit approval, payment,
rate publication, cash recording/correction, invitation resend, account deletion or
new credentials. Service-created financial fixtures were confined to the disposable
audit database. Saved screenshots include `.uv-cache/audit-customer-desktop.png`,
`audit-customer-mobile.png`, `audit-owner-today-desktop.png`,
`audit-owner-today-mobile.png`, `audit-owner-payments-mobile.png` and
`audit-progress-mobile.png` (all under `.uv-cache`). The audit server/database was
removed, viewport reset and temporary tab closed. No application code or production
configuration changed; this does not replace regression tests for a future UI/HTMX
implementation or a complete keyboard/screen-reader/accessibility acceptance run.

Expired Checkout operations regressions live in `schemes.tests.test_expired_checkouts`.
They cover shared expiry boundaries, all-mode and missing-order visibility, queue
pagination, aggregate redaction, recent/exact/grace/age/limited provider inspection,
provider errors, owner/CSRF/method guards, signed review binding/tampering/expiry,
fresh changed-provider evidence, capture during inspection and unchanged balances.
`CheckoutTimerTests` execute the wrapper with deterministic Docker/curl boundaries,
including combined failure routing, secret-URL redaction, delivery errors and missing
required heartbeat configuration. No real provider or monitor is contacted by tests.
