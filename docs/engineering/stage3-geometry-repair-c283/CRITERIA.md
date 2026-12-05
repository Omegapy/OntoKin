# C283: the criteria record

The criteria record of REQ-019 (TASK-017), written on 2026-12-04 (America/Denver). Its commit precedes the first
render of the scripted sequence (REQ-011) and is the sequence's code revision. It takes over C282's criteria record
([../stage3-static-exterior-c282/CRITERIA.md](../stage3-static-exterior-c282/CRITERIA.md)): the eight areas, the
visual rubric, the rows with their thresholds, the declarations of the exercises and the task sheet. Section 9 lists
every difference from that record, with its reason. The existing tolerance rows keep their values.

The record consists of these files:

- this file;
- the task sheet of the non-car task, [NONCAR-TASK.md](NONCAR-TASK.md) (REQ-022);
- the computed declarations of the exercises, [evidence/EXERCISE-DECLARATIONS.json](evidence/EXERCISE-DECLARATIONS.json),
  written by [checks/exercise_declarations.py](checks/exercise_declarations.py) for the corrected project (REQ-021);
- the coverage matrix, [COVERAGE.json](COVERAGE.json), with [COVERAGE.md](COVERAGE.md) (REQ-005);
- the declaration of the closing ends, [checks/boundary_declaration.py](checks/boundary_declaration.py), and the
  visual check's cameras and measure, [checks/closing_views.py](checks/closing_views.py) and
  [checks/line_visibility.py](checks/line_visibility.py) (section 8).

The freeze record (MODEL-SESSIONS.md) holds the SHA-256 of each of these files before the first judged session starts.
After that start, no criterion, tolerance, threshold, rule, configuration or budget is added, removed or loosened
without the owner's recorded decision; the decision record shows the digests unchanged, or lists each change with that
decision. A change of a camera, a region or the measure after the first render of the scripted sequence needs the
owner's decision too, and the earlier results are kept (REQ-011). No model session can read or write this record or
the matrix: a session's only tool source is the interface's adapter, which serves the session's project and nothing of
the repository.

## 1. The eight areas

The areas and their conditions are RH5's (section 4), as in C282. Each area passes only when every check named for it
passes. The gate passes only when all eight pass and the independent review accepts the result (REQ-027, REQ-029).

