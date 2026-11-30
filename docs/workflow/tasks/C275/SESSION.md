# C275 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-11-30T14:24Z; Director of C275.
- Task, session, and agent or tool identity: C275. One Claude Code session in the Claude
  desktop application (Code tab), model `claude-opus-5-5`, owner token `c275-b06b2c512abb`.
- Execution mode, and the entry document or record that declared it: `local`, declared by
  [LOCAL-START-HERE](../../../../LOCAL-START-HERE.md) and recorded in `task.json`.
- Worktree and branch: `../OntoKin-worktrees/c275` on `work/c275-measured-agent-trial`, made
  from `origin/main` at `e4236225`. This is the executing checkout of the measured run (DEC-005).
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

- Starting revision and current code checkpoint: `e4236225d383408f14af79cee5e2f9b7a0f95b9e`.
  The declaration commit follows this checkpoint.
- Dirty and untracked state: the new task directory, the scope directory and the committed copy
  of the TRD, all of which go into the declaration commit. The main checkout keeps its
  untracked plan tracker and the two regenerated indexes, as DEC-004 says.
- Actual remote observation, with command and time: `git ls-remote --heads origin` at
  2026-11-30T03:28Z showed one head, main at `e4236225`. `git fetch --prune` at 03:29Z then
  removed the stale remote-tracking ref of the deleted C274 branch from the main checkout.
- Repository, actual main SHA/tree, and observation time: Omegapy/OntoKin, main `e4236225`
  (tree `162d909b`), 03:28Z.
- Active branch/head, open PR, and scope issue: `work/c275-measured-agent-trial`. The pushed
  head is read in the commit history. The draft PR is
  [295](https://github.com/Omegapy/OntoKin/pull/295) and the scope issue is
  [294](https://github.com/Omegapy/OntoKin/issues/294).
- Local checkout identity and unpublished changes: the declaration files listed above.

## Work

- Requirements completed, incomplete, blocked, and excluded: the requirements are judged at the
  audit (TASK-027). The records for REQ-001 to REQ-022, REQ-024 and REQ-025 exist. REQ-023,
  REQ-027 and REQ-028 are open.
- Completed acceptance items and last completed gate: TASK-001 to TASK-025.
  - The measured run (13:53:32Z to 14:08:08Z) finished all 36 slots, with no halt, interruption
    or rerun.
  - Both measurements found no difference.
  - The client's settings were restored.
  - The raw records are preserved with a verified copy on the Mac internal disk.
  - The tables, token parts, accounts, annotations, report and list of remaining requirements
    are written. The publication scan passed.
- Changed artifact paths and exact code/input identities: `docs/engineering/localized-repair-c275/`.
  The run's `results.json` SHA-256 is recorded in `evidence/run/RUN-SUMMARY.json`; the archive's
  SHA-256 is `d523e572…6077`. No bound path changed.
- Decisions made: the owner's four answers at 13:51Z, recorded in `task.json` under
  `owner_decisions`. The report recommends X3, for the owner's selection.
- Remaining items: TASK-026 to TASK-031.
- Learning checkpoint result and capture preference: at closeout (TASK-031).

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

- Commands actually executed and observed outcomes: the doctor (exit 0, main checkout and
  worktree); `chat_workflow.py check` (passed, 18 tasks); the plan helper's `show` and
  `validate` (revision 3, pass); `cmp` of the TRD copy (identical).
- Failures: none.
- Pending and not-run checks: all of DEC-012.
- Durable logs, review findings, and evidence links: none yet.
- Evidence locations and hashes: none yet.
- Relevant validation/CI results and source revisions: hosted CI is manual-only and not used.
- Current review eligibility and any changes since review: not applicable yet.

## Recovery

- Unpublished commits: none.
- Unique uncommitted files: the declaration files. They are recoverable from the plan tracker
  and the TRD in the main checkout.
- Outstanding operations and owned processes: none.
- Unknown operation: none.
- Remote readback needed before retrying that operation: not applicable.
- Current blockers with concrete evidence: none.
- Unpublished work that must be recovered and its known location: none beyond the above.
- Actual unpublished recovery payloads and declared external dependencies: none.

## Coordination

- Active workers and reserved files: none.
- Actual subagents, assigned scopes, and unresolved worker activity: none.
- Integration owner, expiry, and latest verified ownership record: none held. STATUS shows the
  lease released by `c274-records-owner-decision`.
- Lease status: released.
- Ownership released, renewed, transferred, or still uncertain: not applicable.

## Continuation

- One exact next action, inputs, acceptance gate, and stopping condition: TASK-026.
  1. Run the focused tests, the documentation verifier, the workflow check and
     `knowledge-summary --check` at the candidate.
  2. Tell the owner the routine driver's cost (about 21 min of machine time; main's known
     baseline expected), then run it once in a clean detached worktree with its own
     environment.
  3. TASK-027: audit the requirements and changed files.
  4. TASK-028: the independent review by a separate worker, of the report against the raw
     records in `../OntoKin-local/c275/measured/run-1`.
- The condition that makes that action safe and useful to execute: the candidate is pushed. The
  run directory and the archive verify against `evidence/RAW-INVENTORY.json`.

## Delivery

- Local checkpoint status: in progress.
- Verified push state, or unconfirmed: pushed. The remote head equals the local head after
  every commit, as `git ls-remote` showed.
- Actual merge/resulting-main checks, or remaining integration gate: PHASE-007.
- Branch retention/deletion evidence, or exact pending cleanup instruction: not applicable yet.
- Durable evidence references: none yet.
- Integration state separate from saved-delivery state: not integrated. No ZIP is required in
  local mode.
- Published checkpoint revision and readback result: the commit that carries this checkpoint,
  read back with `git ls-remote`.
