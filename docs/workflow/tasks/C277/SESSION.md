# C277 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-12-01T06:41Z (2026-11-30 23:41 MST), the Director's
  Claude Code session (`claude-opus-5-5`) in the owner's Claude desktop application.
- Task, session, and agent or tool identity: C277, Stage 2: geometry and basic materials; owner
  token `c277-36f7503bdca7` (Director and integration owner).
- Execution mode, and the entry document or record that declared it: `local`, declared by
  [LOCAL-START-HERE](../../../../LOCAL-START-HERE.md), from which this session started in the
  owner's persistent clone.
- Worktree and branch: `../OntoKin-worktrees/c277` on `work/c277-stage2-geometry`, with its own
  `.venv`.
- Current user objective and bounded milestone: the owner's session goal "execute:" naming
  PLAN-20261201-1DEE3381 (this scope) and PLAN-20261201-74587994 (C278, the Unreal trial, in its
  own session). Milestone now: the completion, from PHASE-009; the checkpoint is integrated (PR302, `2c9606aa`, records `504d2ff0`).
- Task, requirements, and plan paths: [task.json](task.json), [REQUIREMENTS.md](REQUIREMENTS.md),
  [PLAN.md](PLAN.md); TRD `TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md`.

## Context loaded

- Entry file and registry revision: `LOCAL-START-HERE.md` and `docs/workflow/registry.json` at
  `95892ba5`.
- Required read-set actually opened, with revision or hash: at `95892ba5`: LOCAL-START-HERE,
  AGENTS, CLAUDE, GOAL (first 40 lines and 'Invariants, budgets and completion'), STATUS (first 60
  lines and 'Main integration lease'), ROLE, registry, CURRENT, PROTOCOL (in full); both plans'
  identity, requirements and decisions; this plan's PHASE-001 and PHASE-002 in full.
- Required files missing, truncated, or inaccessible: none. The two TRDs are read by section as
  each step needs them.
- Current/deferred product work and applicable adopted contracts: the direction of 2026-11-30,
  stage 2; OK-ENG-009; the interface specification `ontokin.author/0.1`; C276's records. GOAL.md's
  wording is treated as approved, as C276's OWNER-DECISIONS records ("Approve as drafted"); the
  earlier sentence of the C276 report reopens nothing (RH2 section 7).
- Recall: queries "parametric geometry tessellation revolve loft" (no hit), "GLB export ceiling 100
  parts", "preview framing blender render", "independent review subagent worktree", "model session
  claude code mcp", "evidence outside git manifest", "routine driver check_local baseline" (ranked,
  local). Selected: memory-c276-glb-export-ceiling-at-100-parts,
  memory-c276-claude-code-mcp-image-content, memory-subagent-private-memory,
  memory-local-state-in-checkpoint, memory-c272-ignored-evidence-files,
  memory-routine-driver-partial-copy, memory-c273-blender-sphere-face-order,
  memory-c274-setup-lock-parallel, memory-c274-claude-cli-output-cap,
  memory-c275-bytecode-in-executing-checkout, memory-c275-scan-self-match,
  memory-c276-move-markdown-with-root-links, MEM-001, MEM-006, MEM-007. Unresolved applicability:
  the sphere face-order lesson concerns Blender's own mesh builder, not OntoKin's exporter; it
  applies only if a Blender-side mesh is compared byte for byte. The subagent lesson means each
  review's assignment records that a fresh subagent still receives the owner's private memory
  index.

## Source

- Starting revision and current code checkpoint: `95892ba5da8017b620b0c0cee13e5984041234b7`;
  the declaration commit follows this record.
- Dirty and untracked state: the worktree holds only this scope's new records and the TRD. The
  main checkout keeps the untracked approved TRDs and plan trackers and the modified indexes.
- Actual remote observation, with command and time, or offline and stale: `git ls-remote --heads
  origin` at about 2026-12-01T02:36Z: one head, main at `95892ba5`.
- Repository, actual main SHA/tree, and observation time: Omegapy/OntoKin, main `95892ba5`, at
  the time above.
