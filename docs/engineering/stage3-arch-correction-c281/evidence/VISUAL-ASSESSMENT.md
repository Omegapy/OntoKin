# C281: the author's visual assessment of the judged shell

Written on 2026-12-03 at about 08:50 (America/Denver) by the scope's Director, the local agent session that
prepared the shell (TASK-015). It is the author's assessment. The independent reviewer records its own notes
on the views before it opens this file (REQ-016). The views were read first. What is said below about causes
was looked up afterwards, as each paragraph says. The rubric is [RUBRIC.md](../RUBRIC.md), C280's, byte for
byte.

The numerical results were known before the views were read. Every row passes at every revision the model
accepted ([SHELL-CHECKS.json](SHELL-CHECKS.json)). Row B2 of the judged shell measures 41.5997 mm at both
arches, against the prediction `max(sin 72° (R + c) − R, m)` = 41.5997 mm. They are numerical checks and are
judged as such; no view below passes or fails them.

## What was looked at

All images under `OntoKin-local/c281/judged/views-1/` (outside Git), bound to their GLBs in
[VIEWS.json](VIEWS.json). Every image shares one framing, fitted on the judged shell. The host also cropped
both arches of the side views and the nose of the three-quarter views (`sips`, into `judged/crops/`).

| Image | Revision | Kind |
| --- | --- | --- |
| `height-views.png`, `height-highlight.png` | `a992c4d9…` (judged: the height edit) | four fixed views; the highlight-line view (side, three-quarter, rear three-quarter, top) |
| `c280-views.png`, `c280-highlight.png` | `81923f59…` (C280's judged shell) | the same, for the pair with C280 |
| `constructed-*.png` → `corrected-*.png` | `306f436a…` → `5729cdf7…` | session 1's correction: arch crown clearance 45 → 60 mm |
| `corrected-*.png` → `wheelbase-*.png` | `5729cdf7…` → `3519bbf2…` | session 2's first edit: wheelbase 2,600 → 2,700 mm |
| `wheelbase-*.png` → `height-*.png` | `3519bbf2…` → `a992c4d9…` | session 2's second edit: overall height 1,450 → 1,500 mm |

Also seen: the web viewer's screenshot and Unreal's four lit renders of the same GLB
([DESTINATIONS.json](DESTINATIONS.json)).

## What the views show, over the whole shell

- **Side.** A three-box saloon: a short nose, a level hood at about the belt, the cowl, a windshield, a long
  level roof, a rear window falling over the rear wheel, a short level deck and the tail. The wheels sit in
  their arches. A light band runs all round each tire: over the crown, down both legs past hub height, to
  the sill. It is wider at the crown than at hub height, and the legs stand clear of the tire's sides.
- **Three-quarter, front.** Hood, greenhouse and a deck lower than the roof. The arch openings show the tire
  inside them, with the dark arch lining behind. The judged shell's nose shows no line or change of shading
  at the centre line (but see the nose line below, at 2,600 mm).
- **Front and rear.** Symmetric, standing on four wheels, wider than tall. As in C280's shell, a shading
  boundary on the lower face of the nose and of the tail rises gently toward the centre line and is rounded
  there.
- **Highlight lines.** The bands run continuously over the hood, the windshield, the roof, the rear window
  and the deck, and down the greenhouse's sides. They break at the cowl, at the rear joint and along the
  greenhouse's top edges, all declared, and at the arch openings. Around the arches the bands on the body's
  side follow the openings' edges, with no break or kink where the knots at 37° stand.

**Every crease and break, and whether it is declared.** These are C280's, unchanged:

| Where | Declared? |
| --- | --- |
| The cowl, across the car | declared: the shared boundary of `FrontBody` and `Cabin` (B1) |
| The rear joint, across the car | declared: the shared boundary of `Cabin` and `RearBody` (B1) |
| The greenhouse's top edges, along the roof's sides | declared: the profile's `top-edge` and `shoulder` knots |
| The arch openings' edges | declared: the openings of `front-arch` and `rear-arch` |

No other crease or break of the highlight lines is seen on the judged shell. The thin line across the hood
near the cowl and the double line behind `front-arch-0`, which C280's review explained (a reflection of the
cabin, and the hood's declared transition into its level run), show here too, unchanged.

## The comparable pair with C280

Under one framing, C280's judged shell (2,700 mm, 1,500 mm, crown clearance 30 mm) and this scope's (the same
wheelbase and height, 60 mm): in C280's side view the light band shows only over the crown, and the legs meet
the tire's sides at about hub height. In this scope's, the band runs all round the tire down to the sill. The
openings are larger by the 30 mm of crown clearance. In the highlight views the windshield's and the rear
window's bands differ a little. Looked up afterwards: the cowl stands at `front_axle_station − arch_radius −
120 mm` and the rear joint at `rear_axle_station + arch_radius + 120 mm`, so 30 mm more crown clearance moves
each 30 mm toward the other and shortens the cabin. That is a declared dependency of C280's components. No
other visible difference is seen.

## The nose line at 2,600 mm

**Seen.** In the three-quarter views of the two 2,600 mm revisions (`constructed` and `corrected`), a faint,
straight vertical line runs down the nose's front face at about its centre, below the hood's edge. It does
not show in the judged shell's view, in the wheelbase revision's or in C280's judged shell's, all at 2,700 mm
under the same camera. C280's own views of its 2,600 mm revisions show the same line at the same place, and
C280's assessment does not name it.

**Tested with controlled renders** ([SLOT-VISIBILITY.json](SLOT-VISIBILITY.json); the plan asks this of a
line that the rows pass). The script is this scope's copy of C280's slot check: the engineering copy at the
corrected revision's dimensions (2,600 mm, 1,450 mm, 60 mm), with the closing ends' declared gap at 0.5,
0.25 and 0.2 mm, all under the judged views' camera. In the three-quarter panel, the darkest column on the
nose's face is column 211 at every width. Its mean dip against its neighbours, in grey levels of 255, follows
the gap:

| Declared gap | Mean dip | Largest dip | Largest mean dip at other columns (noise) |
| --- | ---: | ---: | ---: |
| 0.5 mm | 4.582 | 8.833 | 0.112 |
| 0.25 mm (as declared) | 2.775 | 5.5 | 0.123 |
| 0.2 mm | 2.407 | 4.833 | 0.142 |

The same measure on the judged views gives 2.775 at `corrected` and 2.783 at `constructed` (column 211). At
2,700 mm it gives 0.24 at `height`, 0.248 at `wheelbase` and 0.235 at C280's judged shell (column 197), about
twice the image's noise and not visible by eye. That agrees with C280's measure of the judged shell at
2,700 mm (0.24).

**Reading.** The line is the declared slot of the closing ends: it lies on the centre line, and it deepens
and fades with the declared gap. Whether it shows depends on where the nose stands under the camera and the
lights, not on the gap alone: at the same 0.25 mm it shows at 2,600 mm and not at 2,700 mm. The closing
construction is C280's, which this scope keeps unchanged (REQ-004), and the arch correction does not move
the nose.

**Bearing on the rubric.** The rubric asks that "the slots of the closing ends are below 1 mm and do not
show". In the judged shell's views the slot does not show, so the openings criterion passes for the judged
shell. In the views of the 2,600 mm revisions the slot shows faintly, so the criterion as written is not met
by those views. That is recorded here as a finding against the closing construction, beside rows G1 and G2,
which pass at every revision. It is left to the independent reviewer to test, and it is not presented as
settled.

## The pairs

- **The model's correction (crown clearance 45 → 60 mm).** Under one framing: the arch openings are a little
  wider and taller and the band around each tire a little wider, front and rear. Nothing else visible
  changes. The model called the difference "very slight", which matches the view.
- **The wheelbase edit.** The car is longer by the front axle's move. The front arch and wheel move forward
  and the cabin is longer; the rear body and the rear wheel do not move.
- **The height edit.** The roof and the greenhouse rise; the hood, the deck, the arches and the wheels do not
  change.

## Verdicts by criterion (RUBRIC.md, criteria for reading the views)

| Criterion | Verdict | Reason |
| --- | --- | --- |
| Completeness and framing | pass | The whole shell in every view; nothing clipped; four wheels in place; one framing for every image |
| Proportion and recognition | pass | It reads as an original compact passenger car, a three-box saloon; the deck short and below the roof |
| Shared boundaries | pass | The cowl and the rear joint show as declared creases, without a gap or overlap; no centre-line crease on the judged shell |
| Openings | pass for the judged shell, with a finding | Each arch is a real opening with its tire visible, and the band around the tire runs down both legs. The closing slot does not show on the judged shell, but it shows faintly at 2,600 mm (above). The arch's clearance is judged by B2, not here |
| Highlight continuity | pass | No step at any interior section; no break or kink at the arch's new knots; the hood's lines are C280's, explained by its review |
| Sharp edges | pass | Only the declared boundaries, openings and the greenhouse's top edges |
| Materials | pass | Clay body, opaque; chrome wheels and rubber tires; no transparency, clearcoat or texture |
| Before-and-after pairs | pass | Each pair shares one framing, and each declared change is visible with its declared dependencies. The nose line's disappearance between `corrected` and `wheelbase` follows from the nose's move under the camera (above), not from a change of the surface |

## Bearing on the six checks (the author's)

| Check | The views | The numerical evidence | The author's verdict |
| --- | --- | --- | --- |
| 1 Proportions and recognition | pass | E1 and T3 pass | pass |
| 2 Surface quality | pass | E2, T8, T9, O1, O2 pass | pass |
| 3 Boundaries and openings | pass for the judged shell, with the nose-line finding | B1, B2 (41.5997 mm against the declared 20 mm, equal to the prediction), S1, G1, G2, the closing span's self-intersection and the free-boundary check pass; the mesh probe reads 41.6059 mm | pass |
| 4 Model control | pass (pairs) | every action a tool call; the store reads match the declared edits ([EDITS.md](../EDITS.md)); the crown clearance written as `0.06[m]` | pass |
| 5 Geometry and delivery | — | fresh, repeatable deliveries of all eight accepted revisions match the store; structure, normals, deviation bound (at most 0.9268 mm), Khronos with Three.js, units, identity, budget and every shape row pass | pass |
| 6 Destination evidence | Blender, web and Unreal show the same shell | Blender's import check, the viewer's load, Unreal's extents (4.4 × 1.8 × 1.5 m, lowest 0.14 m), the mirrored control, identities and factors pass | pass |

No visual judgment above passes a numerical row, and no image passes one.

## Addendum after the independent review (2026-12-03)

Added after the reviewer's record ([review/REVIEW.md](review/REVIEW.md), findings A3 and A4). The text above
is left as it was read. These corrections change no verdict.

- **The correction pair (A3 a).** "Nothing else visible changes" is not exact. The cowl stands at
  `front_axle_station − arch_radius − 120 mm` and the rear joint at `rear_axle_station + arch_radius + 120 mm`,
  so the correction from 45 to 60 mm moves each 15 mm toward the other. The difference shows faintly at the
  windshield's base and at the rear window. It is the declared dependency named in the pair with C280 above.
- **The greenhouse's top edges (A3 b).** They are not declared creases. The profile's `top-edge` and
  `shoulder` knots are `bounded` knots, not sharp ones. The source declares no sharp edge there, the GLB
  checker finds none, and the normals are smooth. They are tight, smooth transitions between closely spaced
  knots, which C280's review also found "not a crease". They are explained creases in the views, not declared
  ones.
- **C280's legs (A3 c).** In C280's judged shell the legs do not meet the tire's sides. They stand 13.07 mm
  off (C280's B2), a narrow band that shows only when enlarged. "Meet" is right only for C280's construction at
  20 mm, 3.56 mm (READINESS.md).
- **Check 6 (A4).** Unreal's renders show marks that Blender and the web viewer do not: short, bright, curved
  streaks to the right of the centre of the rear end face, and a few light specks on the side near the front
  arch. Their cause is not established. They do not bear on the geometry: the GLB is the one that Blender and
  the web viewer render without them, and Unreal's extents, identities and factors pass. The renders' hashes
  are in [OUTPUTS.json](OUTPUTS.json).
