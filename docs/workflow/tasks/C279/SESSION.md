# C279 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-12-01T21:40Z (14:40 America/Denver); the Director, a Claude Code session (claude-opus-5-5) in the Claude desktop application.
- Task, session, and agent or tool identity: C279, Stage 3: first body-shell checkpoint; owner token `c279-d2e0120f8aa7`.
- Execution mode, and the entry document or record that declared it: `local`, from [LOCAL-START-HERE](../../../../LOCAL-START-HERE.md) through CLAUDE.md; recorded in `task.json`.
- Worktree and branch: `../OntoKin-worktrees/c279` on `work/c279-first-shell`.
- Current user objective and bounded milestone: execute PLAN-20261201-C5F03166 (selection under DEC-003) up to the first-shell decision.
- Task, requirements, and plan paths: [task.json](task.json), [REQUIREMENTS.md](REQUIREMENTS.md), [PLAN.md](PLAN.md).

## Context loaded

- Entry file and registry revision: LOCAL-START-HERE.md and docs/workflow/registry.json at `dfe923ca`.
- Required read-set actually opened, with revision or hash: AGENTS.md, CLAUDE.md, LOCAL-START-HERE.md, ROLE.md, docs/workflow/PROTOCOL.md, HANDOFF.md (its local section), CURRENT.json, STATUS.md (its lease section and the C276 to C278 entries), all at `dfe923ca`. The plan's PLAN.md and PHASE-001 and PHASE-002. The TRD's intent, its RH3 sections and its REQ-001 to REQ-004 and decisions, at SHA-256 `b95ae724…9aafb3`. GOAL.md, the registry and the TRD's other requirement sections are read as each step needs them.
- Required files missing, truncated, or inaccessible: none.
- Current/deferred product work and applicable adopted contracts: stage 3, first body-shell checkpoint only (REQ-041). The parametric and authoring-interface specifications are read before the steps that change them.
- Recall (TASK-004): run with `.venv/bin/python tools/chat_workflow.py lookup QUERY --mode ranked --execution-mode local` in the main checkout at `dfe923ca`, because the worktree's records were mid-creation and the lookup runs the structural check first. The catalogs are identical there.
  - Queries: "identity comparison cost assembly ceiling", "evidence outside git second copy archive", "routine driver check_local baseline", "independent review separate worker", "model session launcher headless", "blender pinned render preview", "unreal editor launch import interchange", "parametric loft tangent overshoot".
  - Selected records:
    - `memory-c277-identity-gate-edit-cost-at-assembly-scale`: the repair's cause.
    - `memory-c276-glb-export-ceiling-at-100-parts`: about the animated export only, which stays out of scope.
    - `memory-c278-hash-engine-project-and-give-reruns-to-an-executor`: hash the Unreal project before and after each run; assign engine steps to a worker that may run them.
    - `memory-c278-unreal-editor-python-launch-and-crash-dialogs`: use `-ExecCmds="py SCRIPT"` with a tick callback, not `-ExecutePythonScript`.
    - `memory-c278-chaos-hinge-loses-amplitude-at-60-hz`: the physics no-go is carried forward and no physics is run.
    - `memory-c272-ignored-evidence-files`: `*.log` is ignored, so check manifests against `git ls-files`.
    - `memory-routine-driver-partial-copy`: the driver's isolated copy lacks `.claude/`.
    - `memory-subagent-private-memory`: a fresh-context review subagent still receives the owner's private memory index, and the review assignment records that.
    - `memory-c276-claude-code-mcp-image-content`: a preview image reaches the model through the MCP tool result.
    - `memory-c274-claude-cli-output-cap`: the headless client sends max_tokens 128,000 unless `CLAUDE_CODE_MAX_OUTPUT_TOKENS` is set.
    - `memory-c277-blender-import-keeps-corner-order`: the render path compares normals by face and corner.
    - `memory-c275-bytecode-in-executing-checkout`: helper runs use `-I -B`.
  - Unresolved applicability: the parametric overshoot query returned no shape-control record; C277's report and the parametric specification govern it. The memory-audit for STATUS.md, `ontokin/parametric/service.py` and `tools/check_authoring.py` runs before each is edited.

## Source

