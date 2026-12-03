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
| 5 | `FrontBody` and `RearBody` gain the parameter `closure_gap` (`closure-gap`, Length, default 0.5 mm at first, 0.25 mm since change 11). It is not bound to the car: it has no counterpart among the design targets. | `PARAMS`, `USES`, `BOUND` | DEC-007 (a): the slot is declared in the source as an open boundary with its gap. |
| 6 | The floor's centre edge stands 0.3 mm from the centre plane (C279: 0.2 mm), 0.279 mm at the nose and the tail after their 0.93 narrowing. | `FLOOR_EDGE` | Below the closing end's half gap (0.25 mm) the floor-centre knot would move outward into the end, against every other knot, and the closing span's outward normal would change sign (row SI). The first engineering copy, with 0.2 mm, failed the self-intersection row and the GLB normal check (back-facing triangles, 4 at the nose and 2 at the tail); 0.3 mm passes both. The declared `closure_gap` must therefore stay below 0.558 mm. |
| 7 | The cabin's inner sections stand at the fractions of DEC-010's first form: 0.05 and 0.13 (rear window), 0.21 and 0.60 (roof), 0.76 and 0.90 (windshield), from C279's 0.10, 0.25, 0.40, 0.62, 0.78 and 0.90. | `CABIN` | The coupé-utility proportions (REQ-017); see [the cabin](#the-cabin). |
| 8 | The cabin is one component `Cabin` (C279's starting project already had it; the step-2 `CabinStrip` is not used). The assembly places the three body components. | `components`, `body_parts` | The engineering copy is the whole shell. |
| 9 | DEC-010's second form carries the greenhouse over the rear body: the rear joint's section, in both components, stands at the roof; the cabin's inner sections are `roof-rear` (0.30), `roof-front` (0.60), `windshield-high` (0.76) and `windshield-low` (0.90), the rear-window sections of the cabin being gone; the rear body's `rear-arch-2` to `rear-arch-4` take tops in the greenhouse (0.46, 0.86, 1.0 of it, insets 183, 226 and 240 mm); `RearBody` gains `roof_height`, bound to the car's. No station moves. | `CABIN_SECOND`, `REAR_GREENHOUSE`, `rear_stations`, `uses`, `FORM` | The first form did not meet the proportion criterion; see [the second form](#second-form-the-greenhouse-carried-over-the-rear-body). |
| 10 | Three retained rows follow the second form's source: the roof's level run starts at the rear joint in the cabin and has a second part over the rear body from `rear-arch-4` to the rear joint; the rear body's at-most row is the overall height in place of C279's 960 mm; and the regions (dated entry of the task's requirements). | [checks/shell_declaration.py](checks/shell_declaration.py) | The rear body's highest knots are at the roof; the rows judge the source's declared values, not a stale one. |
| 11 | The declared `closure_gap` of `FrontBody` and `RearBody` is narrowed from 0.5 mm to 0.25 mm (commit `56a550ee`), after the first readiness record and before any session. | `PARAMS` | At 0.5 mm the slot showed as a faint line down the nose in the fixed views, and the rubric, C279's unchanged, says that "the slots of the closing ends are below 1 mm and do not show". [evidence/SLOT-VISIBILITY.json](evidence/SLOT-VISIBILITY.json), by [checks/slot_visibility.py](checks/slot_visibility.py), renders the shell at C279's judged dimensions under one framing with the slot at 0.5, 0.25 and 0.2 mm: the nose's centre column is darker than its neighbours by 1.13 grey levels of 255 on average (4.0 at most) at 0.5 mm, 0.24 (2.2) at 0.25 mm and 0.17 (1.8) at 0.2 mm, against a largest mean dip of 0.12 at the window's other columns; in the views at three times their size a line shows at 0.5 mm and none at 0.25 mm. The knots' minimum spacing of 0.1 mm (the half gap separates the top-centre and the top-edge knots) keeps the slot at least 0.2 mm, so 0.25 mm keeps a margin. Every check of the readiness gate was run again on this revision. |

Nothing else of C279's shell changes: the stations of the arches and of the component boundaries at the
cowl and the rear joint, the knots of the arches, the styling heights, the wheel and tire references, the
named dimensions and the imported modules (pinned by the SHA-256 of their committed bytes).

## The closing ends

The nose's `nose-closure` and the tail's `tail-closure` are the closing ends of the front and the rear
body. Each names the square joint: the end's one-sided tangent loses its component along the station, so
the end normal lies in the end's plane, square to the mirror plane, and the two halves meet with equal
limiting normals (row G2). The component boundaries at the cowl and at the rear joint are not closures and
keep the one-sided tangent, as in C279: each is a declared component boundary.

The slot is an open boundary of declared width `closure_gap` (0.25 mm since change 11; 0.5 mm before): the halves are not welded, and no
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

### Second form: the greenhouse carried over the rear body

Under DEC-010's second form, one recorded design step (change 9): the rear joint stands at the roof in
both components; the cabin's roof is level from the rear joint to `roof-front`; the rear window descends
within the rear body over the rear arch's stations to the deck; the rear body takes the car's roof height.
The stations of the rear arch and of the rear joint are C279's, so the rear joint stays behind the arch's
last station (`rear-arch-4`) and the opening between `rear-arch-0` and `rear-arch-4`, by construction;
the configurations check the station order (TASK-022). The overall dimensions do not change.

| Dimensions | Level roof (`rear-arch-4` to `roof-front`) | Rear window, run and angle from the horizontal | Deck, tail to `rear-arch-1` | Windshield run |
| --- | --- | --- | --- | --- |
| starting: 2,600, 1,450, 45 mm | 1,120.5 mm | 598.5 mm, 39.9° | 594.8 mm | 655.2 mm |
| C279's judged shell: 2,700, 1,500, 60 mm | 1,163.3 mm | 623.4 mm, 41.4° | 584.2 mm | 683.2 mm |

**A first set of the second form's fractions failed O2 and was changed.** Its rear window began at
`rear-arch-1` (tops 0.20, 0.52, 0.88 and 1.0 of the greenhouse, top insets 200, 210, 230 and 240 mm, the
cabin's shoulder of 920 mm) and its deck was `rear-arch-0` alone. Judged once at the starting dimensions,
by the exploratory run of the host, it failed O2 in two regions: over the deck, between `rear-bumper` and
`rear-arch-0`, the tops' slope fell to 4 % of the smaller end slope (the deck no longer ended in a level
run, and the shoulder rose from 910 to 920 mm just behind it); over the rear window, between `rear-arch-1`
and `rear-arch-2`, the top edge's inset slope fell to 18 % (uneven inset steps). Its side view
(`../OntoKin-local/c280/readiness/second-form-1/`, GLB `c9217fa9…5d1` at the judged dimensions) showed
the same as a small step where the rear window met the deck. The committed set keeps the deck level at
950 mm over `rear-arch-0` and `rear-arch-1`, raises the tops and the insets evenly with the station from
there to the roof, and keeps the rear body's shoulder at 910 mm over the arch; the rows were not changed
to pass it.

**Numerical result at the starting dimensions** (the exploratory run before the configurations): every
shape row passes (55 rows, 30 listed exclusions); O1 ratios at least 1.0 in every region; G2 0.0° at the
nose and the tail; the independent GLB checker passes structure and normals; the deviation bound is
0.92 mm at 29 × 29.

**Views.** Rendered by [checks/readiness_views.py](checks/readiness_views.py) on the uncommitted
second form (engineering source SHA-256 `ff23ab5e…`, the bytes committed with this record; the script's
`code_revision` field names the previous commit `b89fe7b2`): the copy at C279's judged dimensions
(revision `ebd32440ecb9…`, GLB `462ebbbd…523`) beside C279's judged shell (GLB `1e936bc1…d3d`) under one
framing for the fixed and the highlight-line views, and the copy at the starting dimensions (revision
`4163bd3d6d92…`, GLB `6e629229…84c`). Images under `../OntoKin-local/c280/readiness/second-form-2/`.

What the side view shows: a hood, a windshield, a long level roof, a rear window falling at about 40° to a
short level deck over the rear wheel, and the tail. The three-quarter views show a three-box body: the
greenhouse ends over the rear wheel, the deck behind it is short and lower than the roof, and there is no
open load deck. In the highlight-line views the bands run continuously over the hood, the windshield, the
roof, the rear window and the deck; the bands that bunch at a section in C279's judged shell (the cabin's
five flattened sections) are gone. The creases at the cowl and at the rear joint are the declared
component boundaries.

**Preliminary result against the rubric's proportion criterion: met.** The host's own preliminary
assessment, not a verdict of any gate: the side reads as an original compact passenger car, a three-box
saloon, and no longer as a coupé-utility. The readiness record (TASK-024) gives the full preliminary
assessment over the four criteria after the configurations.
