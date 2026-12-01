# C277 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-12-01T03:10Z (2026-11-30 20:10 MST), the Director's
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
  own session). Milestone now: the opening records (PHASE-001, PHASE-002), then the checkpoint.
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

- Requirements completed, incomplete, blocked, and excluded: none completed; REQ-001 to REQ-041
  open; stage 3 to 5 and the Unreal trial's work excluded.
- Completed acceptance items and last completed gate: TASK-001 (startup report given to the owner
  before the first change), TASK-002 (worktree and environment ready, doctor passes, tree clean
  before these records), TASK-003 (declaration commit `8614922e`, branch published, issue #298),
  TASK-004 (recall above), TASK-005 (the owner's three answers, OWNER-DECISIONS.md), TASK-006
  (the approval record, `1b6d7ae6`, corrected after review 0).
- Changed artifact paths and exact code/input identities: `docs/workflow/tasks/C277/*`; the TRD
  with SHA-256 `f6c0b5a47d7a4fa8dc1a8576ff31cb44d64f537b80470c739987e9edb86b7dc9`.
- Decisions made: C277 was unused and is taken; C278 is left for the Unreal trial. This scope
  started first and therefore writes the record of REQ-002.
- Remaining items: TASK-007 (re-review, lease, merge of the opening records), PHASE-003 onward.
- Learning checkpoint result and capture preference: not yet; at closing.

## Environment

- Profile and its readiness: python-verification ready in the worktree (doctor exit 0);
  visual-verification not prepared in the worktree (its preparation is an owner decision, DEC-015);
  ready in the main checkout with Node 22 from the Homebrew keg `node@22`.
- Interpreter, operating system and architecture: `.venv/bin/python` (Python 3.12.13), macOS 26.6.2,
  arm64.
- Manifest and lock identities: `tools/native-reader-verification-macos-arm64-cp312.lock` (7
  packages, hash-enforced).
- Relevant tool versions: Node v26.13.1 first on PATH, v22.23.5 in the `node@22` keg; Blender 4.3.2
  and 5.2.5 beside the clone.
- Terminal and executed interpreter/platform: zsh; the worktree's `.venv/bin/python`.
- Available read/write/conditional-update/merge operations: authenticated Git and `gh`.
- Missing capabilities and their effect on this milestone: none observed.

## Verification

- Commands actually executed and observed outcomes: `tools/doctor_local.py` (main and worktree,
  exit 0); `tools/chat_workflow.py check` (passed, 21 tasks, with C277); the plan helper's
  `validate` for both plans (pass, revision 3, SHA-256 as approved).
- Failures: the visual-verification doctor in the main checkout exits 1 with Node 26 first on PATH
  and is ready with `--node` pointing at Node 22.
- Pending and not-run checks: everything after the declaration commit.
- Durable logs, review findings, and evidence links: none yet.
- Evidence locations and hashes: none yet.
- Relevant validation/CI results and source revisions: no hosted CI is used.
- Current review eligibility and any changes since review: not yet a candidate.

## Recovery

- Unpublished commits: none before the declaration commit.
- Unique uncommitted files: none beyond these records.
- Outstanding operations and owned processes: none.
- Unknown operation and its intended parent/tree/commit or request identity: none.
- Remote readback needed before retrying that operation: none.
- Current blockers with concrete evidence: none.
- Unpublished work that must be recovered and its known location: none.
- Actual unpublished recovery payloads and declared external dependencies: none.

## Coordination

- Active workers and reserved files: the C278 session (the Unreal trial), started by this Director
  at about 02:50Z in its own session, which works in its own worktree; it owns `docs/engineering/unreal-trial-c278/`,
  `docs/engineering/unreal-editor-boundary/`, `examples/unreal-trial/`,
  `docs/workflow/tasks/C278/` and one link in `docs/engineering/semantic-export-c210/UNREAL-INTEROP.md`.
- Actual subagents, assigned scopes, and unresolved worker activity: the review-0 subagent in
  `../OntoKin-worktrees/c277-review` (review commit `812f1b36`), resumed for the re-review.
- Integration owner, expiry, and latest verified ownership record: none; lease released at
  `95892ba5`.
- Lease status: released.
- Ownership released, renewed, transferred, or still uncertain: not applicable.

## Continuation

- One exact next action, inputs, acceptance gate, and stopping condition: TASK-007, obtain the
  re-review of the fixes of review 0, then acquire the lease, merge the opening records as a
  documentation-only change and name the scope in STATUS and CURRENT; tell C278 the record is on
  main.
- The condition that makes that action safe and useful to execute: the lease is released and
  main is still `95892ba5`, both read immediately before acquiring.

## Delivery

- Local checkpoint status: the declaration commit.
- Verified push state, or unconfirmed: read back after publication.
- Actual merge/resulting-main checks, or remaining integration gate: the opening records' gate
  (TASK-007).
- Branch retention/deletion evidence, or exact pending cleanup instruction: branch active.
- Durable evidence references: none yet.
- Integration state separate from saved-delivery state: not integrated.
- Published checkpoint revision and readback result: pending.
