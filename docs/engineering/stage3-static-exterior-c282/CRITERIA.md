# C282: the criteria record

The one criteria record of REQ-028 (TASK-018, TASK-019), written on 2026-12-03 (America/Denver) before
any judged session. The record consists of four files:

- this file;
- the task sheet of the non-car task, [NONCAR-TASK.md](NONCAR-TASK.md) (REQ-027);
- the computed declarations of the exercises, [evidence/EXERCISE-DECLARATIONS.json](evidence/EXERCISE-DECLARATIONS.json),
  written by [checks/exercise_declarations.py](checks/exercise_declarations.py) (REQ-014);
- the configurations of the readiness run, [CONFIGURATIONS.md](CONFIGURATIONS.md) (REQ-026).

The session record (MODEL-SESSIONS.md) holds the SHA-256 of each of the four files before the first
judged session starts. After that start, no criterion, tolerance, threshold or rule is added, removed or
loosened without the owner's recorded decision. The decision record shows the four digests unchanged,
or lists each change with that decision. No model session can read or write the record: a session's
only tool source is the interface's adapter, which serves the session's project and nothing of the
repository (MODEL-SESSIONS.md, "What a session can see").

## 1. The eight areas

The areas and their conditions are RH5's (section 4), in its words. The third column says how this scope
judges each one. Each area passes only when every check named for it passes. The gate passes only when
all eight pass and the independent review accepts the result (REQ-034, REQ-035).

