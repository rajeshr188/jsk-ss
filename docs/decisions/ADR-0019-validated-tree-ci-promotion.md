# ADR-0019: Reuse full CI validation for an identical merged tree

Date: 7 December 2026

Status: Accepted and rollout verified on 7 December 2026 through protected PRs
#84/#85. Full PR run 47794341954 verified all 1,605 cases; main 47797462008 reused
the identical-tree proof, built/scanned/published its actual image and passed the
final publication gate. No branch protection is weakened.

## Context

The owner prioritizes minimal development/release CI expenditure. The current
public repository uses standard Ubuntu runners (compute is free under current
GitHub policy), but storage, other account usage and future private operation remain
separate concerns. A measured full main run consumed 123.2 suite runner-minutes;
the old workflow repeats the entire suite on both a PR and its unchanged merge.
Four equal-count shards took approximately 18.9, 10.1, 36.4 and 57.8 minutes.

## Decision

Continue to require full discovery, four complete isolated serial shards,
migration/deployment checks and the existing `django`/`container` gates for every
ready runtime PR. Do not trim financial, migration, concurrency or authentication
tests, move CI onto the serving Linode, or treat a targeted local pass as full CI.

After complete inventory verification, the isolated `django` job records a tiny
seven-day validation receipt: repository/run/PR identities, exact tested merge
commit/parents, complete Git tree, workflow blob and test count. Only a completed
successful same-repository CI run with successful `django` and `container` jobs
can supply reusable evidence. The receipt alone is insufficient.

On an ordinary two-parent main merge, reuse requires the receipt's base/head to
match the merge parents, the associated merged PR to match main's exact merge
commit, and independent GitHub commit lookup to confirm the tested merge parents
and identical tree. The receipt's workflow blob must equal the current one.
Artifact expiry, ambiguity, checksum/size errors, different trees, missing proof,
permission/network failures, forks, direct/squash/rebase pushes or manual dispatch
run the full suite. The scoped reuse output can satisfy `django` only on a main
push with the duplicate checks/tests jobs skipped. It cannot approve a PR.

Main always builds and scans its actual production image before recording its
immutable digest. A PR binary is never promoted with production credentials.
Image jobs explicitly handle skipped ancestors while requiring successful scope
and validation; `always()` is not permission to publish failed validation. A final
main publication gate rejects a missing/skipped/failed runtime publisher, while
recognizing intentional docs/manual validation-only runs. This addresses observed
run 47793130423, whose successful proof reuse also implicitly skipped its publisher.
This decision changes source-validation reuse, not production migration, backup,
health, financial reconciliation or deployment-approval requirements.

Use measured whole-class timing hints for placement; never split a migration or
concurrency class. Unknown classes retain complete coverage using a size estimate.
Recompute and verify the exact complete inventory regardless of timing hints.
Cancel other shards when a revision fails; an incomplete/cancelled run cannot pass.
Build PR images after test acceptance. Remove redundant default-DB migration from
test shards: Django still creates and migrates each fresh test DB, and the checks
job retains explicit normal migration/drift/deploy checks. Keep reports three days,
receipts seven days; only main exports the large Docker builder cache. Allow
same-run artifact replacement for explicit failed-job retries at the same revision.

After the first weighted run still hit its limit, local PostgreSQL diagnostics
identified repeated JIT compilation on short, many-join history queries. Set
libpq `PGOPTIONS=-c jit=off` on disposable CI checks/test connections only. Verify
normal triggers/durable writes and exact numeric parity; keep production settings,
password hashing, SQL semantics and all financial/migration/concurrency tests.
Print individual case progress. This is a CI execution choice, not production
query-performance acceptance; regenerate timing hints only from complete evidence.
Limit read-only actions/pull-request permissions to the proof-lookup scope job,
with contents-read for Git checkout/commit lookup. Other jobs do not gain these
additional reads. The existing main publisher alone retains packages-write.

## Consequences and acceptance

An eligible unchanged merge avoids one complete duplicate suite. The measured
baseline suggests roughly 123 suite runner-minutes avoided, not a guaranteed bill
reduction. Duration-weighted placement projects a longest shard near 31.2 minutes
for that baseline versus 57.8; it does not itself reduce total test compute.

The first rollout must demonstrate a successful full PR, then an identical-tree
main reuse and a newly built/scanned main image. Missing/expired/mismatched proof
must demonstrably fall back to full validation. Existing historical runs lack the
receipt and cannot retroactively receive this optimization. Local unit/API fixtures
and workflow lint do not replace that hosted acceptance.

Sources: [GitHub billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions),
[PR merge-commit semantics](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request),
[commit-to-PR API permissions](https://docs.github.com/en/rest/commits/commits#list-pull-requests-associated-with-a-commit).
