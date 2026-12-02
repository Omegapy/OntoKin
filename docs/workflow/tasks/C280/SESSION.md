# C280 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-12-02 (America/Denver), working day 1; the Director, a Claude Code session (claude-opus-5-5) in the Claude desktop application.
- Task, session, and agent or tool identity: C280, Stage 3: first body-shell correction after C279; owner token `c280-5f013f5b23d0`.
- Execution mode, and the entry document or record that declared it: `local`, from [LOCAL-START-HERE](../../../../LOCAL-START-HERE.md) through CLAUDE.md; recorded in `task.json`.
- Worktree and branch: `../OntoKin-worktrees/c280` on `work/c280-shell-correction`.
- Current user objective and bounded milestone: implement PLAN-20261202-A349EE38 (selection under DEC-003) up to the first-shell decision and the scope's closing.
- Task, requirements, and plan paths: [task.json](task.json), [REQUIREMENTS.md](REQUIREMENTS.md), [PLAN.md](PLAN.md).

## Context loaded

- Entry file and registry revision: LOCAL-START-HERE.md and docs/workflow/registry.json at `423be7ac`.
- Required read-set actually opened, with revision or hash: AGENTS.md, CLAUDE.md, LOCAL-START-HERE.md, ROLE.md, docs/workflow/PROTOCOL.md, CURRENT.json, STATUS.md (its lease lines), all at `423be7ac`. The plan's PLAN.md and PHASE-001. The TRD's intent, its RH4 sections, its context and its REQ-001 to REQ-002, at SHA-256 `4622519e…f5ce`. GOAL.md, HANDOFF.md, the specifications and the TRD's other requirement sections are read as each step needs them.
- Required files missing, truncated, or inaccessible: none.
- Current/deferred product work and applicable adopted contracts: stage 3, the correction of the first body shell only (REQ-042). The parametric and authoring-interface specifications are read before the steps that change them.
- Recall (TASK-004): run with `.venv/bin/python tools/chat_workflow.py lookup QUERY --mode ranked --execution-mode local` in the main checkout at `423be7ac`; the catalogs are identical in the worktree.
  - Queries: "bounded section rule flattening", "closing end centre line ridge", "mirrored GLB parts primitives", "account model sessions tool errors", "headless model client claude code", "unreal editor launch nanite import", "evidence logs outside git", "routine driver check_local baseline", "independent review separate worker subagent".
  - Selected records and how they apply:
    - `memory-c279-bounded-section-rule-flattens-sloping-surfaces`: the defect the new option removes; rechecked against curves.py `section_factors` (one factor per coordinate per section). Applies to PHASE-003 and PHASE-004.
    - `memory-c279-closing-end-meets-centre-plane-at-a-ridge`: the defect the end joint removes; no existing check covers it, hence the closure check G1/G2 (DEC-009).
    - `memory-c279-mirrored-glb-parts-have-one-primitive-per-half`: every measure of delivered positions reads every primitive of a mesh.
    - `memory-c279-session-account-lists-tool-errors`: the account marks every call with `is_error` and says what the model did next.
    - `memory-c279-unreal-interchange-builds-nanite-fallback-counts`: the Unreal import reports Nanite fallback counts and the rewritten DefaultEngine.ini as observed, not as failures.
    - `memory-c279-identity-comparison-repaired-for-parametric-binding`: the 103-part repair keeps focused regression coverage (REQ-027) without a rebuild.
    - `memory-c276-claude-code-mcp-image-content`: the preview image reaches the model through the MCP tool result.
    - `memory-c274-claude-cli-output-cap`: the launcher sets CLAUDE_CODE_MAX_OUTPUT_TOKENS as C279's launcher did.
    - `memory-c278-unreal-editor-python-launch-and-crash-dialogs`: use `-ExecCmds="py SCRIPT"` with a tick callback; the owner is told before the editor starts.
    - `memory-c278-hash-engine-project-and-give-reruns-to-an-executor`: hash the engine project before and after the run.
    - `memory-c272-ignored-evidence-files`: `*.log` is ignored, so OUTPUTS.json is compared with `git ls-files`.
    - `memory-routine-driver-partial-copy`: the driver's isolated copy lacks `.claude/`; tests of the scope read catalogs directly.
    - `memory-subagent-private-memory`: the review assignment records that a fresh-context subagent still receives the owner's private memory index.
  - Unresolved applicability: none.