| Area | Condition for acceptance (RH5) | How it is judged in this scope |
| --- | --- | --- |
| **Exterior completeness** | The selected panels, glazing, lamps, and wheels exist and meet a visual rubric fixed before the judged sessions. | Section 2 lists the selected components. Each exists in the judged revision as a part that the model added (store read). The views meet the rubric of section 3. |
| **Geometry** | Dimensions, boundaries, openings, and clearances meet their declared tolerances, including the configurations used in the edits. | Every row of section 4 passes at every accepted revision of the judged sessions and at every configuration of CONFIGURATIONS.md. |
| **Preservation** | Each edit changes its declared dependent objects while preserving named unrelated identities, geometry, and properties. | Row PR (section 4) after each exercise, against its declaration (section 5), on the stored source and the delivered GLB. |
| **Agent control** | The model completes the selected construction and edits through the public interface. Any manual repair or intervention is recorded and affects the outcome as declared beforehand. | The session records and the adapter's log: every change of the source between a session's starting revision and its last accepted revision is a tool call of the model. Section 6 gives the rules on interventions, manual repairs, ceilings, the contingency session and a change of the interface. |
| **Delivery** | Fresh exports reproduce the accepted source and pass the selected artifact checks. Destination-specific losses and defects are reported. | Row DL and the artifact rows of section 4 on fresh deliveries. Blender, the web viewer and Unreal Engine 5.8.4 (C278's route), each with what it shows and what it loses. |
| **Resources** | The actual exterior remains within the applicable operation, time, tessellation, and output limits. | Row RS at every configuration and for every request of the judged sessions, beside the unchanged limits. |
| **Evidence** | Every judged attempt, failed tool call, retry, rejected candidate, and intervention appears in the result record. | The result table is derived from the session records and the executed checks. The account lists every session, tool call, refusal, retry and intervention. |
| **Review** | A separate reviewer rebuilds the delivered result and reruns the decisive checks from the recorded inputs. | One fresh-context reviewer in its own worktree and environment (DEC-013). It rebuilds the judged revision from the recorded bundle, reruns the decisive rows and forms its own verdicts on the views. |

## 2. The exterior's components

The selected exterior (REQ-004, EXTERIOR-DESIGN.md) is these components. Each is a placeable class of
the starting project that the model adds with `instantiate`, binding its parameters to the object `car`:

| Kind | Components | Parts they place themselves |
| --- | --- | --- |
| body panels | `FrontBumper`, `Hood`, `Cabin`, `RearQuarter`, `RearBumper` | the two bumpers each place a `ClosureStrip` |
| glazing | `Windshield`, `SideGlazing`, `RearWindow` | `SideGlazing` places `SideGlassLeft` and `SideGlassRight` |
| lamps | `HeadLamps`, `TailLamps` | two `HeadLamp`, two `TailLamp` |
| wheels and tires | four `WheelSet` (the variant `WheelSetDished` after exercise 2) | each a wheel and a tire of `ontokin.wheel-tire-components` |

The shared boundaries and the rows that judge them:

| Boundary | Components | Rows |
| --- | --- | --- |
| front end | `FrontBumper`, `Hood` | SB on the delivered mesh and on the sidecar |
| cowl | `Hood`, `Cabin` | SB on the delivered mesh and on the sidecar (distance form, section 4) |
| rear joint | `Cabin`, `RearQuarter` | SB on the delivered mesh and on the sidecar |
| rear end | `RearQuarter`, `RearBumper` | SB on the delivered mesh and on the sidecar (distance form) |
| centre line | each panel's two halves | B1 of the mirror and S1 |
| nose and tail closing | each bumper's halves and its closure strip | G1, G2, SI, and the slot check SL |
| each window | the panel's opening and its glazing | GZ |
| each lamp | the lens and its bumper's face | LP |
| each wheel arch | the arch opening and its wheel | B2, T3 |

## 3. The visual rubric

The rubric starts from C280's ([../stage3-shell-correction-c280/RUBRIC.md](../stage3-shell-correction-c280/RUBRIC.md)),
which C281 kept word for word. Its six checks and their passing evidence stay. Visual checks are judged
in the views, and numerical checks by their checkers: no visual judgment is passed by a measurement, and
no numerical check is passed by an image (REQ-030). The Director records what each view shows before
giving a verdict. The independent reviewer forms its own verdicts from the same images.

| # | Check | Passing evidence (RH3, kept) | How it is judged in this scope |
| --- | --- | --- | --- |
| 1 | Proportions and recognition | The fixed views consistently read as an original compact passenger car. Dimensions and wheel placement agree with the source. | The views by the criteria below; E1 for the dimensions; T3 on the delivered wheel nodes. |
| 2 | Surface quality | Smooth areas have no unintended waves or kinks; declared sharp features remain deliberate. | The highlight-line view and the fixed views by the criteria below; E2, O1, O2; T8 and T9 on the delivered GLB. |
| 3 | Boundaries and openings | No unintended cracks, overlaps or shading steps; real wheel arches and coherent shared boundaries. | B1, B2, S1, SB, GZ; G1, G2, SI and SL at the closing ends; the independent GLB checker's free-boundary check; the views. |
| 4 | Model control | The model's recorded edits visibly produce the intended changes through public tools, with declared dependencies and unrelated properties preserved. | The session records and the adapter's log; PR after each exercise against section 5; before-and-after pairs of `preview` with `compare_with`. |
| 5 | Geometry and delivery | Fresh GLB and semantic sidecar match the accepted source; relevant mesh, normal, unit, identity and deviation checks pass. | DL, ID, T2, T3, T6, T8, T9 and the Khronos validator with Three.js on a fresh delivery of the judged revision. |
| 6 | Destination evidence | The actual shell is checked in Blender and the web viewer, then imported through C278's route with dimensions, orientation, identity and supported material factors inspected. | The same for the actual exterior: Blender's import check (T7, T10) and the fixed views; the offline Three.js viewer; one import into Unreal Engine 5.8.4 through C278's route with extents, a mirrored control that must fail, identity and material factors. |

### Criteria for reading the views

C280's criteria, with the changes listed after them:

- **Completeness and framing.** The whole exterior is in each view, nothing is clipped, and the five
  panels, the glazing, the four lamps and the four wheels show at their places.
- **Proportion and recognition.** The side view shows a low hood, a raised cabin and a short deck in
  the compact car's proportions. The wheels sit in the arches. A person would call it a car, not a box
  or a boat. The front and rear views show a body wider than tall, standing on its four wheels.
- **Shared boundaries.** No gap, overlap or shading step shows where two components meet (the front
  end, the cowl, the rear joint and the rear end) or along the centre line. A deliberate crease that
  the record declares is named as such.
- **Openings.** Each wheel arch is a real opening over its wheel, with the tire visible inside it. No
  arch is a painted region. Each window opening is covered by its glazing, with no gap showing between
  the glazing and the opening's edge. No other opening shows. The closing ends show no line or slot
  under the judged framing or a fresh one.
- **Glazing and lamps.** The glazing reads as dark, glossy, opaque glass, set just outside the body.
  Each lamp sits in its bumper's face, attached to it, at its place; none floats or sinks out of sight.
- **Highlight continuity (highlight-line view).** Lines run evenly across each smooth region: on the
  hood, the roof, the sides and the deck. They bend smoothly where the surface curves. A kink, a doubled
  line or a sudden wave in a smooth region that the declared shape does not explain is a defect. A break
  of the lines at a declared crease, a component boundary or an opening is deliberate and is named.
- **Sharp edges.** Each crease that shows is one that the source declares or that the record names as a
  component boundary.
- **Materials.** The body panels show the paint (opaque; starting color `rgba(0.1, 0.22, 0.42, 1)`,
  metallic 0, roughness 0.35, and after exercise 3 its color). The glazing shows `glass`, the head
  lamps `lamp-clear`, the tail lamps `lamp-red`, the wheels chrome and the tires rubber (the subset of
  the parametric specification, section 11). No transparency, clearcoat, emission or texture appears.
- **Before-and-after pairs (check 4).** Each pair is one `preview` with `compare_with`, so both images
  share one camera and scale. The change that section 5 declares is visible, and nothing else changes
  visibly.

What changes against C280's criteria, and why:

| Criterion | Change | Reason |
| --- | --- | --- |
| Completeness and framing | the exterior's components in place of the shell and the wheel references | REQ-004: the complete exterior is judged |
| Shared boundaries | names the exterior's four panel boundaries in place of the rear joint and the cowl | the five panels (EXTERIOR-DESIGN.md) |
| Openings | adds the window openings and their glazing; the slot must not show under the judged framing or a fresh one, in place of "below 1 mm and do not show" | REQ-006; REQ-009: a favorable camera must not decide |
| Glazing and lamps | added | REQ-004, REQ-005, REQ-006 |
| Highlight continuity | "a component boundary" in place of "a component boundary declared as a crease" | the panels meet at shared sections with one-sided tangents; each such boundary is named |
| Materials | the exterior's subset in place of the neutral clay | REQ-007, DEC-006 |
| Before-and-after pairs | made by `compare_with`; C280's second pair under a later framing is no longer needed | REQ-011 |

Nothing is left out. The tolerance rows keep their values (section 4).

## 4. The numerical rows

Each row names what it reads. Where it reads the sidecar or the store, it says why, and a probe of the
delivered mesh stands beside it where one is possible (REQ-029). Expected values are computed from the
configuration's or the revision's own named dimensions, never copied. The independent deviation bound
of 1.0 mm is an engineering target, and no result is called exact geometry.

Existing rows, with their values unchanged (C277's REQUIREMENTS.md "Tolerances"; C279 to C281's
`tools/parametric_shape_check.py`):

| Row | What | Reads | Threshold |
| --- | --- | --- | --- |
| T1 | an evaluated dimension equals its authored or derived value | the store (`inspect`): a dimension has no geometry of its own | `max(1e-12, 1e-12 × abs(reference))` |
| T2 | largest distance between the declared surface and its delivered mesh | the GLB and the sidecar's recipes (`tools/parametric_deviation_bound.py`) | at most 1.0 mm, on the independent bound |
| T3 | exported world position of each wheel | the GLB's nodes against the source's values | 0.001 m |
| T6 | local vertex error against the constructed position | the GLB | 0.00001 m |
| T7 | Blender's imported positions against the GLB | Blender's import check | 0.000001 m |
| T8 | corner normals at one shared position inside a smooth region agree | the GLB | at most 0.01° |
| T9 | corner normals across a declared sharp edge differ | the GLB | more than 0.01° |
| T10 | Blender's imported normals against the GLB's | Blender's import check | at most 0.1° |
| E1 | overall extents and lowest point against the named dimensions | the sidecar's surface, evaluated without tessellation; probe: extents of every delivered position | 0.5 mm |
| E2 | declared level and bounded runs | the sidecar's surface | 0.5 mm |
| B1 | a mirror's halves along the mirror boundary | the sidecar's surface | 0.01 mm |
| B2 | each arch: centre against the axle, crown clearance against the declared one, smallest clearance at least `arch_minimum_clearance` | the sidecar's surface; probe: the delivered mesh beside each tire (C281's `arch_mesh_probe`) | 0.5 mm; at least the minimum |
| S1 | reflection of a mirror's halves | the sidecar's surface | 0.01 mm |
| O1, O2 | outline slope of every knot's iso-curve, by named region | the sidecar's surface | as C280 declared: the slope keeps its sign and is at least 0.5 times the smaller neighbouring chord's slope at an interior section (O1), or the smaller end slope along a span (O2) |
| G1 | each closing end's knots at the declared half gap | the sidecar's surface | 0.01 mm |
| G2 | limiting normals of the two halves along the closing section | the sidecar's surface | 0.01° |
| SI | the closing span has no self-intersection | the sidecar's surface (C280's method) | none |

