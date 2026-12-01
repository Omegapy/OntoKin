# C278 session checkpoint

Every time below is either observed from command output or taken from a commit. The commit that
carries this record is later than every time in it.

## Identity

- Checkpoint time and author identity: 2026-12-01T18:51Z (2026-12-01 11:51 MST).
  - Written by the Director's Claude Code session (`claude-opus-5-5`) in the owner's Claude
    desktop application. The C277 Director started this session for this scope.
  - Earlier checkpoints are in the commits `cbc29979` (02:51:19Z), `21dfef3c` (03:18:24Z),
    `72b78c20` (03:35:04Z, the checkpoint of 03:34Z), `9f19fe8a` (06:31:00Z, the checkpoint
    of 06:29Z), `0e6b6e32` (15:25:36Z), `0680731c` (16:26:02Z, the checkpoint of 16:25Z) and
    `811efe61` (17:31:48Z, the checkpoint of 17:31Z) and `7cf09b9e` (the checkpoint of
    18:21Z).
- Task, session, and agent or tool identity: C278, Stage 1U: Unreal Engine 5.8.4 feasibility
  trial. Owner token `c278-05a668fb02fb`, which serves as both Director and integration owner.
- Execution mode, and the entry document or record that declared it: `local`, declared by
  [LOCAL-START-HERE](../../../../LOCAL-START-HERE.md). This session started from that document in
  the owner's persistent clone.
- Worktree and branch:
  - `../OntoKin-worktrees/c278` on `work/c278-unreal-trial`, with its own `.venv`.
  - The documentation-only opening candidate `work/c278-opening` was merged by PR301; its
    branch and worktree no longer exist.
  - Review 0 worked in `../OntoKin-worktrees/c278-review` on the local branch `work/c278-review`,
    which is kept for review 1.
  - `task.json` lists all three under `branches`.
- Current user objective and bounded milestone:
  - The objective is the owner's session goal "execute:", which names PLAN-20261201-74587994
    (this scope) and PLAN-20261201-1DEE3381 (C277, in its own session).
  - PHASE-001 to PHASE-007 are complete: the trial ran on 2026-12-01, one prepared-environment day.
    Stage 3 is a go; stage 5 is a no-go at the declared settings (the pendulum's hinge loses
    amplitude at 1/60 s), with diagnostics showing that 8 substeps pass. The milestone now is
    PHASE-008 (report, checks, audit, preservation, review 1), then the integration (PHASE-009).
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
  - `work/c278-unreal-trial` merged main `209d56bb` at `1f6e99a2`, main `3be43f89` at
    `b0acd136` and main `504d2ff0` at `0670eb65` (`main_merges` in `task.json`). Main has since
    moved to `8b489fc2` (C277 closed); the work branch merges it before its integration. This
    checkpoint is the first commit after `4f01dbb9`.
  - `work/c278-opening` started from `bbb4edc9` and merged main `209d56bb` at `11f656d9`. Its
    candidates were `6192532c` (review 0, round 1), `64d49d74` (round 2) and `14d2a98e` (round
    3, accepted); PR301 merged `6dc2e928` at `4581ee02`.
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
  - At 06:30:35Z it showed main `504d2ff0` (C277's feasibility checkpoint, PR302, with the lease
    released) and `work/c278-unreal-trial` at `b0acd136`; `work/c277-stage2-geometry` was absent,
    deleted on merge.
- Repository, actual main SHA/tree, and observation time: Omegapy/OntoKin, main `504d2ff0`, tree
  `737885d3`, at 06:30:35Z.
- Active branch/head, open PR, and scope issue: no open pull request (PR301 is merged); scope
  issue #299, opened at 02:51:38Z.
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
  - The last completed gate is the opening integration (TASK-006): PR301 merged at `4581ee02`
    under the lease (acquired by `ef4ed862`, released by `3be43f89`), and the resulting main
    passed its checks
    ([INTEGRATION.json](../../../engineering/unreal-trial-c278/INTEGRATION.json)).
  - TASK-001 to TASK-007 are done. TASK-005 verified the record of REQ-002 on main
    ([REQ-002-VERIFICATION.md](../../../engineering/unreal-trial-c278/evidence/REQ-002-VERIFICATION.md)).
  - TASK-010, TASK-012 and TASK-013 are done on the work branch. They cover the sources (`9aba16f4`),
    the delivery, reproduced byte for byte, and REFERENCE-AND-TOLERANCES.md (`4972db7d`, before
    any simulation). They also cover the reference and comparison code and their focused tests.
  - TASK-011 is in progress: its declared side was committed in `4972db7d`. The engine-setting
    side of MAPPING.json follows at TASK-014.
  - TASK-008 is done: B1 was removed by the owner at about 14:57Z, and Unreal Engine 5.8.4
    (changelist 58902052, Core Components only) was installed at about 15:02Z. It was started
    before its listed dependency TASK-006; the note on TASK-008 in `task.json` gives the reason.
  - TASK-009 is done. The first start (15:16:43Z to 15:18:28Z) ended at the Metal renderer:
    "Unreal Engine requires Xcode to compile shaders for Metal" (B2). A diagnostic start without a
    renderer (15:19:46Z to 15:22:53Z) ran the probe. The owner chose Xcode 26.1.1, then installed
    Xcode 27.2 from the Mac App Store; with it and its Metal Toolchain the editor started with its
    renderer (16:22:42Z to 16:23:40Z). Every start crashes after it logs "Exiting.".
  - Review 0, round 1, raised M1 to M3 and O1 to O7. Round 2 closed M1, M2 and O1 to O6, and
    raised N1 to N3 (mandatory) and P1 to P5 (optional). Round 3 accepted the candidate
    `14d2a98e` with no mandatory finding open, and left two optional notes, Q1 and Q2. Both are
    taken up in the commit after `0670eb65`: Q1 restates the untested launcher clause in
    UNREAL-DEPENDENCY.json as an expectation, and Q2 is answered by naming commits in this
    record instead of "the commit that carries this record".
