# C278 session checkpoint

Every time below is either observed from command output or taken from a commit. The commit that
carries this record is later than every time in it.

## Identity

- Checkpoint time and author identity: 2026-12-01T03:34Z (2026-11-30 20:34 MST).
  - Written by the Director's Claude Code session (`claude-opus-5-5`) in the owner's Claude
    desktop application. The C277 Director started this session for this scope.
  - Earlier checkpoints are in the commits `cbc29979` (02:51:19Z) and `21dfef3c` (03:18:24Z).
- Task, session, and agent or tool identity: C278, Stage 1U: Unreal Engine 5.8.4 feasibility
  trial. Owner token `c278-05a668fb02fb`, which serves as both Director and integration owner.
- Execution mode, and the entry document or record that declared it: `local`, declared by
  [LOCAL-START-HERE](../../../../LOCAL-START-HERE.md). This session started from that document in
  the owner's persistent clone.
- Worktree and branch:
  - `../OntoKin-worktrees/c278` on `work/c278-unreal-trial`, with its own `.venv`.
  - The documentation-only opening candidate is on `work/c278-opening`, in
    `../OntoKin-worktrees/c278-opening`.
  - Review 0 worked in `../OntoKin-worktrees/c278-review` on the local branch `work/c278-review`.
  - `task.json` lists all three under `branches`.
- Current user objective and bounded milestone:
  - The objective is the owner's session goal "execute:", which names PLAN-20261201-74587994
    (this scope) and PLAN-20261201-1DEE3381 (C277, in its own session).
  - The milestone now is the opening integration (TASK-006). The engine's installation waits for
    the owner's in-person steps (B1).
- Task, requirements, and plan paths: [task.json](task.json), [REQUIREMENTS.md](REQUIREMENTS.md),
  [PLAN.md](PLAN.md), and the TRD
  `TRDs/trd_stage-1u-unreal-engine-5-8-4-feasibility-trial_2026-11-30.md`.

## Context loaded

- Entry file and registry revision: `LOCAL-START-HERE.md` and `docs/workflow/registry.json` at
  `95892ba5`. Neither changed on main up to `209d56bb`.
- Required read-set actually opened, with revision or hash:
  - at `95892ba5`: LOCAL-START-HERE, AGENTS and CLAUDE (as loaded into the session), STATUS (the
    lease section), CURRENT, the registry and its task validation rules;
  - the TRD in full;
  - the plan's identity, scope and decisions DEC-001 to DEC-015, PHASE-001 to PHASE-003 in full,
    and the tasks of PHASE-004 to PHASE-009;
  - C277's `task.json` and the head of its `SESSION.md`;
  - the record of REQ-002, and C277's owner-decisions record, on main at `209d56bb`.
- Required files missing, truncated, or inaccessible:
  - GOAL, ROLE and PROTOCOL were not reopened in full in this session. The plan's baseline
    records them at `95892ba5`, with digests, as read in full at planning. The commits on main
    after `95892ba5` change none of them; they change STATUS and CURRENT only as C277's records.
    Their sections are read as each step needs them.
- Current/deferred product work and applicable adopted contracts:
  - the direction of 2026-11-30, stage 1U;
  - `ontokin.semantic-export/0.1`, read-only here;
  - the C210 conceptual Unreal boundary;
  - OK-ENG-002's output tolerances, as starting values;
  - OK-ENG-006 and OK-ENG-009.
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
      Epic's own route, not brew; the lesson applies as "report any change to shared software
      before it happens".
    - The quaternion sign-equivalence lesson applies to the replay comparison: a control must
      alter actual capture bytes and handle q and -q as one rotation.
    - The export-ceiling lesson does not bind: the trial objects have at most three parts.

## Source

- Starting revision and current code checkpoint:
  - The base is `95892ba5da8017b620b0c0cee13e5984041234b7`.
  - `work/c278-unreal-trial` merged main `209d56bb` at `1f6e99a2`. Its checkpoint follows in the
    commit that carries this record.
  - `work/c278-opening` started from `bbb4edc9` and merged main `209d56bb` at `11f656d9`. Its
    candidates are `6192532c` (review 0, round 1) and `64d49d74` (round 2). The next candidate
    answers round 2.
- Dirty and untracked state:
  - There is none after each commit.
  - The main checkout keeps the untracked approved TRDs, the plan trackers and the modified
    indexes, untouched. Its untracked copy of this scope's TRD equals the committed blob byte for
    byte (`cmp`, between 03:11Z and 03:16Z).
- Actual remote observation, with command and time, or offline and stale:
  - `git ls-remote --heads origin` at 02:45:34Z showed main `95892ba5` and
    `work/c277-stage2-geometry` `1b6d7ae6`.
  - At about 03:09Z, after the push of `4972db7d`, it showed main `209d56bb`. That is after C277's
    opening integration (PR300 at `d9b167fa`) and the release of the lease at 03:06:26Z.
  - At 03:33:09Z, main was still `209d56bb`.