| Area | Condition for acceptance (RH5) | How it is judged in this scope |
| --- | --- | --- |
| **Exterior completeness** | The selected panels, glazing, lamps, and wheels exist and meet a visual rubric fixed before the judged sessions. | Section 2 lists the selected components. Each exists in the judged revision as a part that the model added (store read). The views meet the rubric of section 3. |
| **Geometry** | Dimensions, boundaries, openings, and clearances meet their declared tolerances, including the configurations used in the edits. | Every row of section 4 passes at every accepted revision of the judged sessions (the partial ones by the rows that apply to them) and at every configuration of section 7. |
| **Preservation** | Each edit changes its declared dependent objects while preserving named unrelated identities, geometry, and properties. | Row PR (section 4) after each exercise, against its declaration (section 5), on the stored source and the delivered GLB. |
| **Agent control** | The model completes the selected construction and edits through the public interface. Any manual repair or intervention is recorded and affects the outcome as declared beforehand. | The session records and the adapter's log: every change of the source between a session's starting revision and its last accepted revision is a tool call of the model. Section 6 gives the rules. |
| **Delivery** | Fresh exports reproduce the accepted source and pass the selected artifact checks. Destination-specific losses and defects are reported. | Row DL and the artifact rows of section 4 on fresh deliveries. Blender, the web viewer and Unreal Engine 5.8.4 (C278's route), each with its extents, identities, material factors and how the glazing and the lamps show, and what it loses (REQ-024). |
| **Resources** | The actual exterior remains within the applicable operation, time, tessellation, and output limits. | Row RS at every configuration, at every revision, and for every request of the scripted sequence and of the judged sessions, beside the unchanged limits (REQ-025). |
| **Evidence** | Every judged attempt, failed tool call, retry, rejected candidate, and intervention appears in the result record. | The result table is derived from the session records and the executed checks; the coverage matrix's second evaluation (REQ-007). The account lists every session, tool call, refusal, retry and intervention. |
| **Review** | A separate reviewer rebuilds the delivered result and reruns the decisive checks from the recorded inputs. | One fresh-context reviewer in its own worktree and environment (DEC-013), before integration; and one before any model session for readiness (REQ-018). |

## 2. The exterior's components

The selected exterior is C282's, with the closing repair (CLOSING-REPAIR.md). Each component is a placeable class of
the starting project (`examples/authoring/closed-exterior`, PREPARED-PROJECT.md) that the model adds with
`instantiate`, binding its parameters to the object `car`:

| Kind | Components | Parts they place themselves |
| --- | --- | --- |
| body panels | `FrontBumper`, `Hood`, `Cabin`, `RearQuarter`, `RearBumper` | the two bumpers each place a `ClosureStrip` and a `FloorClosure` |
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
| nose and tail closing | each bumper's halves, its closure strip and its floor closure | G1, G2, SI; **CB** and **CV** (section 8) |
| the floor's centre line between the nose and tail sections | each panel's two halves | an intentional opening of the open underside (section 8), reported by CB, not judged |
| each window | the panel's opening and its glazing | GZ |
| each lamp | the lens and its bumper's face | LP |
| each wheel arch | the arch opening and its wheel | B2, T3 |

## 3. The visual rubric

C282's rubric, which starts from C280's ([../stage3-shell-correction-c280/RUBRIC.md](../stage3-shell-correction-c280/RUBRIC.md)),
with its six checks and their passing evidence. Visual checks are judged in the views, and numerical checks by their
checkers: no visual judgment is passed by a measurement, and no numerical check is passed by an image. The Director
records what each view shows before giving a verdict (REQ-023). The independent reviewer forms its own verdicts from
the same images.

| # | Check | Passing evidence (RH3, kept) | How it is judged in this scope |
| --- | --- | --- | --- |
| 1 | Proportions and recognition | The fixed views consistently read as an original compact passenger car. Dimensions and wheel placement agree with the source. | The views by the criteria below; E1 for the dimensions; T3 on the delivered wheel nodes. |
| 2 | Surface quality | Smooth areas have no unintended waves or kinks; declared sharp features remain deliberate. | The highlight-line view and the fixed views by the criteria below; E2, O1, O2; T8 and T9 on the delivered GLB. |
| 3 | Boundaries and openings | No unintended cracks, overlaps or shading steps; real wheel arches and coherent shared boundaries. | B1, B2, S1, SB, GZ; G1, G2, SI, CB and CV at the closing ends; the independent GLB checker's free-boundary check; the views. |
| 4 | Model control | The model's recorded edits visibly produce the intended changes through public tools, with declared dependencies and unrelated properties preserved. | The session records and the adapter's log; PR after each exercise against section 5; before-and-after pairs of `preview` with `compare_with`. |
| 5 | Geometry and delivery | Fresh GLB and semantic sidecar match the accepted source; relevant mesh, normal, unit, identity and deviation checks pass. | DL, ID, T2, T3, T6, T8, T9, MT and the Khronos validator with Three.js on a fresh delivery of the judged revision. |
| 6 | Destination evidence | The actual shell is checked in Blender and the web viewer, then imported through C278's route with dimensions, orientation, identity and supported material factors inspected. | The same for the actual exterior: Blender's import check (T7, T10) and the fixed views; the offline Three.js viewer; one import into Unreal Engine 5.8.4 through C278's route with extents, a mirrored control that must fail, identity and material factors. |

### Criteria for reading the views

C282's criteria, word for word except where the table after them says:

- **Completeness and framing.** The whole exterior is in each view, nothing is clipped, and the five panels, the
  glazing, the four lamps and the four wheels show at their places.
- **Proportion and recognition.** The side view shows a low hood, a raised cabin and a short deck in the compact car's
  proportions. The wheels sit in the arches. A person would call it a car, not a box or a boat. The front and rear
  views show a body wider than tall, standing on its four wheels.
- **Shared boundaries.** No gap, overlap or shading step shows where two components meet (the front end, the cowl,
  the rear joint and the rear end) or along the centre line. A deliberate crease that the record declares is named as
  such.
- **Openings.** Each wheel arch is a real opening over its wheel, with the tire visible inside it. No arch is a
  painted region. Each window opening is covered by its glazing, with no gap showing between the glazing and the
  opening's edge. No other opening shows. The closing ends show no line or slot under the judged framing, a fresh one
  or the detail framings of section 8, the lower rounding included.
- **Glazing and lamps.** The glazing reads as dark, glossy, opaque glass, set just outside the body. Each lamp sits in
  its bumper's face, attached to it, at its place; none floats or sinks out of sight.
- **Highlight continuity (highlight-line view).** Lines run evenly across each smooth region: on the hood, the roof,
  the sides and the deck. They bend smoothly where the surface curves. A kink, a doubled line or a sudden wave in a
  smooth region that the declared shape does not explain is a defect. A break of the lines at a declared crease, a
  component boundary or an opening is deliberate and is named.
- **Sharp edges.** Each crease that shows is one that the source declares or that the record names as a component
  boundary.
- **Materials.** The body panels, their closure strips and their floor closures show the paint (opaque; starting
  color `rgba(0.1, 0.22, 0.42, 1)`, metallic 0, roughness 0.35, and after exercise 3 its color). The glazing shows
  `glass`, the head lamps `lamp-clear`, the tail lamps `lamp-red`, the wheels chrome and the tires rubber (the subset
  of the parametric specification, section 11). No transparency, clearcoat, emission or texture appears.
- **Before-and-after pairs (check 4).** Each pair is one `preview` with `compare_with`, so both images share one
  camera and scale. The change that section 5 declares is visible, and nothing else changes visibly.

## 4. The numerical rows

Each row names what it reads. Where it reads the sidecar or the store, it says why, and a probe of the delivered mesh
stands beside it where one is possible. Expected values are computed from the configuration's or the revision's own
named dimensions, never copied. The independent deviation bound of 1.0 mm is an engineering target, and no result is
called exact geometry.

Existing rows, with their values unchanged (C277's REQUIREMENTS.md "Tolerances"; C279 to C282):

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

Rows that C282 added, unchanged:

| Row | What | Reads | Threshold |
| --- | --- | --- | --- |
| SB | each shared panel boundary of section 2: the two neighbours' boundary curves coincide, measured as the largest distance from each sample of one to the other's polyline | the GLB: the neighbours' boundary vertices; and the sidecar's curves | at most 0.01 mm |
| GZ | each glazing part lies over its opening: its distance outside the panel's delivered surface, and its reach past the opening's edge, seen along the panel's normal | the GLB | the outset within 1.0 mm of the declared 2 mm; every vertex of the opening's edge covered |
| LP | each lamp lens stands proud of its bumper's face and reaches behind it, at the place its panel's expressions give | the GLB | proud more than 0, behind more than 0; centre within 1.0 mm |
| ID | every node carries its source identity; a replaced part's identity ends and its successor has its own | the GLB's nodes and the store | exact |
| DL | two fresh deliveries are byte-identical; the sidecar names the GLB's SHA-256 and the revision | the GLB and the sidecar | exact |
| PR | the comparison of two revisions against the declaration of section 5 | the store (each part's class, identity and authored values) and the GLB (each node's vertex positions and material factors) | an expected change is present with its expected value; a part that must stay keeps its class, identity and values exactly, and its positions within T6 and its material factors exactly |
| RS | resources | the counting harness, the tessellation budget and the tool results | each request at most 100,000 operations and 30,000 ms; tessellation units 4,000,000; triangles 2,000,000 per scene and 200,000 per geometry; mesh memory and GLB 268,435,456 bytes each; each tool result at most 16,384 bytes |

Rows that this scope adds or names (section 8 gives CB's and CV's declarations):

| Row | What | Reads | Threshold |
| --- | --- | --- | --- |
| CB | the geometric check of both closing ends (REQ-009): for each boundary declared as intended to close, the widest opening that the delivered parts leave there | the GLB and the sidecar's curves (`tools/parametric_boundary_check.py`, with `checks/boundary_declaration.py`'s declaration of the configuration) | at most 0.01 mm (DEC-007: row SB's tolerance for edges that two parts share) at every closed boundary; the intentional openings are reported and not judged |
| CV | the visual check of both closing ends (REQ-010, REQ-011): a compared set of three deliveries rendered with one camera per view and measured along the closing end's centre line | the controlled renders through the pinned Blender 5.2.5 (`checks/closing_views.py`, `checks/line_visibility.py`) | in each judged view, the candidate's line statistic within its threshold (no line, bright or dark), with both defective controls showing a line; a view in which a control shows none makes CV inconclusive |
| MT | the materials of the subset as delivered: each painted part (the panels, the closure strips, the floor closures) in the configuration's paint, the glazing `glass`, the head lamps `lamp-clear`, the tail lamps `lamp-red`, each with its declared factors and no emission, alpha mode or extension | the GLB | exact |

C282's row SL (the slot check) is replaced by CB and CV.

**How each row is computed in this scope.** At each configuration, `checks/readiness_sequence.py` judges a fresh
delivery through `checks/configurations.py`'s `judge_config` (C282's, unchanged in its checks) and maps its results to
the rows: T1 from the inspected dimensions against the configuration's authored and derived values
(`exercise_declarations.derived`); T2 from the independent deviation bound, T6 from the independent GLB checker, T8
and T9 from the normals check (C279's `check_delivery`, unchanged); T3, SB, GZ, LP, ID and MT from `mesh_rows`; E1,
E2, B1, B2, S1, O1, O2, G1, G2 and SI from `tools/parametric_shape_check.py` with `checks/exterior_declaration.py`,
E1 with the delivered envelope beside it and B2 with the arch's mesh probe; DL from the two deliveries, the sidecar's
names, the building store's GLB and the Khronos validator with the Three.js loader; RS from the counting harness over
the configuration's building actions and fresh delivery, and from the product's tessellation counter; T7 and T10 from
Blender's import check of the candidate in CV's compared set. At each partial revision of the construction it judges
T2, T6, T8, T9, ID, DL and RS, and GZ, LP, T3 and B2 over the parts that stand, from the first revision on which
glazing, lamps or wheels stand (B2 there: the surface rows of the arches and the mesh probe).

**The decisive rows and their controls.** For each decisive row (B2, G1, SB, GZ, LP, CB, CV, PR), a control with a
deliberately violated value must fail as declared ([checks/controls.py](checks/controls.py), C282's controls with CB
and CV in place of SL). The unviolated copy must pass the same row. CB's control is the exterior with the repair
removed (without its floor closures, which is C282's construction): it must fail CB at both closing ends, at every
configuration of section 7. CV's controls are part of every compared set: C282's construction and the open exterior
(without its closure strips and floor closures) must each show a line in every judged view.

## 5. The exercises (DEC-011)

C282's five exercises, unchanged, on one line of revisions, in this order, in sessions 3 and 4. The declarations are
computed for the corrected project by [checks/exercise_declarations.py](checks/exercise_declarations.py)
(evidence/EXERCISE-DECLARATIONS.json gives every value). The floor closures are nested parts of the bumpers: they
change and stay with their bumper. "Must stay" means: the part's class, identity and authored values, its delivered
geometry and its materials.

1. **The dependent dimension change** (counts toward the two). Request: `edit` of `car.wheelbase` from 2,600 to
   2,700 mm. Expected: `wheelbase`, `overall_length` (4,300 → 4,400 mm) and `front_axle_station` (3,450 → 3,550 mm)
   change; the overhangs stay. The parts binding `front_axle_station` follow: `front_bumper`, `hood`, `cabin`,
   `windshield`, `side_glazing`, `head_lamps`, `wheel_front_left`, `wheel_front_right`. Must stay: `rear_bumper`,
   `rear_quarter`, `rear_window`, `tail_lamps`, `wheel_rear_left`, `wheel_rear_right`.
2. **The component replacement** (counts toward the two). Request: four `replace` actions, each wheel set by
   `WheelSetDished` under the name `<wheel>_dished`, with no `set`. Expected: each old part's key and identity end;
   each new part has its own key and identity, the class `WheelSetDished`, and every bound value carried. Each
   wheel's rim changes to the variant's; each tire's geometry stays. T3 and B2 pass after it. Must stay: every body,
   glazing and lamp part.
3. **The localized appearance change.** Request: `edit` of `car.paint` to `rgba(0.55, 0.08, 0.06, 1)`. Expected: the
   paint material's base color of the five panels (and their closure strips and floor closures) changes; no geometry
   changes. Must stay: every glazing, lamp and wheel part, with its materials, and every part's geometry. The revision
   accepted here is the judged revision.
4. **The invalid edit and its recovery** (the recovery counts toward the two). The invalid request: `edit` of
   `car.overall_height` to `1500`, without a unit. Expected: refused with a unit diagnostic; the accepted revision, its
   source and its artifacts keep their bytes. The recovery: `1500[mm]`. Expected: `overall_height` and `roof_height`
   change from 1,450 to 1,500 mm, and `cabin`, `rear_quarter`, `windshield`, `side_glazing` and `rear_window` follow.
   Must stay: `front_bumper`, `hood`, `rear_bumper`, `head_lamps`, `tail_lamps` and the four wheels.
5. **The stale revision and its recovery.** The stale request: `edit` of `car.ground_clearance` to `150[mm]` sent with
   the session's starting revision as the expected revision. Expected: refused as stale, naming the current accepted
   revision; nothing changes, its artifacts included. The recovery: `reconcile` (or `state`), then the same edit
   against the current revision. Expected: `ground_clearance` and `underside_height` change to 150 mm, and the five
   panels follow (the bumpers' floor closures with them). Must stay: the glazing, the lamps and the four wheels.

At least two successes of exercises 1, 2 and 4 must hold with their preservation evidence. Exercises 3 and 5 replace
one value each and are not counted among the two.

**How a difference is judged** (C282's rule). After each exercise, row PR compares the revision before and after,
reading the stored source and the delivered GLB directly, not the model's report. An expected change that is missing,
or has another value, fails the exercise. A change to a part or property that must stay fails the exercise's
preservation. A change to something neither declared nor named is reported as a finding; it passes only if the stored
source shows that it follows from the edited value through a binding. A model that binds a component differently from
the prepared plan changes what follows; the declaration is then recomputed from the stored bindings before the
comparison, and the account says so.

## 6. Rules

C282's rules, with C283's allowance (DEC-012, OWNER-DECISIONS.md).

**Interventions and manual repairs.** A manual repair is any change of a session's store or source that is not a tool
call of the model. None is planned. An intervention is any input to a running session beyond its launch: its system
text and instructions. None is planned. Each one is listed with its time, its content and its reason. After a manual
repair of the source, the area of agent control fails for the work of that session, and no exercise whose line of
revisions passes through the repair counts as a success. An intervention that tells the model how to complete a step
makes that step a host's step. An operational intervention that changes neither the store nor the model's information
is recorded and does not change the outcome.

**A session that reaches a ceiling.** The launcher stops it at its time or tool-call ceiling, and the account checks
the tokens afterwards. The session is reported as reaching the ceiling and counts against the six. What it accepted
before the stop stays in the store and is judged as it is. Its steps that were not done are failures of that session
unless the contingency session completes them.

**The contingency session.** It is used only when a planned session fails, is interrupted, or reaches a ceiling, never
to improve a session that ended normally. It continues on the same store, from the last accepted revision, with the
unfinished session's instructions and a note of what was already accepted. Both attempts stay in the result record,
and each counts against the six.

**A change of the interface.** Every judged session uses the one frozen interface (MODEL-SESSIONS.md, "The freeze").
Each session's record holds the hash that it was served. A change between judged sessions needs the owner's recorded
decision; the sessions before and after are then reported separately, and the decision states that the condition of
one interface for every judged session is missed.

**The non-car task.** NONCAR-TASK.md gives the task, its expected changes and its preserved properties. Session 5 is
judged by them. Its preservation is judged by the rule of section 5, and its delivery by DL and the artifact rows of
section 4 that apply to it (T2, T6, T8, T9, ID), the independent bound of 1.0 mm among them. The result is a transfer
check on one small object.

## 7. The configurations

C282's ten configurations ([../stage3-static-exterior-c282/CONFIGURATIONS.md](../stage3-static-exterior-c282/CONFIGURATIONS.md),
made the same way from the corrected starting project) and the earlier shell's configuration. The list is
`CONFIGURATIONS` in [checks/configurations.py](checks/configurations.py). Every named dimension that the table does not
give keeps its starting value (overhangs 850 mm, body width 1,800 mm, tracks 1,550 mm, tire 205/55 R16, arch minimum
clearance 20 mm).

| # | Name | Wheelbase | Overall height | Ground clearance | Crown clearance | Wheels | Paint | Why |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| 1 | `start` | 2,600 mm | 1,450 mm | 140 mm | 45 mm | `WheelSet` | starting | the constructed exterior, from which exercise 1 starts |
| 2 | `ex1` | 2,700 mm | 1,450 mm | 140 mm | 45 mm | `WheelSet` | starting | reached by exercise 1 |
| 3 | `ex2` | 2,700 mm | 1,450 mm | 140 mm | 45 mm | `WheelSetDished` | starting | reached by exercise 2 |
| 4 | `ex3` | 2,700 mm | 1,450 mm | 140 mm | 45 mm | `WheelSetDished` | exercise 3's | reached by exercise 3: the judged revision |
| 5 | `ex4` | 2,700 mm | 1,500 mm | 140 mm | 45 mm | `WheelSetDished` | exercise 3's | reached by exercise 4's recovery |
| 6 | `ex5` | 2,700 mm | 1,500 mm | 150 mm | 45 mm | `WheelSetDished` | exercise 3's | reached by exercise 5's recovery |
| 7 | `crown20` | 2,600 mm | 1,450 mm | 140 mm | 20 mm | `WheelSet` | starting | the lowest admitted crown clearance |
| 8 | `crown85` | 2,600 mm | 1,450 mm | 140 mm | 85 mm | `WheelSet` | starting | the highest admitted crown clearance at this tire |
| 9 | `low` | 2,550 mm | 1,420 mm | 130 mm | 45 mm | `WheelSetDished` | starting | the lower end of each admitted range, together |
| 10 | `high` | 2,750 mm | 1,520 mm | 160 mm | 45 mm | `WheelSetDished` | starting | the upper end of each admitted range, together |
| 11 | `crown60` | 2,600 mm | 1,450 mm | 140 mm | 60 mm | `WheelSet` | starting | the earlier shell's configuration (C281's S281), which C282's `start` did not reproduce (REQ-016) |

The admitted ranges are C282's: wheelbase 2,550 to 2,750 mm, overall height 1,420 to 1,520 mm, ground clearance 130
to 160 mm, arch crown clearance 20 to 85 mm at 205/55 R16, any opaque paint, `WheelSet` or `WheelSetDished`. Every
row of section 4 runs at every configuration; the coverage matrix names each (`cfg/<configuration>/<row>`).

## 8. The closing ends

**What is intended to close, and what is open (REQ-008, DEC-006).** `checks/boundary_declaration.py` gives, for a
configuration, the declaration that CB reads:

- **intended to close**, at each closing end over its whole height: each bumper half's closing-section curve
  (`nose-closure`, `tail-closure` and their mirrors), from the crown to the floor; and each half's `floor-centre`
  curve over the lower rounding, from the nose section (120 mm before the front closing station) to the closing
  section, and from the closing section to the tail section (120 mm after the rear closing station);
- **intentional openings** of the open underside, reported and not judged: the `floor-centre` curves of the hood, the
  cabin and the rear quarter, and the bumpers' `floor-centre` curves from the bumper section (300 mm from the closing
  station) to the nose or tail section. Reason (DEC-006): the body is a declared open surface whose halves share only
  the centre line of the top; closing the whole floor would need a part across each of the five panels against a
  margin of 1.2% of the operation ceiling (CLOSING-REPAIR.md); and no view of the rubric shows the underside. The
  selected repair closes the bumpers' part of it as well; the report names the rest as a limit of the exterior.

Windows, wheel arches and the lamps' places keep their meaning: they are judged by GZ, B2 and LP, not by CB.

**CB's measure.** `tools/parametric_boundary_check.py` reads the GLB and the declaration. A boundary's edges are the
triangle edges of the curve's region (the GLB's own curve records name the curves and their objects) whose two ends
are both vertices of the curve, kept where the edge's midpoint lies within the declared station interval. Each kept
edge is sampled at a quarter, a half and three quarters of its length; a sample's opening is its distance to the
nearest delivered triangle of any other region of the scene, at least 5 mm when none lies within that radius. The
boundary's opening is the largest of its samples'. A boundary declared closed passes when its opening is at most the
threshold, 0.01 mm; a declared curve that is absent or keeps no edge is a problem, and the check does not pass over
it. In every form measured so far, the closing sections stand 5
micrometres apart at their widest, half the threshold (CLOSING-REPAIR.md).

**CV's cameras, regions and measure (REQ-010, REQ-011, DEC-008).** The compared set at each configuration: the
candidate (the configuration as delivered), C282's construction (without the floor closures) and the open exterior
(without the closure strips and floor closures), each rendered by the pinned Blender 5.2.5 with the concise
interface's preview studio and settings (`ontokin/authoring/blender_studio.py`, `ontokin/authoring/preview_settings.py`:
Cycles, 24 samples, seed 276, 1,024 by 768 pixels).