- Changed artifact paths and exact code/input identities:
  - `docs/engineering/unreal-trial-c278/`, `examples/unreal-trial/`, `docs/workflow/tasks/C278/`
    and the TRD.
  - The inputs are recorded in `docs/engineering/unreal-trial-c278/evidence/INPUTS.json`.
  - The outputs kept so far are recorded in
    `docs/engineering/unreal-trial-c278/evidence/OUTPUTS.json`, on the work branch.
  - Main at `504d2ff0` (C277's feasibility checkpoint, PR302) changed `ontokin/`. After its merge
    into the work branch (`0670eb65`), a fresh delivery reproduced every input GLB, sidecar and
    binding byte for byte, so the trial's declarations stay bound to the same hashes
    (`later_reproduction_checks` in INPUTS.json).
- Decisions made:
  - TASK-004 is carried under REQ-001.
  - The opening integration used its own documentation-only branch (see `branches` in
    `task.json`).
  - The work branch merges main whenever main moves; each merge is listed under `main_merges`
    in `task.json`.
  - The period check uses all zero crossings, decided before any run.
  - The owner's answer on the second copy of the captures ("Mac internal disk") is recorded in
    [OWNER-DECISIONS.md](../../../engineering/unreal-trial-c278/OWNER-DECISIONS.md).
- Remaining items: PHASE-008 and PHASE-009, and the owner's decision on a revised physics setting for stage 5.
- Learning checkpoint result and capture preference: at closing.
- Corrected slips:
  - A relative `--out` path resolved against the worktree and created
    `OntoKin-worktrees/OntoKin-local/c278/scratch/try1/`. It held the first trial delivery: the
    three objects' GLBs, sidecars, program stores and interface outputs. That delivery was moved to
    `../OntoKin-local/c278/scratch/try1/`, and the emptied folders were removed, within minutes.
  - Times in the records were several times estimated rather than observed: in the first records,
    at round 1 (O3) and at round 2 (N3). Each was replaced by an observed time. From this
    checkpoint on, a time is written only from command output or a commit.
  - Commit `fb1f1f38` was made with a failing workflow check (TASK-022's artifact RESULTS.md did not
    yet exist), because the session again read only the first line of the check's output. It was
    fixed in `811efe61`. The full output is read before every commit.
  - A shell loop whose arguments zsh did not split started six editor runs with an empty case.
    They stopped at once and are kept as `runs/invalid-invocations-1`, not as trial runs. Later
    loops run under bash with explicit arguments.
  - The trial's editor runs started Unreal's crash reporter, which crashed and put system dialogs on
    the owner's screen. The owner reported four. The session closed the two reporters its runs had
    left open, and changed the launch form so that a run exits cleanly
    (`evidence/ENGINE-SIDE-EFFECTS.json`).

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
  - Unreal Engine 5.8.4, changelist 58902052, is installed in
    `../OntoKin-local/tools/unreal-engine-5.8.4/UE_5.8`; its embedded Python is 3.11.8.
- Terminal and executed interpreter/platform: zsh, with the worktree's `.venv/bin/python`.
- Available read/write/conditional-update/merge operations: Git over SSH and the owner's
  authenticated `gh`. Pull-request merge is available; C277 used it for PR300.
- Missing capabilities and their effect on this milestone: none known. Xcode 27.2 (27B52) and its
  Metal Toolchain 27B47 are installed; Xcode 27.2 lies outside Epic's stated range for 5.8.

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
      round 2 (N2), found it. Commit `72b78c20` adds OUTPUTS.json, and the check passes from
      there on. The full output of each check is read from now on.
  - `checks/verify_req002_record.py`: all 28 quotations are found. Control 1 passes. Control 2
    executes 28 alterations and reports each one missing.
  - The focused tests of `reference/`, `compare/` and `scripts/editor/` pass on the work branch.
  - On the resulting main `4581ee02` of the opening integration: the documentation verifier, the
    workflow check, the knowledge-summary drift check and the REQ-002 quotation check passed.
  - On `0670eb65`, the work branch after merging main `504d2ff0`, between 06:27:56Z and
    06:28:02Z: the documentation verifier, the workflow check (22 tasks), the drift check, the
    REQ-002 quotation check, the focused tests (10, 22 and 4) and the input reproduction check
    passed.
- Failures:
  - The failing workflow check above.
  - Review 0's mandatory findings (M1 to M3, N1 to N3), all answered.
  - The first version of the revised check's second control caught 22 of 28 alterations and
    credited two that it did not run (N1). It was repaired.
- Pending and not-run checks: every engine check after the first start (TASK-009 with the
  renderer, and PHASE-005 on), review 1 of the result, and the checks on the resulting main after
  the result's integration.
- Engine runs so far: `first-start-1` (stopped by B2) and `diagnostic-nullrhi-1` (probe written,
  exit code 1 from a crash at shutdown). Their files are listed in OUTPUTS.json. Because the first
  start exited with 0 without running its script, `run_editor.py` counts a run as successful only
  when every expected output file exists as well.
- Durable logs, review findings, and evidence links:
  `docs/engineering/unreal-trial-c278/evidence/review-0/` (ASSIGNMENT.md, REVIEW.md, REVIEW-2.md,
  REVIEW-3.md).
- Evidence locations and hashes: under `../OntoKin-local/c278/`, recorded in INPUTS.json,
  OUTPUTS.json and UNREAL-DEPENDENCY.json.
- Relevant validation/CI results and source revisions: no hosted CI is used.
- Current review eligibility and any changes since review: the opening records were reviewed and
  integrated. Review 1 covers the result, with everything on the work branch since `14d2a98e`.

## Recovery

- Unpublished commits: none once this record is pushed with its commit.
- Unique uncommitted files: none.
- Outstanding operations and owned processes: none of this session's. The Epic Games Launcher
  and its UnrealEditorServices helper keep running; the launcher was restarted for the owner's
  sign-in. No editor, Zen server or trace server is left running. Review 0's subagent has
  finished.
- Unknown operation and its intended parent/tree/commit or request identity: none.
- Remote readback needed before retrying that operation: not applicable.
- Current blockers with concrete evidence: none open. B1 was removed at about 14:57Z and B2 at
  16:23:40Z ([BLOCKERS.md](../../../engineering/unreal-trial-c278/BLOCKERS.md)).
- Unpublished work that must be recovered and its known location: none.
- Actual unpublished recovery payloads and declared external dependencies:
  - the delivered inputs, in `../OntoKin-local/c278/inputs/delivery-1/`;
  - the launcher image, in `../OntoKin-local/c278/downloads/launcher-1/`.

## Coordination

- Active workers and reserved files:
  - C277's Director works in its own worktree and owns the paths that C277's record names.
  - This session owns the paths listed in REQUIREMENTS.md.
- Actual subagents, assigned scopes, and unresolved worker activity: review 0 by a separate
  subagent, three rounds, each finished.
- Integration owner, expiry, and latest verified ownership record: none held. This scope held
  the lease from 03:39:16Z (`ef4ed862`) to 03:40:18Z (`3be43f89`) for PR301. C277 then held it
  for PR302 and released it at 06:24:29Z (`504d2ff0`), as STATUS on main `504d2ff0` shows.
- Lease status: released. It is read again before acquisition.
- Ownership released, renewed, transferred, or still uncertain: not applicable.

## Continuation

- One exact next action, inputs, acceptance gate, and stopping condition: see `next_action` in
  [task.json](task.json).
  - TASK-029: review 1 accepted `7cf09b9e` with mandatory fixes M1 to M4. They are fixed in
    `39b8cd51`, with a rerun from a fresh checkout (FRESH-RERUN.json); round 2 of the review follows,
    then PHASE-009.
  - The owner decided the stage 5 question at 17:44:56Z: close with the no-go at the declared
    settings. The requirements audit's not-met lines were answered by runs from 17:46Z to 18:12Z.
  - The checks ran on `39b8cd51` from 18:50:30Z to 18:50:37Z and passed (CHECKS.json).
- The condition that makes that action safe and useful to execute:
  - every judged result is recorded in RESULTS.md, RESULT.json and the evidence files;
  - nothing is installed beyond the approval and the owner's decisions.

## Delivery

- Local checkpoint status: committed on `work/c278-unreal-trial` with REPORT.md, the requirements
  audit, the check records and the response to review 1 (TASK-026 to TASK-029).
- Verified push state, or unconfirmed: read back from the remote after each push.
- Actual merge/resulting-main checks, or remaining integration gate: the opening records are
  integrated (PR301 at `4581ee02`, resulting-main checks passed). The result's integration
  (TASK-030) remains.
- Branch retention/deletion evidence, or exact pending cleanup instruction:
  `work/c278-opening` is merged and deleted (remote by GitHub, local by this session).
  `work/c278-unreal-trial` and the local `work/c278-review` are active. The plan for each is in
  `task.json` under `branches`.
- Durable evidence references: INPUTS.json, OUTPUTS.json, UNREAL-DEPENDENCY.json,
  HOST-INSPECTION.json, REQ-002-VERIFICATION.md and review 0's records.
- Integration state separate from saved-delivery state: the opening records are integrated; the
  result is not.
- Published checkpoint revision and readback result: the commit with the check records on
  `work/c278-unreal-trial`, read back from the remote after its push.
