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

Committed by TASK-010 on 2026-12-02 (America/Denver), before the product code of the new section
option, before the implementation of the new checks and before any commit of the corrected
whole-shell geometry. They are engineering targets that this scope declares, not manufacturing
tolerances. A later change of a value is a dated entry below the tables with its reason, made before
the result that it judges. No value is loosened after a failure in order to pass.

As in C279, the rows are judged on the **independent evaluation of the source-defined curve or
surface** (`tools/parametric_shape_check.py`), which uses none of the product's interpolation or
tessellation, unless a row says otherwise. No record says that a shape is right because its mesh
bound holds.

### Retained rows, unchanged

C279's rows ([C279's requirements](../C279/REQUIREMENTS.md#tolerances-req-010-dec-008)):

| Row | Kind | What is judged | Value |
| --- | --- | --- | --- |
| E1 | envelope (shape intent) | Each overall extent of the source-defined body surface (overall length, body width, overall height) equals its named parameter, and the body's lowest point equals the ground clearance | within `0.5 mm` |
| E2 | envelope (shape intent) | Along a run that the source declares level or bounded, the surface does not leave the declared level or bound | by at most `0.5 mm` |
| B1 | boundary | Along a shared boundary, the two regions' delivered positions are identical value for value where the representation shares the samples; otherwise they agree | within `0.01 mm` (T6's local vertex limit) |
| B2 | boundary (wheel arch) | The arch's centre lies at the axle position in the side plane; the radial clearance between the arch boundary and the tire's nominal radius is nowhere below its declared minimum, and equals its declared value at the arch's crown | centre within `0.5 mm`; crown clearance within `0.5 mm` of its declared value |
| S1 | symmetry | Mirrored positions are identical after reflection where the representation mirrors; otherwise they agree | within `0.01 mm` |