- The cameras (`checks/closing_views.py`): the **kept** framing (C282's judged camera: centre (0, −2.2, 0.751),
  distance 9.971159 m, orthographic scale 5.06 m) and the candidate's **fresh** framing (the preview's
  `framing_from_bounds`), each in the front `[0, −1, 0]`, rear `[0, 1, 0]` and three-quarter `[1, −1, 0.7]`
  directions; and three **detail** cameras, orthographic, 0.24 m across (0.234 mm a pixel), 3.0 m from their centre:
  `detail-front` and `detail-rear` looking along the car at each end, centred on the centre line 0.19 m above the
  ground, and `detail-three-quarter` in the three-quarter direction at the nose, centred 0.30 m above the ground.
- The region of each view: the closing end's centre line, the candidate's vertices of the bumper halves' closing-section
  and floor-centre curves within 0.32 m of the end's closing station, moved to the centre plane; each point counts
  unless the camera's ray meets the candidate more than 2 mm before reaching it (a point at an opening of the
  candidate still counts).
- The measure (`checks/line_visibility.py`): for each row of the path, the signed contrast of the three columns nearest
  the path against their neighbours at 3 to 5 columns on both sides (the largest in magnitude). A column's contrast is
  two-sided: the smaller of its two differences when it is brighter than both sides, the larger when darker than both,
  and 0 otherwise, so that a step edge along the path is no line. (The owner's decision of 2026-12-05,
  OWNER-DECISIONS.md, "CV's measure after readiness run 2", replaced the first form, which took the mean of the two
  sides' neighbours and read the silhouette's edge at configuration `ex5` as a bright line.) The line's statistic,
  the signed mean over the window of 12 rows with the largest magnitude; the noise, the largest magnitude of the same
  statistic at the path moved 8 to 40 columns either side; the threshold, `max(1.5 × noise, 1.0)` grey levels. An
  image shows a line, bright or dark, when its statistic's magnitude exceeds its threshold.
