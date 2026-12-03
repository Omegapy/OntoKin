# C280 independent review: notes on the views, before the author's assessment

Written by the independent reviewer of C280 (TASK-044, REQ-034) on 2026-12-02 (America/Denver), on the
candidate `d0493d51`. These notes are committed alone, before the reviewer opens
`evidence/VISUAL-ASSESSMENT.md` or `READINESS.md`. The reviewer had read the TRD, the rubric, the tolerance
table, the plan's task, the scope's source, scripts and numerical evidence (among them `SHELL-CHECKS.json`,
which already records that B2 fails at the judged shell), and C279's assessment of its own shell, but not
this scope's visual assessment or readiness record.

## What was looked at, and its identity

- The ten images of `OntoKin-local/c280/judged/views-2/` (fixed views and highlight-line views of `c279`,
  `constructed`, `corrected`, `wheelbase`, `height`): each file's SHA-256 equals its entry in
  `evidence/VIEWS.json`, and each `.glb` beside them has the SHA-256 that VIEWS.json binds.
- The web screenshot `web/web-1/shell-web.png` (`548ec748…`) and the four Unreal renders
  `unreal/import-1/run/renders/*.png` (`67337bb1…`, `c9c2c625…`, `26fbacce…`, `2218d7b6…`): equal to
  `DESTINATIONS.json` and `OUTPUTS.json`.
- Crops and enlargements made with Pillow, kept under `OntoKin-local/c280/review/`.
- **Controlled renders of the reviewer** (`OntoKin-local/c280/review/controlled/`, script
  `controlled_render.py`, using the scope's `checks/readiness_views.render` unchanged with the pinned
  Blender 5.2.5 and the judged framing of VIEWS.json):
  1. the judged bundle again: GLB, fixed-view sheet and highlight sheet are **byte-identical** to the
     judged images (`4a2d0fba…`, `7154bd9a…`), so the judged views are reproducible from accepted source;
  2. the judged bundle with every loft's quality 23 × 23 instead of 29 × 29 (same source surface);
  3. the judged bundle with the cabin part and its bindings removed (front and rear bodies unchanged).
- **An analytic reproduction of the highlight diagnostic** (`OntoKin-local/c280/review/hood_line.py`,
  `hood_raster.py`, `hl_screen.py`): the band world of `HIGHLIGHT_SETTINGS` (bright where
  sin(2π·9·r_up) > 0.55) evaluated with the delivered GLB's own vertex normals, without inter-reflection,
  projected with the recorded highlight camera. Its silhouette matches the Blender tile to one pixel
  (body bounding box 218–805 × 212/213–584/585 px in both), and its bands on the windshield and roof
  match Blender's.

## Region by region (judged revision `81923f59…`, fixed views and highlight views)

- **Nose.** Rounded in plan, the closing end meeting the centre plane. Front view: no centre ridge and no
  shading step of the kind C279 showed; the centre column of the front face is darker than its
  neighbours by about 1.3 grey levels of 255 (C279: about 5, with a 3.7-level step between the halves).
  At normal size no line shows; at three times the size a faint vertical seam can just be made out. The
  upper edge of the front face dips gently toward the centre and the lower edge rises gently toward the
  centre: both follow the closing end's declared knot heights (top 740 mm and floor 220 mm at
  `nose-closure` against 780 mm and 140 mm at `nose`), and both are smooth curves, not C279's V. In the
  side highlight view the bands end in short irregular tips at the very front edge (the closing span).
- **Hood.** Level from `front-arch-0` to `front-arch-4` (dark, even in the highlight views), falling to the
  bumper and the nose ahead of it with evenly spaced transverse bands. Near the cowl: see "The line on the
  hood near the cowl" below.
- **Cowl.** The declared component boundary between cabin and front body: a crease across the top where
  the windshield's slope meets the hood's rise. The highlight lines break there. Declared (component
  boundary).