C277's rows ([C277's requirements](../C277/REQUIREMENTS.md#tolerances-req-013-dec-009)):

| Row | Kind | Value |
| --- | --- | --- |
| T1. An evaluated dimension equals its authored or derived value | source dimensions | at most `max(1e-12, 1e-12 × abs(reference))` in the quantity's canonical unit |
| T2. Largest distance between the declared parametric curve or surface and its delivered mesh, at car scale | mesh approximation error | at most `1.0 mm` (`0.001 m`), judged on the bound of the independent checker |
| T3. Exported world position | export and import numerical error | `0.001 m` maximum absolute component error |
| T4. Exported orientation | export and import numerical error | `0.001 rad` |
| T5. A source key time represented in the file | export and import numerical error | `0.000001 s` |
| T6. Local vertex error of a delivered surface vertex against its constructed position | export and import numerical error | `0.00001 m`, or the caller's stricter position tolerance |
| T7. The render path's import check (positions imported by Blender against the GLB) | export and import numerical error | `0.000001 m` |
| T8. Corner normals at one shared position inside a declared smooth region (including along a named shared boundary between two smooth surfaces) agree | declared by the scope | angle at most `0.01°` |
| T9. Corner normals across a declared sharp edge differ | declared by the scope | angle greater than `0.01°` |
| T10. Imported normals compared with the GLB's normals by face and corner correspondence | declared by the scope | angle at most `0.1°` |

### New rows of this scope

A knot's **iso-curve** is the curve that the knot traces across the sections of a loft. Its **slope**
in a profile coordinate (x across, y up) is that coordinate's derivative against the station. At a
section the slope is the ratio of the across-section tangent's coordinate to its station component;
inside a span it is the ratio of the derivatives of the span's cubic. A **chord slope** is the change of
the knot's coordinate between two neighbouring sections divided by the change of station.

| Row | Kind | What is judged | Value |
| --- | --- | --- | --- |
| O1 | outline at a section (allowed outline behavior) | For every knot of a judged loft and each profile coordinate, at every interior section through which the coordinate changes strictly monotonically (both neighbouring changes nonzero with one sign), the slope keeps the sign of the chords and its magnitude is at least the stated fraction of the smaller of the two neighbouring chord slopes' magnitudes | fraction `0.5` |
| O2 | evenness along a span | For every knot and coordinate, over every span on which the coordinate changes, the slope keeps the chord's sign at every sampled parameter, and its magnitude nowhere falls below the stated fraction of the smaller of its magnitudes at the span's two sections | fraction `0.5`, sampled at 256 equal parameter steps of the span |
| G1 | closure position or gap | At each named closure region, every knot of the end section except the mirror's boundary knot lies at the declared half gap from the centre plane; the declared gap (twice the half gap) is below the stated maximum. The boundary knot lies on the centre plane (specification section 4.4) | each knot within `0.01 mm` of the half gap; gap below `1 mm` |
| G2 | closure normals | Along the whole end section of each named closure region, the angle between the limiting geometric normal of the half and that of its mirrored half (the reflection of the first, with its winding reversed) | at most `0.01°`, the value of T8 |

**Physical meaning.** The fraction 0.5 of O1 and O2 says that a sloping line of the body may not become
less than half as steep as its gentler neighbouring chord, at a section or anywhere inside a span. A
step in the outline, which is a section where a sloping line runs level, and a bunching of highlight
lines, which is a slope that collapses and recovers between sections, are such losses of slope. The
value comes from that meaning and from the controls below; it was fixed before any value of the
corrected shell existed. Under C279's `bounded` rule the five failing sections have a slope of zero,
so the value is not one that sits between an old and a new measured value. G1's 0.01 mm is the
boundary agreement of B1; a gap below 1 mm is one that the views at car scale do not resolve as a
slot. G2's 0.01° is T8: a closure that the source declares smooth must be as smooth as any other
smooth region.

**What the outline rows do not judge.** A section at which the coordinate is at an extreme or at the
start or end of a level run is not an O1 section; that is how a deliberate plateau and a true
extremum pass, and their levels are judged by E2. A component boundary is the end section of the
loft on each side and no interior section; that is how a declared crease passes, and its sharpness is
judged by T9. A span on which the coordinate does not change is judged by E2, not O2. O1 and O2 do not
require any tangent to be nonzero: a slope that is small but not zero on a sloping section fails as a
zero slope does.

**Undefined derivatives.** A slope whose station component is zero at an interior section, or
anywhere inside a span, is a failure. At an end section that names the square end (DEC-007) the station
component is zero by construction; the span's parameter at that end is a **named exclusion** of O2,
listed in each result, because the closure there is judged by G1 and G2. A normal of zero length
along a closure's end section is a failure of G2. Every exclusion is listed in the result.

**Regions.** O1 and O2 are reported by named physical regions: the nose, the hood, the windshield,
the roof, the rear window, the deck and the tail. A region is a component with a range of its
sections; every interior section of a judged loft belongs to one region. For C279's judged shell:

| Region | Component | Interior sections |
| --- | --- | --- |
| nose | front body | `bumper`, `nose` |
| hood | front body | `front-arch-0` to `front-arch-4` |
| windshield | cabin | `windshield-high`, `windshield-low` |
| roof | cabin | `roof-rear`, `roof-front` |
| rear window | cabin | `rear-window-low`, `rear-window-high` |
| deck | rear body | `rear-arch-0` to `rear-arch-4` |
| tail | rear body | `tail`, `rear-bumper` |

The regions of the corrected shell are entered as a dated entry below, with the commit of its source
and before it is first judged. The closure regions are the front body's end section (`front`, the
nose) and the rear body's end section (`rear`, the tail).

**Absence of self-intersection in the closing regions.** Stated here before it is run. For the span
next to each closure's end section: (1) every control-point column of the span's patch net is
monotone in each coordinate, so the span's control net does not fold back; and (2) the analytic normal
of the source-defined surface keeps the sign of its component along the outward direction of the end
(away from the body along the station axis) at every delivered vertex of the span. Both are reported
for each closure region; a failure of either is a failure of the closure.

