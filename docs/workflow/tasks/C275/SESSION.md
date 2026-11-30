# C275 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-11-30T14:56Z; Director of C275 (closing checkpoint).
- Task, session, and agent or tool identity: C275. One Claude Code session in the Claude
  desktop application (Code tab), model `claude-opus-5-5`, owner token `c275-b06b2c512abb`.
- Execution mode, and the entry document or record that declared it: `local`, declared by
  [LOCAL-START-HERE](../../../../LOCAL-START-HERE.md) and recorded in `task.json`.
- Worktree and branch: the scope ran in `../OntoKin-worktrees/c275` on `work/c275-measured-agent-trial`,
  which was the executing checkout (DEC-005); both are removed and deleted after the merge. This
  closing checkpoint is written in the integration worktree `../OntoKin-worktrees/c275-main`.
- Current user objective and bounded milestone: execute PLAN-20261130-28EBC13D at revision 3.
  That means running the 36 admitted attempts once, then the report, the independent audit,
  one recommended next scope, integration and closing.
- Task, requirements, and plan paths: [task.json](task.json), [REQUIREMENTS.md](REQUIREMENTS.md),
  [PLAN.md](PLAN.md). The requirements baseline is TRD-20261129-22EAACD0 at revision 2.

## Context loaded

- Entry file and registry revision: `LOCAL-START-HERE.md` and `docs/workflow/registry.json`
  at `e4236225`.
- Required read-set actually opened, with revision or hash, all at `e4236225`:
  - LOCAL-START-HERE, AGENTS, CLAUDE, GOAL, STATUS (without its empty anchor lines), ROLE,
    registry, CURRENT and PROTOCOL;
  - the plan tracker (PLAN.md, all seven phase files) and the TRD, which was read in full;
  - the session skill.
- Required files missing, truncated, or inaccessible: none.
- Current/deferred product work and applicable adopted contracts:
  - C274's admission record, trial contract version 6, execution contract and monitoring
    rules;
  - C253's frozen run plan and scoring with amendment 1.
  - Deferred, as STATUS records: development memory M3 and M4, the C260 groups, receivers,
    the language, physics and main's known failing test.
- Recall, with `.venv/bin/python tools/chat_workflow.py lookup QUERY --mode ranked
  --execution-mode local`. Queries:
  - "measured agent trial run launch claude client allowance";
  - "independent review of a report against raw records subagent";
  - "preserve raw records evidence commit ignored files scan";
  - "routine driver check_local worktree environment setup lock".

  Also run: `memory-audit --capability localized-repair-qualification`.

  Records that bear on the work, with what each means here:
  - `memory-c274-setup-lock-parallel`: the launch command prepares a rebuild environment, so
    nothing else that prepares one runs in the executing checkout during the run.
  - `memory-local-state-in-checkpoint`: task state stays here, not in private memory.
  - `memory-subagent-private-memory`: the reviewer's assignment records that it receives the
    owner's private memory index.
  - `memory-c272-ignored-evidence-files`: `*.log` is ignored, so the evidence manifest is
    compared with `git ls-files` before the evidence commit.
  - `memory-c274-claude-cli-output-cap`: the runner sets `CLAUDE_CODE_MAX_OUTPUT_TOKENS`;
    observed with client 2.1.332, the admitted version.
  - `memory-routine-driver-partial-copy`: the driver's isolated copy; it bears on the
    tests of `analysis/` if they read the catalogs.
  - `memory-c274-thread-code-confinement`: the Blender build is confined, and the run uses the
    unchanged confinement.

  Unresolved applicability: none. Each record's limits are noted in the catalog and hold
  here: the same client version, host and runner.

## Source

- Starting revision and current code checkpoint: base `e4236225`; merged head `ca2e71aa`;
  merge commit `72a4e629` on main. The closing commit follows it.
- Dirty and untracked state: none in the integration worktree beyond this closing commit. The
  owner's main checkout keeps the untracked plan tracker and the two regenerated indexes
  (DEC-004).
- Actual remote observation, with command and time: `git ls-remote origin refs/heads/main`
  returned `72a4e629` at 14:50:47Z. `git ls-remote --heads origin` lists only main.
- Repository, actual main SHA/tree, and observation time: Omegapy/OntoKin, main `72a4e629`,
  2026-11-30T14:51Z.
- Active branch/head, open PR, and scope issue: no work branch. PR 295 is merged. Issue 294 is
  closed by the closing step.
- Local checkout identity and unpublished changes: none after the closing commit is pushed.

## Work

- Requirements completed, incomplete, blocked, and excluded: REQ-001 to REQ-029 met
  ([REQUIREMENTS-AUDIT.md](../../../engineering/localized-repair-c275/REQUIREMENTS-AUDIT.md),
  self-review; the independent review is REQ-023).
- Completed acceptance items and last completed gate: TASK-001 to TASK-031. The scope is closed
  on the local closing state.
