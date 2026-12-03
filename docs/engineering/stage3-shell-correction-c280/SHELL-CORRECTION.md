# C280 shell correction: the host's engineering copy and every change against C279's shell

Host preparation (TASK-018 to TASK-021), not a model's work and not evidence of a session. Recorded on
2026-12-02 (America/Denver).

The engineering copy is [examples/authoring/corrected-shell-engineering/](../../../examples/authoring/corrected-shell-engineering/),
written by this scope's own generator [checks/shell_source.py](checks/shell_source.py), a changed copy of
C279's [body_source.py](../stage3-first-shell-c279/checks/body_source.py). C279's generator, its examples
`body-section` and `compact-car-shell`, and its records keep their bytes (REQ-004); the audit compares them
with the base revision `423be7ac`.

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/shell_source.py [--check]

The copy holds the whole shell: the three body components `FrontBody`, `Cabin` and `RearBody`, placed in
the assembly `car` and bound to its named dimensions, with the four wheel and tire references of C279
(the existing `Wheel` and `Tire`, unchanged). C279's starting project placed no body component; the
engineering copy places all three, so its delivery is the whole shell.

## Every change against C279's accepted shell

| # | Change | Where in the generator | Reason |
| --- | --- | --- | --- |
| 1 | Every interior section of the three lofts names the section joint `"knotwise"` (specification section 4.7) in place of `"bounded"`. The knots keep the knot joint `"bounded"`. | `INTERIOR`, `section_joint` | The flattening at five interior sections (REQ-008, REQ-009): the section-wide bounded rule flattens a section's sloping knots when one knot of the section has a level run. |
| 2 | The nose's and the tail's closing ends name the section joint `"square"`. | `CLOSURE`, `section_joint` | The 14.5° ridge at the nose and the tail (REQ-010, REQ-011): the one-sided tangent at the end did not meet the mirror plane square. |
| 3 | The closing end sections are renamed `nose-closure` (was `front`) and `tail-closure` (was `rear`). | `front_stations`, `rear_stations` | The closure regions take their names from the source and the sidecar (REQ-011). |
| 4 | Every knot of a closing end but the top-centre stands at `self.closure_gap / 2` from the centre plane (C279: 0.2 to 0.5 mm, varying by knot); the shoulder stands `CORNER_STEP`, 0.005 mm, further out. | `end` | The slot between the halves is a declared dimension and G1 measures it; the shoulder's step keeps the top-edge knot from being an extreme in both coordinates, which under the bounded knot joint would give a zero profile tangent (focused case 4). |
| 5 | `FrontBody` and `RearBody` gain the parameter `closure_gap` (`closure-gap`, Length, default 0.5 mm). It is not bound to the car: it has no counterpart among the design targets. | `PARAMS`, `USES`, `BOUND` | DEC-007 (a): the slot is declared in the source as an open boundary with its gap. |
| 6 | The floor's centre edge stands 0.3 mm from the centre plane (C279: 0.2 mm), 0.279 mm at the nose and the tail after their 0.93 narrowing. | `FLOOR_EDGE` | Below the closing end's half gap (0.25 mm) the floor-centre knot would move outward into the end, against every other knot, and the closing span's outward normal would change sign (row SI). The first engineering copy, with 0.2 mm, failed the self-intersection row and the GLB normal check (back-facing triangles, 4 at the nose and 2 at the tail); 0.3 mm passes both. The declared `closure_gap` must therefore stay below 0.558 mm. |
| 7 | The cabin's inner sections stand at the fractions of DEC-010's first form: 0.05 and 0.13 (rear window), 0.21 and 0.60 (roof), 0.76 and 0.90 (windshield), from C279's 0.10, 0.25, 0.40, 0.62, 0.78 and 0.90. | `CABIN` | The coupé-utility proportions (REQ-017); see [the cabin](#the-cabin). |
| 8 | The cabin is one component `Cabin` (C279's starting project already had it; the step-2 `CabinStrip` is not used). The assembly places the three body components. | `components`, `body_parts` | The engineering copy is the whole shell. |

Nothing else of C279's shell changes: the stations of the arches and of the component boundaries at the
cowl and the rear joint, the knots of the arches, the styling heights, the wheel and tire references, the
named dimensions and the imported modules (pinned by the SHA-256 of their committed bytes).

## The closing ends

The nose's `nose-closure` and the tail's `tail-closure` are the closing ends of the front and the rear
body. Each names the square joint: the end's one-sided tangent loses its component along the station, so
the end normal lies in the end's plane, square to the mirror plane, and the two halves meet with equal
limiting normals (row G2). The component boundaries at the cowl and at the rear joint are not closures and
keep the one-sided tangent, as in C279: each is a declared component boundary.

The slot is an open boundary of declared width `closure_gap` (0.5 mm): the halves are not welded, and no
record calls the closure watertight. Row G1 measures each end knot's distance from the plane against half
the declared gap (0.01 mm). The self-intersection row SI, whose method is declared in [the task's requirements](../../workflow/tasks/C280/REQUIREMENTS.md#new-rows-of-this-scope)
before it is run and implemented in `tools/parametric_shape_check.py`, reads the closing span's control-point columns for monotone order and one outward sign.
The delivered normals are the analytic normals of the source-defined surface; no normal is smoothed or
averaged across the centre line.

At the starting dimensions, before the configurations, the engineering copy's first form passes every
shape row (54 rows, 30 listed exclusions): G2 is 0.0° at the nose and at the tail, G1 and SI pass, and the
independent GLB checker passes structure and normals. The deviation bound is 0.92 mm at the declared
quality 29 × 29 (limit 1.0 mm). The checks at every configuration are TASK-022's.

## The cabin

DEC-010 corrects the cabin in two attempts, and this record states the first before any component
boundary is moved.

### First form: the roof and the rear window redistributed within the present boundaries

The cabin's inner sections move to the fractions of change 7. The level roof, from `roof-rear` to
`roof-front`, takes 39 % of the cabin's length, against 22 % in C279's shell:

| Dimensions | Cabin length | Level roof, first form | Level roof, C279 | Deck behind the rear joint | Hood ahead of the cowl |
| --- | --- | --- | --- | --- | --- |
| starting: 2,600 mm wheelbase, 1,450 mm height, 45 mm crown clearance | 1,638.1 mm | 638.9 mm | 360.4 mm | 1,330.9 mm | 1,330.9 mm |
| C279's judged shell: 2,700 mm, 1,500 mm, 60 mm | 1,708.1 mm | 666.2 mm | 375.8 mm | 1,345.9 mm | 1,345.9 mm |

The cabin's length is the wheelbase less twice the arch radius and its 120 mm margin; the deck and the
hood are each the overhang, the arch radius and the margin. The first form changes neither.

**Views.** Rendered on 2026-12-02 by [checks/readiness_views.py](checks/readiness_views.py) at code revision
`d9a68304` (label "first form (DEC-010)"), through the concise interface with the pinned Blender 5.2.5:
the engineering copy at C279's judged dimensions (revision `a39d788d9b05…`, GLB SHA-256
`5ec5bd43…d1c`) and C279's judged shell (revision `c48a2aaa138a…`, GLB `1e936bc1…d3d`) under one framing
(the record confirms the same camera for the fixed views and for the highlight-line views), and the copy at
the starting dimensions (revision `5772ffbf3dff…`, GLB `c78fd07f…c6d`). The images stay outside Git, under
`../OntoKin-local/c280/readiness/first-form-1/`, with the record `first-form-1.json`.

What the side view shows: the windshield rises from the cowl at a lower slope than C279's, the level roof
is plainly longer, and the rear window falls steeply just ahead of the rear joint. Behind the rear joint the
rear body's deck stays level at its belt height for 1.35 m to the tail, as long as the hood. The three-quarter
view shows the same: a short, upright cab standing between two long level decks of equal length. The front
and rear views show the shoulders and the closing ends without C279's centre crease.

**Preliminary result against the rubric's proportion criterion: not met.** The host's own preliminary
assessment, not a verdict of any gate: the side still reads as a cab with an open load deck behind it, a
coupé-utility, and not as a compact passenger car, because the deck behind the rear joint stays as long as
the hood, which is the condition under which DEC-010 calls for its second form. The redistribution within
the present boundaries cannot change it: the deck's length is the rear body's, from the tail to the rear
joint.

### Second form

Recorded in the next revision of this file, with its views, after the generator carries it.
