# C281 independent review: notes on the views, before the author's assessment

The reviewer's notes of REQ-016 (TASK-019), written and committed before the reviewer opened
`evidence/VISUAL-ASSESSMENT.md`, `READINESS.md`, `REPORT.md` or `REQUIREMENTS-AUDIT.md`. The reviewer is a
fresh-context Claude Code subagent that wrote no file of the candidate. Inspected commit: `25e8031d`
(branch `work/c281-arch-correction`), checked out detached in its own worktree with its own `.venv`.

## What the reviewer read before writing these notes

- The requirements document (REQ-001 to REQ-020), [RUBRIC.md](../../RUBRIC.md),
  [ARCH-CONSTRUCTION.md](../../ARCH-CONSTRUCTION.md), [CONFIGURATIONS.md](../../CONFIGURATIONS.md),
  [EDITS.md](../../EDITS.md), [MODEL-SESSIONS.md](../../MODEL-SESSIONS.md), [ACCOUNT.md](../../ACCOUNT.md).
- The scripts `checks/judged_checks.py`, `checks/shell_declaration.py`, the first part of
  `checks/configurations.py`, `checks/judged_views.py`, `render()` of `checks/readiness_views.py`, C279's
  `checks/shell_declaration.py`, and the parts of `tools/parametric_shape_check.py` and
  `tools/verify_parametric_glb.py` that judge B2 and free edges.
- The evidence `SHELL-CHECKS.json`, `DEVIATION-BOUNDS.json` (largest bounds only), `VIEWS.json`,
  `DESTINATIONS.json` (this includes the author's one-sentence field `differences_from_blender_seen` on the web
  viewer, which the reviewer read), the hashes in `OUTPUTS.json`, and `judged-bundle.json`.
