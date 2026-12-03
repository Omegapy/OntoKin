# C280: the author's visual assessment of the judged shell

Written on 2026-12-02 at about 20:45 (America/Denver) by the scope's Director, the local agent session that
prepared the shell (TASK-040). It is the author's assessment: the independent reviewer records its own
notes on the views before it opens this file (REQ-034). The views were read first; what is said below about
causes was looked up afterwards, in the sidecar and the source, as each paragraph says.

One numerical result was known before the views were read: the shape check's row B2 fails on the judged
shell ([SHELL-CHECKS.json](SHELL-CHECKS.json); [ACCOUNT.md](../ACCOUNT.md)). It is a numerical check and is
judged as one; no view below passes or fails it.

## What was looked at

All images under `OntoKin-local/c280/judged/views-2/` (outside Git), bound to their GLBs in
[VIEWS.json](VIEWS.json); every image shares one framing, fitted on the judged shell.

| Image | Revision | Kind |
| --- | --- | --- |
| `height-views.png`, `height-highlight.png` | `81923f59…` (judged: session 2's end) | four fixed views; the highlight-line view (side, three-quarter, rear three-quarter, top) |
| `c279-views.png`, `c279-highlight.png` | `c48a2aaa…` (C279's judged shell) | the same, for the pair with C279 |
| `constructed-*.png` → `corrected-*.png` | `65d3e06a…` → `56ba7910…` | session 1's correction: arch crown clearance 45 → 30 mm |
| `corrected-*.png` → `wheelbase-*.png` | `56ba7910…` → `61d7c8e6…` | session 2's first edit: wheelbase 2,600 → 2,700 mm |
| `wheelbase-*.png` → `height-*.png` | `61d7c8e6…` → `81923f59…` | session 2's second edit: overall height 1,450 → 1,500 mm |

Also seen: the web viewer's screenshot and Unreal's four lit renders of the same GLB
([DESTINATIONS.json](DESTINATIONS.json)).

## What the views show, over the whole shell

- **Side.** A three-box saloon: a short nose, a level hood at about the belt, the cowl, a windshield rising at
  a moderate slope in two visible facets, a long level roof, a rear window falling at about 40° over the rear
  wheel, a short level deck and the tail. The wheels sit in their arches; the ring between tire and arch is
  thin and even, thinner than in the starting project's views. No terrace appears in the outline.
- **Three-quarter, front.** Hood, greenhouse and a deck lower than the roof. The nose's centre line shows no
  line or change of shading. The hood's front edge is a soft shoulder; the greenhouse's top edges are crisp
  lines along the roof's sides.
- **Front and rear.** Symmetric. The shoulders and the crown run across without a centre crease. On the lower
  face of the nose and of the tail, where the face turns under toward the floor, a shading boundary rises
  gently toward the centre line and is rounded there. In C279's shell, under the same camera, the same
  boundary comes to a point at the centre line, part of the ridge that C279 recorded.
- **Highlight lines.** The bands run continuously over the hood, the windshield, the roof, the rear window
  and the deck, and down the greenhouse's sides, evenly spaced on the roof and the rear window. They bend
  where the surface's slope changes along the car and do not step at any interior section. They break at the
  cowl and at the rear joint (both across the car) and along the greenhouse's top edges.

**Every crease and break, and whether it is declared.**

| Where | Declared? |
| --- | --- |
| The cowl, across the car | declared: the shared boundary of `FrontBody` and `Cabin` (B1) |
| The rear joint, across the car | declared: the shared boundary of `Cabin` and `RearBody` (B1) |
| The greenhouse's top edges, along the roof's sides | declared: the profile's `top-edge` and `shoulder` knots of the cabin's and rear body's sections, as in C279 |
| The windshield's two facets, at `windshield-high` | not a crease: the bands bend there without a break; the section is the interior knotwise section where the slope changes |
| The arch openings' edges | declared: the openings of `front-arch` and `rear-arch` |

No other crease or break of the highlight lines is seen.

**The line across the hood near the cowl.** C279 left its cause unestablished. Under the shared camera a thin
curved line crosses the hood in both shells, in the three-quarter highlight view: it starts at the hood's
side ahead of the cowl and curves toward the cowl's centre. It runs diagonally across the car, so it lies
neither along a section (each section is at one station, across the car) nor along a component boundary,
and the bands on both sides of it continue without a step. After the views were read, the sections of
`FrontBody` were listed in the sidecar: none lies along that line. The author's reading is that it is the
edge of one highlight band on the hood's crown, not a crease or a seam. This reading is left to the
independent reviewer to test, and it is not presented as established.

**The closing ends.** At the nose and the tail, the declared slot of 0.25 mm does not show in any view; the
shading is the same on both sides of the centre line (also [SLOT-VISIBILITY.json](SLOT-VISIBILITY.json),
measured before the sessions).

## The pairs

- **The model's correction (crown clearance 45 → 30 mm).** Under one framing: the arch openings are smaller
  and the ring between tire and arch is thinner in both arches, front and rear; nothing else visible
  changes. Whether the arch keeps its declared minimum clearance is not judged from the image; row B2 judges
  it, and it fails (13.07 mm against 20 mm).
- **The wheelbase edit.** The car is longer by the front axle's move; the front arch and wheel move forward,
  and the cabin is longer; the rear body and the rear wheel do not move.
- **The height edit.** The roof and the greenhouse rise; the rear window's and the windshield's tops follow;
  the hood, the deck, the arches and the wheels do not change.

## Verdicts by criterion (RUBRIC.md, criteria for reading the views)

| Criterion | Verdict | Reason |
| --- | --- | --- |
| Completeness and framing | pass | The whole shell in every view; nothing clipped; four wheels in place; one framing for every image |
| Proportion and recognition | pass | It reads as an original compact passenger car, a three-box saloon; no open load deck; the deck is short and below the roof |
| Shared boundaries | pass | The cowl and the rear joint show as declared creases, without a gap or overlap; no undeclared centre-line crease at the nose or the tail |
| Openings | pass (by the view) | Each arch is a real opening with its tire visible; no other opening shows; the closing slots do not show. The arch's clearance is judged by B2, not here |
| Highlight continuity | pass | No step at any interior section; the bands bend evenly; the line across the hood is read as a band's edge (above), left to the reviewer |
| Sharp edges | pass | Only the declared boundaries, openings and the greenhouse's top edges |
| Materials | pass | Clay body, opaque; chrome wheels and rubber tires; no transparency, clearcoat or texture |
| Before-and-after pairs | pass | Each pair shares one framing, and each declared change is visible with its declared dependencies |

## Bearing on the six checks (the author's)

| Check | The views | The numerical evidence | The author's verdict |
| --- | --- | --- | --- |
| 1 Proportions and recognition | pass | E1 and T3 pass | pass |
| 2 Surface quality | pass | E2, T8, T9, O1, O2 pass | pass |
| 3 Boundaries and openings | pass | B1, S1, G1, G2, the closing span's self-intersection and the free-boundary check pass; **B2 fails**: the arch's smallest clearance is 13.07 mm against the declared 20 mm, at both arches | **fail** |
| 4 Model control | pass (pairs) | every action a tool call; the store reads match the declared edits; the wheelbase written as `2.7[m]` | pass |
| 5 Geometry and delivery | — | fresh deliveries match the source and the store; structure, normals, deviation bound (0.923 mm), Khronos with Three.js, units, identity pass; the shape evaluation fails at B2 | **fail** (the shape evaluation) |
| 6 Destination evidence | Blender, web and Unreal show the same shell | Blender's import check, the viewer's load, Unreal's extents, identity and factors pass | pass |

No visual judgment above passes a numerical row, and no image passes one: B2 fails whatever the views show.

## Addendum after the independent review, 2026-12-02 (America/Denver)

Added by the author after reading [the review](review-checkpoint/REVIEW.md) and its
[notes on the views](review-checkpoint/VIEW-NOTES.md). The text above stays as committed; these lines
correct or complete it. No verdict above changes.

- **The ring between tire and arch (A3).** "Thin and even" is wrong for the judged shell. At 30 mm crown
  clearance the ring narrows from the crown toward the arch's legs, to about 13 mm at hub height, where the
  legs stand closest to the tire. That is the defect that B2 measures (FIRST-SHELL-DECISION.md).
- **The line across the hood near the cowl (A6).** Its cause is established by the reviewer's controlled
  renders: a reflection of the cabin in the hood. It disappears with the cabin removed and stays with the
  tessellation changed, and an analytic shading without inter-reflection shows no such line. The author's
  reading (a band's edge) is withdrawn. It is not a surface feature and not a defect under check 2.
- **The double line just behind `front-arch-0` (A5).** Not named above. It is the hood's declared
  transition into its level run: on the centre line the span from the cowl to `front-arch-0` bends from
  about 20° to 0°, half of that within the last 40 mm, and the highlight bands crowd there. It is a
  deliberate, visible feature of the source's styling heights, not a crease; O2 passes there trivially,
  since the span ends with a zero tangent.
- **Unreal's renders (A7).** Not described above. The rear view shows short diagonal bright streaks right of
  the centre and faint vertical banding on the end faces, and the wheels render dark, which the Blender views
  do not show. The cause is not established. The delivered body normals point into the body with
  double-sided materials, as in C279's GLB; whether the engine's shadowing of those faces explains it was not
  tested. The destination checks (extents, the mirrored control, identities, factors) are unaffected.
- **A small closed contour on the rear greenhouse side (A11),** over the rear axle at the greenhouse's lower
  rear corner, in the side highlight view. Not a break of the bands; its cause is not established.
