# C278 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-12-01T03:25Z (2026-11-30 20:25 MST); first checkpoint at about 02:50Z. Written by the
  Director's Claude Code session (`claude-opus-5-5`) in the owner's Claude desktop application.
  The C277 Director started this session for this scope.
- Task, session, and agent or tool identity: C278, Stage 1U: Unreal Engine 5.8.4 feasibility
  trial. Owner token `c278-05a668fb02fb`, which serves as both Director and integration owner.
- Execution mode, and the entry document or record that declared it: `local`, declared by
  [LOCAL-START-HERE](../../../../LOCAL-START-HERE.md). This session started from that document in
  the owner's persistent clone.
- Worktree and branch: `../OntoKin-worktrees/c278` on `work/c278-unreal-trial`, with its own
  `.venv`.
- Current user objective and bounded milestone:
  - The objective is the owner's session goal "execute:", which names PLAN-20261201-74587994
    (this scope) and PLAN-20261201-1DEE3381 (C277, in its own session).
  - The milestone now is the opening records (PHASE-001, PHASE-002). The host inspection and the
    engine-free inputs run while the record of REQ-002 is not yet on main.
- Task, requirements, and plan paths: [task.json](task.json), [REQUIREMENTS.md](REQUIREMENTS.md),
  [PLAN.md](PLAN.md), and the TRD
  `TRDs/trd_stage-1u-unreal-engine-5-8-4-feasibility-trial_2026-11-30.md`.

## Context loaded

- Entry file and registry revision: `LOCAL-START-HERE.md` and `docs/workflow/registry.json` at
  `95892ba5`.
- Required read-set actually opened, with revision or hash:
  - at `95892ba5`: LOCAL-START-HERE, AGENTS and CLAUDE (as loaded into the session), STATUS (the
    lease section), CURRENT, the registry and its task validation rules;
  - the TRD in full;
  - the plan's identity, scope, decisions DEC-001 to DEC-015, PHASE-001 to PHASE-003 in full and
    the tasks of PHASE-004 to PHASE-006;
  - C277's `task.json` and the head of its `SESSION.md` at `1b6d7ae6`;
  - the record of REQ-002 at `1b6d7ae6`.
- Required files missing, truncated, or inaccessible:
  - GOAL, ROLE and PROTOCOL were not reopened in full this session. The plan's baseline records
    them at `95892ba5`, with digests, as read in full at planning, and main has not moved since.
    Their sections are read as each step needs them.
  - The phases after PHASE-006 are read when they are reached.
- Current/deferred product work and applicable adopted contracts: the direction of 2026-11-30,
  stage 1U; `ontokin.semantic-export/0.1` (read-only here); the C210 conceptual Unreal boundary;
  OK-ENG-002's output tolerances as starting values; OK-ENG-006; OK-ENG-009.
- Recall:
  - **Queries** (ranked, local): "install external application dependency record", "Unreal
    engine destination import", "semantic sidecar export GLB", "independent review subagent
    worktree", "evidence outside git manifest", "native experiment destination execution",
    "blender preview render".
  - **Selected:** memory-c272-homebrew-shared-dependency, memory-subagent-private-memory,
    memory-local-state-in-checkpoint, memory-c275-bytecode-in-executing-checkout,
    memory-c272-ignored-evidence-files, memory-c272-sign-equivalence-control,
    memory-c275-scan-self-match, memory-c276-glb-export-ceiling-at-100-parts, MEM-001, MEM-006.
  - **Unresolved applicability:**
    - The Homebrew lesson concerns a shared library that brew upgraded. The engine comes from
      Epic's own route, not brew, so the lesson applies as "report any change to shared software
      before it happens".
    - The quaternion sign-equivalence lesson applies to the replay comparison: a control must
      alter actual capture bytes and handle q and -q as one rotation.
    - The export-ceiling lesson does not bind: the trial objects have at most three parts.

## Source

- Starting revision and current code checkpoint: `95892ba5da8017b620b0c0cee13e5984041234b7`. The
  declaration commit follows this record.
- Dirty and untracked state: the worktree holds only this scope's new records and the TRD. The
  main checkout keeps the untracked approved TRDs and plan trackers and the modified indexes,
  untouched.
- Actual remote observation, with command and time, or offline and stale: `git ls-remote --heads
  origin` at about 2026-12-01T02:45Z showed main at `95892ba5` and `work/c277-stage2-geometry`
  at `1b6d7ae6`.
- Repository, actual main SHA/tree, and observation time: Omegapy/OntoKin, main `95892ba5`, at
  the time above.
- Active branch/head, open PR, and scope issue:
  - The branch is `work/c278-unreal-trial`. No pull request is open, and the scope issue is
    opened at publication.
  - Observed open issues: #298 (C277) and #296 (C276's scope issue, outside this scope; reported
    to the owner).
- Local checkout identity and unpublished changes, if a workspace exists: the declaration commit
  is published with this record.

## Work

- Requirements completed, incomplete, blocked, and excluded: none is closed yet; their
  evidence is collected in `task.json`. REQ-002 is verified against the shared record
  ([REQ-002-VERIFICATION.md](../../../engineering/unreal-trial-c278/evidence/REQ-002-VERIFICATION.md)).
  REQ-005 is blocked by B1.
- Completed acceptance items and last completed gate:
  - TASK-001 to TASK-005 and TASK-007 are done.
  - TASK-010 to TASK-013 are done: the sources, the delivery (reproduced byte for byte), the
    declarations, REFERENCE-AND-TOLERANCES.md (committed in `4972db7d` before any simulation),
    the reference and comparison code, and 36 focused tests. The engine-setting side of
    MAPPING.json follows at TASK-014.
