# C279 requirements

The requirements baseline is the approved
[TRD-20261201-B433CF40](../../../../TRDs/trd_stage-3-first-body-shell-checkpoint_2026-12-01.md),
revision 2, SHA-256 `b95ae724e4de35f5363e1aea2eac8198d39ed948ca30a0708fb29c48e69317aa`. The TRD
states each requirement in full, with its sources, its acceptance criteria and its dependencies.
This file does not restate them. `task.json` carries REQ-001 to REQ-041 with the TRD's own
headings and the number of acceptance lines (165 in all), and records status and evidence.
Before the declaration commit, the committed copy of the TRD was compared with the approved,
untracked copy in the owner's main checkout with `cmp` and `shasum -a 256`, as DEC-004 requires.

The plan is PLAN-20261201-C5F03166, ready at revision 3, canonical SHA-256
`fe70c44972eef2bff421a3a33ceeab9a00ea48790d6d71c5b327c08bb4ab16ea`. Its tasks TASK-001 to TASK-054
carry the TRD's acceptance lines (DEC-001) and appear in `task.json` under `plan` with their
acceptance and verification.

## Authority and selection

- The owner approved revision 1 of the TRD in conversation on 2026-12-01. Revision 2 is its
  `trd_done` record.
- The owner approved the plan at revision 1 with its decisions DEC-001 to DEC-021 as written, with
  the words "mark it ready". Revision 3 is the ready plan. At about 21:18Z on 2026-12-01 the plan
  helper's `validate` returned `ok` with no finding, and `shasum -a 256` of `plan.json` gave the
  SHA-256 above.
- Selection (REQ-001, DEC-003). At about 21:17Z on 2026-12-01 the owner gave the instruction
  `/goal execute Implementation_Plans/Plan_stage-3-first-body-shell-checkpoint_2026-12-01_C5F03166/`
  in the Director's Claude Code session. No task record, branch, worktree, issue or pull request
  existed for this scope before it.
- The instruction does not make the decisions that the TRD keeps with the owner (its D12, the
  plan's DEC-003). Each is asked for when it arises and is recorded in
  `docs/engineering/stage3-first-shell-c279/OWNER-DECISIONS.md` and in `task.json` under
  `owner_decisions`:
  - the model, its client, its settings and its authorization (REQ-023);
  - the preparation of the visual-verification profile in the scope's worktrees (DEC-015);
  - the place of the second copy of the raw session records (DEC-018);
  - only if they arise: what the shell sessions do when the repair is split out (REQ-008),
    Manifold on a demonstrated closed-solid Boolean need (REQ-015), a revision of the TRD, a
    change of a ceiling or of a budget limit (REQ-035), what follows a failed gate or an
    exhausted box (REQ-034), and a mandatory review finding closed by decision.

## The four decisions (REQ-002)

These four are settled. No record or message of this scope asks the owner for them again. The
table is RH3's, as the TRD reproduces it under "RH3's decisions on the four questions".

| Question | Decision | Implementation boundary |
| --- | --- | --- |
| 1. Accept Unreal 5.8.x, ordinary rigid bodies and constraints first, with an early go/no-go trial? | Yes. Keep the installed, tested Unreal Engine 5.8.4 pin. | The early trial is complete. Reuse its measured import route. Its physics no-go remains in force at the declared settings. No patch change or repeated installation is warranted by this review. |
| 2. An original car to class dimensions? | Yes. An original compact passenger car, exterior only. | Start with the shell and dimensioned wheel references. The full static exterior later adds panels, glazing, lamps and wheels. Interior, engine bay, opening panels and a complete vehicle simulator stay deferred. |
| 3. One evolving authoring profile, versioned per stage? | One coherent current authoring experience, with compatibility-driven contract versions. | Use stages to organize delivery. Change a source, protocol, store or export version only when its compatibility contract requires it. Preserve existing meanings and defaults; do not create a complete parallel contract family automatically for each feature. |
| 4. Native curves, Manifold when needed, no OpenCASCADE? | Continue restricted native curves and surfaces. Use Manifold only for a demonstrated closed-solid Boolean need; defer OpenCASCADE for this milestone. | C277 demonstrated useful native geometry. Keep its narrow backend boundary. If the shell exposes a concrete representation limit, revise that bounded decision before extending the implementation into a general geometry kernel. |

Who decided what, as RH3 reports it (TRD D04): the owner decided question 1 and accepts Unreal
5.8.x. The reviewer of RH3 decided questions 2 to 4, which the owner delegated. The direction
record of 2026-11-30 adopted the four answers, and its approval record reaffirmed them.

A finding of this scope that speaks against one of the four is recorded with its evidence and
handled under REQ-015. It neither reopens the decision silently nor overrides it silently.

## Base and reconciliation (REQ-001)

RH3 reviewed main `dfe923caf2bc5a1c9cfd5b8e8ec2e909de279f29`. At 2026-12-01T21:18Z,
`git ls-remote --heads origin` showed main at that same revision as the only remote head, equal
to the local main after `git fetch`. No commit of main follows that revision, so no file on which
a requirement relies has changed since the review. The branch `work/c279-first-shell` starts at
that revision.

## Tolerances (REQ-010, DEC-008)

Committed by TASK-018 on 2026-12-01 (America/Denver), before any commit that adds body-section
or shell geometry. The rows E1, E2, B1, B2 and S1 are the starting values of DEC-008. They are
engineering targets that this scope declares, not manufacturing tolerances. A later change of a
value is a dated entry below the table with its reason, made before the implementation that it
judges is committed. No value is loosened after a failure in order to pass.

Unless a row says otherwise, the rows of this scope are judged on the **independent evaluation of
the source-defined curve or surface** (`tools/parametric_shape_check.py`), which uses none of the
product's tessellation. They are never judged on the delivered mesh, and no record says that a
shape is right because its mesh bound holds.

| Row | Kind | What is judged | Value |
| --- | --- | --- | --- |
| E1 | envelope (shape intent) | Each overall extent of the source-defined body surface (overall length, body width, overall height) equals its named parameter, and the body's lowest point equals the ground clearance | within `0.5 mm` |
| E2 | envelope (shape intent) | Along a run that the source declares level or bounded, the surface does not leave the declared level or bound | by at most `0.5 mm` |
| B1 | boundary | Along a shared boundary, the two regions' delivered positions are identical value for value where the representation shares the samples; otherwise they agree | within `0.01 mm` (T6's local vertex limit) |
| B2 | boundary (wheel arch) | The arch's centre lies at the axle position in the side plane; the radial clearance between the arch boundary and the tire's nominal radius is nowhere below its declared minimum, and equals its declared value at the arch's crown | centre within `0.5 mm`; crown clearance within `0.5 mm` of its declared value |
| S1 | symmetry | Mirrored positions are identical after reflection where the representation mirrors; otherwise they agree | within `0.01 mm` |

C277's rows T1 to T10 apply unchanged
([C277's requirements](../C277/REQUIREMENTS.md#tolerances-req-013-dec-009)). T2, the mesh
approximation, stays at `1.0 mm` on the independent checker's bound. Wheel placement is judged by
T3 (`0.001 m`). Smooth and sharp transitions are judged by T8 (`0.01°` within a smooth region or
across a boundary declared smooth) and T9 (`> 0.01°` across a declared sharp edge).

**Visual quality** has no number in this table. RUBRIC.md judges it in the fixed views and the
highlight-line view.

### Dated changes of this table

None.
