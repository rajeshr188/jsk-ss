# Working on JSK Savings

JSK is a single-business Django application. Read [AGENTS.md](AGENTS.md),
[current status](docs/STATUS.md), and the relevant
[plan](docs/MVP_PLAN.md) / [domain rules](docs/DOMAIN_RULES.md) before changing it.
Keep changes scoped and preserve immutable financial history.

## Find the right reference

| Need | Reference |
| --- | --- |
| Local installation and environment variables | [README](README.md) |
| Current release, work in progress and handoff | [STATUS](docs/STATUS.md) |
| Execution sequence and acceptance gates | [MVP plan](docs/MVP_PLAN.md) |
| Stable business and financial rules | [Domain rules](docs/DOMAIN_RULES.md) |
| Deferred work and priorities | [Future work](docs/FUTURE_WORK.md) |
| Test commands, evidence and limitations | [Testing](docs/TESTING.md) |
| Production release, backup and recovery | [Deployment guide](docs/PRODUCTION_DEPLOYMENT.md) |
| Owner plan-configuration manual | [Illustrated owner guide](docs/guides/plan-configuration/index.html) |
| Significant architecture decisions | [ADR index](docs/decisions/README.md) |

Application code lives in `accounts`, `schemes`, `catalog`, `pages` and `blog`;
`django_project` holds Django configuration. Shared UI belongs in `templates` and
`static`. Deployment sources belong in `deploy`. Generated logs, test reports and
scratch tools belong under ignored `.uv-cache`, not alongside application files.
Keep recovery keys, production exports and protected recovery artifacts outside Git.

## Start an isolated task

Check `git status --short` and `git worktree list` first. An existing dirty checkout
belongs to its current work: do not reset, clean, stash or switch it automatically.
Refresh remote references, then create a separate worktree for an independent task:

```powershell
git fetch --prune origin
git worktree add -b agent/short-task-name .worktrees/short-task-name origin/main
```

Use the appropriate existing feature branch if the task depends on unpublished work.
Worktrees share Git history, not environment files. Follow README setup inside the
new checkout; never copy production credentials into a development environment.
Use PostgreSQL for tests and keep SMTP/payment calls isolated from real customers.

## Verify and save changes

CI changes in ADR-0019 require normal protected review and hosted acceptance. For
minimum churn, keep related edits local, run affected tests, then use a draft PR
while work is incomplete. Mark it ready only for the final reviewed head. Before
another substantial revision, return it to draft; do not repeatedly push evidence
updates into a ready runtime PR. A draft intentionally cannot satisfy release gates.
Prose-only evidence belongs in a separate lightweight PR; the served HTML handbook
and its assets remain runtime changes. Never use `[skip ci]` to bypass required checks.

ADR-0019 is active. An unchanged two-parent merge may reuse a fresh complete
PR proof and still builds/scans a new main image. A different tree or unavailable
proof runs full CI. Manual dispatch always forces full validation. Do not assume
that an old PR pass or a similar-looking source snapshot is reusable evidence.

Review locally with synthetic customer and owner logins. Keep new notification
switches off unless testing with an in-memory backend and inspect scheduled
reminder candidates without `--apply` before controlled delivery acceptance.

1. Put financial mutations in explicit services and non-trivial reads in selectors.
   Preserve Decimal precision, database invariants and separate liabilities.
2. Run affected tests and Django checks, then broader checks appropriate to the risk.
   Use the commands and isolation guidance in TESTING.md. Financial changes require
   meaningful tests; documentation-only cleanup does not need the full Django suite.
3. Update canonical documentation, especially STATUS.md when project state changes.
   Inspect the diff and run `git diff --check` before committing.
4. Stage named files deliberately. Check the staged diff for unrelated changes,
   secrets, data exports, generated files and environment settings.
5. Agree the hosted-CI budget before pushing branches that trigger Actions or opening
   a PR. A draft PR alone does not guarantee workflows will be skipped. Local success
   does not replace required release checks; do not weaken branch protection.

Build and scan production images off the serving host. The current single-host
database profile, serialized maintenance and recovery steps are documented in the
deployment guide. A push or merge does not itself authorize production deployment.
The standard path is local verification, one budgeted ready-for-review CI run,
validated main image/digest, then an approved serialized release window. An ordinary
app release does not switch the server checkout or upgrade PostgreSQL. Use the
read-only app-release comparison and the active runbook; proposed retention examples
do not change protected production configuration by themselves.
Budget the subsequent main publication and conservative full-validation fallback.
Only a fresh proof-backed identical tree can avoid the duplicate suite; actual
main image build/scan/publication and all deployment checks still apply. Check
STATUS for observed rollout acceptance; a green validation-only run is not a
deployable image. Keep profiling updates in a necessary runtime/CI change batch.

## Keep the workspace tidy

- Remove a local feature branch only after checking its commits are preserved in
  current `origin/main`, or after a separately reviewed consolidation. An old or
  similarly named branch is not proof that work is merged.
- Before removing a worktree, inspect tracked changes, untracked files **and ignored
  files**. A clean Git status can still hide local environments, media and evidence.
- Preserve pending work and retained evidence. Avoid forced branch deletion, broad
  `git clean`, volume pruning and cache deletion that includes recovery material.
- Archive useful test logs/reports under `.uv-cache` with a dated manifest. Such local
  archives are scratch retention, not a substitute for protected off-host backups.
- Keep environment files, media, virtual environments and the named production
  database volume out of generic cleanup. Remote branch removal is a separate action.

The 17 November cleanup inventory, verified Git bundle and archived test logs are
under the original checkout's `.uv-cache/project-housekeeping-20261117/`. Restore
a removed reference deliberately after inspecting `git bundle list-heads`; do not
bulk-overwrite current branches. Retained worktrees and pending branches are listed
in STATUS.md.
