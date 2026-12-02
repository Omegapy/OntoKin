# C280 requirements

The requirements baseline is the approved
[TRD-20261202-13C76E9A](../../../../TRDs/trd_stage-3-first-body-shell-correction-after-c279_2026-12-02.md),
revision 2, SHA-256 `4622519ee9a774be92011a7762505a1a1b7b464b35c7948a61a6671fd4e0f5ce`. The TRD
states each requirement in full, with its sources, its acceptance criteria and its dependencies.
This file does not restate them. `task.json` carries REQ-001 to REQ-042 with the TRD's own
headings and the number of acceptance lines (193 in all), and records status and evidence.
Before the declaration commit, the committed copy of the TRD was compared with the approved,
untracked copy in the owner's main checkout with `cmp` and `shasum -a 256`, as DEC-004 requires.

The plan is PLAN-20261202-A349EE38, ready at revision 3, canonical SHA-256
`22da3233a2fc43fe369b1389be351939c65e15c9d7071c3355b0624ad2cafc51`. Its tasks TASK-001 to TASK-048
carry the TRD's acceptance lines (DEC-001) and appear in `task.json` under `plan` with their
acceptance and verification.

## Authority and selection

- The owner approved the TRD in conversation on 2026-12-02. Revision 2 is its `trd_done` record.
- The owner approved the plan at revision 1 with its decisions DEC-001 to DEC-022 as written, with
  the words "I approve". Revision 3 is the ready plan. On 2026-12-02 at about 18:05Z the plan
  helper's `validate` returned `pass` with no finding, and `shasum -a 256` of `plan.json` gave the
  SHA-256 above.
- Selection (REQ-001, DEC-003). On 2026-12-02 (America/Denver) the owner gave the instruction
  `/goal implement Implementation_Plans/Plan_stage-3-first-body-shell-correction-after-c279_2026-12-02_A349EE38/`
  in the Director's Claude Code session. No task record, branch, worktree, issue or pull request
  existed for this scope before it.
- The instruction does not make the decisions that the TRD keeps with the owner (its D15, the
  plan's DEC-003). Each is asked for only if it arises and is recorded in
  `docs/engineering/stage3-shell-correction-c280/OWNER-DECISIONS.md` and in `task.json` under
  `owner_decisions`: a client or configuration that differs from the authorized setup (REQ-023),
  an extension of the box (REQ-003), a change of a ceiling or of a budget limit (REQ-027), a wider
  geometry implementation after a reported missing capability and Manifold (REQ-036), what follows
  a failed gate or an exhausted box (REQ-035), a mandatory review finding closed by decision
  (REQ-034), and a revision of the requirements document.
- Settled and not asked again (TRD D04 to D06): the four decisions below, the model configuration
  with its cumulative ceiling, and the place of the second copy of the raw session records.

## The four decisions (REQ-002)

These four are settled. No record or message of this scope asks the owner for them again. The
table is RH4's, as the TRD reproduces it under "RH4's decisions on the four questions".

| Question | Decision | Implementation boundary |
| --- | --- | --- |
| 1. Accept Unreal 5.8.x, ordinary rigid bodies and constraints first, with an early go/no-go trial? | Yes. Retain the installed and tested Unreal Engine 5.8.4 build. | The early trial is complete. Use its import route for the corrected shell. No reinstallation, patch upgrade or repeat of the full physics trial is needed for this correction. |
| 2. Build an original car to class dimensions? | Yes: an original compact passenger car, exterior only. | Correct the shell with the existing dimensioned wheel references. Panels, glazing, lamps and wheel detail follow a successful shell gate. Interior, engine bay, opening panels and a complete vehicle simulator remain deferred. |
| 3. Use one evolving authoring profile, versioned per stage? | Use one coherent authoring experience, with contract versions determined by compatibility. | Stages organize delivery. Preserve existing meanings and defaults. Change only the identifiers whose consumers need a new contract; do not create a complete language, Agent, store and export family for every feature. |
| 4. Native curves, Manifold when needed, no OpenCASCADE? | Continue restricted native curves and surfaces. Keep Manifold optional for a demonstrated closed-solid Boolean need. Defer OpenCASCADE for this milestone. | The present failure identifies interpolation and component-construction problems. It does not demonstrate a need for a Boolean package or general CAD kernel. If the bounded correction cannot satisfy the shape, report the exact missing capability before expanding the geometry implementation. |

Who decided what, as RH4 reports it: the owner decided question 1 and accepts Unreal Engine 5.8.x.
The reviewer of RH4 decided questions 2 to 4, which the owner delegated. The direction record of
2026-11-30 adopted the four answers, and its approval record reaffirmed them.

A finding of this scope that speaks against one of the four is recorded with its evidence and
handled under REQ-036. It neither reopens the decision silently nor overrides it silently.

## Base and reconciliation (REQ-001)

RH4 reviewed main `423be7ac514e93895dd998da3a613ba107432b7e`. On 2026-12-02 at about 18:10Z,
`git ls-remote --heads origin` showed main at that same revision as the only remote head, equal
to the local main after `git fetch`. No commit of main follows that revision, so no change of the
geometry, the readers and checkers, the prepared components or the session limits has to be
reconciled. The branch `work/c280-shell-correction` starts at that revision.

## Tolerances (REQ-009, REQ-011, REQ-014, DEC-009)

To be committed by TASK-009, before the implementation that they judge and before the corrected
whole shell is judged. Until then the retained rows are C279's E1, E2, B1, B2 and S1
([C279's requirements](../C279/REQUIREMENTS.md#tolerances-req-010-dec-008)) and C277's T1 to T10
([C277's requirements](../C277/REQUIREMENTS.md#tolerances-req-013-dec-009)), unchanged.