## Source

- Starting revision and current code checkpoint: `423be7ac`; no code change yet.
- Dirty and untracked state: the owner's main checkout keeps the untracked TRD and plan tracker and the modified indexes until the declaration commit reaches main (DEC-004).
- Actual remote observation, with command and time, or offline and stale: `git ls-remote --heads origin` at about 2026-12-02T18:10Z: main `423be7ac`, the only head.
- Repository, actual main SHA/tree, and observation time: Omegapy/OntoKin main `423be7ac`.
- Active branch/head, open PR, and scope issue: `work/c280-shell-correction`; no PR yet; the scope issue follows the declaration commit.
- Local checkout identity and unpublished changes, if a workspace exists: ../OntoKin-worktrees/c280; C279's c279-integrate and c279-review are left as they are.

## Work

- Requirements completed, incomplete, blocked, and excluded: none completed yet; REQ-042's exclusions hold.
- Completed acceptance items and last completed gate: TASK-001 (startup report), TASK-002 (branch, worktree, environment).
- Changed artifact paths and exact code/input identities: docs/workflow/tasks/C280/*; the TRD, the plan tracker and the indexes, committed unchanged.
- Decisions made: task ID C280 (unused at reconciliation); owner token c280-5f013f5b23d0.
- Remaining items: TASK-003 to TASK-048.
- Learning checkpoint result and capture preference: recall recorded above; closeout at closing.

## Environment

- Profile and its readiness: python-verification is ready in the worktree, created in place by `python3.12 tools/bootstrap_local.py`. visual-verification is not prepared in the worktree (Node v26 on PATH; npm dependencies missing); it is prepared in `c280-check` under DEC-016 when the checks need it.
- Interpreter, operating system and architecture: CPython 3.12.13 (Homebrew), macOS 26.6.2 (25G83), arm64.
- Manifest and lock identities: tools/local-environment.json and tools/native-reader-verification-macos-arm64-cp312.lock at `423be7ac`.
- Relevant tool versions: Node.js v26.13.1 on PATH, node@22 at /opt/homebrew/opt/node@22; Blender 5.2.5 and Unreal Engine 5.8.4 beside the clone under ../OntoKin-local/tools; `claude --version` 2.1.332 (Claude Code).
- Terminal and executed interpreter/platform: zsh; `.venv/bin/python` of each checkout.
- Available read/write/conditional-update/merge operations: authenticated git and gh, as observed with fetch and ls-remote.
- Missing capabilities and their effect on this milestone: none known.

## Verification

- Commands actually executed and observed outcomes: doctor (python-verification ready) and workflow check (passed, 23 tasks) in the main checkout; plan helper `validate` (pass); doctor in the worktree (python-verification ready).
- Failures: none.
- Pending and not-run checks: everything of PHASE-002 onwards.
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
- Integration owner, expiry, and latest verified ownership record: none held; the lease is released (STATUS, c279-d2e0120f8aa7).
- Lease status: released.
- Ownership released, renewed, transferred, or still uncertain: not applicable.

## Continuation

- One exact next action, inputs, acceptance gate, and stopping condition: TASK-003's declaration commit and publication, then TASK-005's message, then PHASE-002 (baseline and opening records).
- The condition that makes that action safe and useful to execute: the workflow check passes on these records, and the committed TRD, tracker and indexes are byte-identical to the main checkout's copies.

## Delivery

- Local checkpoint status: open.
- Verified push state, or unconfirmed: unconfirmed until the declaration commit is pushed and read back.
- Actual merge/resulting-main checks, or remaining integration gate: the opening records and the checkpoint (DEC-005).
- Branch retention/deletion evidence, or exact pending cleanup instruction: the branch is active.
- Durable evidence references: none yet.
- Integration state separate from saved-delivery state: not integrated.
- Published checkpoint revision and readback result: none yet.
- (browser) Required session ZIP delivery still open, with intended filename and folder: not applicable.
- (browser) Latest confirmed saved recovery/handoff identity, version, size and SHA-256: not applicable.
