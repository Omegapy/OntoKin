# C283 result review: notes on the views

Written by the independent result reviewer of C283 (TASK-041; a fresh-context Claude Code subagent, `claude-opus-5-5`)
on 2026-12-05, from the images alone, before reading VISUAL-ASSESSMENT.md, evidence/RESULT-VIEWS.json, REPORT.md,
REQUIREMENTS-AUDIT.md, RESULTS.md or any commit message after `a3121d14`. The only records read before these notes are
CRITERIA.md (sections 1 to 9, for the rubric and the closing ends) and evidence/VIEWS.json (to map files to
revisions). Inspected candidate: `f4281af7e0aac2714bd70cd8952ea37a9f54986b`.

The images were read at full size; where a detail mattered, a crop was made with macOS `sips` into
`OntoKin-local/c283/review/crops/` (copies; the kept images are unchanged). Section 5 gives each file's SHA-256, so the
reading can be tied to the bytes.

## 1. The judged views (`OntoKin-local/c283/views-judged/`)

Six revisions, each a fixed-view sheet (front, side, rear, three-quarter) and a highlight-line sheet (side,
three-quarter, rear three-quarter, top). Every sheet is under one camera (VIEWS.json: fitted once on `clearance`'s
envelope), and I confirmed this by eye: the rear wheel, the tail and the roof's rear corner sit at the same pixels in
every side view, so each exercise's before-and-after pair (complete/wheelbase, wheelbase/replaced, replaced/paint,
paint/height, height/clearance) is comparable pixel for pixel.

| Revision (label in image) | Files |
| --- | --- |
| complete (74af3150ea7b) | `complete-views.png`, `complete-highlight.png` |
| wheelbase (40520d956a25) | `wheelbase-views.png`, `wheelbase-highlight.png` |
| replaced (1c0a16f71bd0) | `replaced-views.png`, `replaced-highlight.png` |
| paint, the judged revision (6597917a413f) | `paint-views.png`, `paint-highlight.png` |
| height (29db844c124b) | `height-views.png`, `height-highlight.png` |
| clearance (51957683cbb9) | `clearance-views.png`, `clearance-highlight.png` |

**What every fixed sheet shows.** A whole compact car in each view, nothing clipped. Side view: a low hood, a raised
cabin with a rectangular side window, a short deck; the hood rises smoothly into the windscreen at the cowl. Front and
rear: a body clearly wider than tall, standing on its two visible tires; two round head lamps (white) set in the front
bumper's face; two round tail lamps (red) set in the rear bumper's face; the windscreen and the rear window dark and
glossy. Three-quarter: hood, windscreen, roof, side window, rear window, deck, the two right wheels and the two head
lamps; the head lamps sit on the bumper face, neither floating nor sunk. All five panels, the glazing (windscreen,
side glass, rear window), the four lamps and four wheels show at their places (two wheels per side view; the other two
in the front/rear views). A person would call it a car.

**Wheel arches.** Each arch is a real opening: in the side views the background shows through the gap between the
tire's crown and the arch's edge (the body is an open surface with no wheelhouse), and the tire and rim sit inside it.
In the three-quarter view the arch's rear edge shows the dark interior behind the wheel. No arch is a painted region.

**Shared boundaries.** No gap, overlap or shading step shows at the front end, the cowl, the rear joint, the rear end
or along the top's centre line in any sheet. The front end (bumper to hood) reads as a soft, continuous horizontal
crease across the front (front view, about one fifth down the bumper face; three-quarter view, along the bumper's top
edge): a component boundary at a declared change of the outline, with no line or step in it. The cowl reads as a
smooth rise.