**Controls**, which the checks must meet before the corrected shell is judged: a straight slope, a
deliberately level roof, a genuine extremum and a declared crease pass; C279's judged shell (its five
sections under O1 and its ridge at both ends under G2) and a control whose tangent at a section is a
tenth of the chord slope fail. Their results are recorded in
`docs/engineering/stage3-shell-correction-c280/evidence/CHECK-CONTROLS.json` (TASK-012).
A good control that fails or a bad control that passes leads to a dated change below before the
corrected candidate is judged, never after.

### Dated changes of these tables

- 2026-12-02, before any result that it judges: G1 names the mirror's boundary knot as the one knot of
  an end section that lies on the centre plane instead of at the half gap. DEC-009's starting text says
  "every knot of the end section"; the boundary knot must lie in the plane under section 4.4, which is
  what makes the halves meet there. O2's sampling and the named exclusion at a square end are stated
  as part of the row; DEC-009 gives no sampling.
- 2026-12-02, TASK-012, before any result of the corrected shell: two statements of the implementation.
  (1) A change of a knot's coordinate between neighbouring sections smaller than 1 nm (`1e-9 m`) counts as
  no change for O1 and O2; it is the arithmetic noise of binary64 expressions, not a slope. (2) For the
  self-intersection method, "keeps the sign" means that no delivered vertex of the closing span has the
  opposite sign; a vertex whose outward component is exactly zero, where the surface runs parallel to the
  station axis, is listed and is no reversal, because a fold makes the component take both signs. Found
  when the method was first run on C279's judged shell: its columns are monotone and every nonzero
  component has one sign, while 62 vertices on the level crown at the closing span's inner section have a
  zero component.
- 2026-12-02, TASK-018 to TASK-020: the regions and the closure regions of the corrected shell, as
  `docs/engineering/stage3-shell-correction-c280/checks/shell_declaration.py` gives them. The closure
  regions are the front body's end section, renamed `nose-closure` in the source, and the rear body's,
  renamed `tail-closure`; the names come from the source and appear in the sidecar. In DEC-010's first
  form the regions are C279's, unchanged. Not entered here before it was first judged: the first form was
  judged at the starting dimensions by an exploratory run before this entry, and its source and
  declaration were committed in `b89fe7b2`; this entry records them unchanged. In the second form, written
  here while its first exploratory run at the starting dimensions was under way and committed with its
  source, the greenhouse is carried over the rear body and the regions follow the
  source: the roof (cabin) is `roof-rear` and `roof-front`; the rear window is the rear body's
  `rear-arch-2` to `rear-arch-4`; the deck is `rear-arch-0` and `rear-arch-1`; the nose, the hood, the windshield and the
  tail are as in C279. In the second form two retained rows follow the source, with their reasons in
  SHELL-CORRECTION.md: the roof's level run starts at the rear joint and has a second part over the rear
  body from `rear-arch-4` to the rear joint, and the rear body's at-most row is the overall height in
  place of C279's 960 mm, because its highest knots are now at the roof. The regions given here are those
  of the second form's committed source; its first exploratory set of fractions, judged once at the
  starting dimensions with the rear window over `rear-arch-1` to `rear-arch-4` and the deck at
  `rear-arch-0`, failed O2 and was changed in the source, not in the rows (SHELL-CORRECTION.md).
- 2026-12-02, after the independent review (finding A2), stated plainly: the rear body's region assignment
  changed with its source. In the second form's first exploratory set of fractions the rear window was
  `rear-arch-1` to `rear-arch-4` and the deck `rear-arch-0`; that set failed O2 at the starting dimensions,
  the fractions were changed in the source, and the regions moved with them: `rear-arch-1` from the rear
  window to the deck. The rows and their tolerances did not change.