- **The judged views** are the three detail views; they are REQ-010's declared framings of CV (the owner's decision of
  2026-12-05 on the readiness review's finding M1, OWNER-DECISIONS.md). In each, CV is inconclusive when a control
  shows no line; otherwise it passes when the candidate shows none and fails when it shows one. CV passes at a
  configuration only when it passes in all three. The six whole-car views are rendered and measured in every set and kept for the reading of the views;
  they decide nothing in CV (CLOSING-REPAIR.md, "The visual check's qualification", gives the reason: a pixel there is
  about 5 mm, and the controls are not reliably detectable).
- Detectable strength on synthetic images: a bright or a dark line of 12 grey levels, one to three pixels wide
  (`checks/test_line_visibility.py`).

## 9. Differences from C282's criteria record

| Where | Difference | Reason |
| --- | --- | --- |
| Files of the record | adds the coverage matrix and the closing ends' declaration, cameras and measure; the configurations are in section 7 here (C282 had a file of their own) | REQ-005, REQ-009, REQ-011 |
| Section 1 | the areas' conditions are C282's; Geometry names the partial revisions, Delivery the four observations of REQ-024, Resources the scripted sequence, Evidence the matrix's second evaluation, Review the readiness review | REQ-007, REQ-016, REQ-018, REQ-023, REQ-024 |
| Section 2 | the bumpers place a floor closure; the closing ends are judged by CB and CV; the floor's centre line between the nose and tail sections is named an intentional opening | REQ-008, DEC-005, DEC-006 |
| Section 3, check 3 and Openings | CB and CV in place of SL; the closing ends are read under the detail framings as well, the lower rounding included | REQ-008, REQ-011 |
| Section 3, check 5 | MT named | the materials were judged in C282 without a row of their own |
| Section 3, Materials | the floor closures show the paint | the repair |
| Section 4 | rows CB, CV and MT added; SL removed; how each row is computed in this scope, the partial revisions' rows and the decisive rows' controls with CB and CV; no threshold of an existing row changes | REQ-009, REQ-010, REQ-023, T282 REQ-029 |
| Section 5 | the declarations are computed for the corrected project; the refusals keep the artifacts as well as the source; the floor closures follow their bumpers | REQ-017, REQ-021 |
| Section 6 | C283's allowance and freeze (MODEL-SESSIONS.md) | REQ-019, REQ-020 |
| Section 7 | `crown60` added | REQ-016 |
| Section 8 | new: the closing ends' declaration, CB's measure, CV's cameras, regions, measure and judged views | REQ-008 to REQ-011 |