- Active branch/head, open PR, and scope issue: `work/c277-stage2-geometry`; no pull request yet;
  scope issue [#298](https://github.com/Omegapy/OntoKin/issues/298).
- Local checkout identity and unpublished changes, if a workspace exists: the declaration commit is
  published with this record.

## Work

- Requirements completed, incomplete, blocked, and excluded: the checkpoint's requirements are
  met in the self-audit ([REQUIREMENTS-AUDIT](../../../engineering/stage2-geometry-c277/REQUIREMENTS-AUDIT.md)),
  pending review 1 (REQ-037) and the checks at the candidate (REQ-036); the completion's
  requirements are open; stages 3 to 5 and the Unreal trial's work excluded.
- Completed acceptance items and last completed gate: PHASE-001 to PHASE-007 (TASK-001 to
  TASK-031); the opening records integrated at `d9b167fa` (PR 300); the exit decision "continue"
  at `f624a606`.
- Changed artifact paths and exact code/input identities: after `f624a606`, `46a103e9` (the
  checkpoint's known failures in the registry and both specifications; the driver comparison,
  preservation and edit-size checks), `4b1c2ebd` (a preview made under other settings is not
  current), `c274abbe` (merge of main `3be43f89`, C278's opening records).
- Decisions made: the Agent/0.5 cohort and the visual job apply to the final driver run, because
  `ontokin/construction.py`, which the Agent/0.5 route and the construction demos import, changed.
- Remaining items: CHECKS.json and the checks at the candidate; review 1; integration (TASK-035);
  PHASE-009 to PHASE-013.
- Learning checkpoint result and capture preference: not yet; at closing.

## Environment

- Profile and its readiness: python-verification ready in each worktree; visual-verification
  prepared in `../OntoKin-worktrees/c277/tools` (the owner's approval, DEC-015) and in the main
  checkout; Node 22.23.5 from the `node@22` keg is put first on PATH for the visual checks.
- Interpreter, operating system and architecture: `.venv/bin/python` (Python 3.12.13), macOS 26.6.2,
  arm64.
- Manifest and lock identities: `tools/native-reader-verification-macos-arm64-cp312.lock` (7
  packages, hash-enforced); the Agent/0.5 pins of `tools/force-agent-verification-requirements.txt`
  are present in each `.venv`.
- Relevant tool versions: Node v26.13.1 first on PATH by default, v22.23.5 in the keg; Blender
  5.2.5 LTS beside the clone.
- Terminal and executed interpreter/platform: zsh; each worktree's `.venv/bin/python`.
- Available read/write/conditional-update/merge operations: authenticated Git and `gh`.
- Missing capabilities and their effect on this milestone: none observed.

## Verification

- Commands actually executed and observed outcomes: the routine driver at `f624a606` in
  `../OntoKin-worktrees/c277-check` (output `../OntoKin-local/c277/checks/driver-f624a606`);
  `checks/compare_driver.py` with its control (two C276 runs: same answers);
  `checks/preservation.py` at `f624a606` (passed; control failed as it should);
  `checks/edit_sizes.py` (passed); the documentation verifier, `chat_workflow.py check` (passed
  after the ledger correction) and the knowledge summary's check (passed).
- Failures: the workflow check had failed since TASK-017 was marked done (three ledger artifact
  paths that never existed); corrected. The rest is in REPORT.md's list.
- Pending and not-run checks: the driver at the candidate with `--full --force-agent`; the
  specimens, protocol cases and focused subset at the candidate.
- Durable logs, review findings, and evidence links: `docs/engineering/stage2-geometry-c277/evidence/`.
- Evidence locations and hashes: OUTPUTS.json; CHECKS.json when written.
- Relevant validation/CI results and source revisions: no hosted CI is used.
- Current review eligibility and any changes since review: the candidate is the commit that adds
  CHECKS.json and these records; review 1 follows.

## Recovery

- Unpublished commits: the branch's commits after `f624a606` until the next push.
- Unique uncommitted files: none after the candidate commit.
- Outstanding operations and owned processes: the routine driver run(s) in
  `../OntoKin-worktrees/c277-check`; the review-1 subagent in `../OntoKin-worktrees/c277-review`.
- Unknown operation and its intended parent/tree/commit or request identity: none.
- Remote readback needed before retrying that operation: none.
- Current blockers with concrete evidence: none for this scope. C278 waits for the owner to sign in
  to the Epic launcher and start the installation (C278's BLOCKERS.md).
- Unpublished work that must be recovered and its known location: the branch in
  `../OntoKin-worktrees/c277`.
- Actual unpublished recovery payloads and declared external dependencies: none.

## Coordination

- Active workers and reserved files: the C278 session in its own worktree with its owned paths
  (C278's task record); the review-1 subagent, which writes only its review record.
- Actual subagents, assigned scopes, and unresolved worker activity: review 0 done (`812f1b36`,
  `c1ef6840`); review 1 to be launched.
- Integration owner, expiry, and latest verified ownership record: none; main at `3be43f89`, lease
  released by C278.
- Lease status: released.
- Ownership released, renewed, transferred, or still uncertain: not applicable.

## Continuation

- One exact next action, inputs, acceptance gate, and stopping condition: PHASE-009, TASK-036, as
  task.json's `next_action` states; the specimens' sources change, so their bundles
  (`specimens/bundles.py`), deviation bounds, specimen checks and outputs manifest are regenerated
  and the earlier records stay as they were.
- The condition that makes that action safe and useful to execute: the branch equals main
  `504d2ff0` plus the integration record; the lease is released.

## Delivery

- Local checkpoint status: the checkpoint integrated; the branch continues for the completion.
- Verified push state, or unconfirmed: read back after each push.
- Actual merge/resulting-main checks, or remaining integration gate: PR302 merged at `2c9606aa`,
  records `504d2ff0`; resulting-main checks passed (INTEGRATION.json). The completion's integration
  (PHASE-013) remains.
- Branch retention/deletion evidence, or exact pending cleanup instruction: GitHub deleted the
  head branch on merge; it was pushed again for the completion.
- Durable evidence references: `docs/engineering/stage2-geometry-c277/`.
- Integration state separate from saved-delivery state: the checkpoint is integrated development
  on main.
- Published checkpoint revision and readback result: `504d2ff0` on main, read back.