- **Windshield.** Evenly running bands, no bunching at `windshield-low` (C279's step there is gone). A
  speckled band edge crosses it in the top view: sampling noise of a band edge on a nearly plane region,
  not a line of the geometry. Where the bands reach the A-pillar's shoulder they turn with small kinks at
  the `top-edge` knot's iso-curve: the profile is C1 there, flat inboard and curved outboard, so the band
  direction changes abruptly with the curvature. Explained by the declared construction; not a crease.
- **Roof.** Level and long, from the rear body's `rear-arch-4` to `roof-front`; dark and even. The rear
  joint crosses the roof as a fine line in the highlight views: the declared component boundary.
- **Rear window.** Falls at about 40° over the rear wheel to a short deck; bands even, no step (C279's
  flattened rear-window section is gone with the cabin's second form).
- **Deck.** Short, level at 950 mm over `rear-arch-0` and `rear-arch-1` (the reviewer's supplementary
  E2 probe on the sidecar: 0.0 mm departure), even bands.
- **Tail.** Like the nose: no centre ridge; centre column about 0.8 grey levels darker in the rear view;
  upper edge dips and lower edge rises toward the centre (declared closing-end heights 840 mm and 240 mm).
  Bands at the tail's upper corners bend downward over a short distance in the rear three-quarter highlight
  view; at the image's resolution this reads as the closing span's turn into the centre plane, not a step.
- **Sides.** Even longitudinal bands from nose to tail along the belt and the rocker. Around each arch the
  bands swoop up over the arch (the profile's `side` and `arch` knots change across the arch stations,
  which is declared); no doubled line. On the greenhouse side, over the rear axle station, the side
  highlight view shows a small closed contour (an "eye") at the lower rear corner of the greenhouse, where
  the rear window's sections (`rear-arch-1` to `rear-arch-2`) raise the top from 950 to about 1,187 mm and
  change the top-edge inset. It is not a kink or a break; it is a local extremum of the reflected value,
  which a twisting blend can produce. Not established as a defect; noted for the author.
- **Arches.** Real openings over the wheels, the tires visible inside them, the arch boundaries following
  the axles in every revision. In the judged revision (crown clearance 30 mm) the arch's vertical legs
  stand very close to the tire at hub height: at four times the size the light ring between tire and arch
  narrows to two or three pixels at the sides, against a wider ring at the crown. The sidecar confirms it:
  the legs stand at 0.951 × (315.95 + 30) mm from the axle, 13.07 mm beyond the tire, below the declared
  minimum of 20 mm (B2). The constructed revision (45 mm) shows a visibly wider ring at the sides.
- **Centre line.** No ridge along the top, the nose or the tail. The top-centre is the mirror boundary
  and shows no line in any view.
- **Materials.** Body clay, opaque, neutral; wheels rubber and chrome; no transparency, clearcoat or
  texture. (The delivered body normals point into the body and the materials are double-sided, as in
  C279's GLB; noted for the Unreal observation below, not a view defect.)
- **Completeness and framing.** The whole shell and the four wheels are in every view; nothing clipped.

## Creases and breaks of the highlight lines

| Where | Declared? |
| --- | --- |
| The cowl, across the top | Declared: component boundary (cabin / front body) |
| The rear joint, across the roof | Declared: component boundary (rear body / cabin) |
| The arch openings' edges | Declared: openings |
| The closing ends' slot (0.25 mm) | Declared: open boundary with its gap; does not show at normal size |
| Band kinks at the `top-edge` iso-curve on the windshield, roof edge and hood edge | Not a crease: C1 knot of the profile (flat to curved); explained by the declared profile |
| The double line just behind `front-arch-0` on the hood | Not a crease: see below; explained by the declared transition into the level hood |
| The thin curved line on the hood near the cowl | Not a surface feature: a reflection of the cabin in the hood (below) |
| The small closed contour on the rear greenhouse side over the rear axle | Not a break; cause not established |

No undeclared crease and no undeclared break of the lines was found.

## The line on the hood near the cowl (REQ-032)

The thin curved line that C279 noted in both three-quarter views is present in the corrected shell too,
at the same place, in all four revisions of the judged line. Its cause, established by the reviewer:

1. **It is a reflection of the cabin in the polished hood.** In the controlled render with the cabin
   removed and everything else unchanged, the curved line is gone; the straight band behind
   `front-arch-0` remains. With the tessellation changed from 29 × 29 to 23 × 23 the curved line stays,
   so it is not a mesh artefact. The analytic reproduction, which has no inter-reflection, shows no curved
   line, and in an overlay with the Blender tile the curved line is the only band present in Blender alone.
   Geometrically: the reflected view ray from the level hood behind about `z ≈ 3.3 m` rises backwards at
   about 26° and meets the windshield, so that part of the hood mirrors the windshield and its bands; the
   edge of that mirrored region runs diagonally across the hood. It is a property of the diagnostic (a
   polished metal surface reflecting the rest of the body), not of the hood's surface.
2. **The straight double line just behind `front-arch-0`** is the hood's own: on the centre line the span
   from the cowl (900 mm) to `front-arch-0` (860 mm, the start of the hood's level run) is the cubic with the
   cowl's one-sided tangent at one end and a zero tangent at the other. Its tilt rises from 16.3° at the cowl
   to 20.1° a third of the way along and falls to 0° at `front-arch-0`, half of that fall within the last
   40 mm (from 15.7° at `z = 3.182 m`). The band world's thresholds are crossed in that short distance, which
   gives two thin bright lines at `z ≈ 3.18–3.19 m` and `3.209 m`. The same profile is found, to 0.1°, in
   C279's judged shell and in the constructed revision. The slope is continuous (no kink); the curvature
   jumps to zero at the start of the level run, which C1 continuity permits. Explained by the declared shape.

Neither is a defect of the surface under check 2. The concentrated bend into the level hood is a visible
consequence of the construction, which a reader of the highlight views should know.

## Before-and-after pairs (one framing each; VIEWS.json `framing: kept`, and the reviewer's re-render)

- **C279 → judged.** The coupé-utility becomes a three-box saloon: long level roof carried over the rear
  wheel, a rear window at about 40°, a short deck. The steps at the windshield's base, the nose and the tail
  are gone from the side outline; the centre ridge and the shaded halves of the front and rear faces are
  gone; the bunched bands of the windshield and the rear window are even. The hood line near the cowl
  stays (cause above).
- **Correction (constructed → corrected, crown 45 → 30 mm).** The light ring between tire and arch becomes
  thinner, most at the arch's legs; the cowl and the rear joint move 15 mm toward the axles, too small to
  see. Nothing else changes visibly. The change is the one the model stated it wanted ("hug the tires").
- **Wheelbase (corrected → wheelbase).** The front axle, the front arch, the front body and the nose move
  forward by about 100 mm at this scale; the cabin and roof lengthen; rear body and rear wheels stay.
- **Height (wheelbase → height).** The roof rises by about 50 mm at this scale; the windshield and the
  rear window steepen slightly with it, the deck, the hood, the wheels and the length stay.

## Destinations

- **Web viewer.** The shell loads and shows as a car with its wheels; the body is lighter (near white)
  under the viewer's lighting; an orange selection box frames the cabin (the viewer's object selection).
  No visible defect of geometry at its size.
- **Unreal renders.** Dimensions and silhouette read correctly in the four views. In the rear view a group
  of short diagonal bright streaks shows on the rear face, right of the centre, and faint vertical banding
  shows on the front and rear faces. The Blender views of the same GLB show neither. Their cause is not
  established from the images; shadow or normal handling of the double-sided, inward-facing body faces is
  one possibility the reviewer could not test without the editor. The wheels show dark, without the chrome
  highlights seen in Blender.

## Preliminary verdicts on the view criteria (the reviewer's own)

| Criterion | Verdict | Basis |
| --- | --- | --- |
| Completeness and framing | pass | all views |
| Proportion and recognition | pass | side view reads as an original compact three-box saloon; front and rear views wider than tall, on four wheels |
| Shared boundaries | pass | cowl and rear joint are declared joints with no gap, overlap or step; no centre-line ridge or shading step |
| Openings | pass in the views, with a reservation | real arches with tires inside; slots do not show at normal size. The arch legs stand visibly close to the tires at 30 mm crown clearance, and numerically the minimum clearance fails (B2, a check-3 number, not a view verdict) |
| Highlight continuity | pass | no undeclared kink, doubled line or wave in a smooth region; the hood line near the cowl is an inter-reflection and the line behind `front-arch-0` is the declared transition; the small contour on the rear greenhouse side is noted, not established as a defect |
| Sharp edges | pass | every crease is a declared component boundary or opening |
| Materials | pass | clay body, rubber and chrome wheels, nothing else |
| Before-and-after pairs | pass | each pair one framing; each declared change visible, nothing else visibly changed |

These are view verdicts only. The numerical rows are judged by their checkers in the review record.
