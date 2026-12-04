# C282: the author's visual assessment of the judged exterior

Written on 2026-12-04, at about 00:10 (America/Denver), by the scope's Director (TASK-035). The Director is the
local agent session that prepared the exterior and ran the model's sessions, so this is the author's assessment.
The independent reviewer records its own notes on the views before it opens this file (REQ-030, CRITERIA.md
section 3).

The views were read first. Anything said below about a cause was looked up afterwards, and each paragraph says
so. The rubric is CRITERIA.md section 3: C280's six checks, with the changes that section lists.

The exercises' comparisons were known before the views were read ([EXERCISES.md](../EXERCISES.md)): all five
pass. The numerical rows at the judged revision were still running when this was written
(EXTERIOR-CHECKS.json). They are numerical checks and are judged as such. No view below passes or fails one.

## What was looked at

All images are under `OntoKin-local/c282/judged/views-8140bcbb/` (outside Git). Each is bound to its GLB in
[VIEWS.json](VIEWS.json). Every image shares one framing. It was fitted once, on the line's largest envelope
(`clearance`: 4.4 × 1.8 × 1.5 m), and every exercise's pair shares it. The host also cropped one region of the
judged revision's views (`sips`, into `judged/crops/`): the front arch in the side view, the nose in the
three-quarter view, and the front view's lower edge.