- Changed artifact paths and exact code/input identities: `docs/engineering/localized-repair-c275/`,
  `docs/workflow/tasks/C275/`, the TRD, `authorization.measuredRun` in TRIAL-ADMISSION.json, and
  the closing records (CURRENT, STATUS, memory, knowledge, KNOWLEDGE.md's summary). The code
  digest of the bound paths is unchanged: `6a6d362d…9fbe9eb`.
- Decisions made: the owner's four answers before the launch (`task.json` `owner_decisions`).
  The report recommends X3, for the owner's selection.
- Remaining items:
  - the owner's one plan-skill invocation for PLAN-20261130-28EBC13D (DEC-004), and then the
    records-only commit of the tracker and the indexes;
  - the selection of the next scope.
- Learning checkpoint result and capture preference: disposition `updated`.
  - Three lessons added: `memory-c275-bytecode-in-executing-checkout`,
    `memory-c275-scan-self-match` and `memory-c275-estimate-labels`.
  - The limits of `localized-repair-qualification` now include C275's measured result. All are
    self-reviewed against `72a4e629`.
  - The records recalled at the start stay applicable.

## Environment

- Profile and its readiness: `python-verification` ready in the worktree (doctor exit 0).
- Interpreter, operating system and architecture: CPython 3.12.13 (Homebrew) on macOS 26.6.2,
  arm64. Binary SHA-256 `31b9c9a8…b805` (52,448 bytes); library `81e88e84…6337`. Both are the
  admitted values.
- Manifest and lock identities: `tools/native-reader-verification-macos-arm64-cp312.lock`,
  SHA-256 `b1e3e866…081c`.
- Relevant tool versions: `claude` 2.1.332, executable SHA-256 `5b8214f8…700f` (admitted),
  logged in on the subscription. Blender 4.3.2 beside the clone; its digest is not yet
  measured.
- Terminal and executed interpreter/platform: zsh; the worktree's `.venv/bin/python`.
- Available read/write/conditional-update/merge operations: local Git; authenticated `gh`.
- Missing capabilities and their effect on this milestone: none observed.

## Verification

- Commands actually executed and observed outcomes: see
  [CHECKS.json](../../../engineering/localized-repair-c275/evidence/CHECKS.json).
  - The routine driver at `2732c263` failed only by main's known baseline, identical to main's
    run `3b723bd4`.
  - The documentation verifier, the workflow check, the knowledge-summary check and the
    focused tests (launch 20, analysis 27) pass at the candidate.
- Failures: none beyond the known baseline.
- Pending and not-run checks: `--full`, `--force-agent`, C274's fake-provider launch test and
  hosted CI were not run, with their reasons in CHECKS.json. The resulting-main checks come
  after the merge.
- Durable logs, review findings, and evidence links: `evidence/review-1/`. Review 1 (four
  mandatory and ten optional findings) was resolved; review 2 accepted `fa97b5c9`; the
  confirmation accepted `57c4efa8`. The driver's output is `<OntoKin-local>/c275/checks/driver-2732c263`.
- Evidence locations and hashes: [PRESERVATION.json](../../../engineering/localized-repair-c275/evidence/PRESERVATION.json),
  [RAW-INVENTORY.json](../../../engineering/localized-repair-c275/evidence/RAW-INVENTORY.json).
- Relevant validation/CI results and source revisions: no hosted CI.
- Current review eligibility and any changes since review: the confirmed revision is
  `57c4efa8`. The commits after it are records only: the review records, the audit,
  CHECKS.json, EFFORT, the ledger and this checkpoint.

## Recovery

- Unpublished commits: none after the closing commit is read back.
- Unique uncommitted files: none of the scope. The plan tracker in the owner's main checkout is
  the owner's (DEC-004).
- Outstanding operations and owned processes: none. The integration worktree `c275-main` is
  removed after the closing commit is read back.
- Unknown operation: none.
- Remote readback needed before retrying that operation: not applicable.
- Current blockers with concrete evidence: none.
- Unpublished work that must be recovered and its known location: none.
- Actual unpublished recovery payloads and declared external dependencies: these live beside the
  clone and are not committed, by DEC-008:
  - the raw records, the archive and its copy under `<OntoKin-local>/c275/` and on the Mac
    internal disk;
  - the review branch's bundle.

## Coordination

- Active workers and reserved files: none.
- Actual subagents, assigned scopes, and unresolved worker activity:
  - one documentation subagent, for the client's auto-update setting;
  - one independent reviewer, for review 1, review 2 and the confirmation.

  Both have finished; none is active.
- Integration owner, expiry, and latest verified ownership record: `c275-b06b2c512abb`, lease
  acquired by `ba2a3f3f`, expiry 15:20:16Z.
- Lease status: released by the closing commit.
- Ownership released, renewed, transferred, or still uncertain: released.

## Continuation

- One exact next action, inputs, acceptance gate, and stopping condition: none in C275. The owner
  decides two things:
  1. the plan-skill invocation of DEC-004 for PLAN-20261130-28EBC13D, after which, or without
     which, the tracker and the regenerated indexes are committed records-only under the lease;
  2. the next scope. X3 is recommended in
     [REPORT.md](../../../engineering/localized-repair-c275/REPORT.md), section 14.
- The condition that makes that action safe and useful to execute: the owner's instruction.

## Delivery

- Local checkpoint status: closed on the local closing state.
- Verified push state, or unconfirmed: the closing commit is pushed to main and read back with
  `git ls-remote`, as the closing report states.
- Actual merge/resulting-main checks, or remaining integration gate: PR 295 merged at `72a4e629`.
  The documentation verifier, the workflow check, the knowledge-summary check and the focused
  tests (20 + 27) passed there.
- Branch retention/deletion evidence, or exact pending cleanup instruction: the remote branch
  was deleted by GitHub. Both local branches were deleted. The review branch's commits are kept
  in a verified bundle.
- Durable evidence references: [INTEGRATION.json](../../../engineering/localized-repair-c275/INTEGRATION.json),
  [PRESERVATION.json](../../../engineering/localized-repair-c275/evidence/PRESERVATION.json).
- Integration state separate from saved-delivery state: integrated. No ZIP is required in local
  mode.
- Published checkpoint revision and readback result: the closing commit, read back with
  `git ls-remote`.

No receipt of the receipt: Git reveals the commit that carries this record.
