# MVP Plan

## Current delivery order — 9 December 2026

1. **Verify image cleanup before the next production window.** The stale
   current-image pin was corrected while preserving all prior pins. The locked
   preview found zero candidates. Confirm a successful timer run and refresh
   the current pin again after the next healthy release.
2. **Package the current app work in one review.** Include both workspaces,
   monthly windows, savings metrics, simplified settlement views and the three
   opt-in customer email settings. Review desktop and mobile with synthetic
   customers, replay the email scenarios locally, and check migrations 0064/0065
   on PostgreSQL. Run one full hosted PR gate on the final reviewed tree.
3. **Deploy the scanned main digest with the new email switches off.** Check
   recovery, migration plan, public readiness, roles, customer balances,
   payment intake and all seven timer schedules. Keep the previous image pinned.
4. **Activate and verify the emails separately.** Review a scheduled-reminder
   dry run and real-inbox delivery for an approved recipient. Then enable the
   monthly, payment-update and welcome flows individually. Continue to observe
   genuine delivery evidence in the owner log or provider, as appropriate.
5. **Use customer feedback for the next product iteration.** First candidates
   are the active monthly deadline beside the payment button and clearer
   payment outcome states. Keep the two live 22K offers as the core range.

The two overdue deletion reviews are a separate owner operation. Keep native
mobile expansion, new plan variants and paid monitoring deferred. Older dated
checklists document prior decisions and do not supersede this sequence.

## Accepted CI execution sequence — 7 December 2026

- [x] #84 full 1,601-case acceptance and protected merge `3ccab98`.
- [x] #85 publication regression fix, refreshed timings, full **1,605-case**
  acceptance (47794341954), protected merge `7921d90`.
- [x] Main 47797462008: actual proof reuse, duplicate tests skipped, actual image
  build/scan/publication and final publication gate passed. **FW-CI-002 accepted.**
- [x] Prepare Markdown-only evidence and verify prose classification locally;
  this evidence PR exercises the hosted path without a full suite/image build.
- [ ] Separately prepare the bounded single-host application/FW-PROD-011 release.

Batch local edits/affected tests, draft until final review, run one ready runtime
PR's full CI, merge normally with guarded reuse and actual image publication, then
use the approved serialized digest-pinned release. Earlier checkpoints are history.

## Current source-release acceptance — 7 December 2026

- [x] Full #84 run 47789580074: 1,601 cases exactly once, gates/image scan pass;
  protected merge `3ccab98`, clean local main, superseded #81 source retained.
- [x] Observe actual exact-tree reuse on main run 47793130423; no duplicate suite.
- [x] Diagnose unexpected publisher skip; implement explicit status conditions and
  a tested final publication gate. 23 direct / 34 Linux checks and lint pass.
- [x] Regenerate timing hints from that complete green run during this already
  necessary follow-up; discover every one of the new 1,605 cases.
- [ ] Publish the single follow-up head, pass complete hosted CI, merge normally.
- [ ] Observe actual main image build/scan/digest plus successful publication gate.
  Only then prepare the separate bounded application/host-operations release.

Main's first green reuse-only run did not publish an image and is not an accepted
deployable release. Do not deploy an invented tag or claim ADR-0019 rollout complete.

## Current timeout correction — 7 December 2026

The combined `feed242` run still timed out on shard 3. Preserve the failed evidence;
do not merge it or infer success from the other three reports. Local profiling
identified repeated PostgreSQL JIT compilation on a retained-history join.

- [x] Diagnose locally; retain password hashing and all financial/migration tests.
- [x] Limit JIT-off connections to CI checks/tests, assert database safety/Decimal
  parity and add individual-case progress output. Production is unchanged.
- [ ] Finish fresh local execution and retain/qualify any harness-only errors;
  targeted checks pass, so the remaining run may overlap one corrected hosted head.
- [ ] Require complete hosted inventory/gates, then protected merge and verify
  exact-tree main reuse plus actual main image build/scan. No deployment yet.

## Current combined validation — 7 December 2026

Original PR #84 CI failed solely because shard 3 hit the confirmed 60-minute job
limit; complete validation remains required. Owner approved proceeding with one
final hosted validation. Combine #84 source and the local CI-efficiency candidate
in the existing PR, run final local checks, then publish one head/one full run.
Do not merge the incomplete head, increase the timeout, narrow the suite, or start
a competing optimization PR. After green full inventory/gates, the approved merge
can exercise exact-tree main reuse and actual image publication. Application and
host-operations installation remain separate from source validation/merge.

- [x] Combine full #84 ancestry with CI efficiency; final 114 affected tests,
  19 direct Git/policy tests, checks/drift/lint pass; discover all 1,601 cases.
- [ ] Publish one final combined head to existing #84; require full hosted pass.
- [ ] Merge the exact accepted head and verify guarded main reuse plus actual
  main image build/scan. Keep production deployment/host-unit acceptance separate.

## CI efficiency priority — 7 December 2026

Owner requested minimum-cost development/release cycles. A separate local
`agent/ci-efficiency` candidate implements ADR-0019: complete PR validation once,
guarded identical-tree main reuse or full fallback, plus measured whole-class
placement and bounded cache/artifact/build work. Current #84 is not restarted.

- [x] Verify live repository billing category and measure actual storage/timings.
- [x] Preserve all 1,550 baseline test identities and migration/concurrency classes
  while generating duration hints from a verified complete successful run.
- [x] Implement fresh same-repository proof, artifact/parent/tree/workflow checks,
  conservative fallback and the unchanged required-gate/image-scan boundaries.
- [x] Finish local workflow/policy/runner checks: 19 direct checks including real
  shallow Git, 24 isolated Django-runner checks (one Git-only case verified above),
  complete discovery and actionlint; details in TESTING.md.
- [ ] After current #84 delivery, reconcile onto current main; approve one final
  hosted full PR validation and first proof-backed main publication acceptance.

No paid runner/provider, serving-host CI, new hosted run or production change is
authorized or performed by this local preparation. Billing savings remain unmeasured.
## Return-to-project execution order — 7 December 2026

**Approved continuation:** #83 merged as `6e08a86`; main CI/image verification is
pending. Owner reports old managed cluster permanently deleted: FW-PROD-010 and its
tracked goal are complete on that attestation plus prior verified recovery evidence.
Both legacy offers are now audited retirements; existing 14 agreements unchanged.
The next production improvement is **FW-PROD-011: bounded image retention and
pre-pull disk safeguards**, followed by release of the integrated #80/#81 owner
workflows and the refreshed daily-workflow handbook. Local affected tests/checks
pass; combined full CI and actual host-unit acceptance remain required. Root main
is clean, old edits/evidence archived and obsolete worktrees removed.

Read-only host/repository/product checks are recorded in STATUS.md. The application
and scheduled jobs are healthy; PR #83's complete CI has passed but it is unmerged.

1. Obtain the separately required #83 merge approval, reconcile reviewed source,
   and verify the resulting main CI/image. Do not redeploy merely to record a merge.