- Starting revision and current code checkpoint: `dfe923caf2bc5a1c9cfd5b8e8ec2e909de279f29`; the declaration commit follows this record.
- Dirty and untracked state: the worktree holds only this task's new records and the copied TRD. The main checkout keeps its untracked plan directory and TRD and its two modified indexes, all left as they are.
- Actual remote observation, with command and time, or offline and stale: `git ls-remote --heads origin` at 2026-12-01T21:18Z showed only `main` at `dfe923ca`.
- Repository, actual main SHA/tree, and observation time: Omegapy/OntoKin main `dfe923ca` (tree `d89c2ec9`), 21:18Z.
- Active branch/head, open PR, and scope issue: `work/c279-first-shell`. No pull request is open. The scope issue is opened at publication (TASK-003).
- Local checkout identity and unpublished changes, if a workspace exists: worktree `../OntoKin-worktrees/c279`; its changes are unpublished until the declaration commit is pushed.

## Work

- Requirements completed, incomplete, blocked, and excluded: none completed; REQ-001 to REQ-041 open.
- Completed acceptance items and last completed gate: TASK-001 (startup report given to the owner before the first change) and TASK-002 (C279 free; worktree and environment ready).
- Changed artifact paths and exact code/input identities: docs/workflow/tasks/C279/*; the TRD, committed unchanged.
- Decisions made: none beyond the plan's DEC-001 to DEC-021.
- Remaining items: TASK-003 publication, TASK-005, then PHASE-002 onward.
- Learning checkpoint result and capture preference: the recall above; capture comes at closing.

## Environment

- Profile and its readiness: python-verification is ready in the worktree, with its environment created in place by `python3.12 tools/bootstrap_local.py --profile python-verification`. In the main checkout, visual-verification is ready with `--node /opt/homebrew/opt/node@22/bin/node`. In the worktree it is not prepared: the npm dependencies are missing (DEC-015, asked in TASK-005).
- Interpreter, operating system and architecture: CPython 3.12.13 (Homebrew), macOS 26.6.2 (25G83), arm64.
- Manifest and lock identities: tools/local-environment.json and tools/native-reader-verification-macos-arm64-cp312.lock at `dfe923ca`.
- Relevant tool versions: Node.js v26.13.1 on PATH, v22.23.5 at /opt/homebrew/opt/node@22; Blender 5.2.5 and Unreal Engine 5.8.4 beside the clone under ../OntoKin-local/tools.
- Terminal and executed interpreter/platform: zsh; `.venv/bin/python` of each checkout.
- Available read/write/conditional-update/merge operations: authenticated git and gh, as observed with fetch and ls-remote.
- Missing capabilities and their effect on this milestone: none known.

## Verification

- Commands actually executed and observed outcomes: the doctor (main checkout and worktree) reported python-verification ready. `chat_workflow.py check` passed on main (22 tasks). The plan helper's `validate PLAN-20261201-C5F03166` returned `ok`. `shasum -a 256` of the TRD gave `b95ae724…`, and of plan.json `fe70c449…`.
- Failures: none.
- Pending and not-run checks: the workflow check on these records follows before the commit.
- Durable logs, review findings, and evidence links: none yet.
- Evidence locations and hashes: none yet.
- Relevant validation/CI results and source revisions: no hosted CI is used.
- Current review eligibility and any changes since review: not applicable.

## Recovery

- Unpublished commits: none yet.
- Unique uncommitted files: this record set in the worktree.
- Outstanding operations and owned processes: none.
- Unknown operation and its intended parent/tree/commit or request identity: none.
- Remote readback needed before retrying that operation: none.
- Current blockers with concrete evidence: none.
- Unpublished work that must be recovered and its known location: none.
- Actual unpublished recovery payloads and declared external dependencies: none.

## Coordination

- Active workers and reserved files: the Director only.
- Actual subagents, assigned scopes, and unresolved worker activity: none.
- Integration owner, expiry, and latest verified ownership record: none. The lease is released (owner `records-retire-c277-c278`, commit `dfe923ca`).
- Lease status: released.
- Ownership released, renewed, transferred, or still uncertain: not applicable.

## Continuation

- One exact next action, inputs, acceptance gate, and stopping condition: publish the declaration commit and the scope issue (TASK-003), then put the owner decisions in one message (TASK-005), then PHASE-002's opening records.
- The condition that makes that action safe and useful to execute: the workflow check passes on these records, and the committed TRD is byte-identical to the approved copy.

## Delivery

- Local checkpoint status: in progress.
- Verified push state, or unconfirmed: not pushed yet.
- Actual merge/resulting-main checks, or remaining integration gate: all three integrations remain.
- Branch retention/deletion evidence, or exact pending cleanup instruction: the branch is active.
- Durable evidence references: none yet.
- Integration state separate from saved-delivery state: not integrated.
- Published checkpoint revision and readback result: none yet.
- (browser) Required session ZIP delivery still open, with intended filename and folder: not applicable.
- (browser) Latest confirmed saved recovery/handoff identity, version, size and SHA-256: not applicable.
