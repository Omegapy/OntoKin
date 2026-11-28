# MEMORY-M2-20261128 session

## Identity

- Checkpoint time and author identity: 2026-11-28T21:17:45Z; Director `memory-m2-f77915067a9f` (Claude Code, desktop application, Code tab).
- Task, session, and agent or tool identity: MEMORY-M2-20261128; the Director session that closed MEMORY-M1-20261128; workers: the held-back question writer (finished) and the closeout-exercise worker (running), both separate subagents with fresh context.
- Execution mode, and the entry document or record that declared it: `local`, declared by [LOCAL-START-HERE](../../../../LOCAL-START-HERE.md) in the owner's persistent clone.
- Worktree and branch: `../OntoKin-worktrees/memory-m2`, `work/memory-m2-recall-and-maintenance`.
- Current user objective and bounded milestone: execute PLAN-20261128-C8D6C4DD; this task is M2, recall and maintenance (PHASE-006 to PHASE-008). TASK-021 to TASK-028, TASK-030 and TASK-031 are done; TASK-029 is in progress.
- Task, requirements, and plan paths: [task.json](task.json), [REQUIREMENTS.md](REQUIREMENTS.md), [PLAN.md](PLAN.md); requirements document at `TRDs/trd_development-memory-first-release-evidence-and-ranked-recall_2026-11-28.md`.

## Context loaded

- Entry file and registry revision: LOCAL-START-HERE.md and `docs/workflow/registry.json` at `47e0194d`.
- Required read-set actually opened, with revision or hash: listed with SHA-256 in [START-STATE.json](../../../engineering/development-memory-20261128/m2/START-STATE.json).
- Required files missing, truncated, or inaccessible: none.
- Current/deferred product work and applicable adopted contracts: no product contract is affected; MEMORY-POLICY and MEMORY-SCHEMA-MAPPING revision 2 govern the catalogs.
- Recall: query, selected record IDs, unresolved applicability issues: not run at this session's start, because the ranked recall did not exist yet; the records that bear on the task were read directly and are named in START-STATE.json.

## Source

