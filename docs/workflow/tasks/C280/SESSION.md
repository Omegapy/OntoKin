# C280 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-12-02 (America/Denver), working day 1, the closing checkpoint; the Director, a Claude Code session (claude-opus-5-5) in the Claude desktop application.
- Task, session, and agent or tool identity: C280, Stage 3: first body-shell correction after C279; owner token `c280-5f013f5b23d0`.
- Execution mode, and the entry document or record that declared it: `local`, from [LOCAL-START-HERE](../../../../LOCAL-START-HERE.md) through CLAUDE.md; recorded in `task.json`.
- Worktree and branch: `../OntoKin-worktrees/c280` on `work/c280-shell-correction` until the merge; the closing commit from the detached `../OntoKin-worktrees/c280-integrate`.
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

- Starting revision and closing state: base `423be7ac`; opening records merged by PR310 at `8daaabb4`; the checkpoint's candidate `b025e9fc` (code final at `a10185f5`) merged by PR311 at `be30a156`; this checkpoint is the closing commit on main, whose only parent is `be30a156`.
- Dirty and untracked state: none after the closing commit.
- Actual remote observation: `git ls-remote --heads origin` after each push; after the merge, main is the only remote head.
- Repository and main: Omegapy/OntoKin main `be30a156`, then the closing commit.
- Branch, PR and scope issue: `work/c280-shell-correction`, merged by [PR311](https://github.com/Omegapy/OntoKin/pull/311) and deleted by GitHub on merge; scope issue Omegapy/OntoKin#309, closed with a comment after the closing commit.
- Local checkouts: as INTEGRATION.json's `branches_and_worktrees` records them. C279's c279-integrate and c279-review are left as they are.

## Work

- Result: **the shell gate fails, kind shape control, at row B2** ([FIRST-SHELL-DECISION.md](../../../engineering/stage3-shell-correction-c280/FIRST-SHELL-DECISION.md), final). C279's three defects are gone; after the model's supported correction of the crown clearance to 30 mm, the arch openings keep 13.07 mm against the declared 20 mm, because the host's arch legs stand at 0.951 of the arch radius and `arch_minimum_clearance` is used by no expression.
- Requirements: all 42 addressed, with verdicts in [REQUIREMENTS-AUDIT.md](../../../engineering/stage3-shell-correction-c280/REQUIREMENTS-AUDIT.md). Not met: REQ-014, REQ-019 and REQ-029 (B2) and one line of REQ-008 (the base GLB checker does not refuse 0.4), which the owner closes. REQ-042's exclusions hold.
- Plan: PHASE-001 to PHASE-010, TASK-001 to TASK-048, done.
- Decisions made at closing: none beyond the records; what follows the failed gate is the owner's (REQ-035).
- Learning closeout: **updated**, four records (memory-c280-*) added with memory-apply against the expected digests; knowledge-summary --write shows no drift. C279's records on the bounded joint stay current.

## Environment

- Profile: python-verification in each worktree; visual-verification packages in `c280-check` (DEC-016) with node@22 v22.23.5.
- Interpreter, operating system and architecture: CPython 3.12.13 (Homebrew), macOS 26.6.2 (25G83), arm64.
- Tools: Blender 5.2.5 and Unreal Engine 5.8.4 beside the clone under ../OntoKin-local/tools; Claude Code 2.1.332 for the model sessions.

## Verification

- At the candidate: the routine driver with the visual job (`a10185f5`, 1,905.8 s) failed only by main's known baseline (one test, three skips), nothing new or worsened ([CHECKS.json](../../../engineering/stage3-shell-correction-c280/evidence/CHECKS.json)); the documentation verifier and the workflow check passed; the regeneration in a fresh checkout at `f503cfba` reproduced the GLBs, sidecars and both view images byte for byte.
- On the resulting main `be30a156`: the documentation verifier, the workflow check, the drift check, the interface documents check, the 28 protocol cases, the 103-part identity tests and the focused authoring subset ([INTEGRATION.json](../../../engineering/stage3-shell-correction-c280/INTEGRATION.json)).
- Review: a fresh-context reviewer rebuilt the candidate byte for byte and gave the same six verdicts; its second reading accepted the changed records (evidence/review-checkpoint/).
- Outputs outside Git: ../OntoKin-local/c280/, listed in [OUTPUTS.json](../../../engineering/stage3-shell-correction-c280/evidence/OUTPUTS.json); the sessions' raw records archived in two places with one SHA-256.
- No hosted CI is used.

## Recovery

- Unpublished commits: none after the closing commit's push.
- Unique uncommitted files: none.
- Outstanding operations and owned processes: none.
- Unknown operations: none.
- Blockers: none in this scope.

## Coordination

- Workers: the Director; the independent reviewer (a fresh-context subagent) finished.
- Integration lease: acquired by `8be9329f` for PR311 and released by the closing commit (STATUS).

## Continuation

- Next action: none in this scope. The owner selects what follows the failed gate, with its own requirements; the decision recommends a bounded correction of the prepared components (the arch's first and last sections placed by an expression of the tire radius and `arch_minimum_clearance`, with B2 checked from 20 mm up), and two of the eight model sessions remain. REQ-008's unmet line awaits the owner's closure. The plan tracker PLAN-20261202-A349EE38 awaits the owner's retirement invocation (DEC-004).
- Box: one working day used of two (target) and three (cap), 2026-12-02; two with C279's.

## Delivery

- Local checkpoint status: closed.
- Push state: the closing commit pushed without force and read back.
- Integration: PR310 (`8daaabb4`) and PR311 (`be30a156`), integrated development; no release.
- Branches: see INTEGRATION.json.
- (browser) not applicable.
