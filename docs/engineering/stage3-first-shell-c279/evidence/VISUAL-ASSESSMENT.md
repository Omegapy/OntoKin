# C279: visual assessment of the judged shell

The Director's record of TASK-043 under [RUBRIC.md](../RUBRIC.md), written on 2026-12-01 (America/Denver)
after the views were rendered and before the independent review. It records what each view shows,
then a verdict for each view criterion. The independent reviewer forms its own verdicts from the
same images and evidence. The numerical checks are judged by their checkers in
[SHELL-CHECKS.json](SHELL-CHECKS.json), not here.

## What was looked at

All of these images are outside Git, under `OntoKin-local/c279/judged-1/`. The run's
`RESULTS.json` holds each binding record: revision, GLB SHA-256, framing and settings.

| Image | Revision | Kind |
| --- | --- | --- |
| `views/judged.png` | `sha256:c48a2aaa…` (judged: session 2's end) | four fixed views: front, side, rear, three-quarter |
| `views/correction-{before,after}.png` | `c522ddd7…` → `60df9644…` | session 1's correction: arch crown clearance 45 → 60 mm |
| `views/wheelbase-{before,after}.png` | `60df9644…` → `3f558941…` | session 2's first edit: wheelbase 2,600 → 2,700 mm |
| `views/height-{before,after}.png` | `3f558941…` → `c48a2aaa…` | session 2's second edit: overall height 1,450 → 1,500 mm |
| `highlight/3cbb6913….png` | judged | highlight-line view: side, three-quarter, rear three-quarter, top |
| `highlight/*.png` (the other five) | each pair's two revisions | the highlight-line pairs |

Each pair's later revision was rendered with a fresh framing and the earlier one under that stored
framing. All three pairs report `fresh` / `kept`, so each pair shares one framing. The Blender import
check of the judged view passed, with a largest coordinate difference of 0.0 m.

The measures in [VIEW-MEASURES.json](VIEW-MEASURES.json)
(`checks/view_measures.py`) were taken after the views had been read by eye. They measure what was
seen, on the delivered GLB and the sidecar.

## What the views show

**Fixed views of the judged revision.**

- **Completeness.** The whole shell is in every view and nothing is clipped. All four wheels show at
  their places.
- **Side view.**
  - The body is a clay shell on four wheels. Each wheel sits in a real arch with its tire visible
    inside.
  - From front to back, the outline is a low hood, a short raised cabin and a long flat rear deck.
    The deck is as long as the hood: in the source, the rear body runs 0 to 1,346 mm and the
    front body runs 3,054 to 4,400 mm: 1,346 mm each, at the judged revision's crown clearance of
    60 mm.
  - The roof is level over only about 380 mm (stations 2.04 to 2.42 m). It is framed by a long
    windshield and a long rear window.
  - The silhouette reads as a coupé utility or small pickup rather than a compact passenger car.
    The model described its own preview as pickup-like once in session 1 and once in session 2
    (SESSIONS.json).
- **Steps in the outline.**
  - The outline of the nose shows a step: the hood line drops, flattens and drops again, twice.
    The tail shows the same twice.
  - At the windshield's base there are two knees in turn:
    - the declared cowl crease, where the hood meets the windshield;
    - about 190 mm higher, a second knee where the windshield's slope flattens for a moment and
      steepens again.
  - The cowl crease is declared. The second knee is not.
- **Front and rear views.**
  - The body is wider than tall and stands on its wheels.
  - A thin vertical line runs down the centre of the front face and of the rear face.
  - The two halves of each face are shaded differently: on the front, the left half is lighter by
    about 3.8 grey levels out of 255, and on the rear by about 2.1.
  - The lower edge of each face forms a shallow V towards the centre.
  - Together, these read as a ridge along the centre line, as if the nose and tail were pointed in
    plan.
- **Three-quarter view.**
  - Panel-joint creases run across the top at the cowl and at the rear joint.
  - The same ridge shows faintly at the nose's centre.
  - Shallow bands of shading run across the hood near the nose and across the windshield. They match
    the steps of the side outline.

**Highlight-line view of the judged revision.**

- **Even bands.** The lines run evenly along the long smooth areas: the hood between the cowl and the
  nose step, the roof, the deck and the body sides.
- **Bunched bands.** On the windshield and the rear window, the lines bunch into groups with gaps
  between them, where an evenly curved surface would space them evenly. The nose's front edge and
  the tail's upper edge show irregular bands.
- **A line on the hood.** In both three-quarter views, one thin curved line crosses the hood near
  the cowl, apart from the bands around it: the edge of one reflected band. It lies over the front
  arch's stations. Its cause is not established (noted after the independent review, advisory A7).
- **Creases.** The cowl and the rear joint break the lines across the top. Both are declared panel
  joints.
- **Wheels.** The tires and wheels show the moiré of a band pattern on dense revolved meshes. That
  is a property of the diagnostic, not of the body.
- **Background of the top view.** The top view's background is white, because a camera looking down
  sees the studio's lit floor. The body reads against it.

**Pairs.**

- **Correction (45 → 60 mm crown clearance).**
  - The gap above each tire inside its arch grows. The arch edge moves outward from the tire by a
    visible margin.
  - The cowl and the rear joint stand at `axle ∓ (arch_radius + 120 mm)`, so each moves 15 mm with
    the change, as declared. The windshield's and the rear window's outlines move with them, and the
    cabin is 30 mm shorter. The wheels and the framing are unchanged. (This line first said "otherwise
    unchanged"; corrected after the independent review, advisory A3.)
- **Wheelbase (2,600 → 2,700 mm).**
  - Under one framing, the distance between the wheel centres grows. In the side view it goes from
    525 px to 546 px, at about 4.9 mm per pixel: about 100 mm.
  - The overall length grows by the same amount, so both overhangs keep their length.
  - Each arch moves with its axle. The roof height and the width are unchanged.
- **Overall height (1,450 → 1,500 mm).**
  - Under one framing, the body's total height grows by about 10 px (about 50 mm). The added height
    is in the greenhouse: the roof rises, and the belt line and the deck stay where they were.
  - The length, the wheel places and the arches are unchanged.

**The web viewer.** The same GLB, loaded in the offline viewer `examples/visual/viewer.html`
(headless Chromium, C277's `view_material_set.mjs`; `OntoKin-local/c279/web-1/shell-web.png`),
added after the independent review (finding M3):
- The shell loads whole, with its four wheels in their arches and no page error.
- The viewer's lights (hemisphere and two directional, no environment map, no tone mapping) render
  the clay nearly white and flatter than Blender's studio.
- The viewer draws its orange selection box around one part, the cabin.
- The ridge on the nose's centre line shows as a vertical line, as in Blender and Unreal, and the
  side proportions read the same.
- No difference of geometry, placement or orientation was seen.

## What the measures show

[VIEW-MEASURES.json](VIEW-MEASURES.json) is computed on the judged GLB
(`1e936bc1…`) and its sidecar.

1. **The steps come from the bounded across-section rule.**
   - Specification section 4.6 gives each bounded section one factor per coordinate, common to every
     control point of the section. The factor is zero when any control point is at a local extreme
     in that coordinate, including a point that is flat on one side.
   - The floor knots are level along the car. So at five sections the vertical factor is zero,
     while the top centre line still rises or falls through them:

     | Section | Top centre line's chord slope across the neighbouring spans | Silhouette slope at the station |
     | --- | --- | --- |
     | `windshield-low` | −1.165 | −0.083 |
     | `bumper` | −0.215 | −0.042 |
     | `nose` | −0.267 | −0.037 |
     | `tail` | 0.333 | 0.050 |
     | `rear-bumper` | 0.134 | 0.010 |

   - At each such station the surface is forced level along the car. These are the steps seen in
     the outline and the bunched bands of the highlight view.
   - The rule keeps the shape within its knots' range (row E2 passes) and keeps C1 continuity
     (the normals pass). It flattens the surface at every section where any part of the profile is
     level.
   - The body section's highlight record (HIGHLIGHT-CONTROL.json) did not reveal it. This
     assessment does not examine whether the body section's sections met the condition.
2. **The centre line of the nose and the tail is a ridge.**
   - On the end faces at mid height, the normals of the two mirrored halves meet at the centre plane
     at about 14.5°: the front body's end at 14.52° and the rear body's end at 14.50°.
   - The closing end section is a thin profile within 0.5 mm of the centre plane. The span from it
     to the next full section leaves the plane at an angle instead of square to it.
   - No source declares this crease. The sidecar declares the mirror joins `smooth`.
3. **The shading step at the centre line** of the front and rear views is the ridge's: 3.81 and
   2.08 grey levels between the columns either side of the centre.

## Verdicts by criterion (RUBRIC.md, criteria for reading the views)

| Criterion | Verdict | Reason |
| --- | --- | --- |
| Completeness and framing | pass | Whole shell in every view; nothing clipped; four wheels in place |
| Proportion and recognition | **fail** | It reads as a car, with four wheels in real arches, a hood, a cabin and a deck. But the side view does not show the compact car's proportions: the deck is as long as the hood, and the cabin is short with a roof level over about 380 mm. It reads as a coupé utility or small pickup, as the model itself said twice. The rubric asks for "a short deck in the compact car's proportions" |
| Shared boundaries | **fail** | Cowl and rear joint: declared panel joints, named as such; no gap or overlap. Along the centre line of the nose and the tail, a shading step and an undeclared ridge of about 14.5° show, which the criterion excludes |
| Openings | pass | Each arch is a real opening with its tire visible; no other opening shows; the closing slots are below 1 mm and do not show as openings |
| Highlight continuity | **fail** | Undeclared waves: bunched bands on the windshield and the rear window, irregular bands at the nose and the tail. These are the five forced-level sections above, not declared creases, boundaries or openings |
| Sharp edges | **fail** | The centre-line ridge of the nose and the tail and the second knee of the windshield are not declared by the source, and the record does not name them as component boundaries |
| Materials | pass | Clay body, opaque; chrome wheels and rubber tires; no transparency, clearcoat or texture |
| Before-and-after pairs | pass | Each pair shares one framing; each declared change is visible with its declared dependencies (in the correction pair, the cowl and the rear joint move 15 mm each); nothing else changes visibly |

## Bearing on the six checks

These are the Director's view verdicts. The decision record combines them with the numerical
checks and the independent review.

- **Check 1, proportions and recognition: fail in the views.** The dimensions themselves agree with
  the source: E1 and T3 are in SHELL-CHECKS.json. The failure is the proportion of the prepared
  components: the cabin's length and the stations of its windshield and rear window, which the host
  wrote.
- **Check 2, surface quality: fail in the views.** The surface waves at the five forced-level
  sections are a property of the bounded across-section rule as specified and implemented in this
  scope. They are not a property of the model's edits.
- **Check 3, boundaries and openings: fail in the views**, by the undeclared centre-line ridge of
  the closing ends. The arches and the declared joints pass.
- **Check 4, model control: pass in the views.** The account of the sessions and the store-read
  comparison are in SESSIONS.json and ACCOUNT.md.

Every failing finding traces to the host's shape construction: the across-section rule of section
4.6 and the prepared components' closing ends and proportions. None traces to the model's
construction through the public tools, to preservation or to delivery. In the decision record's
terms, the failed kind is **shape control**.