- C280's tolerance rows (`docs/workflow/tasks/C280/REQUIREMENTS.md`), and lines found by a text search in
  C280's `FIRST-SHELL-DECISION.md` and its review's `VIEW-NOTES.md`, `REVIEW.md` and `RESPONSE.md` (on B2, the
  crown value of C280's judged shell, and which creases C280 named).
- Not read yet: `evidence/VISUAL-ASSESSMENT.md`, `READINESS.md`, `REPORT.md`, `REQUIREMENTS-AUDIT.md`,
  `evidence/SLOT-VISIBILITY.json`, `PREPARED-PROJECT.md`.

## The images and their binding

Every image of `OntoKin-local/c281/judged/views-1/` has the SHA-256 that `evidence/VIEWS.json` records (ten
PNGs, five revisions, fixed and highlight-line views), and each GLB beside them has the recorded GLB SHA-256.
The judged GLB there, `56ad678a…7ba8`, is byte-identical to the reviewer's own rebuild from
`judged-bundle.json`. The web screenshot `web/web-1/shell-web.png` matches `DESTINATIONS.json`
(`dde359cf…0d50`). Unreal's four renders match the hashes in `OUTPUTS.json`; `DESTINATIONS.json` names them
without hashes. The four before-and-after pairs share one camera (`VIEWS.json`: every framing after the judged
one is "kept"; the reviewer's difference images show no shift of unchanged parts).

The reviewer read every image whole and in enlarged crops (Pillow), and made difference images of each
pair, in `OntoKin-local/c281/review/crops/`.

## The judged shell (`height`, `a992c4d9…`), region by region

- **Completeness and framing.** The whole shell is in each of the four fixed views and the four
  highlight-line views; nothing is clipped. The near wheels show in the side view, all four tires in front
  and rear, three in the three-quarter view.
- **Proportion and recognition.** Side view: low hood, raised cabin with a sloped windshield and rear window,
  a short level deck, wheels sitting in their arches. It reads as a plain three-box compact sedan in clay,
  not a box or a boat. Front and rear views: a body clearly wider than tall, standing on its four tires. The
  front and rear faces are slab-like ("cushion" shaped), as C280's are.
- **Nose.** Rounded front face with a soft top edge. In the front view the lower edge has a gentle
  upward wave at the centre. The same wave is in C280's judged shell; it is the closing end's shape (the
  `nose-closure` section's lower knots stand at 220 to 222 mm, against 140 mm on the floor), declared by the
  source. No centre-line line is visible on the judged shell's nose (see "The nose centre line" below).
- **Hood.** Flat top with soft shoulders along the `top-edge` iso-curves. In the highlight view the bands
  run evenly along the hood; the curved light line on the hood near the cowl is present identically in
  C280's judged shell (C280's review explained it as a reflection of the cabin). No new wave.
- **Cowl.** A crease across the body where the windshield meets the hood: the declared component boundary
  (cabin and front body), B1 0.0 mm.
- **Windshield, roof, rear window.** Even bands; the roof is level (E2 0.0). The bands break at the roof's
  front and rear edges and at the C-pillar edge; the roof's rear edge over the rear body is the rear joint,
  a declared component boundary; the other edges are the `top-edge` knot transitions that C280's review named
  as such (not creases: the verifier reports no declared sharp edge and smooth normals, at most
  1.2e-6 degrees, at every shared position).
- **Deck and tail.** Level deck with even bands; the tail mirrors the nose, with the same lower wave at the
  centre in the rear view (the `tail-closure` end, declared).
- **Sides.** Even, nearly vertical side with a soft rocker; the highlight band along the sill runs
  straight between the arches and sweeps up around each arch.
- **Centre line.** No ridge, groove or shading step along the centre line in the top highlight view, the
  front and rear views or the three-quarter views of the judged shell.
- **Materials.** Neutral opaque clay; chrome rims and dark tires. The Three.js loader reports for the body
  base colour 0.62/0.60/0.57, metallic 0, roughness 0.55, no transparency, double-sided; no texture or
  clearcoat seen in any image.

## The arches

- **A real opening over each wheel**, with the tire visible inside it in every view; dark interior behind
  the tire in the three-quarter views and in Unreal. No arch is a painted region.
- **The band of clearance.** In the side view the band is visibly wider than C280's everywhere and is no
  longer pinched at the legs. Measured on the source surface by the reviewer (4,096 samples per cubic piece,
  16 times the shape check's 256): legs 41.5997 mm, crown 60.000 mm, and the top curve's own smallest
  clearance between the stations 60.000 mm, at the crown itself; the shoulder pieces stay at 72.17 to 75.17
  mm. So the band is narrowest at the legs at hub height (41.6 mm), widest at the shoulders, 60 mm at the
  crown. The eye sees this as an arch somewhat squarer than a circle: vertical legs, a shoulder, a flatter
  top.
- **The new 37 degree knots.** No kink: the top curve's side-plane direction is identical on both sides of
  each joint (change 0.0000 degrees at all three interior joints of both arches), with equal handle lengths.
  What the eye reads near the second and fourth sections is a concentration of curvature (the first top
  piece turns 20 degrees over 113 mm, the second 30 degrees over 244 mm), not a break. The highlight lines
  around the arches bend there smoothly, with no doubled or broken line.
- **The legs.** Vertical, as constructed (each leg is one section's profile at a fixed station). The corner
  where a leg meets the top curve (about 40 to 50 degrees) is the opening's own corner at the arch knot of
  the first and last sections: declared by the opening.
- **Fore and aft asymmetry.** The top curve leaves the front leg at 50.0 degrees and the rear leg at 44.5
  degrees (front arch; mirrored on the rear arch), because the knotwise joint also uses the neighbouring
  cowl and bumper sections. Slight, visible only when the two ends are compared closely; explained by the
  declared joint.
- **In Unreal's side render** the arch outline reads more polygonal (darker interior, harder lighting) than
  in Blender. Same geometry; a lighting difference.

## Creases and breaks of the highlight lines, as declared or not

| Seen | Reading |
| --- | --- |
| Cowl, across the top | Declared: component boundary (cabin and front body) |
| Rear joint, across the roof's rear edge | Declared: component boundary (rear body and cabin) |
| Each arch's edge, and the corner at each leg's top | Declared: the openings `front-arch` and `rear-arch` |
| Bands turning at the `top-edge` iso-curves (hood, roof, windshield, C-pillar) | Not a crease: smooth, the profile's flat-to-curved knot; C280's review named them the same way |
| Lower edge wave in front and rear views | Declared: the closing ends' sections |
| Curvature concentration near the 37 degree sections of each arch | Not a crease: tangent continuous (measured) |
| Curved light line on the hood near the cowl | Present unchanged since C280; a reflection, not a surface feature |
| Faint one-pixel vertical line on the nose's centre at 2,600 mm (`constructed`, `corrected`) | Declared feature (the nose closure's slot), but it shows; see below |

No undeclared crease and no undeclared break of the lines was found on the judged shell.

## The nose centre line, in every revision's three-quarter view

The reviewer measured, in each fixed three-quarter view, the darkest one-pixel column on the nose's front
face against the mean of its neighbours two pixels away (rows 1300 to 1380):

| Revision | Wheelbase | Darkest column against neighbours |
| --- | --- | --- |
| `c280` (C280's judged shell) | 2,700 mm | -0.39 grey levels (nothing) |
| `constructed` | 2,600 mm | -4.42 grey levels at x = 1235 |
| `corrected` | 2,600 mm | -4.45 grey levels at x = 1235 |
| `wheelbase` | 2,700 mm | -0.39 grey levels (nothing) |
| `height` (judged) | 2,700 mm | -0.39 grey levels (nothing) |

So at 2,600 mm a thin vertical line on the nose's centre shows: faint at native contrast, plainly on
enlargement and contrast stretch. At 2,700 mm it does not show. Its place (the centre plane at the nose's
closing end) and its size (one pixel at about 5 mm per pixel, about 3 percent darker, which is what a
0.25 mm opening onto the dark interior would give as partial pixel coverage) agree with the declared
`closure_gap` slot of the nose closure. The rubric says that the slots "are below 1 mm and do not show";
at 2,600 mm this one shows. The judged shell is not affected. The reviewer tests this reading with controlled
renders (`closure_gap` changed in copies of the bundle) and reports the result in REVIEW.md.

## The before-and-after pairs (check 4)

- **C280's judged shell against this one** (2,700 mm, 1,500 mm; crown 30 mm against 60 mm). The arches are
  larger and the band around each tire is wider all round, most at the legs, where C280's ring was pinched
  (13.07 mm). The cowl and the rear joint move with the arch radius; nothing else changes. This pair mixes
  the construction change with the model's choice of 60 mm; C280's construction at 60 mm would give the same
  41.6 mm at the legs, so the pair shows the outcome, not the construction alone.
- **The model's correction** (`constructed` to `corrected`, crown 45 to 60 mm). The difference image is
  concentrated on the arch outlines; faint lines at the windshield base and rear window, where the cowl and
  the rear joint move 15 mm (their stations depend on the arch radius, which EDITS.md names). The change the
  model said it wanted, a larger gap above the tires, is visible. Nothing else changes visibly.
- **The wheelbase edit** (`corrected` to `wheelbase`). The front axle, front wheel, front arch, nose and the
  windshield's base move forward; the rear body and rear wheels do not change. Matches the declaration.
- **The height edit** (`wheelbase` to `height`). Only the roof and greenhouse (cabin and the rear body's rear
  window) change; front body, wheels and arches do not. Matches the declaration.

## Destinations

- **Web viewer.** The same three-box shell from the front three-quarter, wheels in their arches with a light
  interior visible behind the front tire (the double-sided inner face lit); the viewer's orange selection box
  around one part. No line at the nose in that framing.
- **Unreal (4 renders).** Recognisably the same shell; the front, side, rear and three-quarter extents look
  right. Two unexplained marks: on the rear render, a small group of light curved strokes on the right half
  of the end face; on the side render, a few light specks near the front arch's lower edge and on the
  rear door area. The geometry is identical to the GLB that Blender shows without them, so they look like
  renderer artifacts (reflection or lighting noise), not geometry. The rear render also shows the end face's
  upper edge dipping to a point at the centre, the closing end's profile seen from a low eye height.

## Preliminary verdicts on the view criteria

| Criterion | Preliminary | Basis |
| --- | --- | --- |
| Completeness and framing | pass | whole shell in every view; pairs share one camera |
| Proportion and recognition | pass | plain compact three-box sedan; wider than tall; wheels in arches |
| Shared boundaries | pass | cowl and rear joint declared; no gap, overlap or step; no centre-line step |
| Openings | pass for the judged shell, with a note | real arches with the tire inside; the nose slot shows faintly at 2,600 mm only (constructed, corrected), not on the judged shell |
| Highlight continuity | pass | even bands; every break at a declared boundary or opening; the 37 degree knots are tangent continuous |
| Sharp edges | pass | every crease seen is a component boundary or an opening |
| Materials | pass | clay factors as declared; no transparency, texture or clearcoat |
| Before-and-after pairs | pass | each declared change visible, nothing else changes visibly |

These are the reviewer's preliminary view verdicts. The six rubric verdicts, with the numerical checks, are
in REVIEW.md.
