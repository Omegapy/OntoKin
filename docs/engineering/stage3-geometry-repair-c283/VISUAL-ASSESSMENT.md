# C283: the Director's reading of the judged views

TASK-033 (REQ-023, REQ-010, REQ-011). The reading of the scope's Director (Claude Code, `claude-opus-5-5`) under the
rubric of [CRITERIA.md](CRITERIA.md), section 3, and its criteria for reading the views. For each set of images, what
it shows is written first and the verdict after it. No measurement passes a visual check here and no image passes a
numerical row: the numerical rows are in [evidence/RESULT-CHECKS.json](evidence/RESULT-CHECKS.json), CV's measure in
[evidence/CLOSING-VIEWS-JUDGED.json](evidence/CLOSING-VIEWS-JUDGED.json). The independent reviewer forms its own
verdicts from the same images before reading this file.

## The images

- **Fixed and highlight-line views** ([evidence/VIEWS.json](evidence/VIEWS.json); images in `OntoKin-local/c283/views-judged/`):
  the six named revisions of the car's line ([evidence/REVISIONS.json](evidence/REVISIONS.json)): `complete` (session
  2's last), `wheelbase`, `replaced`, `paint` (the judged revision), `height` and `clearance`. Blender 5.2.5, the
  pinned executable; the framing fitted once on `clearance` (the largest envelope) and kept for every other image, so
  each exercise's pair shares one camera. CRITERIA.md section 3 describes each pair as one `preview` with
  `compare_with`; the judged pairs are instead two renders of the delivered GLBs under one stored camera and scale,
  which gives the same shared camera from the delivered files (the reviewer's finding P7). Every image is bound to its revision's GLB and settings, and Blender's
  import check passed at each.
- **The closing ends** ([evidence/CLOSING-VIEWS-JUDGED.json](evidence/CLOSING-VIEWS-JUDGED.json); images in
  `OntoKin-local/c283/closing-judged/`): the judged revision's compared set, the candidate beside its two controls
  (C282's construction and the open exterior), in the three detail framings of section 8 (about 0.23 mm a pixel) and the
  six whole-car framings, which decide nothing (the owner's decision on M1).
- **The destinations** ([evidence/DESTINATIONS.json](evidence/DESTINATIONS.json)): the web viewer's screenshot and
  Unreal's four lit captures, read in their own record.

## What the views show

**The judged revision (`paint`), fixed views.** Front: a body wider than tall on four dark tires, the windshield as a
dark grey-blue opaque panel above a red hood, two white head lamps set into the front face at equal heights, the lower
edge of the face gently curved. Side: a low hood, a raised cabin whose side window is one dark panel, a short deck; the
two wheels sit inside their arch openings with the tire visible in each and a grey gap above it; the dished wheel faces
show concentric rings; at the nose and the tail the lamps show edge-on as small marks. Rear: the rear window as a dark
panel, two red tail lamps in the rear face, the lower edge curved like the front. Three-quarter: the same parts in one
view, the paint even across the hood, the cabin, the doors' surface and the deck; the glazing stands slightly proud of
the panels; no seam, slot, gap or step shows where the hood meets the cabin, along the deck or at either end. The
whole car is in each view; nothing is clipped. The paint is the exercise's dark red throughout the panels; no
transparency, glow or texture shows.

**The judged revision, highlight-line views.** Side: lines run in long, even bands along the doors, the hood and the
cabin's slope, bending smoothly over the cowl and the C-pillar; they break at the arch openings, at the glazing's edge
and at the bumpers' joints, which are openings and component boundaries; the wheels show the dense moiré of their
dished faces. Three-quarter and rear three-quarter: the hood and the roof carry broad even bands; the lines turn
smoothly over the cabin's shoulders; the deck carries straight bands. Top: the hood, the roof and the deck carry
parallel bands; the roof shows fine sampling speckle in its dark band, which the renderer's noise explains and the
other views do not repeat. No doubled line, kink or sudden wave shows in a smooth region.

**The closing ends (detail framings), the judged revision.** Three-quarter detail: an even red field down to the
underside's dark edge, the lower rounding a soft graded band, no line along the closing path. The same framing of C282's
construction shows a short dark curved line at the lower rounding, which is the defect that the repair removes; the
open exterior shows its slot. Front and rear details: the face's colour passes into the darker lower rounding in a
smooth gradient and ends at the underside's straight edge against the grey floor; no line, slot or step shows across
the width.

**The exercises' pairs** (each pair under one camera, VIEWS.json `pairs`):

| Pair | What changes between the two images | What stays |
| --- | --- | --- |
| 1, `complete` to `wheelbase` (2,600 to 2,700 mm) | The front axle, the nose and the hood move forward; the cabin's front slope and the side window move forward a little with the front, as the declaration says (the front components and the cabin follow the front axle); the car is longer at the front | The rear wheel, the deck, the tail, the lamps' places on their faces, the heights, the paint (blue) |
| 2, `wheelbase` to `replaced` (four `WheelSetDished`) | The four wheel faces show the dished hub's concentric rings in place of the plain cap | The body, the glazing, the lamps, the wheels' places and sizes, the paint |
| 3, `replaced` to `paint` | The body panels' paint changes from blue to dark red | The shape, the glazing, the lamps, the wheels |
| 4, `paint` to `height` (1,450 to 1,500 mm) | The roof rises (about 10 pixels at this scale) and the windows grow taller | The length, the wheels, the hood's and the deck's heights, the paint |
| 5, `height` to `clearance` (140 to 150 mm) | The body's lower edge rises a little (about 2 pixels) | The roof's height, the wheels' places, the length, the paint |

## Verdicts

| # | Check | Verdict | Grounds (from the observations above) |
| --- | --- | --- | --- |
| 1 | Proportions and recognition | **pass** | A compact passenger car in every view: low hood, raised cabin, short deck, body wider than tall on four wheels in their arches. E1 and T3 are the numerical rows, judged in RESULT-CHECKS.json. |
| 2 | Surface quality | **pass** | Even highlight bands on every smooth region; every break is at an opening or a component boundary; the speckle in the top view is the renderer's sampling noise. |
| 3 | Boundaries and openings | **pass** | Real arch openings with the tire inside; every window covered by its glazing; no gap, overlap or step at the joints; no line or slot at either closing end in the detail framings, where C282's construction shows its line. |
| 4 | Model control | **pass** (visual part) | Each pair shows the declared change and nothing else visible. The session records and row PR are the decisive evidence (EXERCISES.json, SESSIONS.json). |
| 5 | Geometry and delivery | not judged here | Numerical rows only (RESULT-CHECKS.json). |
| 6 | Destination evidence | read in DESTINATIONS.json | Blender's import check passed at every rendered revision; the web viewer and Unreal are read in their record. Unreal's rear capture shows streaks that Blender and the web viewer do not show on the same GLB, as in C280 to C282. |

**Limits of this reading.** The images are at about 5 mm a pixel for the whole car and about 0.23 mm a pixel for the
closing details; a defect smaller than that cannot show. A defect that only the rear detail could show rests on row CB
(READINESS.md, known limits). The reading is the author's, and the reviewer's reading decides with it.