- Changed artifact paths and exact code/input identities:
  - `docs/engineering/unreal-trial-c278/`, `examples/unreal-trial/`, `docs/workflow/tasks/C278/`
    and the TRD.
  - Inputs: [INPUTS.json](../../../engineering/unreal-trial-c278/evidence/INPUTS.json), sources at
    `9aba16f4`.
- Decisions made:
  - TASK-004 is carried under REQ-001.
  - The opening integration uses a separate documentation-only branch, `work/c278-opening`,
    made from `bbb4edc9` with the corrections and the REQ-002 verification. The work branch
    continues.
  - The period check uses all zero crossings: the first five span two periods inside the 3 s
    case. This was decided before any run.
- Remaining items: TASK-006, TASK-008 (B1), TASK-009, then PHASE-005 to PHASE-009.
- Learning checkpoint result and capture preference: at closing.
- Corrected slips:
  - A relative `--out` path resolved against the worktree and briefly created an empty
    `OntoKin-worktrees/OntoKin-local/`. Its contents were moved to `../OntoKin-local/c278/scratch/`
    and the stray folder was removed within minutes.
  - Estimated timestamps in the first records were replaced by actual command, commit and issue
    times.

## Environment

- Profile and its readiness: core and python-verification are ready in the worktree. The doctor
  exits 0. visual-verification is a mismatch (Node.js 26, npm dependencies not installed in this
  worktree); this scope does not use it.
- Interpreter, operating system and architecture: CPython 3.12 (`.venv/bin/python`) on macOS
  arm64.
- Manifest and lock identities: `tools/native-reader-verification-macos-arm64-cp312.lock`, as the
  setup tool installed it with hash enforcement.
- Relevant tool versions: Unreal Engine is not installed yet.
- Terminal and executed interpreter/platform: zsh, with the worktree's `.venv/bin/python`.
- Available read/write/conditional-update/merge operations: Git over HTTPS with the owner's
  authenticated `gh`. Pull-request merge is expected to be available.
- Missing capabilities and their effect on this milestone: none known yet. Xcode is absent, which
  is the open compatibility point that the first start of the editor tests.

## Verification

- Commands actually executed and observed outcomes:
  - `tools/doctor_local.py` exited 0, both in the main checkout and in the worktree.
  - `tools/chat_workflow.py check` passed: 20 tasks on main, 21 with this record.
  - The plan helper's `validate` returned `pass`, at revision 3 with the approved SHA-256.
  - `cmp` and `shasum -a 256` matched the TRD with its approved copy.
- Failures: none.
- Pending and not-run checks: the documentation verifier, which runs before integration.
- Durable logs, review findings, and evidence links: none yet.
- Evidence locations and hashes: none yet.
- Relevant validation/CI results and source revisions: no hosted CI is used.
- Current review eligibility and any changes since review: not reviewed.

## Recovery

- Unpublished commits: none. `work/c278-unreal-trial` and `work/c278-opening` are pushed.
- Unique uncommitted files: the review worktree `../OntoKin-worktrees/c278-review` will hold
  `REVIEW.md` once the reviewer writes it.
- Outstanding operations and owned processes:
  - the review subagent (review 0), running;
  - the Epic Games Launcher, started for the owner's steps.
- Unknown operation and its intended parent/tree/commit or request identity: none.
- Remote readback needed before retrying that operation: not applicable.
- Current blockers with concrete evidence: B1 in
  [BLOCKERS.md](../../../engineering/unreal-trial-c278/BLOCKERS.md). It needs the owner's Epic
  sign-in, the owner's decision on Epic's pricing options and EULA, and the launcher steps.
- Unpublished work that must be recovered and its known location: none.
- Actual unpublished recovery payloads and declared external dependencies:
  - the delivered inputs, in `../OntoKin-local/c278/inputs/delivery-1/`;
  - the launcher image, in `../OntoKin-local/c278/downloads/launcher-1/`.

## Coordination

- Active workers and reserved files: C277's Director, in its own worktree, owns the paths that
  C277's record names. This session owns the paths in REQUIREMENTS.md.
- Actual subagents, assigned scopes, and unresolved worker activity: none so far.
- Integration owner, expiry, and latest verified ownership record: none. The lease is released,
  as STATUS at `95892ba5` shows.
- Lease status: released (C276 released it at 2026-11-30T23:22:06Z).
- Ownership released, renewed, transferred, or still uncertain: not applicable.

## Continuation

- One exact next action, inputs, acceptance gate, and stopping condition: see `next_action` in
  [task.json](task.json). Take review 0 into `work/c278-opening`, and integrate it under the lease
  once it is accepted. At the same time, follow B1 until the owner has started the 5.8.4
  installation.
- The condition that makes that action safe and useful to execute:
  - the lease is released;
  - main is at `209d56bb` or is reconciled;
  - the review record names a verdict for REQ-001 and REQ-002 with no open mandatory finding.

## Delivery

- Local checkpoint status: committed with the declaration commit.
- Verified push state, or unconfirmed: read back after the push.
- Actual merge/resulting-main checks, or remaining integration gate: both integrations remain.
- Branch retention/deletion evidence, or exact pending cleanup instruction: the branch is active.
- Durable evidence references: none yet.
- Integration state separate from saved-delivery state: not integrated.
- Published checkpoint revision and readback result: Git shows the later commit that carries this
  record.