**Closing ends in the whole-car views.** At the front and rear bumpers' lower rounding the front and rear views show a
soft, wide darker band that sags toward the centre (a "frown" in the lower rounding's shading). It is smooth, symmetric
and continuous across the centre, with no vertical line or slot at the centre; I read it as the shading of the lower
rounding's shape, not a defect of the closing. At this framing (about 5 mm a pixel) no line shows at the centre line
of either end in any sheet.

**Openings.** Each window opening is covered by its glazing with no visible gap at its edge. No other opening shows in
the fixed views.

**Glazing and lamps.** Glazing: dark slate, glossy, opaque, set on the body. Head lamps: light grey-white, round, flush
with the bumper face; tail lamps: red, round, in the rear bumper face. In the side view each end shows its lamp's edge
as a small mark on the bumper's face.

**Materials.** Paint: opaque blue (complete, wheelbase, replaced), opaque red (paint, height, clearance), matte-glossy
with soft highlights; wheels chrome-looking (light grey, reflective); tires black rubber. No transparency, emission or
texture shows.

**Highlight-line sheets** (read on the paint revision at full size and in crops, and in the five others at sheet
scale). Lines run evenly along the body sides, the hood and the deck; they bend smoothly over the cowl's rise and the
roof's edges, loop around the side window (an opening), and break at the component boundaries (front end, rear end)
and at the arches' flares. I saw no doubled line, kink or sudden wave inside a smooth region. The wheels show dense
moiré (rims and tires, outside the body's judged regions). The top sheet's background is white (a lighting choice of
that view, the same in every revision). The roof and hood show a faint grain (render noise at 24 samples), not lines.

**The exercises' pairs** (same camera; I compared each pair region by region):

1. complete → wheelbase: the front axle, the nose, the hood's front and the cabin's front move forward by about 20
   pixels in the side view (about 100 mm at about 4.9 mm a pixel); the rear wheel, the rear quarter, the deck, the tail
   and the tail lamps stay at the same pixels. The front/rear views are unchanged. Visible change as declared; nothing
   else visibly changes.
2. wheelbase → replaced: each rim's face changes (the replaced rim shows a dished centre with an inner ring; crops
   `wheel-wheelbase.png` / `wheel-replaced.png`); the tires' outline, the wheel positions and the whole body are
   unchanged. As declared.
3. replaced → paint: the body, its ends and its bumpers change from blue to red; glazing, lamps, wheels and every
   outline are unchanged. As declared.
4. paint → height: the roof and the glazing's top rise by about 9 to 10 pixels (about 45 to 50 mm); the front view's
   windscreen top rises; the hood, the bumpers, the lamps and the wheels stay. As declared (+50 mm).
5. height → clearance: the body's lower edge, the bumpers and the arches rise by about 2 pixels (about 10 mm); the
   wheels stay. As declared (+10 mm), at the limit of what this framing can show.

The images are separate renders under one stored camera (VIEWS.json's `same_views_camera_as_fitted`), not each a
single `preview` call with `compare_with`; the rubric's wording of check 4 names `compare_with`. I note it for the
record review; it does not change what the images show.

## 2. The closing ends (`OntoKin-local/c283/closing-judged/`, configuration `paint`)

**The detail framings** (0.24 m across; judged views of CV):

| View | Candidate | C282's construction | Open exterior |
| --- | --- | --- | --- |
| detail-front | uniform paint across the centre from the top of the frame to the floor, through the lower rounding; no line (crop of the centre 160 columns at full size shows none) | a thin bright (background-grey) vertical line at the centre from the lower rounding's top (about row 255) down to the floor | a thin bright vertical line at the centre over the whole height |
| detail-rear | uniform paint, no line, lower rounding included | a thin dark line in the upper part of the lower rounding (rows about 170 to 255) continuing as a bright line down to the floor | a thin bright vertical line over the whole height |
| detail-three-quarter | uniform paint on the nose's face down to the rounding over the floor; no line or slot | a short dark curved mark at the centre in the lower rounding (about x 512, rows 690 to 720) | a thin dark vertical line over the whole height, curving into the lower rounding |

In each detail view both controls show a line at the centre, and the candidate shows none. By eye, CV's condition
holds in all three judged views at this configuration.

**The whole-car framings** (kept and fresh, front, rear, three-quarter; they decide nothing under the owner's decision
on M1). Candidate kept-front: no centre line. Open kept-front: a faint vertical line at the centre of the bumper face
is just visible. At this scale C282's construction is hard to tell from the candidate, which agrees with the record's
reason for not judging these framings.

## 3. The destinations

**Web viewer** (`destinations/web-viewer.png`): the red car on a dark grid, in a three-quarter view
from the front; panels, glazing, two head lamps (white), wheels with dark tires; one part (the cabin, by its box)
selected with an orange bounding box after a click ("click an object"). Orientation upright, nose to the front. The
glazing reads lighter (slate blue-grey) than in Blender under the viewer's lighting. No line at the nose's centre at
this scale.

**Unreal Engine** (`unreal/import-1/run/renders/`, four lit renders on black): the car upright and recognisable in
front, rear, side and three-quarter views; paint red-orange, glazing dark navy, head lamps light grey, tail lamps red.
Differences from Blender: the rims read nearly black (the chrome has no environment to reflect), and the side view is
taken from the car's other side. Two shading features on the bumpers: faint vertical banding across both bumper faces
(the faceting of the tessellation under Unreal's lighting), and, in the rear view, two short curved bright streaks
beside the right tail lamp (`exterior-rear-lit.png`; crop `ue-rear.png`) that have no counterpart at
the left lamp or in Blender. No line at either closing end's centre shows in the front or rear render. A small dark
dot shows on the body side just ahead of the front wheel arch in the three-quarter render.

## 4. Verdicts by rubric check (visual part only)

Visual checks are judged here; numerical checks are judged by their checkers in REVIEW.md, and no image passes a
numerical row.

| # | Check | Verdict from the images | Reason |
| --- | --- | --- | --- |
| 1 | Proportions and recognition | pass | Every fixed sheet reads as a compact car with a low hood, raised cabin and short deck, wheels in the arches, body wider than tall standing on its wheels. E1 and T3 left to the checkers. |
| 2 | Surface quality | pass | No unexplained kink, doubled line or sudden wave in a smooth region of the highlight sheets; breaks only at boundaries, openings, the cowl and the arches. E2, O1, O2, T8, T9 left to the checkers. |
| 3 | Boundaries and openings | pass | No gap, overlap or step at the four shared boundaries or the top's centre line; real arches; glazing covers its openings; the closing ends show no line in the fixed views or in the three detail framings, the lower rounding included, while both controls show one in every detail framing. The lower rounding's soft "frown" shading is read as shape, not a line. |
| 4 | Model control (pairs) | pass, with a note | Each pair shows the declared change and nothing else visibly changes. Note: the pairs are separate renders under one stored camera rather than one `preview` with `compare_with`; whether that matches the record is a record question for REVIEW.md. |
| 5 | Geometry and delivery | not judged by images | A numerical check (DL, ID, T2, T3, T6, T8, T9, MT, validator); see REVIEW.md. |
| 6 | Destination evidence (visual part) | pass, with observations | Blender, the web viewer and Unreal each show the whole car upright with its parts and materials. Unreal losses to be reported: the rims read dark; bumper faces show faceting bands; two unexplained streaks beside the right tail lamp; a dark dot ahead of the front arch. Whether the record reports these is checked in REVIEW.md. |

## 5. The bytes read

SHA-256 of each image read (paths under `OntoKin-local/c283/`):

```text
4470c1496364f36222113ce0d892b7319bb4fa01585d495d2b2c9f8df12ce28c  views-judged/clearance-highlight.png
95d032fae0eb91b8ec5089c537a7ea9f44bfde0fabf699dabcd3ddd02f80f8cb  views-judged/clearance-views.png
658abb200b83221181ffd993b2fdd4314ebd31c33bd28dfe3a17ba0fd619d306  views-judged/complete-highlight.png
41508ac02492bf06c3ef431e7cc834a6b045b490da85189b3d366e13a9a48c34  views-judged/complete-views.png
ec17989d46f4fadecc332c666ea1503923d2f154220c38e894d27136b911ef26  views-judged/height-highlight.png
4db74609bfab478b48fc24193567235c3e3d2031b4130957295fe05ab64e019e  views-judged/height-views.png
51cdbd40bb1347b80cad6380c6e80198090874f192c0d772297423a9a54866bb  views-judged/paint-highlight.png
27c0df483ad8b739b860ba4c9f723ea5d33dbf0fd41474d4bb75b4633a108a5f  views-judged/paint-views.png
b52611b45f78518d879fa16daaccc54557b5325f4ab7915b2ae2f0de030cba08  views-judged/replaced-highlight.png
9e63667e1eff165fc304365d45d636cb18400f107aa56dae80e72d0cd585f617  views-judged/replaced-views.png
29a02de69ac749d8dc0467af06a3a0ed2585dc9aac42745537d42090f87eba95  views-judged/wheelbase-highlight.png
6f33ca199417e95cc1d37d0be7bb22a6ddbfa8685165aaca4240da8d923d3efe  views-judged/wheelbase-views.png
7e0c393a05b969c60c95ae6922f0c6699a433a260008ec854641203e15b6dd75  closing-judged/paint-c282-detail-front.png
ff847b4c5bb2c4d48e8921f341dc0509483c6f39d6fc02298871c09a74c489f1  closing-judged/paint-c282-detail-rear.png
1b1325c26256c1f0e92960fc5126eedb922704ace59c66183e8cf9c326af491f  closing-judged/paint-c282-detail-three-quarter.png
87b3d7934aad54ad931e2ab0716718e0654cb02b5460ffac60cf0994ab077770  closing-judged/paint-candidate-detail-front.png
6051531d8f8c847d628927610a18efc8fc2f76f7d54bec19bcb181aac4798703  closing-judged/paint-candidate-detail-rear.png
4948ec88689ee5ae14f2f5ba34d1605c5b5396cfd904f80b6ceb3147e6839e51  closing-judged/paint-candidate-detail-three-quarter.png
9bb5bb747568c705e86dc79806dd7eb99f22010f240cb801aabf92fda9dfec89  closing-judged/paint-open-detail-front.png
a77c8a081584b198dcb0f17e9cefdbbb0149ab00b055896a179f1d141c9fa7bc  closing-judged/paint-open-detail-rear.png
37996dd2655cbb8ef92cb1219a95c8fd24db58450908b4731efee5b2845def33  closing-judged/paint-open-detail-three-quarter.png
b18194a3210869941b5597b97ab39fb51eb7d5dd761808b579d8d4a8aa5741ea  closing-judged/paint-candidate-kept-front.png
4b683dfc9d68befd1bed7212d703d1f706a30146a30dc88681d9c29ad229d35d  closing-judged/paint-open-kept-front.png
0d3852eebc3f1d6675e5057feb03a6e1e4d53332ec7b94aa7f4c0c2d867716ce  destinations/web-viewer.png
7e850dba56804c30fbf0b1c44e0285cc92dcf9a0fcfbf77f5e1d70f34a57bdfe  unreal/import-1/run/renders/exterior-front-lit.png
1455caf9eadd42e9da9c2acc1f779fde6c174358ecb2b4c25c6d4a9a40cd062e  unreal/import-1/run/renders/exterior-rear-lit.png
71c70521799daf86ce431dad8e40128f032240856ee147d539951b424c2ef9c6  unreal/import-1/run/renders/exterior-side-lit.png
09020834ebe167b13abd9c026b0845dc613ab9b856cd865836126f218d8a5f06  unreal/import-1/run/renders/exterior-three-quarter-lit.png
```