- Starting revision and current code checkpoint: `47e0194d32acbb4c95311d04815884042b1f15c6`; the code last changed in `b62912c8` and, a comment only, in `d8365a60`.
- Dirty and untracked state: the worktree is clean at each commit; the main checkout keeps the plan tracker and two indexes, with digests recorded beside the clone.
- Actual remote observation, with command and time, or offline and stale: `git ls-remote --heads origin` during the M2 startup reconciliation: only `main` at `47e0194d`.
- Repository, actual main SHA/tree, and observation time: Omegapy/OntoKin, `47e0194d`.
- Active branch/head, open PR, and scope issue: `work/memory-m2-recall-and-maintenance`, pushed and read back after each commit; draft [PR 288](https://github.com/Omegapy/OntoKin/pull/288); [issue 287](https://github.com/Omegapy/OntoKin/issues/287).
- Local checkout identity and unpublished changes, if a workspace exists: none unpublished; a clean detached worktree `../OntoKin-worktrees/memory-m2-checks` at `b249dbca` runs the routine driver.

## Work

- Requirements completed, incomplete, blocked, and excluded: see task.json; the evaluation set, ranked recall, recorded recall, closeout reconciliation, the generated summary, the update sequence and the policy's revision 3 are in place; measurement, acceptance, checks, review, integration and closing remain; none blocked.
- Completed acceptance items and last completed gate: fixture frozen at `7c59a1f3` before any ranking code; literal baseline at `57367a49`; TASK-031 done at `b8837e12`.
- Changed artifact paths and exact code/input identities: tools/workflow_memory.py, tools/chat_workflow.py, tests/test_workflow_memory.py, the evaluation fixture, the three skills, the session template, PROTOCOL section 6, the workflow README, KNOWLEDGE.md, knowledge.json (one capability), MEMORY-POLICY.md, and evidence under docs/engineering/development-memory-20261128/m2/.
- Decisions made: M2 starts under DEC-003; O7 of M1's review is carried; the default budget is 20,000 characters after a measured check; no alias table; `memory-apply` is the digest-guarded write path; the capability `localized-repair-qualification` was updated after C272; the GOAL.md phrase is left for the owner.
- Remaining items: the TASK-029 record, then TASK-032 to TASK-037.
- Learning checkpoint result and capture preference: not yet applied; due at closing, under the extended closeout procedure that this task adds. No opt-out given.

## Environment

- Profile and its readiness: worktree `core` and `python-verification` ready.
- Interpreter, operating system and architecture: CPython 3.12.13 (Homebrew), macOS 26.6.2, arm64.
- Manifest and lock identities: as at `47e0194d`, unchanged.
- Relevant tool versions: Git 2.50.1.
- Terminal and executed interpreter/platform: the worktree's `.venv/bin/python`.
- Available read/write/conditional-update/merge operations: authenticated Git and the GitHub CLI.
- Missing capabilities and their effect on this milestone: none known.

## Verification

- Commands actually executed and observed outcomes: at `b62912c8`: helper tests 119 OK, memory tests 81 OK; the workflow check and the documentation verifier passed at each commit; the literal baseline and dry ranked runs outside the checkout.
- Failures: none.
- Pending and not-run checks: the routine driver at `b249dbca` (running), the focused checks and the documentation verifier at the final candidate, the independent review.
- Durable logs, review findings, and evidence links: base logs in `../OntoKin-local/memory-m2/base/`.
- Evidence locations and hashes: START-STATE.json.
- Relevant validation/CI results and source revisions: no hosted CI requested.
- Current review eligibility and any changes since review: no candidate yet.

## Recovery

- Unpublished commits: the declaration commit until it is pushed.
- Unique uncommitted files: the main checkout's plan tracker and two indexes, preserved in place.
- Outstanding operations and owned processes: the routine driver in `../OntoKin-worktrees/memory-m2-checks` (output `<OntoKin-local>/memory-m2/checks/driver-b249dbca`), and the closeout-exercise worker writing in `<OntoKin-local>/memory-m2/closeout-run/`.
- Unknown operation and its intended parent/tree/commit or request identity: none.
- Remote readback needed before retrying that operation: none.
- Current blockers with concrete evidence: none.
- Unpublished work that must be recovered and its known location: none beyond the declaration.
- Actual unpublished recovery payloads and declared external dependencies: none.

## Coordination

- Active workers and reserved files: the closeout-exercise worker: only `<OntoKin-local>/memory-m2/closeout-run/`.
- Actual subagents, assigned scopes, and unresolved worker activity: the held-back question writer, finished: it wrote one file in `<OntoKin-local>/memory-m2/held-back/` (digest in task.json); the closeout-exercise worker, running.
- Integration owner, expiry, and latest verified ownership record: no lease held; STATUS at `47e0194d` records it released.
- Lease status: released.
- Ownership released, renewed, transferred, or still uncertain: not applicable.

## Continuation

- One exact next action, inputs, acceptance gate, and stopping condition: record the worker's closeout exercises in CLOSEOUT-EXERCISES.md (TASK-029), then freeze the ranking and measure (TASK-032).
- The condition that makes that action safe and useful to execute: the workflow check and the documentation verifier pass on the declaration commit.

## Delivery

- Local checkpoint status: declaration commit prepared.
- Verified push state, or unconfirmed: each commit read back with git ls-remote; this record's commit is read back after its push.
- Actual merge/resulting-main checks, or remaining integration gate: TASK-036.
- Branch retention/deletion evidence, or exact pending cleanup instruction: branch active.
- Durable evidence references: START-STATE.json.
- Integration state separate from saved-delivery state: not integrated; no browser ZIP applies.
- Published checkpoint revision and readback result: recorded in the next checkpoint.