| Image | Revision | What it is |
| --- | --- | --- |
| `paint-views.png`, `paint-highlight.png` | `3dc401e0…` (**judged**: session 3's last) | the four fixed views; the highlight-line views (side, three-quarter, rear three-quarter, top) |
| `complete-*` → `wheelbase-*` | `3afc59c6…` → `f47e99b7…` | exercise 1: wheelbase 2,600 → 2,700 mm |
| `wheelbase-*` → `replaced-*` | `f47e99b7…` → `331906fb…` | exercise 2: the four wheel sets replaced by the dished variant |
| `replaced-*` → `paint-*` | `331906fb…` → `3dc401e0…` | exercise 3: paint blue → red |
| `paint-*` → `height-*` | `3dc401e0…` → `b6669f75…` | exercise 4's recovery: overall height 1,450 → 1,500 mm |
| `height-*` → `clearance-*` | `b6669f75…` → `dd3e1ff9…` | exercise 5's recovery: ground clearance 140 → 150 mm |

Also seen: the web viewer's screenshot (`OntoKin-local/c282/web/web-1/exterior-web.png`) and Unreal's four lit
renders (`OntoKin-local/c282/unreal/import-1/run/renders/`), both of the judged GLB (DESTINATIONS.json).

## What the views of the judged revision show

- **Side.** A three-box saloon, painted red:
  - a short nose with a level hood at about the belt;
  - the windshield's slope, a level roof, and the rear slope down to a short level deck and the tail;
  - one dark side window, a rectangle that reaches from the windshield's top to the rear slope's top and up to
    the roof line, with no roof rail above it (as in readiness);
  - the windshield's and the rear window's slopes in paint: those windows face forward and rearward, and the
    side view sees the painted pillars beside them.

  Each wheel stands in a real opening. Above the tire, the grey background shows through a band that runs over
  the crown and down both sides of the tire to the sill (the crop of the front arch). The arch's outline rises
  in straight legs that lean outward at the foot and is rounded over the crown. The wheels are chrome discs with
  a dished face and a dark hub point, in black tires.

  A white head lamp shows as a small mark at the nose. A red tail lamp shows faintly at the tail, red on red.
- **Front.** Symmetric, wider than tall, standing on two visible tires. Two white round head lamps sit on the
  bumper's face at equal heights. The windshield shows as a large dark area above the hood. A soft shading line
  crosses the face above the lamps, and the lower edge between the wheels shows a gentle wave (the crop).
  Looked up afterwards: the line above the lamps is where the bumper meets the hood, the `front end` boundary
  (EXTERIOR-DESIGN.md, shared boundaries). The wave is the underside's line, which readiness's views showed too.
- **Rear.** The same as the front, with the rear window and two red round tail lamps. Against the red paint, the
  lamps stand out only a little.
- **Three-quarter.** The hood, the windshield, the roof and the deck, with the side window on the near side and
  the rear window as a dark band across the back of the roof. Each arch opening shows its tire, with the dark
  lining behind it. At the nose's centre line there is no vertical line and no change of shading (the crop). A
  thin dark wedge shows beside the deck's far side, behind the roof. Looked up afterwards: it is the rear
  window's far end on the rear slope, seen past the roof.
- **Highlight lines.**
  - The bands run continuously over the hood, the roof, the deck and the sides, and bend smoothly round the
    rounded nose and tail.
  - On the cabin's sides they close into long loops round the side window's region.
  - Along the sill a band runs from arch to arch.
  - Round the arches, the bands on the body's side follow the openings' edges without a kink.
  - The bands break across the car at the front end, at the cowl, at the rear joint and at the rear end. They
    also break at the edges of the glazing and the lamps, and at the arch openings.
  - The wheels show dense concentric moiré, the chrome's reflection of the stripes.
  - In the side panel, a few short marks stand at the nose's lower front corner, where the rounded nose turns
    away from the camera.
  - The top panel is drawn on a white background, the others on a dark one. That is the highlight renderer's
    setting (C281's top panel looked the same), not the surface's.

**Every crease and break, and what explains it.**

| Where | Explained by |
| --- | --- |
| The front end, across the car | the shared boundary of `FrontBumper` and `Hood` (section `bumper`; EXTERIOR-DESIGN.md) |
| The cowl, across the car | the shared boundary of `Hood` and `Cabin` (section `cowl`) |
| The rear joint, across the car | the shared boundary of `Cabin` and `RearQuarter` (section `rear-joint`) |
| The rear end, across the car | the shared boundary of `RearQuarter` and `RearBumper` (section `rear-bumper`) |
| The edges of the windshield, the side windows and the rear window | the glazing's own edges, 2 mm outside the body and 6 mm past each opening (EXTERIOR-DESIGN.md, windows) |
| The lamps' edges | separate parts on the bumpers' faces |
| The arch openings' edges | the openings of `front-arch` and `rear-arch` |
| The greenhouse's top edges, along the roof's sides | tight, smooth transitions between the `top-edge` and `shoulder` knots; not declared sharp (C281's review, A3 b) |

No other crease or break of the highlight lines is seen on the judged revision. The four panel boundaries are
component boundaries, which the rubric's highlight criterion names as deliberate breaks. Each is a shared
section with one-sided tangents (EXTERIOR-DESIGN.md), not a gap: no background and no step of shading shows at
any of them in the fixed views.

## The closing ends (row SL, REQ-009)

**Seen.** No line or slot shows on the nose's or the tail's centre line in any view of any revision, in the
fixed views or the highlight-line views.

**Measured afterwards.** The same window and the same measure as row SL ([SLOT-VISIBILITY.json](SLOT-VISIBILITY.json),
`checks/slot_visibility.py`'s `window`, `grey` and `dip`), taken on this record's own images at the slot's
projected column, with no control. The values are mean dips in grey levels out of 255:

| Revision | Column | Candidate's mean dip | Largest at other columns (noise) |
| --- | ---: | ---: | ---: |
| complete (2,600 mm) | 211 | −0.062 | 0.132 |
| wheelbase | 197 | −0.011 | 0.101 |
| replaced | 197 | −0.011 | 0.101 |
| paint (judged) | 197 | −0.002 | 0.107 |
| height | 197 | −0.004 | 0.109 |
| clearance | 197 | 0.002 | 0.139 |

Row SL proper renders a candidate and a control at each of the six revisions, under two framings. The control is
the same source without the two `closure_strip` parts. The candidate passes at every revision in both framings
(SLOT-VISIBILITY.json, `passed`). Its "judged" framing is C281's judged camera, as checks/slot_visibility.py
declares. It differs from this record's camera by 1 mm in the centre's height (0.750 against 0.751 m) and has
the same orthographic scale (5.06). So the table above measures this record's own camera.

**The control does not always show the slot.** The control shows it in both framings at `complete`, `height`
and `clearance`. It shows it in neither at `replaced`. At `wheelbase` it shows it only in the fresh framing, and
at `paint` (judged) only in the judged one (control 0.257 against noise 0.091). In the fresh framing at `paint`
the control's dip is 0.10 against noise 0.136, so it does not fail there, and [CONTROLS.json](CONTROLS.json)
records SL's control as failing as declared in one framing only. Where the control shows no slot, the
candidate's pass shows only that the framing shows none in either image. This is a finding for the decision,
not a verdict of the views: at 2,700 mm the open slot itself barely shows under these cameras, as C281 found
(about twice the noise, not visible by eye).

**Bearing on the rubric.** The criterion asks that "the closing ends show no line or slot under the judged
framing or a fresh one". In every view looked at, none shows, so the criterion passes. The control's weakness
at 2,700 mm limits what the measure adds, and it is left to the reviewer and the decision.

## The pairs

Each pair shares one camera ([VIEWS.json](VIEWS.json): `every_pair_shares_one_framing`). Side silhouettes were
read off the side panel in pixels (top of the image is row 0). Each pair was compared both side by side and as
a stack of the six side panels.

1. **The wheelbase (2,600 → 2,700 mm).** The nose, the front wheel, the front arch, the hood and the windshield
   move forward. The car's front end moves from column 1,111 to 1,091. The side window's front edge moves forward
   less than the windshield. The rear wheel, the rear arch, the rear window, the deck and the tail do not move.
   Looked up afterwards: the side glass is placed at fractions of the cabin's length, which grew by 100 mm
   (EXERCISES.md, exercise 1). The change and its dependencies are visible; nothing else changes.
2. **The replacement.** Only the wheels change. The new wheels' faces are dished: a darker ring inside the rim
   and a deeper centre in the side view, and a recessed face in the three-quarter view. The tires, the arches and
   the body are the same.
3. **The paint.** Every body panel turns from blue to red, the closures under the bumpers with them. The glazing
   stays dark, the head lamps white, the tail lamps red, the wheels chrome and the tires black. Shapes do not
   change. The red tail lamps, distinct on the blue body, barely stand out on the red one.
4. **The height (1,450 → 1,500 mm).** The roof and the greenhouse rise; the roof line moves from row 242 to 232.
   The windshield, the side window and the rear window grow with the cabin. The hood, the deck, the bumpers, the
   lamps and the wheels do not move.
5. **The clearance (140 → 150 mm).** The body rises a little; the sill moves from row 507 to 505. The wheels stay
   on the ground, and the band of background between the tire and the arch grows by the same small amount.
   Nothing else is seen to change.

## The destinations

- **Web viewer** (the offline Three.js viewer). The whole car is shown. The red paint looks lighter under the
  viewer's lights. The glazing is opaque and grey-blue, the head lamps are white, the tires black. The viewer's
  yellow selection box is drawn round the car.
- **Unreal Engine 5.8.4** (four lit renders).
  - The whole car, with opaque dark glazing and white and red lamps.
  - The rear capture shows thin, bright, curved streaks beside the right tail lamp and faint vertical striations
    on the tail's face. C281's review recorded marks of the same kind (A4), and Blender and the web viewer do
    not show them on the same GLB.
  - The glazing is opaque and the lamps emit no light. That is as the GLB carries them: `glass` is OPAQUE, and no
    material has an emissive factor or an extension.

## Verdicts by criterion (CRITERIA.md section 3, criteria for reading the views)

| Criterion | Verdict | Reason |
| --- | --- | --- |
| Completeness and framing | pass | The whole exterior in every view, with nothing clipped: the five panels, the windshield, two side windows and the rear window, two head lamps and two tail lamps, four wheels. One framing for every image |
| Proportion and recognition | pass | It reads as an original compact three-box saloon: a low hood, a raised cabin, a short deck, the wheels in their arches. Front and rear views wider than tall, on four wheels |
| Shared boundaries | pass | The front end, the cowl, the rear joint and the rear end show as soft lines without a gap, an overlap or a step of shading. Each is a named component boundary. No centre-line line on any revision |
| Openings | pass, with the SL control finding | Each arch is a real opening, the background visible round the tire. Each window is covered by its glazing, with no gap at its edge. No other opening. No slot at the closing ends under either camera; the control's weakness at 2,700 mm is recorded above |
| Glazing and lamps | pass, with an observation | The glazing reads as dark, glossy, opaque glass, set on the body. Each lamp sits on its bumper's face at its place; none floats or sinks. Observation: the red tail lamps on red paint have little contrast. That is the declared colors, not a defect of the criterion |
| Highlight continuity | pass | Even lines over every smooth region, bending smoothly round the nose, the tail and the arches. Breaks only at the named boundaries, glazing, lamps and openings. The wheels' moiré is the chrome's reflection, and the marks at the nose's lower corner lie where the surface turns away from the camera |
| Sharp edges | pass | Only the four component boundaries, the openings' edges and the separate parts' edges show as lines |
| Materials | pass | Opaque paint, blue before exercise 3 and red after; dark opaque glazing; white and red lamps; chrome wheels and rubber tires. No transparency, clearcoat, emission or texture |
| Before-and-after pairs | pass | Each pair shares one camera. Each declared change is visible with its declared dependencies, and nothing else is seen to change |

## Bearing on the six checks (the author's)

| Check | The views | The numerical evidence | The author's verdict |
| --- | --- | --- | --- |
| 1 Proportions and recognition | pass | E1 and T3 (EXTERIOR-CHECKS.json) | pending the rows |
| 2 Surface quality | pass | E2, O1, O2, T8, T9 | pending the rows |
| 3 Boundaries and openings | pass, with the SL control finding | B1, B2, S1, SB, GZ, G1, G2, SI, SL and the free-boundary check; SL's control (CONTROLS.json) | pending the rows and the decision on SL's control |
| 4 Model control | pass (the pairs) | every action a tool call; all five exercises pass, structural successes 1, 2 and 4 ([EXERCISES.md](../EXERCISES.md)) | pass |
| 5 Geometry and delivery | — | DL, ID, T2, T3, T6, T8, T9 and Khronos with Three.js on a fresh delivery of the judged revision | pending the rows |
| 6 Destination evidence | Blender, the web viewer and Unreal show the same exterior | Blender's import check (VIEWS.json: passed at every revision); the viewer's load; Unreal's extents, mirrored control, identities and factors (DESTINATIONS.json) | pending DESTINATIONS.json |

No visual judgment above passes a numerical row, and no image passes one.

## After the review: the line at the closing ends (finding R1)

The independent review ([review/REVIEW.md](review/REVIEW.md), finding R1) saw and measured a line that this
assessment says does not show. The author looked at the reviewer's crops again and agrees. The text above is kept
as written. This section corrects it.

**Seen.** A light line, one pixel wide, stands on the lower rounding of each closing end, below the closure strip,
on the car's centre line. It shows in the front and rear views of all six revisions, under the kept framing and a
fresh one. It is faint: a few grey levels at the delivered width.

**What it is.** It is C280's open floor-centre slit, which this scope's generator keeps unchanged (the
`floor-centre` knot stands 0.3 mm from the centre line). Below the closure strip the gap narrows from 0.6 to
0.25 mm and faces the camera. The reviewer's controlled renders vary only that knot's `x`, and the line's
brightness follows the gap's width ([review/REVIEW.md](review/REVIEW.md), "The controlled test"). Row SL does not
see it: SL reads one window on the nose's face and detects dark lines, and this line is light and lies below
that window.

**Corrected verdicts.**

| Criterion | Verdict as written | Corrected verdict |
| --- | --- | --- |
| Openings | pass, with the SL control finding | **fail**. The criterion asks that the closing ends show no line or slot under the judged framing or a fresh one, and it has no threshold. The line shows in both |
| Shared boundaries | pass | pass. Its reason's last sentence, "No centre-line line on any revision", is wrong; the line belongs to Openings, since it is an opening of the floor and not a component boundary |

So the author's verdict on check 3 ("Boundaries and openings") is fail, and the area of exterior completeness
fails on the views, as the reviewer's verdict says. The judged exterior is not changed after its sessions. Whether
the slit is narrowed, covered or carried as a known limit is for a later scope, under the owner's decision.
