# Reviewer's view notes (step 1, written before reading VISUAL-ASSESSMENT.md, VIEW-MEASURES.json, REPORT.md, FIRST-SHELL-DECISION.md)

Written 2026-12-01 by the independent reviewer of candidate 180748f4. Only RUBRIC.md and
judged-1/RESULTS.json (for file names and framing bindings) had been read at this point.
Crops and difference images used are in `crops/` next to this file.

## judged-1/views/judged.png (revision c48a2aaa138a, four views)

- Completeness and framing: the whole shell is in each of the four views, nothing clipped. Front and
  rear views show two tires under the body; side view shows both wheels; three-quarter shows the
  two near-side wheels. Four wheel references present at their places.
- Proportion and recognition: the side view has a low front body (hood), a raised cabin and a rear
  body. It reads as a car (a three-box clay form), not a box or a boat. But: the rear deck is as
  long as the hood (both components are 1.346 m long by the sidecar's extents: rear body 0..1.346,
  front body 3.054..4.4), and the deck is almost as high as the hood, so the silhouette reads closer
  to a long-deck sedan / pickup than to a compact car with a "short deck". The cabin occupies the
  middle 1.71 m. Front and rear views: body clearly wider than tall, standing on two visible tires
  each. My judgment: recognisably a car; "compact car proportions with a short deck" is only weakly
  met (deck not short).
- Shared boundaries: (a) a vertical shading line runs down the centre of the front face and of the
  rear face in the front, rear and three-quarter views; together with the V-shaped lower edge and
  the V-dip of the top edge of the front/rear faces it reads as a centre-line crease (the nose and
  tail are pointed in plan). If the record does not declare it as a crease, it is a shading step
  along the centre line that the rubric names as a defect. (b) At the cowl (front body / cabin
  joint) the side silhouette shows a small notch/step at the base of the windshield, and the
  three-quarter view shows a transverse ridge-and-dip there. (c) No gap or overlap is visible.
- Openings: both arches visible in the side view are real openings: the tire and hub are seen
  through them and background shows between the tire and the arch edge. Arch shape is a rounded top
  with straight vertical legs down to the floor edge (a "tombstone" cut), not a painted region. No
  other opening visible; closing-end slots not visible.
- Highlight continuity: see the highlight image below.
- Sharp edges: the centre-line crease on the front/rear faces; the profile "lip" at the extreme top
  of the nose and of the tail (small upturned kink at the end of the hood/deck line in the side
  view); the step at the cowl. Whether these are declared needs the record.
- Waviness: the hood top line in the side view is visibly wavy near the nose (two small bumps), and
  in the three-quarter view the hood shows transverse undulations (bands) and a ridge at the cowl.
  The cabin roof in the three-quarter view also shows faint longitudinal bands.
- Materials: body is an opaque neutral warm-grey clay, no transparency, clearcoat or texture
  visible; wheels show chrome hub and black rubber. Consistent with REQ-031 (factors not readable
  from pixels; Three.js check reports clay 0.62/0.60/0.57, metalness 0, roughness 0.55).

## Highlight-line image of the judged revision (3cbb6913…png; side, three-quarter, rear three-quarter, top)

- Roof, deck and the flat middle of the hood: stripes run evenly and parallel; top view is clean on
  roof, deck and hood middle.
- Side highlight: the nose and tail tips of the hood/deck line end in sharp up-turned points (the
  profile lip seen in the clay view). Stripes crowd and break at the windshield base (cowl), and
  bend around the arches (expected at openings).
- Three-quarter highlight: on the hood near the cowl a curved isolated line crosses the dark band
  diagonally (crop `hl_tq_cowl.png`), i.e. a stripe that does not follow the hood's other stripes;
  the front-left corner/top of the front face shows lens-shaped stripe bulges (local waves at the
  corner roll). At the cowl the stripes are doubled/crowded where hood meets windshield.
- Rear three-quarter highlight: a diagonal break line across the hood surface near the cowl
  (same feature from the other side).
- Verdict from the images alone: smooth regions are mostly continuous; there are local undeclared-
  looking features (hood line near the cowl, nose/tail tip lips, wavy hood front) whose status
  depends on what the record declares. Not a clean pass by eye.

## Pairs (fixed views; framing: before "kept", after "fresh", same camera hash within each pair)

- correction (c522ddd7 -> 60df9644): visible change = arch legs moved slightly (thin slivers at both
  legs of both arches) and the cabin outline (windshield and backlight slopes) shifted by ~1-3 px;
  a short sliver at the hood line near the nose. Front and rear views unchanged (0 changed pixels).
  Whether the cabin/hood changes are the declared ones depends on EDITS.md.
- wheelbase (60df9644 -> 3f558941): front axle and front wheel moved forward, the nose moved
  forward by the same amount (front overhang kept), hood outline moved; the cabin windshield and
  rear slopes also changed. Rear wheel, rear end unchanged. Front/rear views unchanged.
- height (3f558941 -> c48a2aaa): only the cabin changes: roof raised (~10 px), windshield and rear
  slopes follow; hood, deck, wheels unchanged; front/rear views show only the roof band changed.
- Highlight pairs share their camera within each pair; the correction highlight pair shows no
  visible unrelated change.

## Unreal renders (unreal/import-1/run/renders, four lit views, black background)

- Shell imported, whole body visible in each view, orientation plausible (upright, car-shaped side
  view with arches and tires). Same centre-line crease on front and rear faces (two halves shaded
  differently), same nose/tail lip. Tires show as black rings; the chrome wheel reads dark/black
  against the black environment (cannot confirm chrome from pixels). Body clay is light grey and
  opaque. No missing parts, no visible holes except the arches.
