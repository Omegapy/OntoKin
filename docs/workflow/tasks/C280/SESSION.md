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

- Starting revision and current code checkpoint: `423be7ac`; PHASE-004 complete at `d9a68304`; PHASE-005 complete at `c90423a2` (the corrected shell in DEC-010's second form and the starting project) and `b85b1b8f` (the readiness gate's first record); the slot narrowed to 0.25 mm at `56a550ee` (change 11) and the gate's second record with PHASE-006's declarations at `a328780f`, the second dry run at `1fe1d469`, plus the commit of this checkpoint.
- Dirty and untracked state: none after this checkpoint's commit.
- Actual remote observation, with command and time, or offline and stale: `git ls-remote --heads origin work/c280-shell-correction` after each push; the checkpoint commit read back after each push.
- Repository, actual main SHA/tree, and observation time: Omegapy/OntoKin main `423be7ac`.
- Active branch/head, open PR, and scope issue: `work/c280-shell-correction`; no PR yet; scope issue Omegapy/OntoKin#309.
- Local checkout identity and unpublished changes, if a workspace exists: ../OntoKin-worktrees/c280; ../OntoKin-worktrees/c280-check, detached at the base `423be7ac` for TASK-015, with the visual-verification packages in tools/node_modules (npm ci from the committed lock, 54 MB, no browser download: the cache holds Playwright's shells). C279's c279-integrate and c279-review are left as they are.

## Work

- Requirements completed, incomplete, blocked, and excluded: PHASE-001 to PHASE-004 done (TASK-001 to TASK-017). One acceptance line of TASK-015 is unmet: the base revision's GLB checker does not refuse a 0.4 sidecar (it never read the sidecar's contract and computes no surface from the recipe); COMPATIBILITY.md records it for the owner. REQ-042's exclusions hold.
- Completed acceptance items and last completed gate: PHASE-004's exit criteria: focused cases pass in the product against the independent calculation (FOCUSED-CASES.json), the nine existing sources keep their bytes (BYTE-IDENTITY.json), two of the three base readers refuse 0.4 (CONTRACT-REFUSAL.json), the focused cases' bounds are at most 0.54 mm, and the non-car example passes (SECTION-OPTION-COVER.json).
- Changed artifact paths and exact code/input identities: ontokin/parametric/{curves,backend,recipe,delivery,catalog,__init__}.py and one help text of ontokin/authoring/registry.py (no Python file directly in ontokin/); tools/parametric_shape_check.py, parametric_deviation_bound.py, verify_parametric_glb.py; tests/parametric_section_cases.py, parametric_check_controls.py, test_parametric_section_option.py, test_parametric_shape_check.py; examples/authoring/section-option-cover; the scope's records under docs/engineering/stage3-shell-correction-c280/.
- Decisions made: task ID C280; owner token c280-5f013f5b23d0; DEC-006's candidate (b) and DEC-007 (a) taken (SMALL-CASES.md); the focused cases' quality raised to 48 x 48 under C277's S1; the help text's joint sentence rewritten to stay within 1,024 bytes.
- Remaining items: TASK-030 to TASK-048 (PHASE-005 and PHASE-006 done: TASK-018 to TASK-029).
- Learning checkpoint result and capture preference: recall recorded above; closeout at closing.

## Environment

- Profile and its readiness: python-verification is ready in the worktree. visual-verification packages are installed in `c280-check` (DEC-016) with node@22 v22.23.5 and npm 10.9.9.
- Interpreter, operating system and architecture: CPython 3.12.13 (Homebrew), macOS 26.6.2 (25G83), arm64.
- Manifest and lock identities: tools/local-environment.json and tools/native-reader-verification-macos-arm64-cp312.lock at `423be7ac`.
- Relevant tool versions: Node.js v26.13.1 on PATH, node@22 at /opt/homebrew/opt/node@22; Blender 5.2.5 and Unreal Engine 5.8.4 beside the clone under ../OntoKin-local/tools; `claude --version` 2.1.332 (Claude Code).
- Terminal and executed interpreter/platform: zsh; `.venv/bin/python` of each checkout.
- Available read/write/conditional-update/merge operations: authenticated git and gh, as observed with fetch and ls-remote.
- Missing capabilities and their effect on this milestone: none known.

## Verification

- Commands actually executed and observed outcomes: `.venv/bin/python -m unittest discover -s tests -p 'test_parametric_*.py'`: 133 tests OK. `... -p 'test_authoring_*.py'`: 102 tests, 2 failures from this scope's help text (too long; committed copy stale), fixed, and `tests.test_authoring_registry` then passes (9 tests). The focused-case, byte-identity, refusal and cover checks as their records say. `tools/chat_workflow.py check` passes.
- Failures: the two help-text failures above (fixed); the base GLB checker's acceptance of 0.4 (recorded, unmet).
- PHASE-005 and PHASE-006: the eight configurations, the stations and the probe, run again at the 0.25 mm slot, all pass (READINESS.md, second record); the launcher's tests (7, 2 skipped) pass; two dry runs, no model call.
- Pending and not-run checks: PHASE-007 onwards; the full unit suite and the routine driver run at the code-final candidate (TASK-042).
- Durable logs, review findings, and evidence links: docs/engineering/stage3-shell-correction-c280/evidence/: BASELINE, SMALL-CASES, CHECK-CONTROLS, FOCUSED-CASES, BYTE-IDENTITY, CONTRACT-REFUSAL, SECTION-OPTION-COVER, SHELL-CONFIGURATIONS, STATIONS, READINESS-VIEWS, READINESS, SHELL-ASSEMBLY, SLOT-VISIBILITY.
- Evidence locations and hashes: outputs outside Git under ../OntoKin-local/c280/ (baseline, small-cases, check-controls, focused-cases, byte-identity, noncar, readiness, configurations, assembly, sessions).
- Relevant validation/CI results and source revisions: no hosted CI is used.
- Current review eligibility and any changes since review: not applicable.

## Recovery

- Unpublished commits: none; every commit is pushed after it is made.
- Unique uncommitted files: none.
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

- One exact next action, inputs, acceptance gate, and stopping condition: PHASE-007: session 1 (construction), `sessions/launch_session.py --session 1 --output-dir ../OntoKin-local/c280/sessions/session-1`, then sessions 2 and 3 with `--previous`, verifying the store after each, under the cumulative ledger (five of eight remain; three planned).
- The condition that makes that action safe and useful to execute: the readiness gate's second record passed (READINESS.md, both verdicts, 0.25 mm slot) and the owner is told with the views before session 1; PHASE-006's declarations are committed; the starting project's bundle SHA-256 and revision are in PREPARED-PROJECT.md; the client is 2.1.332.

## Delivery

- Local checkpoint status: open; checkpoint at the end of PHASE-006.
- Verified push state, or unconfirmed: pushed and read back after each commit.
- Actual merge/resulting-main checks, or remaining integration gate: the opening records and the checkpoint (DEC-005).
- Branch retention/deletion evidence, or exact pending cleanup instruction: the branch is active.
- Durable evidence references: as under Verification.
- Integration state separate from saved-delivery state: not integrated.
- Published checkpoint revision and readback result: the branch head after this checkpoint's commit, read back with git ls-remote.
- (browser) Required session ZIP delivery still open, with intended filename and folder: not applicable.
- (browser) Latest confirmed saved recovery/handoff identity, version, size and SHA-256: not applicable.