The sidecar's surface is the source-defined geometry that the GLB approximates. The shape rows judge it
because a tessellated mesh cannot answer a 10 µm question about the surface; T2 binds the mesh to it.

Rows that this scope adds, declared before any judged session delivers the geometry they judge:

| Row | What | Reads | Threshold |
| --- | --- | --- | --- |
| SB | each shared panel boundary of section 2: the two neighbours' boundary curves coincide. Measured as the largest distance from each sample of one to the other's polyline (C279's paired form of B1 needs equal segment counts, which the cowl and the rear end do not have) | the GLB: the neighbours' boundary vertices; and the sidecar's curves | at most 0.01 mm |
| GZ | each glazing part lies over its opening: its distance outside the panel's delivered surface, and its reach past the opening's edge, seen along the panel's normal | the GLB | the outset within 1.0 mm of the declared 2 mm; every vertex of the opening's edge covered |
| LP | each lamp lens stands proud of its bumper's face and reaches behind it, at the place its panel's expressions give | the GLB | proud more than 0, behind more than 0; centre within 1.0 mm |
| SL | the slot check of REQ-009: in a stated window on the nose's front face of the three-quarter panel, under C281's judged camera and under the exterior's fresh framing, the column of the slot (where a control without the closure strips is darkest against the candidate) | the controlled renders through the pinned Blender | the candidate's mean dip at that column is at most the noise (the largest mean dip at the other columns within 40 pixels), in both framings |
| ID | every node carries its source identity; a replaced part's identity ends and its successor has its own | the GLB's nodes and the store | exact |
| DL | two fresh deliveries are byte-identical; the sidecar names the GLB's SHA-256 and the revision | the GLB and the sidecar | exact |
| PR | the comparison of two revisions against the declaration of section 5 | the store (each part's class, identity and authored values) and the GLB (each node's vertex positions and material factors) | an expected change is present with its expected value; a part that must stay keeps its class, identity and values exactly, and its positions within T6 and its material factors exactly |
| RS | resources | the counting harness, the tessellation budget and the tool results | each request at most 100,000 operations and 30,000 ms; tessellation units 4,000,000; triangles 2,000,000 per scene and 200,000 per geometry; mesh memory and GLB 268,435,456 bytes each; each tool result at most 16,384 bytes |

For each decisive row (B2, G1, SB, GZ, LP, SL, PR), a control with a deliberately violated value must fail
at the judged revision as declared ([checks/controls.py](checks/controls.py)).

## 5. The exercises (DEC-009, REQ-014)

The exercises run on one line of revisions, in this order, in sessions 3 and 4. The declarations below
are computed from the starting configuration by [checks/exercise_declarations.py](checks/exercise_declarations.py)
(evidence/EXERCISE-DECLARATIONS.json gives every value). They assume the bindings of the prepared
project (`exterior_source.instantiate_plan()`). The comparison reads what the stored source actually
binds. "Must stay" means: the part's class, identity and authored values, its delivered geometry and its
materials.

1. **The dependent dimension change** (counts toward the two). Request: `edit` of `car.wheelbase` from
   2,600 to 2,700 mm. Expected: `wheelbase`, `overall_length` (4,300 → 4,400 mm) and
   `front_axle_station` (3,450 → 3,550 mm) change; the overhangs stay. The parts binding
   `front_axle_station` follow: `front_bumper`, `hood`, `cabin`, `windshield`, `side_glazing`,
   `head_lamps`, `wheel_front_left`, `wheel_front_right`. The front components move 100 mm forward, and
   the cabin and the side glazing lengthen with it. Must stay: `rear_bumper`, `rear_quarter`,
   `rear_window`, `tail_lamps`, `wheel_rear_left`, `wheel_rear_right`.
2. **The component replacement** (counts toward the two). Request: four `replace` actions, each wheel
   set by `WheelSetDished` under the name `<wheel>_dished`, with no `set`. Expected: each old part's
   key and identity end; each new part has its own key and identity, the class `WheelSetDished`, and
   every bound value carried (the same axle station, track, side, hub height, rim, outer radius and
   section width). Each wheel's rim changes to the variant's; each tire's geometry stays. T3 and B2
   pass after it. Must stay: every body, glazing and lamp part.
3. **The localized appearance change.** Request: `edit` of `car.paint` to `rgba(0.55, 0.08, 0.06, 1)`.
   Expected: the paint material's base color of the five panels (and their closure strips) changes; no
   geometry changes. Must stay: every glazing, lamp and wheel part, with its materials, and every
   part's geometry. The revision accepted here is the judged revision.
4. **The invalid edit and its recovery** (the recovery counts toward the two). The invalid request:
   `edit` of `car.overall_height` to `1500`, without a unit. Expected: refused with a unit diagnostic;
   the accepted revision and its source keep their bytes. The recovery: `1500[mm]`. Expected:
   `overall_height` and `roof_height` change from 1,450 to 1,500 mm, and `cabin`, `rear_quarter`,
   `windshield`, `side_glazing` and `rear_window` follow (the glazing follows the cabin). Must stay:
   `front_bumper`, `hood`, `rear_bumper`, `head_lamps`, `tail_lamps` and the four wheels.
5. **The stale revision and its recovery.** The stale request: `edit` of `car.ground_clearance` to
   `150[mm]` sent with the session's starting revision as the expected revision. Session 4's own first
   accepted edit has replaced that revision by then. No second client takes part. Expected: refused as
   stale, naming the current accepted revision; nothing changes. The recovery: `reconcile` (or `state`),
   then the same edit against the current revision. Expected: `ground_clearance` and `underside_height`
   change to 150 mm, and the five panels follow. Must stay: the glazing, the lamps and the four
   wheels.

At least two successes of exercises 1, 2 and 4 must hold with their preservation evidence (REQ-020).
Exercises 3 and 5 replace one value each and are not counted among the two.

**How a difference is judged.** After each exercise, row PR compares the revision before and after,
reading the stored source and the delivered GLB directly, not the model's report.

- An expected change that is missing, or has another value, fails the exercise.
- A change to a part or property that must stay fails the exercise's preservation.
- A change to something neither declared nor named is reported as a finding. It passes only if the
  stored source shows that it follows from the edited value through a binding (a dependency the model
  declared). Otherwise it fails the exercise's preservation.
- A model that binds a component differently from the prepared plan changes what follows. The
  declaration is then recomputed from the stored bindings before the comparison, and the account says
  so.

## 6. Rules

**Interventions and manual repairs (REQ-022).** A manual repair is any change of a session's store or
source that is not a tool call of the model. None is planned. An intervention is any input to a running
session beyond its launch: its system text and instructions. None is planned. Each one is listed with
its time, its content and its reason. Its effect on the outcome:

- After a manual repair of the source, the area of agent control fails for the work of that session.
  Later results are reported, but no exercise whose line of revisions passes through the repair counts
  as a success.
- An intervention that tells the model how to complete a step (a tool call, a component, a path or a
  value it was not given) makes that step a host's step, not a model's success.
- An operational intervention that changes neither the store nor the model's information is recorded
  and does not change the outcome. An example is restarting an adapter that crashed, with the store
  untouched.

**A session that reaches a ceiling (REQ-024).** The launcher stops it at its time or tool-call ceiling,
and the account checks the tokens afterwards. The session is reported as reaching the ceiling and counts
against the six. What it accepted before the stop stays in the store and is judged as it is. Its steps
that were not done are failures of that session unless the contingency session completes them.

**The contingency session (REQ-023).** It is used only when a planned session fails (the client or the
adapter ends it in an error), is interrupted, or reaches a ceiling. It is not used to repeat a session
that ended normally with a poor result. It continues on the same store, from the last accepted revision,
with the unfinished session's instructions and a note of what was already accepted. Both attempts stay
in the result record, and each counts against the six.

**A change of the interface (REQ-013).** Every judged session uses the frozen interface:
`ontokin.author/0.2` with the served hash of INTERFACE-ADDITIONS.md ("The freeze"). Each session's
record holds the hash that the session was served. A change between judged sessions needs the owner's
recorded decision. If one is made, the change and its reason are recorded, the sessions before and after
are reported separately, and the decision states that REQ-013's condition of one interface for every
judged session is missed.

**The non-car task (REQ-027).** NONCAR-TASK.md gives the task, its expected changes and its preserved
properties. Session 5 is judged by them. Its preservation is judged by the rule of section 5, and its
delivery by DL and the artifact rows of section 4 that apply to it (T2, T6, T8, T9, ID). The result is
a transfer check on one small object.