- Repository, actual main SHA/tree, and observation time: Omegapy/OntoKin, main `209d56bb` at
  03:33:09Z.
- Active branch/head, open PR, and scope issue: no pull request yet; scope issue #299, opened at
  02:51:38Z.
- Label: the C277 Director first wrote C278, its branch name and its owned paths, in `8614922e` at
  02:41:07Z, as plan DEC-002 proposes. This session's reconciliation at about 02:45Z then
  confirmed the label unused on main, in the registry, among the branches and on the remote
  (review 0, O6).

## Work

- Requirements completed, incomplete, blocked, and excluded:
  - None is closed in `task.json` yet.
  - REQ-001 and REQ-002 were accepted on their acceptance lines by review 0, round 2.
  - REQ-005 is blocked by B1.
- Completed acceptance items and last completed gate:
  - TASK-001 to TASK-005 and TASK-007 are done. TASK-005 verified the record of REQ-002 on main
    ([REQ-002-VERIFICATION.md](../../../engineering/unreal-trial-c278/evidence/REQ-002-VERIFICATION.md)).
  - TASK-010, TASK-012 and TASK-013 are done on the work branch. They cover the sources (`9aba16f4`),
    the delivery, reproduced byte for byte, and REFERENCE-AND-TOLERANCES.md (`4972db7d`, before
    any simulation). They also cover the reference and comparison code and their focused tests.
  - TASK-011 is in progress: its declared side was committed in `4972db7d`. The engine-setting
    side of MAPPING.json follows at TASK-014.
  - TASK-008 is in progress: the Epic Games Launcher 20.3.3 is installed and verified, and B1
    waits for the owner. It was started before its listed dependency TASK-006; the note on
    TASK-008 in `task.json` gives the reason.
  - Review 0, round 1, raised M1 to M3 and O1 to O7. Round 2 closed M1, M2 and O1 to O6, and
    raised N1 to N3 (mandatory) and P1 to P5 (optional). All of them are answered in this
    checkpoint and in the next opening candidate.
- Changed artifact paths and exact code/input identities:
  - `docs/engineering/unreal-trial-c278/`, `examples/unreal-trial/`, `docs/workflow/tasks/C278/`
    and the TRD.
  - The inputs are recorded in `docs/engineering/unreal-trial-c278/evidence/INPUTS.json`.
  - The outputs kept so far are recorded in
    `docs/engineering/unreal-trial-c278/evidence/OUTPUTS.json`, on the work branch.
- Decisions made:
  - TASK-004 is carried under REQ-001.
  - The opening integration uses its own documentation-only branch (see `branches` in
    `task.json`).
  - The period check uses all zero crossings, decided before any run.
  - The owner's answer on the second copy of the captures ("Mac internal disk") is recorded in
    [OWNER-DECISIONS.md](../../../engineering/unreal-trial-c278/OWNER-DECISIONS.md).
- Remaining items: TASK-006 (the round-2 answers, then the integration under the lease),
  TASK-008 (B1), TASK-009, and PHASE-005 to PHASE-009.
- Learning checkpoint result and capture preference: at closing.
- Corrected slips:
  - A relative `--out` path resolved against the worktree and created
    `OntoKin-worktrees/OntoKin-local/c278/scratch/try1/`. It held the first trial delivery: the
    three objects' GLBs, sidecars, program stores and interface outputs. That delivery was moved to
    `../OntoKin-local/c278/scratch/try1/`, and the emptied folders were removed, within minutes.
  - Times in the records were several times estimated rather than observed: in the first records,
    at round 1 (O3) and at round 2 (N3). Each was replaced by an observed time. From this
    checkpoint on, a time is written only from command output or a commit.

## Environment

- Profile and its readiness: core and python-verification are ready in the work worktree, and
  the doctor exits 0. visual-verification is a mismatch (Node.js 26; npm dependencies are not
  installed in this worktree), and this scope does not use it.
- Interpreter, operating system and architecture: CPython 3.12.13 (`.venv/bin/python`) on macOS
  26.6.2 arm64.
- Manifest and lock identities: `tools/native-reader-verification-macos-arm64-cp312.lock`, as the
  setup tool installed it with hash enforcement.
- Relevant tool versions:
  - The Epic Games Launcher 20.3.3 is installed in `/Applications`
    ([UNREAL-DEPENDENCY.json](../../../engineering/unreal-trial-c278/evidence/UNREAL-DEPENDENCY.json)).
  - Unreal Engine is not installed yet.
- Terminal and executed interpreter/platform: zsh, with the worktree's `.venv/bin/python`.
- Available read/write/conditional-update/merge operations: Git over SSH and the owner's
  authenticated `gh`. Pull-request merge is available; C277 used it for PR300.
- Missing capabilities and their effect on this milestone: Xcode is absent, which is the open
  compatibility point that the first start of the editor tests.