2. Reconcile/review owner plan details (#80), then its dependent registration-expiry
   work (#81), preserving current SES/single-host code and newer evidence. Validate
   the integrated head before a separately approved application-only release.
3. Review existing saved offer drafts one at a time; do not regenerate them or
   publish all four automatically. Keep legacy-plan retirement a separate audited
   decision preserving existing agreements. New benefit formulas remain conditional.
4. Continue mobile store/readiness and operational follow-ups separately. Revisit
   the elapsed 23 November managed-cluster/manual-monitoring review; neither old
   elapsed dates nor the blocked goal authorize deletion or automatic completion.

No new feature, financial write, application deployment or hosted run was performed
by this checkpoint. Preserve the seven dirty-root edits; use clean current worktrees.

## Consolidated release workflow review — 17 November 2026

Source review branch `agent/lean-release-workflow` combines the retained
`agent/lean-single-host` history with `agent/ci-cost-controls`. This is source
consolidation, not a new production application deployment or protected-main merge.
Owner-approved publication fast-forwarded existing PR #83 to `afd070d` and marked
it ready; full hosted run 44034765632 passed on `afd070d`. Current public-repository
standard-runner compute is free; storage and account-wide paid usage are separate.

- [x] Preserve both histories and resolve only the overlapping status/testing prose.
- [x] Review draft/prose/full CI scope, unchanged required gates and complete inventory.
  New source discovers 1,550 tests across 388/388/387/387-case shards; discovery
  is not full execution. Runtime/deployment/unknown changes still require the suite.
- [x] Add read-only app-release comparison; refuse database/volume/secret/flag/resource
  drift, require consistent full revision metadata and immutable image references.
- [x] Document one-generation, shared-lock app releases, explicit infrastructure
  releases, backup/rollback decisions and artifact/log cleanup bounds.
- [x] Inspect actual backup policy and repository read-only: ordinary nightly diff
  passes; time-based 14-day minimum proposed in the example, not applied live.
- [x] Complete the consolidated focused regression and record exact evidence.
  Initial run: 93/94 passed, one shell fixture blocked by the local harness's
  noexec scratch mount. Corrected infrastructure rerun: all 31 pass; final
  running-baseline guards bring this to 33;
  financial/migration/concurrency cases already passed. Twelve scope/release guards,
  nine inventory guards, Django checks and actionlint also pass (TESTING.md).
- [x] Obtain complete hosted validation before main merge/release. Scope, migration,
  deployment and image-scan checks pass; all four shards and the required `django`
  gate pass, verifying 1,550 tests with no omissions or duplicates. PR publication
  correctly skips releasing an image. Main merge and application rollout remain
  separate approval steps.
- [x] Separately approve and execute the bounded operations rollout: remove exactly
  24 unused images while retaining five protected images, and adopt time-based
  minimum 14-day backup retention in host/runtime/off-host production copies.
  Fresh encrypted differential/archive/monitor and public/financial checks pass;
  app release `a41e727` and container start times remain unchanged. Before-copies
  and existing backup sets are preserved; actual history accumulates from 16 November.
- [ ] Complete separate app/provider-secret and media recovery custody follow-up.
  Retention adoption does not prove these recovery paths or a new full restore.

## Active cost-reduction evaluation - 15 November 2026

**16 November production update:** approved cutover is complete on the existing 1 GB
host, preserving app `a41e727`. Frozen history/liabilities/exact sequences, native
restart, actual encrypted R2 recovery and a real one-time scheduled differential
backup pass. Normal timers and financial monitoring are restored. See STATUS.md and
TESTING.md. The owner explicitly chose suspension of old cluster 513047; Cloud
Manager confirms **Suspended**, stopping cluster billing. Post-suspension health,
financial checks and timers pass. Permanent deletion is deferred for owner review
on **23 November 2026**. The original goal's deletion step is not marked complete.

The following preparation narrative is historical. Its earlier approval/authority
status is superseded by the live update above; the execution checklist records
completed steps and the deferred deletion review.

Owner priority is to eliminate the managed PostgreSQL charge if the existing
1 GB application host can safely run both workloads. The single-node managed
resize is verified at application level; it is not the self-hosting cutover.
Track this bounded deployment change as **FW-PROD-010**, under
[ADR-0018](decisions/ADR-0018-small-single-host-postgresql.md).

**16 November progress:** owner approved the protected real-source rehearsal; run
4fc2e10b21 passes exact app-image reconciliation, 133 table hashes, 117 sequence
floors, schema, separate liabilities, eleven checks and restart. See TESTING.md.
Explicit manual review at 09:00/21:00 IST for seven days after migration is accepted
and implemented without hiding failures (26 focused Linux tests). External backup
alert receipt is deferred, not passed. Next: concrete host/unit/cutover review and
separate migration approval; no authority switch or deletion is authorized yet.

Final review follow-up: corrected-image real-source restore and fresh synthetic
R2 recovery pass again; 27 focused Linux guards and actual Ubuntu unit/calendars
pass. Existing app security scan is clean; corrected gosu has zero affected symbols,
with the raw version finding explicitly assessed in TESTING.md. Protected cutover
configuration/TLS and the maintenance/rollback plan are prepared. Next is the
owner's concrete cutover approval, not another external-provider signup.

**16 November owner priority:** defer new external backup-heartbeat account setup
and proceed with real-source compatibility and cutover review. It does not block
those read-only steps. Keep encrypted automated backups/WAL/recovery verification;
a reduced local-check/manual-review operating mode requires explicit acceptance of
its missed-failure risk before actual cutover. Existing financial alerts remain.

- [x] Audit actual RAM, database size, worker/job overlap and the historical OOM.
  On-host build/preflight overlap explains the earlier incident; normal-traffic
  incapacity has not been demonstrated. Continue off-host builds.
- [x] Prepare a separate candidate profile: private PostgreSQL 18, verified TLS,
  least-privileged app role, protected persistent volume, bounded resources,
  encrypted backup configuration and serialized maintenance helper.
- [x] Finish bounded baseline/candidate capacity rehearsal, financial/concurrency
  assertions, image processing, encrypted backup/PITR and restart evidence.
  One-worker peak 615.1 MiB; two-worker peak 728.1 MiB, both without swap/OOM.
  The baseline recovery-readiness race was fixed and recovery alone rechecked;
  see TESTING.md for the separate run and the remaining scope limits.
- [x] Test actual three-container limits under sustained synthetic HTTPS, serialized
  integrity jobs, real CMS multipart upload/rendition and encrypted local backup.
  331 responses; no failures/OOM/swap; financial hashes unchanged. PG max events
  at the 256 MiB cap are recorded for cache/working-set follow-up with R2. This is a
  bounded local test, not whole-VM capacity or off-host recovery acceptance.
- [x] Prepare the protected local R2 configuration with a unique evaluation prefix
  and generated encryption key. Owner reports bucket **jsk-postgres-backups**.
- [x] Validate filled credentials and perform encrypted R2 backup, archived-WAL
  retrieval and clean-volume PITR after deleting the synthetic source volume.
  Financial hashes, role access and restart pass; restore/checks 58.169s.
  Real CA bundle installed, TLS retained; nine guard tests pass. Synthetic remote
  objects and temporary credential copies cleaned; production remains managed.
- [x] Confirm Cloudflare private/public-domain settings and independent key custody.
  Backup access 200/media denial 403 are verified; anonymous S3 400 alone does not
  prove public-domain absence. On 16 November the owner confirmed Public Development
  URL disabled, Custom Domains empty and an independent protected encryption-key
  copy saved. These are owner attestations; no keys in Git/chat.
- [x] Implement the lightweight read-only backup/archive/disk/OOM/certificate
  monitor, separate per-job failure signals, shared-lock backup wrapper and
  candidate UTC/IST schedules. Twenty-one focused tests pass under isolated Linux;
  Django checks and exact shell syntax pass. No units are installed in production.
- [x] Exercise automatic R2 archival and injected archive failure/recovery locally:
  `8c8346a527` archived a new write without manual switching in 45.196s, retrieved
  it from R2, detected failure and recovered healthy. Repeated empty-volume restore/checks
  passed in 54.356s; financial hashes/access/restart and cleanup pass.
- [ ] Deferred follow-up: external failure/missed-run/recovery delivery acceptance.
  The owner accepted the explicit temporary manual alternative above. Unit/loopback
  notification tests do not prove actual operator receipt or replacement-host RTO.
  Provider-neutral delivery uses independent weekly-full and daily-backup signals;
  full jobs also satisfy daily backup, while differential jobs cannot clear weekly
  failure. No Sunday maintenance blind spot or cron-only provider feature is assumed.
  Owner budget excludes a Better Stack upgrade. Proposed alternative: four hosted
  Healthchecks.io checks within its current free quota; account/provider acceptance
  and actual alert delivery remain pending. Existing financial alerts are unchanged.
  Daily/weekly and false-200 acknowledgement handling pass 23 focused Linux tests.
- [x] Read-only actual-source inventory: PostgreSQL 18.6, 24.8 MB, verified TLS,
  standard plpgsql only, existing jsk_app ownership, no public unlogged/RLS or
  unvalidated constraints; both existing timers remain active. See STATUS/TESTING.
- [x] Protected real-source logical dump/restore rehearsal with 18.x client,
  exact live app image, rebuilt target collation indexes, schema/sequences/rows,
  canonical separate-denomination liabilities and least-privileged role checks.
  Source host clients are 16.15; source/target libc versions differ (2.42/2.36).
- [x] Review the concrete source/destination, extension/role compatibility,
  exact-row and denomination baselines, maintenance window and forward-safe
  rollback; obtain separate production cutover approval.
- [x] Perform controlled migration, compare history/liabilities, verify payments,
  timers, media and a fresh off-host recovery. Observe before separately approving
  managed-cluster deletion. The local database is authoritative after cutover;
  the retained managed copy is stale and must not receive new application traffic.

  Update: the local database became authoritative on 16 November after all frozen
  checks and independent recovery passed. The managed copy is now stale, even if
  retained/suspended. A real scheduled differential cycle passed at 04:12:30 IST.
- [x] Obtain and execute the separate owner decision to suspend managed cluster
  513047. Cloud Manager confirms Suspended; post-action checks pass.
- [ ] Review permanent deletion on 23 November 2026, with separate owner approval.
  The owner chose to retain the suspended source during initial observation.

**Next execution order:** real-source rehearsal -> minimal operating controls and
approved maintenance/rollback plan -> controlled cutover -> fresh R2 recovery plus
one scheduled backup cycle -> separately approved managed-cluster deletion.
New external backup-alert setup is deferred follow-up, not a new-subscription gate.
Do not silently disable the current helper's required heartbeat delivery or label a
local-only check as external acceptance; any temporary manual mode must be wired,
tested and explicitly approved before its use. Readiness is not cutover approval.

This work neither activates PR #83's full hosted CI nor provisions paid resources.
Existing financial/product work is unchanged. The current lab is synthetic and
cannot prove full-host capacity, production R2 durability or migration acceptance.

## Owner builder v1 release contract (approved 24 October 2026)

**Current product checkpoint - 30 October 2026:** owner requested the complete
recommended range as independently reviewable unpublished drafts. Plan 4 flexible
22K is reused; plan 5 customer-choice monthly 22K, plan 6 monthly INR purchase
savings and plan 7 flexible silver are now saved, all inactive/unlisted with no
publication revision or agreement. Proposed contribution bounds are INR 150-100,000.
Monthly families use customer-fixed amounts, 12 months AND 12 calendar-month
payments, three replacements then review. INR proposes a 5% purchase-only bonus
capped at INR 3,000, conditional on schedule qualification and actual fulfilment.
These are concrete review proposals, not commercial approval or a new financial
formula. No existing offer/contract/payment changed. Next is owner review and
individual publication/cutover through the existing controls; no builder code or
deployment is needed merely to publish a supported reviewed draft. See STATUS.md.

**Owner plan management follow-up - 30 October 2026:** approved customer-facing
names are applied: **Monthly Gold Savings (22K)** remains published; **Flexible
Gold Savings (22K)** remains an unpublished draft. Existing agreement snapshots
and economic terms are unchanged. New local `FW-UX-007` owner detail workspace
shows plan-scoped agreements/customers, applications, rules, visibility and revision
history; CI/review/deployment are still required. Existing legacy plans remain
active pending an explicit replacement/cutover decision; retirement will not migrate
or close their agreements. This work adds no benefit formula or financial workflow.

**Approved onboarding direction — Google-first self-service registration.** With
the new flag disabled, public intake creates an application. A first-time plan applicant verifies their
email and confirms details, then waits for coordinated owner approval and a
password-setup invitation. The proposed separation gives the person a login after
email verification. Return them to their chosen offer, where they can supply any
showroom details, confirm the current published terms, submit a request and track it.
Use the existing authenticated agreement-review workflow where possible. The owner
reviews the customer and offer, and only that approval creates the agreement.
Payment remains subject to the approved agreement and normal payment controls.

Show **Continue with Google** first and **Continue with email** alongside it.
For a new Google registration, validate the provider identity server-side and
bind it to the stable Google subject. Use an app-issued verification link when
Google cannot vouch for current control of the email. Use the existing verified
account and recovery path for a matching login or invitation. An email match
alone cannot link accounts or move agreement history. Block inactive, erased and
privileged identities from public registration and preserve pending applications
on their original workflow.

Gate self-service registration separately from public offer listing, existing
sign-in and owner approval. Test both registration methods, existing-account
linking and recovery, repeated submissions and stale terms, and the return to
the chosen offer on mobile. Verify that registration and request submission
create no agreement, rate lock or payment order. Verify that owner approval
creates one agreement against the customer-confirmed terms and that a retry
returns the same record. After a controlled live walkthrough, enable signup for
the normal public catalogue without a per-offer restriction. Compare signup-to-
request completion, time to request, owner review steps and support requests.

**Current product step - 30 October 2026:** owner authorized preparing one new
offer after accepting the deployed presentation. **Plan 4 / FLEX22K-ANYTIME** and
configuration **2/v1** now exist in production, inactive/unlisted and without a
publication revision. Proposed INR 150-100,000 variable contributions reuse legacy
`fsp` bounds for review; 22K only, optional payments, anytime full settlement with
positive verified grams, no bonus and no partial/cash withdrawal. No existing
agreement/publication or financial record changed. Review these actual proposed
terms before publication; another builder or VA formula is not needed. See STATUS.md.

**Current engineering item - 29 October 2026:** owner authorized `FW-UX-006` while
the first published offer is observed. Local branch `agent/denomination-aware-offers`
now contains denomination-aware shared copy, comparable facts, public per-offer
explanations and GET-only Decimal illustrations derived from recorded policy.
No plan rules, agreements or production settings changed. The user-authorized
engineering visual/copy review now passes at desktop/390px/320px and both themes,
including keyboard, examples and errors. Five presentation findings were corrected;
99 local regression tests pass. See TESTING.md. PR #78 full hosted CI passed on
`216ba56` and merged as `b20241a` with an identical tree. Main CI/image publication,
isolated exact-image rehearsal and controlled production rollout now pass; release
`b20241a` is live with unchanged financial snapshots and existing offer/flags.
The owner accepted the deployed Savings Plans presentation on 30 October. Next
is one reviewed differentiated offer using supported rules; proposed amount limits,
eligibility and commercial terms still need offer-specific confirmation before
publication. Operating observation continues independently. The earlier automation interruption was resolved
through a fresh valid native-browser observation, with no safety bypass.
Do not treat this as approval to list INR offers or advertise a gold-value VA waiver.

**Current acceptance checkpoint - 29 October 2026:** the owner's test-customer
enrolment is verified. Agreement **JSK-958ABDE4 / ID 14** is ACTIVE, pinned to offer
revision **2** and configuration **1/v1**: INR 5,000 fixed, GOLD_22K_916, 12-month
minimum AND 12 qualifying calendar-month payments. Customer disclosure/owner
decision evidence and one enrolment audit are retained. All 15 periods validate
(12 original plus three ordinary replacements); first window ends before
1 November 2026 and duration floor is 29 October 2027. Zero contributions/orders,
allocations or principal receipts were created. Only the agreement, request and
period models changed; other 43 compared model snapshots, legacy offers and
liabilities match. Eight integrity commands pass. **Controlled activation and
first-enrolment acceptance are complete. Next is bounded operating observation.**
Recommend 29 October-5 November before the next retrospective, with no scheduled
automation or required payment. Inbox delivery was not independently rechecked.

**Earlier activation checkpoint - 29 October 2026:** owner approved the first
offer unchanged and authorized intake/publication. `CONFIGURED_PLANS_ENABLED=True`
is live on the same tested `8f3ba5a` image. Plan **3 / MC22K-5000-12M** is published
and listed, configuration **1/v1**, immutable publication revision **2 / ID 2**,
audit **118**. Public listing/application CTA, HTTPS health and integrity checks
pass. All 46 compared scheme-model snapshots, legacy offers, 13 existing agreements
and liabilities are unchanged; configured agreements remain zero. No rebuild,
migration, customer enrolment or payment was needed for activation. **Next is one
genuine customer enrolment and frozen-contract verification, with no payment required.**
See STATUS.md and PRODUCTION_DEPLOYMENT.md for the protected production evidence.

**Earlier disabled-first deployment checkpoint:** current-head normal CI `40799459905` passed
all 1,492 tests, inventory verification, checks and container security gate. Final
release review completed and PR #77 merged as `8f3ba5a`, with the tested tree
unchanged. Main CI `40818256991` passed and published digest `e9c126344938846b0e991644958265804317417636305447e364d99d10b75834`.
Its isolated PostgreSQL 18.6 upgrade, financial/history dump-restore, guarded downgrade,
forward reapplication and actual application health rehearsal passed. Owner
laptop/Android/email acceptance and readiness engineering are complete. The owner
confirmed **29 October 2026 10:00 AM IST** recovery-point availability and approved
the exact rollout. Release `8f3ba5a` is now deployed: all 39 migrations applied,
original financial-history hashes/balances match, web/HTTPS and builder integrity
checks pass, and previous payment controls are restored. Configured intake remains
explicitly disabled, with no configured offers/agreements created. Remaining:
separately approve controlled configured-offer activation. Both operational timers
were restored and verified active with future runs scheduled.
Three pre-existing overdue deletion reviews need owner follow-up; both old/new images
report them with no structural deletion errors. Detailed evidence is in TESTING.md
and PRODUCTION_DEPLOYMENT.md.

### CI spending priority — 31 October 2026

Before additional application/evidence merges, owner authorised CI cost controls:
verify budget enforcement, avoid full suites for pure prose/draft work, profile the
actual slow tests, and cache Docker layers. Keep all application/financial/migration/
concurrency tests for ready runtime changes, unchanged `django`/`container` required
gate names, and full merged-code validation before image publication. Drafts with
deferred full validation must not receive release approval. See FW-CI-002 and
TESTING.md; no new paid full run has been initiated by this work. Existing SES
observation, applicant decisions and privacy obligations remain separate work.

### Current execution priority — 29 October 2026

The builder is deployed, the first approved offer is published and one customer
enrolment is verified; **operating observation is next**. Do not restart completed engineering/CI/device acceptance
or expand this release to match every competitor. The market review below records
knowledge and backlog, not new product promises or activation approval. This current
sequence and the release checkpoint above supersede outstanding-release wording in
the older dated implementation/evidence sections, which remain historical evidence.

| Order | Work | Completion boundary |
| --- | --- | --- |
| Done | Document research and reconcile priorities | Sources, compatibility, design observations and conditional gaps recorded here and in FUTURE_WORK.md. |
| Done | Prepare and review one real configuration and draft through the owner interface | Owner accepted configuration 1/v1 and plan 3 unchanged: fixed INR 5,000, 22K only, calendar-month completion plus duration, no benefit, full-only settlement. This does not remove INR/benefit capabilities from the delivered builder. |
| Done | Approved activation and publication of only the reviewed offer | Global configured intake enabled; plan 3 listed with immutable revision 2/audit 118. The two legacy offers, financial history and rights are unchanged. No other configured offer exists. |
| Done | First customer enrolment and frozen-contract verification | JSK-958ABDE4, revision 2/configuration 1/v1, correct amount/grade/count/duration/periods and consent; one audit, no financial side effects. Customer reports enrolment success; inbox delivery not independently rechecked. |
| Now | Observe operation before adding another offer/workstream | Recommend seven calendar days, 29 October-5 November. Record application/review friction and misunderstandings, not invented conversion uplift. Handle actual payments through existing verification/escalation procedures; no payment is required solely for this check. No automatic review was scheduled. |
| Owner-authorized engineering follow-up | FW-UX-006, local presentation candidate during observation | Shared copy, comparable facts and illustrations implemented; engineering visual/copy review and 99 local tests pass. Finish owner commercial-copy/CMS acceptance, hosted CI and deployment before claiming production acceptance. Observation is a recommendation, not a prohibition on authorized engineering. |
| Separate owner operations | Promptly triage the three overdue deletion reviews | Inspect retained requests, balances/holds and next action individually; no bulk closure, erased history or silent balance change. A discovered financial/privacy hold is handled on its own evidence. |

**30 October backlog sequence:** PR #80 CI passed. Finish and release the separate
FW-AUTH-006 audited standalone-registration expiry action before closing the three
expired unverified requests. Keep the verified application for a factual owner
approve/reject decision. For privacy, first review the already-minimized retention
case; then review the contained case and the awaiting-settlement case with open
legacy agreements. Record only established local/external findings and justified
retention/follow-up dates after recent owner authentication. No automatic erasure,
bulk approval or fictional agreement settlement is part of this sequence.

**Conditional gates, not a blanket new release:** before any INR purchase-credit
offer is publicly listed, correct shared metal-only marketing/refund copy
(`FW-UX-006`). Before advertising another benefit formula, tier, day deadline or
product restriction, implement and accept that exact workflow (`FW-PLAN-009`,
with early-exit tiers in `FW-PRICE-002`). These do not block an offer using supported
rules and accurate existing disclosures. If a defect affects the chosen metal
offer, fix it before publication; do not waive it for speed.

Keep one engineering delivery item active after the pilot. Broader calculators,
comparison polish, new financial variants, mandates, gifts, online jewellery
checkout and customer-authored configurations are not parallel launch requirements.
Existing operational checks/incident response continue. Prior budget, rotation and
staging deferrals remain; this plan neither starts another email-provider migration
nor closes separate legal/accounting/monitoring work by assertion.

**Earlier first-draft preparation checkpoint — 29 October:** configuration 1/v1; plan 3,
`MC22K-5000-12M`, **22K Monthly Jewellery Savings**. Owner UI preparation/validation
passed; plan is inactive/unlisted with zero agreements. Existing offers remain
active/listed (10 and 3 agreements). Proposed terms are showroom-fixed INR 5,000,
GOLD_22K_916 only, duration 12 months AND 12 qualifying calendar-month payments,
joining month counts, one qualifying payment per period, no extra grace/catch-up,
three ordinary replacements then review, no bonus/discount, full-only settlement
and no post-cutoff collection. Exact-grade early discontinuation retains customer
authorization, reconciliation and no voluntary cash conversion. Internal review
notes distinguish this from approval. No flag or financial workflow was changed.
Read-only origin/host verification and the financial check passed. The real owner
publication review now loads and reports only the disabled intake gate; its
Publish action is disabled. A transient browser 502/525 recovered on a GET reload,
without changing TLS/proxy/application settings; the cause is not established.

- [x] Prepare one genuine inactive draft using the owner UI and validate its policy.
- [x] Owner accepts or amends the actual amount, monthly obligation, period/count,
  duration, no-benefit and full-exit terms. The older FMS-001 plan is a frequency
  ceiling/date-based agreement; this new draft requires actual qualifying instalments.
- [x] Check server-generated draft/offer facts and read-only publication readiness:
  matching v1, 22K only, full duration/count/monthly/exit boundaries, zero agreements,
  inactive/unlisted, disabled flag as sole application blocker, financial check green.
- [x] Obtain owner acceptance of customer-facing terms and explicit configured
  intake/publication approval; use the existing controlled activation runbook.
- [x] Enable intake and publish only this reviewed offer; verify public listing,
  immutable revision/audit, health and unchanged financial records/liabilities.
- [x] Verify one user-completed enrolment without requiring a payment: agreement
  JSK-958ABDE4; frozen terms, consent, audit, periods and no-financial-side-effect
  checks pass. Existing rights and versions remain unchanged.
- [ ] Observe initial operation and review practical friction before selecting the
  next single offer/improvement; recommended observation ends 5 November 2026.

**29 October CI priority:** the owner asked to optimize CI before the next release
run. Runs `40783890107` (PR) and `40783885495` (duplicate push) were intentionally
cancelled. FW-CI-001 now implements four isolated serial test shards with complete
inventory verification and timing artifacts, retaining the required Django/container
and image publication gates. Local discovery includes all 1,483 application tests
plus nine CI infrastructure cases. The first optimized hosted run completed with
one outdated recovery assertion and seven cascading schema-leak errors, reproduced
locally. Test-only repairs passed the exact nine-case failing order and 31 API
regressions; a successful new-head full run and final-image review remain required. Cancellation of the two earlier duplicate runs was intentional.

**29 October follow-up:** the owner confirmed the representative physical Android
customer check as "All checked and usable". The temporary review's retained-history
assertion and cleanup passed. A subsequently reported translucent light dropdown
was corrected and visually verified at mobile/desktop widths. The bounded readiness
implementation is now under regression: accept validated schema-2 policies, preserve
schema-1 interpretation and distinguish existing rights from the default-off intake
switch. The owner also requested a read-only historical average acquisition cost
on metal agreement pages. Its exact-grade, allocation-weighted definition is in
DOMAIN_RULES.md; it changes no balance, rate or settlement formula. New application
changes require their own tests/CI and final-image evidence before release. The prior
`6c5034b` pass and Android acceptance are not a production activation instruction.

**28 October scope addition:** the owner requested production catalogue housekeeping:
archive unused drafts/configurations and retire plans with offer/customer history,
without deleting retained terms or changing agreements. This is tracked on
`agent/plan-archive-retirement`, separately from integration CI for `8f18263`.
It also corrects the owner plan comparison to one eight-cell row per plan. All 84
affected tests and Django/migration checks passed; Chrome verified draft creation,
archive/history and responsive table scrolling. Full CI on the integrated feature
is still required; existing CI on `8f18263` cannot attest to this later feature.

**28 October review checkpoint:** owner handbook Edition 4 now documents the current
independent preparation path and the complete owner journey, including INR original-source
refunds and a guided full-settlement example. Two isolated INR browser cases passed;
the owner confirmed premature completion refusal on Android and arrival/readability
of all four authorized test emails. Operator/device acceptance and activation remain
incomplete. The full remote run's six failures were
reproduced as missing synthetic webhook configuration in two test classes; the fixture
fix passes the 63-case isolated regression batch and still requires a fresh full CI pass.
See STATUS.md and TESTING.md
for exact evidence and the remaining sequence.

Deliver one coherent owner-builder production activation, rather than activating
the currently supported subset first. Develop, review and test in small increments
behind `CONFIGURED_PLANS_ENABLED=False`; a completed development step or merged PR
is not production acceptance. Existing production workflows continue unchanged.
This supersedes earlier recommendations to release the subset after its next review.

The target is all explicitly agreed **compatible** combinations, not an arbitrary
rules engine. Scope approval does not approve an unspecified financial formula,
remove the separate INR/provider/business approval boundary, or make a family ready.
Use the existing FW-PLAN items; do not create further numbered micro-milestones.

### Approved acceptance matrix and remaining implementation

| Target family/capability | Implemented scope | Remaining release acceptance |
| --- | --- | --- |
| Exact-grade metal, optional contributions, duration eligibility | Local amount variants, duration rules and full settlement | Complete normal/early closure and provider-exception acceptance. Preserve historical agreements. |
| Exact-grade metal, required monthly contributions | Approved amount/count/duration variants; collection/review; gated full closure, full return and explicitly approved VA replacement | Complete presentation and lifecycle/provider-exception acceptance. |
| Flexible anytime metal (`FW-PLAN-007`) | Positive-verified-principal eligibility without invented maturity; gated full settlement, full return and approved VA replacement | Complete late-payment/lifecycle acceptance and consistent offers/reminders. No partial withdrawals. |
| INR purchase credit | Gated principal, collection, eligibility, benefit-aware disposition/return, approved-benefit replacement, principal statements and privacy retention | Owner confirmed product terms/accounting/provider suitability and source-specific refund procedure on 27 October (ADR-0017). Complete presentation, operational refund and end-to-end acceptance before publication. Do not reuse legacy CASH promises by implication. |
| Defined benefits (`FW-PLAN-005`, `FW-PRICE-002`) | Immutable terms, qualification/calculation, retained award, invoice/return and explicit approval consumed atomically by a replacement invoice | Complete presentation and lifecycle acceptance without automatic re-spending or erasure of earned rights/principal. |
| Cross-family owner builder (`FW-PLAN-003/004/006`) | Approved compatibility matrix, versioned policies, gated collection, both application journeys and owner/outage review integration | Complete eligibility/benefit/reminder/closure paths and consistent public/owner presentation. Unsupported combinations remain unavailable; normal CI and one coherent activation are still pending. |

### Single completion checklist

Status reconciled on 27 October 2026: a checked **implementation** item below means
local code and affected synthetic-service tests exist. It does not mean normal CI,
operational acceptance, publication or activation has passed. The release evidence
table below is the current remaining-work list; dated increment notes retain their
historical meaning and are not fresh instructions to reimplement completed work.

- [x] Approve one coherent owner-builder v1 activation with incremental gated development.
- [x] Draft a concrete compatibility matrix, timing defaults, INR settlement and benefit vocabulary for owner review in ADR-0017 (24 October; proposal, not contract approval).
- [x] Owner approved the detailed matrix/timing, INR settlement approach and benefit types in ADR-0017, including one manual final settlement with unused-principal refund, no partial redemption and no replacement credit. External publication approvals and usable refund-route evidence remain required.
- [x] Implement typed compatibility validation and fail-closed operational support checks without altering existing persisted configuration evidence. This is the contract foundation, not new financial-workflow completion.
- [x] Persist independent duration/count/benefit fields under policy schema 2 (0036), preserving schema-1 evidence, append-only version semantics and preparation-only runtime gates. Legacy editor stays schema 1; schema-2 inspection is read-only. Verification is recorded in STATUS.md/TESTING.md.
- [x] Scope-review/checkpoint accumulated local work before widening financial implementation (`84115be`, 24 October). Separate dropdown styling and nested worktrees remain outside the checkpoint. This is a local WIP checkpoint, not exhaustive code review, clean CI or release acceptance.
- [x] Implement separate INR entitlement/full-settlement primitives under the approved manual-fulfilment contract, without enabling public INR offers prematurely. Local implementation through 0051 is present; operational/release acceptance remains open below.
  - Local principal foundation (0037): distinct `INR_CREDIT` denomination, immutable source-linked receipts, full evidenced cash-entry corrections, separate principal reads and fail-closed diagnostics. Pure invoice/refund/top-up arithmetic is covered; it does not fulfil or close anything.
  - Local manual disposition foundation (0038): one immutable full-principal proposal, source-specific manual refund legs, jewellery handover/top-up evidence, remaining liability and completion-linked closure. Supports optional/calendar/no-benefit synthetic INR contracts only; actual fulfilment is owner-attested evidence, not an API-verified refund. No public workflow is enabled.
  - Local correction foundation (0039): void an entirely unfulfilled proposal, or record all fulfilled portions returned in full atomically. Retain original proposals/fulfilments/completions; restore only principal, keep the agreement contained and require fresh customer authorization/signed preview for a replacement full disposition. Partial/staged returns are not enabled. Verification is tracked in STATUS.md/TESTING.md.
  - Schema-2 contract integration: read-only resolution retains independent duration/count, amount choices, exact metal or INR denomination and benefit terms. Migration 0040 adds versioned account storage with explicit eligibility/count snapshots, nullable duration/date for count-only/anytime, and database shape constraints. Frozen-contract diagnostics use the pinned revision, not the current offer. Legacy rows keep their old dates/minimum duration and receive no invented count. This is not enrolment/payment activation; schedule, eligibility and benefit execution remain unfinished.
  - Independent schedule prerequisite: read-only construction uses required count, not duration, for original periods; preserves calendar/anniversary anchors; adds only approved ordinary replacements; and creates no obligations for optional ceilings. Benefit-only schedules do not extend principal maturity.
  - Internal schema-2 schedule/attribution integration (25 October): complete periods can be persisted atomically/idempotently before any contribution. Verified receipt/capture attribution uses the frozen required count independently of duration, with existing timing, review and correction evidence. This is tested on synthetic contracts, not accepted-enrolment or payment-entry activation. Owner investigation/outage amendment services explicitly remain closed for schema 2 until integrated; eligibility and benefit execution remain pending.
  - Gated owner-enrolment orchestration (25 October): the existing enrolment service now resolves schema-2 denomination and frozen independent terms from the locked offer, retains its publication revision, and commits account/schedule/audit together. Duration overrides are refused; count-only/anytime retain null maturity. Tests simulate only operational readiness to exercise the future path; real readiness/publication/model gates still reject schema 2. This is not public request/form/email integration or activation.
  - Verified-source INR integration (0041, 25 October): atomic captured-event principal/instalment hooks with constrained system provenance, owner cash-receipt hooks and full source-correction integration. Duplicate captures cannot create duplicate principal; timing review never discards verified funds. Collection and new-payment eligibility remain gated; callback-only principal and INR API recovery are not enabled.
  - Gated independent payment entry (0042, 25 October): server-date/amount/count/duration checks, optional calendar/anniversary cash ceilings, rate-free INR global payment controls, atomic actual cash receipt/principal/audit and required-monthly online creation/resumption. The contribution frequency retains ONCE_PER_PERIOD rather than pretending it is a calendar month. Existing metal flows remain separate. Optional online creation is explicitly blocked pending durable order-intent/recovery support; callback/API recovery remains pending. This is not collection activation or full policy-family acceptance.
  - Optional online order integration (0043, 26 October): separate immutable pre-I/O request and response/recovery binding, same-attempt resumption, unresolved-attempt containment and owner-authenticated exact identity recovery. No artificial instalments, financial credit, refreshed deadline or automatic refund; recovered orders are reconciliation-only. Runtime readiness stays closed. This is service-level integration, not owner/customer recovery-interface or full collection acceptance.
  - Callback/API principal integration (0044, 26 October): immutable minimal authenticated capture observations, separate from signed webhook timing. Callback HMAC plus exact Live API capture and owner preview/apply recovery commit source confirmation/principal together. Retries retain the original receipt source; later signed capture can supply monthly timing without double credit. Migration reversal preserves retained API evidence. Runtime gates stay closed; verification is tracked in STATUS.md/TESTING.md.
  - Collection-matrix regression checkpoint (26 October): eight new service-level tests cover 120 first-payment combinations across the five approved families, plus benefit-schedule misses, replacements, correction and delayed/ambiguous capture timing. The combined 70-test collection/entry/ledger/enrolment/API run passed. This validates collection behaviour on synthetic contracts, not benefit awards, completed settlement, full normal CI or activation. No runtime/schema change was needed.
  - Gated request/form/email integration (0045, 26 October): versioned requests pin the reviewed configuration, publication revision and offer digest. Duration/count and INR/exact-grade denomination remain independent. Signed forms reject stale terms; owner conversion preserves the requested contract atomically, and messages render frozen rules rather than legacy twelve-month/metal assumptions. Existing requests stay schema 1; rollback refuses to discard version-2 evidence. Operational publication/model gates remain closed. Local verification is recorded in STATUS.md/TESTING.md; this is not release acceptance.
  - Gated registration-first application integration (accounts 0009, 26 October): versioned append-only confirmations retain the published revision and independent terms. INR has no grade; count-only/anytime have no invented duration. Contact/verification/completion create no financial account; owner approval creates identity, exact agreement, required schedule and invitation atomically. Stale or changed-denomination offers require fresh consent. Legacy confirmation JSON remains untouched; migration guards refuse unversioned independent consent or reversal over new evidence. Local verification is recorded in STATUS.md/TESTING.md; publication/readiness gates remain closed.
  - Gated owner review/outage integration (26 October; no migration): exact verified timing, notes and holds retain existing evidence semantics. Acknowledged compensation uses frozen required count, original period basis and the policy's ordinary replacement allowance, not duration. INR reconciliation checks its own source ledger. Benefit schedules retain principal maturity and cannot override a post-duration payment cutoff. The three-period cap, future-window requirement, reconciliation, idempotency and account-lock serialization remain. Readiness still blocks writes; no benefit or eligibility is granted.
  - Independent eligibility progress (26 October; no migration): all five approved families have a current-evidence read. Count-only completes on final verification/attribution; duration-AND-count retains the later duration/final-period boundary; anytime needs verified positive principal. Missed benefit-only instalments do not postpone principal maturity or imply an award. Real-source INR/metal checks, reversals, unresolved exposure and outage holds remain separate. Accepted dispositions are not fresh spendable rights; reads do not mutate account dates/status. Legacy reminders explicitly exclude schema 2. This is not settlement authorization, completed presentation or activation.
  - Benefit qualification/calculation (26 October; no migration): unawarded progress distinguishes normal eligibility from required benefit schedules, ordinary replacement preservation from explicit loss-of-unearned-benefit rules, and acknowledged compensation from free credit. INR previews use verified net qualifying receipts, never grams/top-ups/legacy CASH bonus. VA monetary value requires invoice-charge evidence. Pure capped percentage formulas return versioned once-to-paise HALF_UP calculations. This creates no award or fulfilment and cannot remove previously earned benefits; uncertain and accepted-disposition histories remain review-only.
  - Retained benefit award foundation (0046, 26 October): one immutable purchase-bonus amount or VA right retains the pinned contract, exact source/qualification/outage evidence and calculation version. Owner-only signed previews, locked revalidation, idempotency and database uniqueness prevent stale/duplicate awards. Current-offer changes cannot rewrite history; subsequent source/correction/closure changes require review, not revocation or principal deduction. No automatic trigger, invoice spending or settlement activation is enabled. Rollback refuses existing award evidence.
  - Invoice benefit foundation (0047, 26 October): one immutable invoice application links the retained award to actual full-principal jewellery handover, with explicit gross/net invoice and VA-charge evidence. Owner-bound short-lived previews, locked source revalidation and database uniqueness prevent stale/duplicate consumption. Linked full-return evidence permits only a complete append-only benefit reversal; original records survive and returned benefits remain review-only. These records never alter principal, grams or refunds. An insufficient invoice cannot silently forfeit the unused bonus. Existing benefit-bearing settlement entry points remain blocked: atomic orchestration and lifecycle acceptance are still required. No owner/public UI or activation is supplied.
  - Independent metal settlement integration (26 October; no migration): closure-scoped evaluation preserves the public closure-pending barrier and independently determines normal/early first full disposition. Exact principal, retained/reused VA right, actual invoice benefit and closure commit together. Linked complete returns reverse principal/benefit together and contain the agreement. Missing unearned benefits do not forfeit principal; stale sources and payment/outage holds reject settlement. Existing schema-1 paths remain separate; returned/replacement histories stay blocked. Operational gates remain closed; synthetic real-service verification is tracked in TESTING.md.
  - Independent INR settlement integration (26 October; no migration): separate gated first-disposition preview uses closure-scoped eligibility across the five approved families. Proposal retains/reuses an award but reduces no liability; its split uses the exact net invoice after bonus/VA. Actual jewellery handover and benefit consumption commit together, original-source refund legs remain separate, and completion waits for all principal. Full return atomically restores principal and reverses invoice benefit; void retains unconsumed rights. Existing narrow foundation proofs remain separate; new independent replacement histories remain blocked. Read-only INR/closure diagnostics check the linked lifecycle. Synthetic service verification is recorded in TESTING.md, not release acceptance.
  - Gated replacement integration (26 October; no migration): complete predecessor void/full-return evidence and unchanged original source/qualification proof permit a linked replacement when no benefit has been consumed. Supports principal-only INR/metal and retained unconsumed INR awards. Fresh signed previews, customer authorization and invoice references are required; normal/early basis does not improve merely through time spent correcting. Original gross provider refunds still limit refund capacity. Account containment and one-successor serialization remain. Consumed/reversed benefit invoices stay blocked pending explicit reapplication history; the one-invoice constraint is not weakened.
  - Returned-benefit review foundation (0048, 26 October): owner-bound signed previews retain complete original return/award/closure evidence and append-only APPROVE/HOLD decisions. Approval needs fresh customer authorization; a later hold supersedes it without rewriting history. Account-lock serialization, predecessor/sequence constraints and rollback refusal protect the evidence. Review status never authorizes invoice consumption; the one-invoice invariant and consumed-benefit replacement barrier remain. No monetary or principal mutation is supplied by this checkpoint.
  - Approved-benefit replacement integration (0049, 26 October): a retained current approval is bound into signed replacement evidence and consumed only with the actual jewellery invoice. Original invoices remain version 1; linked successors use version 2 and preserve the award's amount/right/cap. One original invoice, one successor per predecessor and one consumption per approval prevent forks. INR proposal/handovers/refunds remain distinct; superseding holds block new fulfilment without blocking evidenced void/full-return correction. Historical review/return prefixes remain valid after later settlements. Rollback refuses replacement bindings/consumption. Operational/publication gates remain closed; verification is tracked in TESTING.md.
  - Read-only statements/privacy integration (26 October; no migration): purchase-credit receipts and statements separate principal, proposals, actual fulfilments, returns and historical closure. A separate benefit history retains award/application/reversal/review facts without treating them as cash or grams. Documents omit private authority/reason fields and fail closed on invalid principal/disposition proofs. Privacy inventories retain INR/benefit chains; unknown balances are not zero, invalid evidence blocks completion, and open principal/unfulfilled rights retain support identity. Completed minimization preserves financial history/readability. Verification is tracked in TESTING.md.
  - Shared family presentation and gated date reminders (26 October; no migration): offer preparation, owner policy inspection, pinned agreements and statements reuse independent policy facts. Customer/owner agreement cards separate duration/count and INR/metal; no invented maturity or zero-gram INR balance. Duration-based reminders recheck real principal, qualifying count where required, holds and lifecycle under the account lock with both release/readiness gates intact. Count-only/anytime receive no scheduled date forecast. The owner manual distinguishes earlier editor screenshots from broader independent families. Verification is tracked in TESTING.md.
  - Independent owner preparation editor (26 October; no migration): a separate grouped schema-2 form exposes compatible accumulation/amount/obligation/period/count/duration/missed-payment/benefit choices. Preview writes nothing; explicit save reruns model and compatibility validation through the existing owner service. Earlier editor semantics stay unchanged; successors append without rewriting history. Forged schema/provenance/grace/settlement controls are rejected. Offer creation/publication and financial activation remain blocked. Verification is tracked in TESTING.md.
  - Independent draft-offer preparation (0050, 26 October): a separate storage projection preserves true duration/null and period ceilings. Owner draft creation/identity edits retain immutable configuration and revision evidence; INR has no grade offerings. Invalid policy/activation overrides and stale edits are rejected. Existing rows/revisions remain unchanged and rollback refuses independent drafts. Publication/enrolment stay blocked; verification is tracked in TESTING.md.
  - Owner metal settlement screen (27 October; no migration): explicit invoice-benefit preview, exact-quantity/benefit confirmation and atomic full-return evidence now use the existing gated services. INR accounts no longer reach a gram-based mutation form; their route is read-only pending the dedicated interface. Verification is tracked in TESTING.md.
  - Owner INR settlement screen (27 October; no migration): independent agreements now have no-write signed split previews, customer-authorized proposals, exact source-specific actual fulfilment, full completion and signed void/full-return correction forms over the existing gated services. Proposal alone reduces no liability; refunds remain outstanding until evidenced. Full return restores principal and consumed benefits atomically without reopening payments. Verification is tracked in TESTING.md.
  - Owner returned-benefit review screen (27 October; no migration): both settlement workspaces link to signed APPROVE/HOLD previews and separately confirmed append-only decisions. Original rights and balances stay unchanged; status distinguishes stale, held, approved, consumed and investigation. Fresh authorization, owner/account scope, expiry, idempotency and gates remain enforced by existing services. Verification is tracked in TESTING.md.
  - Cross-family notification acceptance review (27 October; no migration): existing request/collection/provider-exception/eligibility/full-disposition suites are mapped in TESTING.md. Event dispatch now rechecks unresolved allocation or unreversed completed redemption, account/date/shape and audience settings before SMTP. Full-return and resolved-exception notices are suppressed. INR final completion remains a separate notification gap; proposal or partial fulfilment must not be reported as full completion.
  - INR completion notifications (0051, 27 October): a distinct retained completion link feeds the existing reminder command and completion-audience switches. Current principal/fulfilment/benefit and closure evidence must be valid, with no full return; proposal or partial fulfilment never qualifies. Authenticated links and principal-only invoice/refund figures avoid metal or bonus claims. Idempotency, private recipient checks and per-family gates remain; rollback refuses retained notification evidence. Verification is tracked in TESTING.md.
  - Owner query review (27 October; no migration): real returned-settlement/reapplication GET profiling identified duplicate full-history checks. Read-only workspaces now reuse freshly validated data within that invocation; public status/balance selectors and locked mutations still revalidate independently. A subsequent one-/two-return profile loads closure sources, INR return fulfilment links and metal reversal links together without removing validation. Consumed historical authorization drift still blocks review. Fixture query budgets and combined lifecycle/provider regression evidence are tracked in TESTING.md. Query counts remain high, and deeper histories/production latency remain unaccepted.
  - Sampled owner browser/message review (27 October; no migration): synthetic read-only responses cover the builder, INR disposition stages and returned-benefit review at narrow and desktop widths. Fixes remove already-fulfilled portions from fresh INR choices, retain safe submitted retries, show readable routes and move confirmation after evidence. Captured INR completion emails preserve the principal/benefit/refund distinctions. TESTING.md records observed keyboard/layout checks; stakeholder, actual inbox and physical-device acceptance remain separate.
  - Still required: complete owner operational-screen acceptance, consolidated lifecycle/provider-exception and notification acceptance, remaining query/latency and device acceptance, normal CI and coherent release rehearsal. No public INR offer is enabled by these foundations.
- [x] Implement count-only and anytime eligibility and the agreed additional amount/schedule combinations, including consistent UI, reminders and full closure. Local gated paths and family tests exist; no automatic maturity forecast for count-only/anytime.
- [x] Implement only defined benefit policies, including qualification, actual fulfilment and append-only corrections/reversal. Local retained awards, actual invoice application, full returns and customer-authorized replacement review are present; no benefit cashout or partial redemption.
- [x] Implement verified provider-history disposition needed for closure: read-only observations, fresh owner-bound payment resolution and separate all-attempt order retirement. Ambiguity remains a hold; no owner checkbox substitutes for provider evidence. Operator containment/escalation acceptance passed on 28 October; current-head CI still applies before release.
- [x] Verify the approved representative family matrix through enrolment, online/cash payment, missed/late/duplicate handling, corrections, normal/early full settlement, unused cancellation and reversal. Current-head CI 40799459905 passed 1,492 tests, including 268 categorical compatibility shapes and 20 unmocked family/denomination/channel journeys, concurrency and legacy history. This does not claim 268 manual device journeys or every numeric variant.
- [x] Update generated agreements, public disclosures and the Edition 5 owner manual; agreed owner/laptop/Android/keyboard/email acceptance is recorded and normal CI 40799459905 passed. Final image/release acceptance remains separate.
- [x] Rehearse exact-image migrations, retained-history restore/forward recovery and financial invariants; obtain rollout approval and deploy disabled-first. Completed on 29 October for `8f3ba5a`; see the release checkpoint and production runbook. This is not configured-intake approval.
- [ ] Complete the separately approved controlled-intake sequence: one reviewed real draft, explicit flag activation, publication of only that offer and one genuine enrolment with frozen terms and no payment requirement.

Excluded from v1: customer-authored configurations (`FW-PLAN-008`), partial redemption,
arbitrary executable rules, unapproved cash-payout products and silent legacy conversion.
Arbitrary grace/catch-up choices are not automatically included; enumerate any required
variants in the accepted matrix first. No production date is promised before that scope
and its dependencies are resolved.

### Remaining release evidence — reconciled 29 October 2026

| Area | Evidence already present | Required next evidence / owner |
| --- | --- | --- |
| Family lifecycle and legacy safety | Collection matrix; independent eligibility, INR/metal settlement, corrections, replacement and concurrency suites. Normal combined CI `40670193738` passed on `6c5034b`: 1,473 tests in 14,359.871s; migrations, drift, deployment checks, static collection and container build/scan passed | Full-CI blocker cleared for this application source. Later runtime activation changes still need their own affected checks and normal CI; preserve each family's journey mapping. This does not activate publication. |
| Owner operations and provider exceptions | 28 October: 24 focused checks passed on `b2a9d62`; actual synthetic queue/cash/online forms reviewed. After guided explanation, owner confirmed the operator can follow hold/escalation, refund, evidence and final-closure decisions | Agreed four-case laptop acceptance complete. Initial operation uses recognition/containment and technical/provider escalation; independent owner mastery of every recovery screen is deferred. Full INR settlement fulfilment cannot clear a separate exception; real cases still require their actual evidence. Revisit if the material workflow changes. |
| Performance | 31 focused tests passed; four-return reads use 1,101 INR / 713 metal queries. Current `6c5034b` local image on PostgreSQL 18.6 at one CPU/768 MB: two-return medians 1.742s INR / 0.860s metal with 1.5 ms added per query; 5.854s / 3.168s at 10 ms. Complete hashes and read-only assertions passed; TESTING.md records samples and limits | Engineering + owner: accept actual device/workflow latency on the final activation candidate. This is bounded synthetic sensitivity evidence, not a load test or SLA. Keep full history and fresh mutation authority; higher latency remains a limitation. |
| Device, accessibility and messages | Current-candidate synthetic export: 16 real owner/customer screens and two captured completion emails; Chrome widths 320/390/1280, labels/error associations and light/dark text sampling. Keyboard-outline/theme-contrast corrected; laptop forms/keyboard reach checked. Owner confirmed all four test emails received/readable and premature completion refused on Android | 29 October: owner confirmed the physical Android browser check as All checked and usable on the 6c5034b runtime; final history/cleanup passed. The subsequent light dropdown fix was locally verified at mobile/desktop widths. Later material UI changes need their own appropriate checks. Full device matrix and comprehensive specialist audit are deferred; critical defects still block. Do not repeat unchanged inbox/premature-closure checks solely for ceremony. |
| INR publication and fulfilment | Owner confirmed business/accounting/provider suitability and approved original-source routes on 27 October. On 28 October, source-linked simulated fulfilment, pending refund containment and zero-outstanding closure were demonstrated; owner accepted the operator procedure | Laptop operational portion complete for `b2a9d62`. Real settlements still require actual fulfilment and customer receipt evidence; pending refunds or unsupported cash fallback cannot discharge liability. No automated refund API required. Base-candidate CI and the agreed Android check passed. Readiness checks and current-head CI 40799459905 passed. Publication still awaits final image evidence and release approval. |
| Migration and recovery | Current `6c5034b` local image passed PostgreSQL 18.6 deployed-checkout upgrade (1 test, 67.801s), configured INR/metal dump/restore, complete row/liability comparison, whole-graph 0056 refusal and eight retained-history guards with forward recovery. The fixture includes archived draft/configuration and retired-plan evidence. Exact image identity and cleanup are recorded in TESTING.md | Engineering: base-candidate normal CI passed; approve a published compatible recovery digest and reconcile final activation-image evidence before deployment. Local image compatibility is not a production rollback approval. Never delete retained evidence to force a downgrade. |
| Activation implementation | Local code now supports validated schema 2, preserves schema-1 restrictions and verifies account encoding/denomination. Publication/new intake stays default off; existing rights and reminders are independent of that switch. Unmocked 20-case family/denomination/channel journeys and the 156/64/47-case affected batches passed; 10 handbook checks passed | Former gate-only tests now exercise actual contract/source/role/fulfilment boundaries. Current-head CI 40799459905 passed; final published-image/recovery review remains. No production flag change or rollout approval is implied. |
| Production rollout | Existing digest-pinned GHCR deployment procedure | Owner + engineering: approve exact digest, current recovery point, compatible recovery image and one coherent activation. No build on the serving host. |

The first refund-resolution prerequisite is local (0052): strict read-only Live
inspection, complete bounded pagination, minimal immutable observations, persisted
owner/binding rechecks and historical entitlement detection. This creates no
resolution and clears no hold; observations are not permission to credit or settle.

The internal payment-resolution prerequisite is also local (0053): owner/evidence-bound
fresh confirmation, independent reinspection, immutable exact-payment resolution,
idempotency and a credit replay guard. It preserves event and contribution states and
does not itself change order or reservation status. A payment refund does not prove
that every attempt on the order has been accounted for.

The shared interpretation and explicit lifecycle prerequisite is now local (0054):
exact resolved capture predicates, separate fresh all-attempt order retirement,
append-only monthly release and additive settlement/benefit proof. Resolving a payment
alone leaves its pending order and reservation in place. No financial credit, benefit
or agreement closure is inferred; contradictory capture retains review.

The private owner UI is now local: retained payment inspection, exact-payment resolution,
separate all-attempt order comparison/retirement and persistent review history. GET
performs no provider I/O or writes. Explicit confirmed POST binds the owner, route and
fresh evidence; Apply rechecks independently. Credited principal has no clearance path.
The guided laptop operator acceptance is complete as recorded below. The physical
Android customer check passed on 29 October; final candidate CI/image evidence and
production approval remain pending. Independent advanced recovery training is deferred
under the agreed recognition/escalation procedure.

Current base-candidate CI, local image/recovery/latency checks and the agreed Android
customer smoke test passed. Next: finish readiness activation regression and current-head
CI, then approve final published release/recovery images.
Local synthetic browser review and the owner's
acceptance of the guided containment/refund/closure procedure are recorded in TESTING.md.
Technical tests still cover the separate payment-resolution and order-retirement
confirmations. Revisit read amplification if final measurements are unacceptable.
Inbox readability and the owner's business/provider confirmation are recorded;
the physical Android check passed on 29 October. Use this table and
TESTING.md rather than adding more numbered milestones.

The foundation?s `NOT_IMPLEMENTED` family barriers are reconciled in the current
local activation change against the accepted workflow matrix. Typed compatibility,
contract validation, source evidence and actual fulfilment checks remain mandatory.
The default-off configured intake flag still blocks new publication/enrolment; it
does not suspend rights or notices for existing accepted agreements.

**29 October readiness review (local implementation; not production activation):**
Validated schema-2 configurations now pass actual runtime readiness. Schema-1
interpretation remains restricted to its existing families, and payment entry verifies
agreement/configuration encoding and denomination. No partial-redemption or custom
rules-engine path is introduced. The independent duration/count projection stays
separate from the legacy monthly projection; callers of the wrong schedule/eligibility
helper receive an explicit validation error.

The initial unmocked 20-case integration journey passed: five accepted policy families
x INR/exact-metal x cash/verified online capture, through publication, enrolment,
eligibility and actual full settlement. The online path replays captured evidence;
INR closure refuses until jewellery and each original-source refund are evidenced.
Pausing intake does not disable existing collection, settlement or notices. The
156-case affected batch passed; the further 64-case boundary/reminder and 47-case
proof batches passed, as did all 10 updated handbook checks. Current-head normal CI 40799459905 passed; final image/recovery acceptance
remains required. An INR cash source without a recorded principal receipt
now refuses correction with a validation error and transaction rollback rather than
an uncaught lookup error. No financial constraint or source requirement was relaxed.

Publication roles, frozen revisions/consent, source/timing/duplicate holds, full-only
settlement and actual fulfilment remain enforced. Keep configured intake default off
through candidate CI and final published-image/recovery review. This bounded change
and the acquisition-cost display do not authorize a production rollout.

Publication integration audit, 28 October (local, not activation): the offer service
now distinguishes exact-metal grades from grade-free INR purchase credit, and the
owner review uses the actual publication blockers. Forty-six affected tests passed;
five-family/two-denomination publication-to-enrolment cases simulate readiness only
inside tests. The following are concrete remaining integration checks, not new scope:

| Path | Required activation treatment |
| --- | --- |
| `plan_policies.require_operational_configuration` and `require_current_payment_workflow` | Reconcile conservative schema/family/INR barriers against accepted end-to-end evidence; preserve typed contract validation and keep new-intake flag separate from existing agreement rights. |
| `selectors.get_customer_payment_availability` | Implemented locally behind unchanged readiness: reload frozen contract, use independent admission/resume rules, check live mode, uncertain/expired orders, closure, containment and denomination-aware operations. INR entry/checkout no longer requires metal rates. Existing checked checkout links can resume; stale creation forms cannot duplicate orders. Included in the 137-test pass below. |
| `SchemeAccount.effective_status` | Implemented locally using independent eligibility; remains a read-only projection, never settlement permission or stored status mutation. Legacy eligibility semantics and configured full-only route guards are retained. |
| `preview_configuration_agreement` | Explicitly rejects schema 2 and directs to the independent-policy preview, preserving legacy metal/minimum-duration assumptions even after future shared readiness changes. |
| Final integrated candidate | Run normal CI after these changes, rehearse its image/migrations/recovery and complete the outstanding operator/device acceptance before publication activation. |

The owner has accepted configuration/inactive draft preparation and the guided
laptop operational procedure, and confirmed all four test emails are readable.
Those observations do not authorize publication or replace the remaining Android,
combined-CI and final-image/release checks. The disposable
review sandbox continues to prohibit publication/enrolment writes independently of
the application release controls.

**Lean operational acceptance agreed 28 October 2026:** the handbook's
`#short-acceptance` section is the runnable procedure. One guided laptop session covers
(1) uncertain/late/different-duplicate hold recognition and escalation, (2) INR 500 /
360 jewellery / 140 cash-return evidence, (3) original-payment-method manual dashboard
refund and pending/unavailable-route containment, and (4) zero outstanding followed
by one explicit final closure with retained history. Technical synthetic cases verify
the financial guards; the responsible operator confirms understanding. No real
test payments/refunds or external customer messages are required. Add one physical
Android/TWA customer smoke test and basic keyboard/critical-screen usability checks.
Do not expand this into 268 manual journeys or every device/browser combination.
Record the exact candidate and observations; preparation alone does not close acceptance.

**Result, 28 October:** owner explicitly confirmed after the guided walkthrough that
the showroom operator can follow these decisions. The four-case laptop operational
acceptance is complete against `b2a9d62` and the recorded synthetic test/browser proof.
Android was explicitly deferred until later, before activation, and remains pending.
No real payment/refund was required or performed, and no production activation follows
automatically from this operator confirmation.

Engineering follow-up: full CI on `b2a9d62` completed 1,473 tests with one failure and
four errors. All five were reproduced in a six-case diagnostic; the reverse-guard
test's missing schema restoration caused the four later fixture errors, and the
owner table had omitted its legacy cash-bonus disclosure. Test cleanup/schema-set
verification and the historical-only disclosure were corrected without weakening
production financial/migration guards. All 53 affected reminder/correction/bonus/
catalogue tests passed in 287.446s. Fresh normal full CI then passed on `6c5034b`
(run `40670193738`, 1,473 tests in 14,359.871s). This clears that candidate's full-CI
requirement; the operator acceptance need not be repeated for this fixture/display fix.
The next acceptance is the explicitly deferred physical Android customer smoke test,
followed by coherent runtime activation review and final published-image/recovery approval.

Customer integration follow-up: 137 affected tests passed in 242.760s, including all
five families/both denominations, INR HTTP checkout, uncertain/expired attempts,
read-only status and existing Razorpay/eligibility regressions. No migration. These
specific integration defects are resolved locally; the shared readiness barrier is
still closed pending the combined release/operational evidence above. It must be
reviewed coherently, not replaced with a global flag that interrupts existing rights.

### Historical implementation boundary after contract approval

The following narrative records the earlier sequencing. INR disposition,
replacement, presentation and reminders subsequently progressed as recorded above;
use the release evidence table for current next actions.

The approved detailed matrix is in ADR-0017 under "Builder-v1 compatibility contract".
Keep the release gate disabled; approved disposition does not supply INR publication
or fulfilment evidence. Schema 2 now persists the approved independent policy dimensions
but remains preparation-only. Operational schema-1 required instalments still require
customer-fixed amounts and duration AND count. `build_instalment_windows` still derives count from agreed months;
`get_monthly_eligibility` and full-settlement proofs depend on those frozen contracts.
Changing a form choice alone is therefore insufficient.

Typed compatibility checks and backward-compatible schema-2 persistence now exist.
The 0037 principal foundation records only verified real-source receipts and
evidenced full cash-entry corrections. The 0041 integration adds atomic captured-event
and cash/correction hooks; synthetic future contracts exercise these paths in disposable
tests while actual collection and enrolment remain blocked. The 0038 manual proposal/fulfilment foundation retains pending
refund liability until recorded evidence permits one full closure, without vouchers
or automated provider refunds. The 0039 correction foundation now distinguishes an
unfulfilled void from evidenced full physical return; neither reopens contributions.
Replacement full dispositions retain their retired predecessors and require fresh authorization.
Read-only independent contract resolution and stronger INR snapshot validation are now
shared. Versioned account storage now supports independent duration/count and no-duration
agreements (0040); structural validation still neither grants eligibility nor enables
account creation. The accumulated foundation is checkpointed at `84115be`; its combined
179-test regression rerun passed after the historical-model test correction. Complete
gated schema-2 enrolment/payment integration and follow the eligibility/benefit checklist.
Inspection identified legacy count-from-duration schedule construction as an enrolment
prerequisite. Schema-2 schedule construction, atomic persistence and internal payment
attribution now exist independently. Gated owner-enrolment orchestration uses those
terms/periods atomically. Verified-source INR receipt integration now exists, and new-payment
validation, actual cash entry and required-monthly online creation are integrated behind
readiness gates. Optional online durable order creation/exact recovery now has a
separate obligation-free evidence path (0043). Callback/API-recovery principal now
has distinct immutable API evidence (0044), not fabricated signed capture timing.
Collection/benefit-schedule service-level regression now covers the approved families;
existing-customer requests and separate registration-first applications now retain
frozen independent terms through forms, confirmation, messages and exact approval.
Schema-2 owner instalment/outage review is now integrated behind readiness gates.
Independent eligibility, retained benefits and first metal full-settlement/return
orchestration now exist behind those gates. Next integrate INR final disposition and
benefits, then replacement handling and presentation/reminder/privacy acceptance.
Do not open publication or remove readiness gates as a shortcut to those workflows.
Required regression examples: January 30 short month; final qualifying payment before
period end (count-only versus both); missed payment with retained versus lost unearned
benefit; optional monthly ceiling without any debt; invoice below/equal/above full INR
credit; correction after a benefit is fulfilled; late capture during accepted closure.
Complete only the relevant checkbox with evidence; local persistence and INR primitives
do not complete the builder or permit activation of a future family.

## Jewellery savings market review (29 October 2026)

### Evidence and scope

Research/discussion requested, then approved for documentation on 29 October.
Reviewed Tanishq, Joyalukkas, Kalyan, Bhima Gold, MN Jewel Park and V Chetty
Radhakrishna Chetty against the deployed builder. Sources: public official sites,
retrievable terms/brochures and publisher app descriptions. Chrome visual inspection
covered Joyalukkas, Bhimagold, V Chetty and Tanishq; JSK's plans page and repository
templates/services were also read. No competitor account, application, payment or
authenticated app journey was created. Design observations are judgments, not
measured conversion gains or comprehensive accessibility results.

Regional, historic and channel variants differ. Recheck one identified dated
showroom contract before proposing its JSK equivalent; do not combine promotional
headlines into an invented contract. Competitor terms do not establish JSK's legal,
accounting or provider suitability. This audit authorizes no financial promise,
refund route, runtime change or activation. "Core fit" below is not exact replication.

### Published schemes versus our builder

| Offering | Public evidence | Compatibility / missing exact terms |
| --- | --- | --- |
| Tanishq Golden Harvest | Ten fixed monthly payments from INR 2,000 with INR 1,000 increments; maturity from day 300; discount rising towards 75% of one instalment at day 365; seven-day grace, lateness reductions and day-421 closure boundary. [Official terms](https://www.tanishqgoldenharvest.co.in/online/TermsandConditions). | Customer-fixed INR/monthly collection and purchase benefits fit. Exact-day rules, first-instalment benefit base, progressive discounts, grace and deadline-driven refund/voucher lifecycle do not. Equal outcomes in an ideal example are not equivalent contracts. |
| Joyalukkas Easy Gold Payment, monthly | Ten monthly advances from INR 1,000; purchase from day 300; gold MC threshold waiver and separate stone/category benefits. [Current comparison](https://www.joyalukkas.in/joyalukkas-gold-scheme). | Core INR family fits; exact waiver, category rules, due dates/default and discontinuation semantics need extensions. |
| Joyalukkas Advance Smart Gold, monthly | Ten monthly payments from INR 5,000; gold weight fixed at payment; purchase from day 300; advertised gold MC threshold of 14%. Same official comparison. | Exact-metal core fits; confirm actual purity in the accepted contract. Day boundaries, waiver basis and category benefits differ from our generic VA calculation. |
| Joyalukkas single-payment variants | Value and weight-fix plans from INR 1 lakh, purchase from day 300. Same official comparison. | Related count/amount primitives exist; a dedicated single-advance preset with precise funding/day-based maturity/benefit terms is not exposed. Do not substitute an anytime or ordinary monthly contract silently. |
| Kalyan purchase advances / Dhan Samriddhi material | Corporate disclosure describes monthly advances up to eleven months and a specified purchase period not exceeding 365 days. Separate illustrations show membership fees, invoice thresholds and alternative gold/studded benefits. [Corporate disclosure](https://www.kalyanjewellers.net/images/investors/pdf/Other/Prospectus%20Kalyan%20Jewellers%20India%20Ltd.pdf), [Dhan Samriddhi illustration](https://www.kalyanmatrimony.com/gold-saving-scheme-online). | Basic INR/monthly family fits; fees, alternative benefits and invoice/category thresholds do not. These pages are not one verified current Vellore contract. Overseas terms are not evidence of Indian scheme rules. |
| Bhimagold My Choice | Golden Key: eleven equal advances from INR 5,000, advertised no VA/MC plus promotional coin and online enrolment/redemption. Shreyas advertises a threshold waiver, Kubera a 50% eligible MC discount, Kanaka Plus a single advance. [Official catalogue](https://www.bhimagold.com/bhima-my-choice). | Multiple core families fit. Percentage-of-eligible-charges resembles current VA arithmetic with agreed scope/cap. Gifts, threshold waivers, product restrictions and online jewellery fulfilment need more work. Several full brochures were inaccessible; no complete-contract equivalence is claimed. |
| V Chetty Swarnalakshmi | Ten monthly gold-weight contributions, INR 500–10,000 in INR 500 groups; purchase in month eleven; advertised 11% VA waiver on accumulated gold, payment cutoff, holiday-rate handling and collection/refund deadlines. [Official plan](https://vchettyjewellery.com/gold-saving-scheme). | Strong core metal/amount/monthly fit. VA base, exact deadlines, holiday pricing and early-exit valuation differ. Its screenshot-assisted payment practice does not replace JSK's verified-source evidence. |
| MN Jewel Park, Vellore | Storefront/app description shows catalogue discovery, accounts, WhatsApp and digital gold/silver booking. [Vellore storefront](https://www.mnjewelparkvellore.com/), [publisher app description](https://apps.apple.com/in/app/mn-jewel-park/id6504754023). | Insufficient consistent public contractual terms to judge tenure, rates, benefits or refunds. Obtain the current brochure/in-app contract; reviews and similarly named older apps/domains cannot establish these rules. |

Bhima regional schemes are not interchangeable: the separate
[Future Gold page](https://www.thebhimajewellery.com/scheme/future-gold-scheme)
describes eleven 22K-weight payments and VA benefits; do not merge that with
Bhimagold Golden Key or older Gold Tree terms. Joyalukkas's
[Easy Gold brochure](https://cdn.joyalukkas.in/media/jas-assets/static/easy-gold-purchase-scheme.pdf)
adds payment/default, excess-purchase and collection conditions beyond the headline.
Exact rules must belong to one identified offer/version.

### Critical calculation distinction

Current `schemes/benefits.py` calculates a capped percentage of verified qualifying
INR principal for purchase bonus, or a capped percentage of evidenced eligible
invoice charges for VA discount. Percentage of charges is not a threshold waiver
expressed as a percentage of gold value. Illustrative eligible gold value INR
100,000 and eligible making/VA charges INR 15,000:

| Promise | Formula | Discount before a separate contractual cap |
| --- | --- | --- |
| 11% off eligible making charges | 15,000 x 11% | INR 1,650 |
| Waive VA up to 11% of eligible gold value | min(15,000, 100,000 x 11%) | INR 11,000 |

Likewise, percentage of one instalment, one additional instalment and percentage of
total principal differ even when ideal completion produces the same amount. Missing
or corrected payments, early closure and caps expose those differences. Do not
encode another formula through misleading copy or arbitrary owner-entered eligible
charges. Base, eligible portion, rate, cap, rounding, qualification and invoice
evidence need explicit retained rules before a new formula is advertised.

### Current capabilities and limits

Keep the implemented separation of INR versus one exact grade; showroom-fixed,
customer-fixed and compatible variable amounts; optional versus required monthly
payments; calendar versus anniversary periods; payment ceilings; duration/count/
both/anytime eligibility; missed-payment consequences; conditional benefits and
one final full settlement. Frozen revisions, verified source records, original-source
refund routes and actual-fulfilment evidence remain valuable foundations.

The **268 valid categorical combinations (104 metal, 164 INR)** hold numeric values
constant. Different amounts, durations, counts, percentages, caps and offered grades
are excluded; this is neither 268 published products nor an arbitrary rules engine.
Current restrictions include whole-month duration, zero extra grace, no bulk catch-up,
bounded replacements, one selected percentage/cap benefit and full-only settlement.
Nomination/succession, fees, combined/alternative category benefits, mandates, gifts
and ecommerce fulfilment are not supplied simply by selecting a configuration.

### Design and onboarding observations

| Reference | Useful observed pattern | Recommended JSK application |
| --- | --- | --- |
| [Tanishq landing page](https://www.tanishqgoldenharvest.co.in/) | Jewellery-goal imagery, benefit calculator, separate joining/payment/auto-debit actions | Explain paid amount and actual conditional benefit with an example; distinguish prospective and returning customers. |
| Joyalukkas comparison | Value versus weight and monthly versus single payment; comparable cards, brochures and callback help | Separate "Accumulate gold grams" and "Build jewellery purchase credit"; use the same facts/order on cards. |
| Bhimagold catalogue | Named offers, short benefit, enrolment, brochure and calculator | Publish a small understandable range, not the entire compatibility matrix. |
| V Chetty local plan | Local identity, accumulation illustration and assisted joining; assumed rates distinguished from actual future accumulation | Connect savings to jewellery and showroom help; disclose assumptions without guaranteed future grams/rates/returns. |
| [Kalyan payment portal](https://payments.kalyanjewellers.net/) | Separate existing-scheme identification/OTP front door | Discoverable payment action through JSK's existing secure account flow, without anonymous identity lookup or weaker verification. |
| MN Jewel Park storefront / publisher description | Catalogue discovery, app presence and showroom communication | Relate jewellery goals to offers without promising stock reservation/future price. Authenticated onboarding/payment was not tested. |

Keep the current plan-first request: select offer, contact/preferences, verify email,
complete details, showroom review and agreed enrolment. Conversion work does not
require bypassing owner approval or unrestricted signup. Preserve the selected plan,
progress and next action. Explain what accumulates, amount, required payments,
eligibility, benefit, exclusions and early exit. Distinguish applications from
agreements and attempts from verified payments; show showroom-only fulfilment.
Do not copy unproven "100% secure", guaranteed-return or instant-approval claims,
accept screenshots as payment authority, or hide Test mode.

### Gaps in priority order and engineering recommendation

| Priority / trigger | Gap | Recommended scope / tracking |
| --- | --- | --- |
| Before public INR listing | Shared homepage/plans introduction and generic instructions assume all contributions create metal | `FW-UX-006`: denomination-aware marketing, FAQs and refund explanation. Examples: homepage lead and plans introduction/"Before you apply". Review every shared path; INR principal is neither grams nor a voluntary cash-withdrawal product. Not a blanket blocker for accurate metal offers. |
| First post-pilot customer improvement | Comparable offer facts and personalised worked illustrations | `FW-UX-006`, approved messaging under `FW-UX-002`: read-only output from recorded policy; separate paid principal, hypothetical grams, benefit qualification/caps, taxes and purchase-time charges. No illustration becomes a rate lock or entitlement. |
| Before advertising a threshold VA waiver | Percentage-of-charges does not implement percentage-of-eligible-gold-value waiver | `FW-PLAN-009`: explicit base, eligible purchase portion, cap and retained calculation/invoice evidence. Never just rename the old formula. |
| Only for a selected offer needing it | Exact days, due-day/grace and collection expiry | `FW-PLAN-009`: agree first-payment versus agreement-start anchor, late confirmation, notices, rights and final refund/settlement behaviour. Never silently convert months to 30 days or forfeit principal. |
| Only for a selected offer needing it | Tiered benefit, early-exit slabs, product/excess-purchase/offer-stacking scope | `FW-PLAN-009`; retain early-exit schedules in existing `FW-PRICE-002`. Versioned calculations and scoping, not prose-only promises or duplicate work. |
| Later / conditional | Single-advance presets, nominees/succession, mandates and richer assistance | Fit analysis after a commercial need; reuse current primitives/verified payment boundaries first. |
| Outside this activation | Fees, gifts, online jewellery redemption/shipping and customer-authored policies | Separate business/architecture decisions and acceptance; `FW-PLAN-008` remains deferred. No partial redemption, replacement-credit wallet/voucher or platform rewrite. |

Recommended direction: operate one reviewed supported offer first, improve
denomination-aware presentation/illustrations next, and add only a specifically
selected new benefit formula afterward. A future small range can distinguish
flexible 22K, required-monthly 22K, INR purchase credit and optionally silver.
These are candidate families, not approved amounts/tenures/benefits or four parallel
launch tasks. Current execution is tracked at the top of this document; actionable
backlog is in FUTURE_WORK.md. Do not reopen the complete-builder release to clone
every competitor.

## Plan builder and agreement lifecycle (owner approved 22 October 2026)

Decision: [ADR-0017](decisions/ADR-0017-plan-agreement-governance-and-discontinuation.md).
Expanded scope: owner-configured plans first, customer-authored proposals later;
full-only redemption, including anytime plans. Do not bundle early financial closure
into an unreviewed plan-editor change. The checklist below distinguishes completed
governance from the partially implemented, not-yet-released builder.

### Progress checkpoint — 23 October 2026

**24 October approved extension — FW-PLAN-003/004:** calendar-month required
instalments and separate owner-facing obligation/period/payment-limit/eligibility/
missed-outcome controls. Preserve legacy/anniversary contracts and the release gate.
This is a supported compatibility-matrix expansion, not unrestricted combinations.

- [x] Record short-first-month, enrolment-day, India-midnight and duration-floor decisions in ADR-0017.
- [x] Implement new calendar schedules, period-aligned compensation, consistent preview/forecast/reminder dates, and explicit owner controls (migration 0035; local only).
- [x] Verify calendar cash/online attribution, delayed/boundary captures, reminders, full settlement and immutable migration; review broad regression. 844/845 broad cases passed; the sole logging-disabled runner failure passed in the final 35-test normal-logging/hashing rerun. Clean normal CI is still a release gate; see STATUS.md.
- [ ] Owner/mobile acceptance of calendar terms, short-month disclosure and new controls; CI and exact-image release rehearsal before activation.
- [x] Builder-v1 family implementation reconciled 27 October: INR purchase-credit accounting/settlement; count-only/anytime eligibility; agreed amount/schedule combinations; defined benefit qualification, loss and fulfilment are implemented behind gates. The current release-evidence table, rather than this historical implementation checkpoint, tracks the remaining acceptance and activation work.

| Work item | Implemented locally | Still required before completion |
| --- | --- | --- |
| FW-PLAN-003 / P1 | Versioned validated configurations; owner create/reuse and draft plans; customer-selected amount and agreement snapshots; shared payment validation; activation gates (P1a/P1b). | B/P4 owner/mobile review, complete configured enrolment-to-settlement acceptance, CI and exact-image release rehearsal. Not production-ready. |
| FW-PLAN-004 / P2 | Anniversary schedule; exclusive online/cash reservations; payment evidence and corrections; callback/webhook/recovery integration; owner investigation and verified timing; bounded outage amendments; exact lost-order identity recovery; late/duplicate-capture containment and owner provider-exception links; accumulated code/migration checkpoint review; owner-form help-text correction and synthetic desktop/mobile rendering smoke. | Final owner exception-scenario acceptance, CI and exact-image release acceptance. Automated refund/verified refund closure is not supplied by this step. Not complete. |
| FW-PLAN-005 / P3 | Shared monthly eligibility/progress projection; guarded customer payment actions; distinct monthly-completion reminders and locked delivery revalidation; checkpoint correction of owner date-only counts, configured redemption-form access and extension/settlement wording. | Complete B/P4 owner/mobile/email review, CI and exact-image acceptance. Benefits remain NONE; no production activation. |
| FW-PLAN-002 / B1–B3 | Configured closure/payment guards (0031), strict unused cancellation (0032) and full exact-grade jewellery settlement with contained reversal (0033), locally implemented and regression-tested. | Held provider-history disposition, legacy cutover and B4 owner/mobile/release acceptance. Publication/enrolment remains blocked. |
| FW-PLAN-006 / P4 | Controlled audited publication/withdrawal (0034), offer revision confirmation and atomic configured enrolment/schedule integration, locally implemented. | Default-off release gate remains off. Complete owner/mobile/keyboard offer-to-closure acceptance, exceptions, CI and exact-image release rehearsal. |

**Direction:** on track with the approved Django/service/append-only architecture.
Payment attribution and outage protection were already P2 requirements, not unrelated
features. However, the many subdivisions and accumulated uncommitted changes create
delivery/review risk. Use the existing P2b.3b closure checklist below instead of adding
new product scope. A checked local substep does not mean its parent milestone is done.
Validation evidence is recorded in STATUS.md. Migrations 0021–0034 remain local
development work; no release/production acceptance is implied.

**Policy decision received:** the owner delegated the outage allowance/cap choice.
ADR-0017 now selects three separate compensation months, at most one per affected
period, through explicit customer-acknowledged amendments. Continue P2b.3b within the
same fixed acceptance boundary (no new numbered subphase):

1. Preserve original contractual dates/count/amount/grade; implement only the approved
   outage remedy with evidence, customer acknowledgement, duplicate protection and
   safe hold closure. No invented grace, free credit or silent three-month-limit change.
   **Implemented locally:** migration 0028, bounded append-only amendments, owner
   acknowledgement-evidence form, reconciled-state guards, schedule/payment integrity
   checks and customer-visible amended windows. No original snapshot/hash is rewritten.
2. Recover an ambiguous provider order only from conclusive matching provider evidence;
   an empty search or owner assertion is not proof that no order/payment exists.
   **Implemented locally:** migration 0029, durable pre-request UUID/receipt, authenticated
   exact-order lookup and immutable owner binding proof. Recovered checkout stays
   reconciliation-only. No match or a legacy intent without a UUID stays held; no
   replacement, payment credit, deadline change or automatic qualification is created.
3. Reconcile late/duplicate captures without double qualification, lost funds or an
   unsafe replacement order; uncertain cases remain explicitly unresolved.
   **Implemented locally:** same-payment idempotency, different-payment review without
   overwriting the original credit, account-scoped captured-event initiation/timing
   guards, owner provider-reconciliation links and original/replacement isolation.
   Existing in-flight confirmation continues; no automatic refund or manual clear.
4. Run affected/race/full tests and integrity checks; review the accumulated local
   changes as a checkpoint before widening development. Do not claim PR/CI or commit
   acceptance until those actions actually occur.
   **Checkpoint reviewed locally:** no additional financial mutation defect identified
   in the inspected paths. Synthetic rendered-HTML probes found dangling help-text
   references in the three owner exception forms. **Corrected locally:** matching
   help IDs with five database-free regression tests; synthetic Chrome form checks
   at 390x844 and 1440x1000. Technical rendering checks do not replace the remaining
   owner exception-scenario and assistive-technology acceptance. Continue local P3
   development with configured activation still blocked; parent P2 remains incomplete.

Then proceed to P3 eligibility, B full-only settlement/closure and P4 publishable builder
acceptance, in that order. INR purchase-credit/bonus families, anytime variants and
customer-authored configurations remain deferred. New configured plans remain inactive,
unlisted and unenrollable. Existing legacy redemption behaviour is not changed by P1/P2.

### Detailed execution checklist

- [x] Preserve pending deployment documentation and user notes; start a clean feature
  branch (`agent/plan-agreement-governance`).
- [x] **A1 — Offer governance:** locked owner mutation service, reason/audit/revisions,
  stale-edit rejection, read-only admin and explicit visibility/impact explanations.
- [x] **A2 — Agreement provenance:** stable name/code and revision for new enrolments;
  legacy observed-name migration without invented historical consent or financial changes.
- [x] **A3 — Presentation:** recorded agreement/statement terms, calendar-versus-instalment
  explanation, longer-agreement policy wording and current-offer confirmation boundaries.
- [x] **A4a — Local verification:** focused/full tests, actual disposable-database
  migration and concurrency checks. See STATUS.md for evidence and scope.
- [ ] **A4b — Release acceptance:** owner visual review, PR/CI, exact-image rehearsal
  against production's PostgreSQL major version and separate approved release.
  No production mutation in development.
- [x] **Design checkpoint:** define the six policy dimensions, compatibility/publication
  boundaries, full-only settlement and deferred customer proposals in ADR-0017.
- [ ] **P1 — Configuration foundation / customer-fixed amounts (`FW-PLAN-003`):**
  typed server-validated configuration versions, owner create/reuse semantics and
  frozen selected amount at enrolment. Keep legacy behaviour explicit. Start with
  no-benefit metal configurations; do not enable incomplete families. Acceptance:
  supported amounts enforced in every payment channel, incompatible submissions fail,
  version edits never mutate existing plans/agreements, stale offers require confirmation.
  - [x] **P1a — Preparation foundation (local):** typed immutable configuration families,
    owner append/reuse, exact amount previews, audited pinned draft plans and database/
    service activation gates. Existing plans remain unconfigured. Migration 0022.
  - [x] **P1b — Individual agreement integration (local, gated):** pass the customer's confirmed fixed
    amount through every intake/owner approval path, persist configuration and operational
    snapshots, enforce in every payment channel, preserve consent/stale-offer checks and
    update integrity checks/copy. Preview-only terms are not accepted agreements.
    Activation remains blocked until B supplies full-only settlement and closure; do
    not add a DEBUG/environment bypass to offer unfinished contractual terms.
  - [ ] **P1 release acceptance:** after B/P4, rehearse the complete configured offer →
    confirmation → enrolment → both payment channels → full settlement journey. Current
    tests use synthetic configured agreements, not an enabled enrolment path. Migrations
    0021–0023, owner/mobile visual review, CI and exact-image upgrade remain unreleased.
- [ ] **P2 — Instalment obligations (`FW-PLAN-004`):** explicit period/due-window/count,
  grace/catch-up/extension policy, payment attribution and append-only corrections.
  Acceptance: one qualifying obligation credit per verified payment as configured;
  failed attempts, duplicate webhooks and Test payments do not qualify; on-time capture
  is not penalized for delayed delivery; pauses and paid-unallocated cases are explicit.
  - [x] **P2a — Approved schedule foundation (local, gated):** owner approved anniversary
    windows, zero extra grace, no bulk catch-up, three extension months, customer-fixed
    amounts, calendar AND count, no benefits, full-only settlement. Typed definitions,
    immutable period snapshots and read-only on-time/missed scenarios; migration 0024.
  - [ ] **P2b — Payment attribution and exceptions:** reserve anniversary periods across
    channels; independently verified payment-time evidence, one credit per qualifying
    payment/period, duplicate/late/reversal/outage handling and append-only corrections.
    Local confirmation time is not provider capture time. No automatic penalty or
    fabricated attribution, and no new family activation before this is accepted.
    - [x] **P2b.1 — Internal ledger foundation (local, gated):** migration 0025;
      exclusive cross-channel period claims, append-only evidence decisions, idempotent
      cash/captured-event attribution, conservative timing review, cash reversal links
      and read-only integrity check. Payment entry-point integration follows in P2b.2.
    - [x] **P2b.2 — Atomic payment-path integration (local, gated):** reserve before provider order/cash
      mutation; integrate callbacks, signed webhooks, recovery, cash and corrections;
      enforce expiry/resumption/extension rules. Release only after documented provider
      reconciliation; handle late captures without duplicating credits or losing funds.
      Migration 0026 adds durable ORDERING and AWAITING/RELEASED/RELEASED_REVIEW evidence. Actual service
      tests use synthetic agreements; this does not authorize configured enrolment.
    - [ ] **P2b.3 — Exception acceptance:** auditable outage/review resolution, owner UI,
      cross-path races and complete payment regression. A review is not a missed payment.
      - [x] **P2b.3a — Owner investigation and bounded timing resolution (local):**
        migration 0027, append-only owner evidence/reason/reference, private paginated
        workspace, stale/idempotent submissions; only already-verified same-payment
        timing within original boundaries may resolve missing evidence. Outage holds
        stop new initiation without rejecting existing captures or awarding credit.
      - [ ] **P2b.3b — Remaining exception remedies:** outage policy approved and its
        bounded acknowledged remedy/hold closure (0028) and conclusive provider-backed
        ambiguous-order identity recovery (0029) implemented locally; late/duplicate
        capture containment now guards both payment channels and owner timing acceptance.
        Final owner/mobile/checkpoint/CI/release acceptance remains open. No manual
        qualification, grace, refund-completion assertion or release bypass.
- [ ] **P3 — Eligibility and benefits (`FW-PLAN-005`):** policy-specific calendar/count/
  combined evaluation, original versus forecast dates, benefit qualification versus
  fulfilment. Require complete approved numeric benefit terms before publication.
  Acceptance: no forfeiture of paid entitlement; no unearned/duplicate awards; extension
  payments work after the original date; UI/reminders/settlement use the same policy.
  Checkpoint handoff: customer availability/next-action presentation must also respect
  monthly outage holds, occupied/reviewed periods and completed counts, and must not
  declare contributions complete solely at the original calendar date while approved
  extension payments remain due. Preserve legacy agreement behaviour explicitly.
  Local progress (23 October): shared read-only monthly count/date/forecast evaluation
  and customer availability implemented, with original dates retained. Reversal,
  pending timing/order, outage, allocation and exhaustion states remain distinct.
  Configured agreements are separated from legacy redemption buckets; legacy
  original-date reminders are suppressed for them. A distinct monthly-completion
  notice and account-locked delivery revalidation are now implemented locally (0030):
  only count-complete, allocated, review-free upcoming period ends qualify. Forecasts
  never trigger mail. Legacy semantics are preserved; stale monthly dates cannot
  replay historical qualification. Local checkpoint review found and corrected a
  date-only owner Today count and direct access to the legacy redemption form for
  configured agreements. Monthly extension wording and configured calendar status
  now distinguish progress from available settlement. Owner/mobile/email, B integration,
  CI and exact-image acceptance remain required before checking P3 off.
  Continue the B lifecycle sequence, not another policy family.
  No benefit award, configured activation or full-settlement release in this step.
- [ ] **B1 — Closure lifecycle (`FW-PLAN-002`):** explicit request, owner authorization/reason, review,
  withdrawal/rejection, contribution blocking and pending-payment resolution boundaries.
  Implemented locally for configured agreements: migration 0031, customer/owner-assisted
  requests, append-only sequenced review events, one-open/idempotent/stale-decision guards,
  private customer/owner screens and owner queue, read-only admin and integrity command.
  Acceptance blocks initiation/resumption while preserving in-flight capture, allocation
  recovery, corrections and history. Pending intent does not change payment rights.
  Only pending requests can withdraw/reject; accepted requests cannot reopen payments.
  This is not B2 cancellation or B3 settlement and does not change legacy agreements.
  Local validation is recorded in STATUS.md; owner/mobile review and release acceptance
  remain open. B2/B3 are implemented locally below; B4 acceptance remains open.
- [ ] **B2 — Unused cancellation:** prove no financial entitlement/history needing
  settlement, append cancellation evidence, retain login and records; no fake redemption.
  **Implemented locally (0032):** an active owner confirms an accepted configured
  closure with a reason, idempotency key and current sequence. Under the shared account
  lock, reject any contribution (including failed/abandoned/test/reversed), redemption,
  reservation or instalment-review/outage-resolution history. Empty scheduled periods
  are allowed. Append CANCEL and atomically mark request/agreement CANCELLED; no
  payment/redemption/refund, deletion, login change or reopening. Owner/customer UI,
  payment/progress/active-count projections and integrity checks distinguish cancellation
  from redemption. Legacy behaviour and configured activation gates remain unchanged.
  Owner/mobile and release acceptance are still open; local test evidence is in STATUS.md.
  The owner workspace now also supports direct, audited cancellation when there is
  no existing closure request. The same locked no-history proof still applies.
  The owner workspace now distinguishes expired, provably local attempts from
  issued or uncertain provider orders. The former can close with no money
  received. The latter can enter owner-started payment review.
- [ ] **B3 — Full-only normal and early settlement:** server-derived full exact-grade
  balance and supported benefit fulfilment, invoice reference, idempotency, concurrent
  payment/webhook handling and controlled reversal. Close the agreement, not the login.
  Inventory existing partial redemptions/contractual promises before cutover; preserve
  history and resolve conflicts without fabricated consent. No partial product option.
  **Implemented and verified locally (0033):** configured-only, exact-metal,
  no-benefit jewellery fulfilment after accepted closure. Owner-bound signed preview,
  full six-decimal balance, invoice, actual customer confirmation, atomic source/event
  records and duplicate/stale guards. Monthly normal eligibility requires payment count
  plus final period end; otherwise supported closure is explicitly EARLY. Reversal
  restores entitlement to CLOSURE_PENDING, not payment collection, and a fresh reviewed
  settlement is possible. Legacy partials/rights are unchanged. Failed/abandoned/Test/mock
  histories and unresolved payment/outage evidence remain held for separate disposition;
  expiry alone cannot clear provider exposure. Publication/enrolment stays blocked.
  28 focused tests passed with normal password hashing; the final 803-test regression
  passed with a test-process fast hasher. Migration preservation and concurrent full
  settlement are covered. This is not owner/mobile, legacy-cutover or release acceptance.
- [ ] **B4 — Acceptance:** customer/owner/statement presentation, financial invariants,
  access/late-capture/race tests, migration rehearsal and disabled-first approved rollout.
  Local automated checkpoint verified: nine focused tests and 201 affected regression
  tests passed. Coverage includes CSRF-protected customer request,
  owner acceptance, unused cancellation and three-of-twelve early full settlement;
  statement/invoice/basis disclosure, correction/replay and customer isolation; late
  duplicate capture retention and identical submission/reversal races. Presentation
  now distinguishes retained terms from permission to continue paying. This does not
  replace real viewport/keyboard/owner review, legacy cutover or exact-image release
  rehearsal, and does not open configured publication/enrolment.
  An isolated, loopback-only synthetic walkthrough helper and owner task protocol
  are available in TESTING.md.
  - [x] Owner confirmed the three local scenarios acceptable on 23 October 2026:
    unused cancellation, three-of-twelve early full redemption/closure, and correction
    restoring entitlement without reopening payments.
  - [ ] Additional explicit viewport/keyboard/print and exception acceptance,
    legacy/provider-history disposition and exact-image release evidence. No device
    coverage or production acceptance is inferred from the three-scenario confirmation.
  This advances local acceptance but does not complete B4 or enable configured plans.
- [ ] **P4 — Owner plan builder (`FW-PLAN-006`):** guided create/reuse, reviewable agreement
  summary and on-time/missed/early-exit scenarios, versioned publish/unpublish and audit.
  Acceptance: only end-to-end supported combinations publish; customer-fixed selection
  is distinct from free rule authoring. Verify Bootstrap/mobile/keyboard/error states.
  - [x] Local controlled publication/enrolment integration: immutable publication revision,
    default-off release flag, audited publish/withdraw, stale-offer protection, frozen
    customer-fixed amount and atomic monthly schedule. Customer copy distinguishes date
    and monthly-completion eligibility. No production activation.
  - [x] Isolated publication-to-closure review helper: two unpublished calendar/monthly
    offers, no pre-created agreement or financial history, process-only release gate,
    existing-customer request/owner enrolment journey and synthetic cash-only settlement.
    The ordinary database/environment stays unchanged; owner acceptance remains below.
  - [ ] Owner/mobile/keyboard review of the complete publication → customer confirmation
    → enrolment → payment → full closure journey; remaining B4 exceptions, CI and
    approved exact-image migration/release rehearsal. Benefits/anytime/legacy cutover stay separate.
- [ ] **P5 — Anytime variants (`FW-PLAN-007`):** separately validate variable-amount
  exact-grade plans with no minimum holding period and full-only closure. No global
  removal of existing minimum-duration constraints, no reusable wallet or cash conversion.
- [ ] **Later — Customer configuration proposals (`FW-PLAN-008`, deferred):** propose
  within the supported catalogue; owner review plus customer confirmation and normal
  enrolment. No agreement or financial effect from proposal submission. Not immediate scope.

Execution order: preserve/review A, P1, P2, P3, B, P4, then P5. Draft UI work may follow
its foundation, but publishing cannot bypass an unfinished settlement/qualification
dependency. No new business numeric grace/benefit/extension defaults are assumed;
incomplete configurations stay draft. New production INR/cash bonus families remain
separately gated. Existing date-based agreements gain no retroactive instalment duties.

## Workflow refinement and HTMX (owner approved 22 October 2026)

Follow the browser audit in `FUTURE_WORK.md` (`FW-UX-004`/`005`) in this order.
The earlier four conversion phases remain complete; this is their approved refinement.

- [x] **1. Scope, blockers and navigation.** Shared validated payment-list/export
  filters, clearly scoped totals and export exclusions; specific read-only cash-entry
  blockers before input; bounded applicant search and retained local return context;
  role-specific navigation and owner readiness links. Dependencies: current selectors,
  services and permission boundaries. Acceptance: list/export scope agrees, invalid
  filters fail closed, no GET creates financial records or calls a payment provider,
  and review navigation preserves filters without external redirects.
- [x] **2. Dashboard, forms and documents.** Compact actionable customer progress,
  clear plan/application/document destinations, owner customer sections and denser
  queues; input units/autofill, understandable stage/copy/formatting, document return
  paths and bounded history. Depends on the role navigation/scope above. Acceptance:
  no duplicated primary payment action for one plan, no mixed-grade balances, retained
  consent/snapshots and useful mobile/desktop/keyboard/error/empty-state behavior.
- [x] **3. Bounded HTMX pilot.** Enhance owner customer search/pagination using existing
  selector-backed HTML, then relevant read-only filters/status refresh where justified.
  Depends on stable full-page flows above. Acceptance: pinned local asset, normal GET
  fallback, unchanged authorization/CSRF, no private history snapshots, stale-response
  protection, visible loading/errors and session-expiry recovery. Never enhance
  consequential financial/approval/authentication actions into automatic retries.
- [x] Run appropriate focused and full serial regressions, Django/migration checks and
  inspect both roles at desktop/mobile sizes. Update architecture/domain/status/testing
  and deployment guidance. No production deployment, environment change or data change.

## Expired Checkout operations (FW-PAY-008, deployed 26 October 2026)

- [x] Add durable checkout submission/order identity and cross-tab coordination for
  existing monthly/flexible production agreements, with signed stale-form protection.
- [x] Retain uncertain create responses and audited exact owner identity recovery;
  preserve original financial terms and never renew recovered checkout.
- [x] Complete new prevention/migration regression and combined release acceptance.
- [x] Shared expired-attempt queue/count projection and privacy-safe alert counts.
- [x] Owner exact-payment inspect/confirm with bounded signed review and fresh provider check.
- [x] Expiry-aware command with exact selection, bounded inspection and backlog/error alerts.
- [x] Five-minute systemd inspection and combined heartbeat wrapper, without financial writes.
- [x] Complete isolated release regression/CI/image verification, existing Better Stack heartbeat verification/configuration,
  delivered failure/missed-run/recovery acceptance and approved production activation.

## Remaining audit work (22 October 2026)

The checked refinement batch above is not closure of the whole audit. Complete these
remaining implementation items, then record release/user acceptance separately.

- [x] Stage tabs/counts use the same scoped application selector and preserve query,
  customer and type across navigation. Count each linked plan/identity once.
- [x] Progress shows contact, verification/details, review, login and first-payment
  milestones from records. Test/practice/pending/failed/reversed records cannot complete
  a real first payment; legacy agreements must not gain invented intake history.
- [x] Owner Access/privacy shows bounded requests linked to the exact customer, with
  existing review links and unchanged privacy/permission/feature-switch boundaries.
- [x] Normalize customer document/request amounts, dates and return/cancel actions;
  retain full printable financial history and existing quantities/snapshot precision.
- [x] Extend read-only HTMX to repetitive owner application/exception/payment filters,
  keeping results, counts, customer context and CSV scope synchronized. Compare full/
  fragment payload, test authorization/privacy/fallback/invalid filters and error/focus.
  Dependencies: the existing pinned pilot and selector safeguards. No automatic POST.
- [x] Relevant regressions, full suite, checks and mobile/desktop browser inspection;
  update canonical status/backlog/architecture/testing/release notes.
- [ ] External acceptance: restored staging, actual customer/owner usability, reviewed
  Tamil/business copy where supplied and separately approved production rollout.
  Lazy-loaded history and bounded polling remain conditional follow-ups, not implicit
  requirements to close the first HTMX pilot.

## Release rehearsal and stakeholder acceptance (22 October 2026)

This follows the completed local UI work. Production approval and the explicit
separate-staging exception were subsequently given on 22 October 2026; see STATUS.md.

- [x] Add and execute an opt-in local synthetic dump/restore/upgrade drill. Dependencies:
  loopback PostgreSQL with CREATE DATABASE permission and pg_dump/pg_restore. Acceptance:
  fresh random targets only, existing application database untouched, no external providers,
  historical rows/snapshots/INR and exact-metal liabilities preserved, pending migrations
  applied, legacy access and new coordinated application/activation still work, cleanup verified.
- [x] Prepare the customer/owner task protocol and evidence fields in TESTING.md, with
  release/restore prerequisites in PRODUCTION_DEPLOYMENT.md. No invented business terms,
  support promises, participant results or translations.
- [x] Rehearse the exact CI-published merged image locally on PostgreSQL 18.6,
  matching inspected production: synthetic dump/restore, additive upgrade, historical
  invariants and owner/customer workflows passed on 22 October 2026. Validate the
  prepared proxy with the deployed Caddy digest. This does not close external staging.
- [ ] Confirm the non-production staging target, candidate image/revision and approved
  sanitized backup provenance; rehearse the exact immutable image and proxy on that target.
  Acceptance: scoped feature/configuration review, normal and enhanced browser journeys,
  disabled-JavaScript fallback, log-sink redaction, operational checks and recoverable rollback.
  Deferred to `FW-PROD-009`: owner explicitly accepted the local-rehearsal/controlled
  production alternative for release `4d92b575` on 22 October 2026; not a staging pass.
- [x] Prepare an isolated fictional local usability preview and verify both role logins and
  starting pages. Leave participant observations unaccepted until supplied; keep lifecycle/stop
  details in TESTING.md and the ignored session manifest.
- [x] Local stakeholder acceptance: on 22 October 2026 the owner reported testing both
  owner and customer roles and being satisfied. No task timings or independent participants
  are inferred from that report.
- [ ] Broader prospective/existing customer observations and reviewed Tamil testing remain
  follow-up research. Record completion, help/confusion and wrong turns when actually observed;
  Tamil work requires reviewed terminology and a Tamil-speaking reviewer.
- [x] Obtain separate production deployment/data-change approval for the concrete candidate
  `4d92b57588d0714eb2e9b48661df1878824953d0` (owner approval 22 October 2026).
  After release, measure funnel outcomes using existing aggregate measurement; local tests
  cannot establish conversion uplift.
- [x] Deploy that exact published digest to the approved Linode, apply the three reviewed
  migrations, preserve financial snapshots, verify health/access/static/redaction/integrity,
  and remove the temporary submission guard. Optional measurement remains disabled;
  subsequent owner/customer production visual acceptance is still a follow-up.

## Customer conversion redesign (approved 5 October 2026)

Implement and review each phase locally before proceeding to the next. Production
deployment and production data changes require the owner's separate approval.

- [x] **Phase 1 — Offer clarity, measurement and payment correctness.** Dependencies:
  current public-plan selectors, staged registration, payment operations and verified
  contribution records. Acceptance: compact mobile/desktop offers derive amounts,
  frequency, grades and durations from plans; selected-plan application is the primary
  public action; unreviewed investment/retirement descriptions are not public; anonymous
  aggregate measurement contains no identity, token URLs or provider references;
  first-payment counts come from server records; paused payments have no Pay/Resume
  action; abandoned attempts and uncertain checkout outcomes are truthful. Relevant
  regressions, Django checks, migration checks and desktop/mobile inspection pass.
- [x] **Phase 2 — Owner workflow.** Depends on Phase 1 measurement/status definitions.
  Acceptance: Today prioritizes verified applications and financial exceptions; customer
  search is bounded and paginated; application review and related customer screens
  retain consistent context and existing owner/CMS permissions. Test unauthorized access,
  queue ordering, search/pagination and customer isolation; inspect desktop/mobile.
  Implementation checklist:
  - [x] Today becomes the owner landing, with 8-record previews, queue counts/jump
    links, oldest financial exceptions and explicit application next actions.
  - [x] One Applications inbox combines record types with 25-record SQL pagination,
    stage/type filters and customer history through explicit approved identity links.
  - [x] Customer search is capped at 100 characters with fixed 25-record pages and
    aggregate agreement counts; historical review/payment/exception lists are bounded.
  - [x] Shared review/context displays snapshots, preferences, decisions and inline
    agreement creation; legacy URLs and service/permission/CSRF guards remain intact.
  - [x] Complete focused/full regressions, mobile/desktop inspection and release notes.
- [x] **Phase 3 — Continuous plan application.** Depends on Phase 2 workspace and revised
  ADR-0011/0012 contracts. Acceptance: plan/grade/preferences and offer evidence survive
  verification; contact details precede remaining required profile fields; protected
  verification and explicit showroom contact/terms review precede coordinated approval;
  one transactional service creates/links separate identity and agreement records with
  conflict/current-offer rechecks, renewed confirmation on material changes, concurrent
  retry safety and separate audit evidence. Notices run after commit with recoverable
  failures. Protected progress and existing-customer applications preserve historical
  records/access. Test concurrency, changed offers, retries, privacy and failure recovery;
  inspect customer and owner desktop/mobile journeys. Prepare additive migration guidance.
  Implementation checklist (in order):
  - [x] Add an additive application link and append-only offer confirmations; retain
    all historical registrations, requests and agreements without backfilling intent.
  - [x] Persist plan, exact grade and preferences at contact submission; after email
    verification collect address and explicit confirmation of current terms/start date.
  - [x] Provide expiring, session-protected progress with a separate digest-only email
    access credential, accurate stage/next action, existing showroom support and retry.
  - [x] Coordinate locked identity approval and agreement creation atomically; require
    explicit contact verification, current customer confirmation and separate evidence.
    Duplicate/concurrent approval returns one agreement; failures leave no partial login.
  - [x] Integrate owner review/queues and existing-customer requests; test legacy access,
    changed offers, permissions, privacy, rollback, concurrency and after-commit delivery.
  - [x] Run focused/full regressions, inspect mobile/desktop, update canonical decisions
    and prepare migration/deployment guidance without touching production.
- [x] **Phase 4 — Activation and continuation.** Depends on Phase 3 approved application
  and progress read model. Acceptance: activation continues into the approved plan and
  correct first-payment state; dashboard foregrounds progress; expired-link recovery
  preserves account privacy; linked-Google eligibility is explicit. Test token/session
  boundaries, expired/replaced invitations and continuation; inspect desktop/mobile.
  Prepare Tamil customer-testing materials; translations require business review.
  Implementation checklist (in order):
  - [x] Continue linked-plan password setup through password sign-in to the scoped
    approved agreement; legacy invitations retain their existing login route.
  - [x] Derive first-payment/continuation guidance from agreement dates, recorded
    contributions and existing payment availability; distinguish Test/practice.
  - [x] Foreground bounded, customer-scoped application stages and next actions on
    the dashboard, including applications for another plan.
  - [x] Add CSRF-protected, repeat-safe expired-link help without disclosing account
    state; retain owner-only replacement and expose bounded owner recovery queues.
  - [x] Explain activated/linked Google eligibility with matching verified email,
    preserve all authentication guards and prepare English Tamil-testing scenarios.
  - [x] Verify relevant/full regressions and desktop/mobile journeys; update decisions,
    domain/architecture/status and additive migration/deployment guidance. No rollout.

All four implementation phases passed local acceptance. Production rollout still
requires separate approval; reviewed translations and Tamil participant testing are
follow-up release/language work, not another automatically authorized implementation phase.

Backlog reconciliation on 22 October 2026: committed implementation is `7d07cf2`.
Remaining rollout/measurement is `FW-UX-001`, approved copy/review expectations are
`FW-UX-002`, and reviewed Tamil testing is `FW-UX-003` in
[Future work](FUTURE_WORK.md#customer-conversion-release-and-validation).

Business inputs still required: approved descriptions/any benefits beyond recorded
financial terms and an achievable showroom response window. Do not invent these.
Phase 1 retained the existing staged approval process; Phase 3 now implements durable
cross-email plan intent and one coordinated approval for newly linked applications.

- [x] Milestone 0 — Lithium adaptation
- [x] Milestone 1 — Customer and scheme enrolment
- [x] Milestone 2 — Cash contributions with mock payment
- [x] Milestone 3 — Gold/silver allocation foundation
- [x] Milestone 4 — Owner liability dashboard
- [x] MVP Alpha checkpoint
- [x] Milestone 5 — Metal-rate provider (superseded by ADR-0003)
- [x] Milestone 6 — Razorpay test mode and idempotent webhooks
- [x] Milestone 7 — Redemption eligibility views
- [x] Milestone 8 — Redemption
- [x] MVP Beta checkpoint
- [x] Milestone 9 — Cash bonus
- [x] Milestone 10 — Audit and exceptions
- [x] Milestone 11 — Receipts and statements
- [x] Post-MVP simplification — Manually published Scheme Rates locked before payment
- [x] Post-MVP modularity — Exact-grade metal contracts, rates, allocations, and redemptions

- [x] `FW-AUTH-002` — Staged public customer registration with owner approval
- [x] `FW-ENROL-001` — Non-binding customer enrolment requests with owner conversion
- [x] `FW-AUTH-004` — Google as an explicitly linked approved-customer credential

- [x] `FW-PRIV-001A` — Disabled verified-request, containment, owner-hold, and integrity foundation
- [ ] `FW-PRIV-001B` — Owner-operated data disposition, minimization and completion (authenticated zero-history production completion accepted 15 September 2026; signed-out email-verification completion, provider evidence, and recovery reconciliation acceptance pending)
  Local 24 October simplification: concise customer request pages with expandable
  retention details; shared owner retention terms with per-category exceptions and
  expandable reference tables. Existing category decisions and financial safeguards remain.
- [ ] `FW-PROD-007` — Budget-conscious security-log preservation (inventory/plan documented; measured sizing, archive implementation and recovery acceptance pending)

- [ ] `FW-MOBILE-001` — Mobile product, policy, account, and release readiness
- [x] `FW-MOBILE-002` — Network-safe installable PWA foundation
- [ ] `FW-MOBILE-003` — Customer-only Android Trusted Web Activity
- [ ] `FW-MOBILE-004` — Play internal-test and controlled customer pilot
- [ ] `FW-MOBILE-005` — Evidence-based native Android/iOS and API decision

Milestones are vertical increments. Each must leave migrations, tests, system checks, user flows, and canonical documentation coherent before the next begins.

Known limitations and their acceptance targets are tracked in [Future work](FUTURE_WORK.md).
