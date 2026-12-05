# C283 readiness review: view notes (step A)

Written before the review proper (TASK-023, REQ-018), and committed alone before any other file of the review.

## Who and what

- Reviewer: a fresh-context Claude Code subagent, model Opus 5.5 (`claude-opus-5-5`, as the environment reports it).
  It wrote none of the work under review and did not consult the author.
- Inspected commit: `a14fc9b7540fa2a5ac7d77a0b68c82035973b462` (branch `work/c283-geometry-repair`).
- Worktree: `OntoKin-worktrees/c283-readiness-review`, branch `work/c283-readiness-review`, with its own `.venv`
  created by `tools/bootstrap_local.py` (doctor: `core` and `python-verification` ready).

## What had been read when this note was written

- The project instructions (AGENTS.md, CLAUDE.md, the auto-loaded memory index), `docs/development/LOCAL-SETUP.md`
  (setup sections only), and the doctor's report (which names C283 as the task in progress).
- The subject lines of the last five commits on `main` that the session context showed (up to `439b464e`, C283's
  opening records). No commit message after `97b0b252` on the candidate branch was read.
- A directory listing of the scope directory S, its `checks/` and `evidence/` (file names only).
- `S/CRITERIA.md` and `S/CLOSING-REPAIR.md`, in full.
- The images listed below, each at full size.

Not yet read: `S/READINESS.md`, `S/OWNER-DECISIONS.md`, `S/EFFORT.md`, any evidence JSON, any check script, the plan
and the requirements document.

## Images read

- Whole car, run `run-d705f636` (outside Git): `low-views.png` (revision label `53c0309e5046`), `high-views.png`
  (`e4a07e714139`), `low-highlight.png`, `high-highlight.png`.
- Closing ends (outside Git, `readiness-2/closing/<cfg>/views/`), for `start`, `ex3`, `ex5`, `low` and `high`: the
  candidate, `c282` and `open` images in `detail-front`, `detail-rear` and `detail-three-quarter` (45 images).
- One crop of my own, made with Pillow from the three-quarter details of `start`, `ex5` and `high` (candidate, `c282`,
  `open`), enlarged two times with nearest-neighbour sampling, to look at the lower rounding more closely (outside Git,
  `readiness-review/crops/tq-crops.png`).

## What the whole-car views show

**`low` and `high`, fixed views (front, side, rear, three-quarter).** Each shows a whole compact car, unclipped, in a
flat mid-blue paint on a grey studio. The side view reads as a three-box saloon: low hood, raised cabin with a sloped
windshield and rear window, short deck; the `high` car is visibly taller in the cabin and has a longer wheelbase and
slightly more ground clearance than `low`. Each wheel sits in a real arch opening with the tire visible inside it; the
wheels are chrome discs with a dished centre and black tires. The front view shows two small white head lamps in the
bumper face, the rear view two red tail lamps; each lamp sits on its face, none floats. The glazing is dark, opaque,
slightly glossy. In the side view the side glass is one dark rectangle between body-coloured pillars; in the
three-quarter view the windshield and the side glass are dark, and the rear window shows as a dark band behind the
roof (with a small dark triangle at the deck in `high`). The front and rear views show a body wider than tall, on four
wheels. No vertical line or slot shows at the centre of the nose or the tail in any whole-car view at this scale.

What I noticed beyond that: in the front and rear views the lower edge of the body face has a soft, slightly wavy
shading band across its width near the bottom (the lower rounding), most visible as a shallow dip at the centre of the
front view's lower edge in both `low` and `high`. It reads as the rounding catching the studio light, not as a line or
a gap, and it is the same in both configurations. In the three-quarter view a light highlight runs along the hood's
side crease and the shoulder; these follow the declared shape. Nothing in these views looks like an unintended crack,
overlap or shading step at the front end, cowl, rear joint or rear end, but at about 5 mm a pixel a sub-millimetre
seam would not show here.

**Highlight-line views (side, three-quarter, rear three-quarter, top).** Dense black-and-white bands. On the hood, the
roof, the deck and the flanks the bands run in long, roughly parallel families and bend smoothly through the
transitions (windshield base, roof edges, shoulder). The wheels show a moiré of tight rings, which is the rim's own
curvature and the image's sampling, not the body. The top view is rendered on a white ground. I see no doubled band or
sudden kink in a smooth region that I could point at with confidence; the band density near the rear joint and along
the C-pillar is high and hard to read at this size. At the nose and tail centre the highlight views show nothing that
looks like a vertical break, but their scale cannot resolve a slit of a fraction of a millimetre. I give these views
little weight for the closing ends.

## What the closing-end detail images show

The detail images are about a quarter of a millimetre per pixel. For each configuration the three detail cameras show,
respectively, the nose face looking along the car (`detail-front`), the tail face (`detail-rear`), and the nose from the
three-quarter direction with its lower rounding in the lower part of the frame (`detail-three-quarter`).

**Candidate (the repaired exterior), all five configurations.** In every one of the 15 candidate images the centre of
the image, where the closing section and the lower rounding lie, is uniform paint with only the smooth horizontal
shading of the face (a lighter upper band, a darker lower band, a darker strip just above the floor). No vertical line,
bright or dark, and no slot shows at the centre line in any of them, from the crown region down through the lower
rounding to the floor edge. In the three-quarter details the lower rounding meets the dark ground at a clean diagonal
edge; nothing breaks the paint near the centre column. The paint is the starting blue at `start`, `low` and `high`, and
the exercise-3 red at `ex3` and `ex5`, as the configurations declare.

**C282's construction (`c282` control).** In both end details a thin **bright** vertical line runs at the exact image
centre from about a third of the way down (where the face turns into the lower rounding) to the floor edge. At the rear
the line has a short **dark** segment at its top, about 85 pixels long (roughly 2 cm), above the bright part. In the
three-quarter detail the control shows only a short **dark** curved hairline at the lower rounding, near the bottom
centre of the frame: about 30 to 40 pixels long at `start`, `ex3` and `low`, and visibly shorter and fainter at `ex5`
and `high` (about 10 to 15 pixels; in the enlarged crop it is a small hook just above the silhouette edge). Nothing
shows above the rounding, which fits C282's strip closing the closing section and leaving the slit only along the lower
rounding.

**The open exterior (`open` control).** A thin line runs the full height of every end detail at the image centre: bright
in `detail-front` and `detail-rear`, from the top of the frame to the floor edge; dark in `detail-three-quarter`, from
the top of the frame down to the lower rounding, where it curves along the rounding into the silhouette. It is clearly
visible in all fifteen images.

## My reading

- At all five configurations I looked at, and at both closing ends, the candidate shows no line or slot under the
  detail framings, the lower rounding included, while both defective controls show their line in every one of the three
  detail views. By eye the visual check discriminates as the criteria intend.
- The weakest control signal is C282's construction in the three-quarter detail at the configurations with the higher
  ground clearance (`ex5` at 150 mm, `high` at 160 mm): its visible slit there is a hook of a few millimetres right at
  the silhouette edge. That is exactly where the two-sided measure and the silhouette interact, so in step B I will check
  the recorded statistics and thresholds of that view at `ex5` and `high` closely, including whether the control is
  detected under the measure now in force and whether the candidate's statistic there sits near its threshold.
- The whole-car and highlight views support recognition, completeness, lamps, glazing and arches, but cannot resolve
  the closing ends; the criteria give them no weight in CV, and I agree with that from what I see.