## Verification

- Commands actually executed and observed outcomes:
  - `tools/doctor_local.py` exited 0 in the main checkout, the work worktree and the review
    worktree.
  - The documentation verifier passed at every commit of both branches.
  - `tools/chat_workflow.py check`:
    - It passed on `work/c278-opening` at `6192532c` and `64d49d74`.
    - On `work/c278-unreal-trial` it **failed at every commit from `4972db7d` to `b68af773`**:
      TASK-010 was done while its artifact `evidence/OUTPUTS.json` was not committed.
    - The session read only the last line of the check's output and missed the failure. Review 0,
      round 2 (N2), found it. The commit that carries this record adds OUTPUTS.json, and the
      check passes there. The full output of each check is read from now on.
  - `checks/verify_req002_record.py`: all 28 quotations are found. Control 1 passes. Control 2
    executes 28 alterations and reports each one missing.
  - The focused tests of `reference/`, `compare/` and `scripts/editor/` pass on the work branch.
- Failures:
  - The failing workflow check above.
  - Review 0's mandatory findings (M1 to M3, N1 to N3), all answered.
  - The first version of the revised check's second control caught 22 of 28 alterations and
    credited two that it did not run (N1). It was repaired.
- Pending and not-run checks:
  - Review 0's re-review of the next opening candidate.
  - The checks on the resulting main after the opening integration.
- Durable logs, review findings, and evidence links:
  `docs/engineering/unreal-trial-c278/evidence/review-0/` (ASSIGNMENT.md, REVIEW.md, REVIEW-2.md).
- Evidence locations and hashes: under `../OntoKin-local/c278/`, recorded in INPUTS.json,
  OUTPUTS.json and UNREAL-DEPENDENCY.json.
- Relevant validation/CI results and source revisions: no hosted CI is used.
- Current review eligibility and any changes since review: the next opening candidate changes
  after round 2, and its changes are re-reviewed before the integration.

## Recovery

- Unpublished commits: none once this record is pushed with its commit.
- Unique uncommitted files: none. Review 0's records are copied into the opening candidate.
- Outstanding operations and owned processes: the Epic Games Launcher, started for the owner's
  steps. Review 0's subagent has finished its round.
- Unknown operation and its intended parent/tree/commit or request identity: none.
- Remote readback needed before retrying that operation: not applicable.
- Current blockers with concrete evidence: B1, in
  [BLOCKERS.md](../../../engineering/unreal-trial-c278/BLOCKERS.md). It needs the owner's Epic
  sign-in, the owner's decision on Epic's pricing options and EULA, and the launcher steps.
- Unpublished work that must be recovered and its known location: none.
- Actual unpublished recovery payloads and declared external dependencies:
  - the delivered inputs, in `../OntoKin-local/c278/inputs/delivery-1/`;
  - the launcher image, in `../OntoKin-local/c278/downloads/launcher-1/`.

## Coordination

- Active workers and reserved files:
  - C277's Director works in its own worktree and owns the paths that C277's record names.
  - This session owns the paths listed in REQUIREMENTS.md.
- Actual subagents, assigned scopes, and unresolved worker activity: review 0 by a separate
  subagent, two rounds so far, each finished.
- Integration owner, expiry, and latest verified ownership record: none held. The lease in
  STATUS on main `209d56bb` is released; C277 released it at 03:06:26Z.
- Lease status: released. It is read again before acquisition.
- Ownership released, renewed, transferred, or still uncertain: not applicable.

## Continuation

- One exact next action, inputs, acceptance gate, and stopping condition: see `next_action` in
  [task.json](task.json).
  - Take round 2 of review 0 and the answers to it into `work/c278-opening`.
  - Have the changes re-reviewed.
  - Once they are accepted, integrate the opening records under the lease.
  - At the same time, follow B1 until the owner has started the 5.8.4 installation.
- The condition that makes that action safe and useful to execute:
  - the lease is released;
  - main is at `209d56bb`, or has been reconciled;
  - the review record gives a verdict for REQ-001 and REQ-002 with no open mandatory finding.

## Delivery

- Local checkpoint status: committed on `work/c278-unreal-trial` with this record.
- Verified push state, or unconfirmed: read back from the remote after each push.
- Actual merge/resulting-main checks, or remaining integration gate: both integrations remain:
  the opening records (TASK-006) and the result (TASK-030).
- Branch retention/deletion evidence, or exact pending cleanup instruction: all three branches
  are active. The plan for each is in `task.json` under `branches`.
- Durable evidence references: INPUTS.json, OUTPUTS.json, UNREAL-DEPENDENCY.json,
  HOST-INSPECTION.json, REQ-002-VERIFICATION.md and review 0's records.
- Integration state separate from saved-delivery state: not integrated.
- Published checkpoint revision and readback result: Git shows the commit that carries this
  record.
