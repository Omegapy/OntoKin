# C282 review: notes on the judged views (step B)

Written by the independent reviewer of C282 (TASK-042) before reading the author's visual assessment,
the report, the requirements audit, the result table or the readiness record. Reviewer: a fresh-context
Claude Code subagent (model Claude Opus 5.5, `claude-opus-5-5`). Inspected commit `ee2e32b3213e37f943aeceba9ff2879eb1fc9dc9`
in the worktree `OntoKin-worktrees/c282-review`, branch `work/c282-review`.

## What I had read when writing this

Exactly these files (no other record of this scope was opened):

- `AGENTS.md` and `CLAUDE.md` (served as session instructions), and the section "Work in a second
  worktree" and the command list of `docs/development/LOCAL-SETUP.md`;
- `docs/engineering/stage3-static-exterior-c282/CRITERIA.md` (whole);
- `docs/engineering/stage3-static-exterior-c282/evidence/VIEWS.json` (whole);
- `docs/engineering/stage3-static-exterior-c282/EXTERIOR-DESIGN.md`: lines 1-30 and 340-389, and the
  lines a search for crease, sharp, boundary, slot, closure, glazing, outset and lamp returned (the
  component table, the windows table, the materials table, the closing note);
- the twelve images in `OntoKin-local/c282/judged/views-8140bcbb/`: `{complete,wheelbase,replaced,paint,height,clearance}-views.png`
  and `...-highlight.png`.

I also saw directory listings of the scope (file names only) and the doctor's summary line naming the
task C282. I opened no `.glb` file and none of the sessions' records.

## How I looked

Each image was opened whole, then cropped and magnified (1x to 16x) with Pillow in this worktree's
`.venv`; the crops are local outputs in `OntoKin-local/c282/review/crops/`. The SHA-256 of each of the
twelve PNGs equals the value VIEWS.json binds to it. Each revision label printed in the images equals the
VIEWS.json revision of that file name. Pixel differences between consecutive revisions were computed
(threshold 12 grey levels) to locate what each exercise changes in the views.

## Each image

### paint-views.png (the judged revision, `3dc401e0`, session 3's paint revision)

Four panels: front, side, rear (orthographic) and three-quarter (perspective), under the kept framing.

- **Completeness and framing.** The whole car is in every panel with a wide margin; nothing is clipped.
  The five panels (front bumper, hood, cabin, rear quarter, rear bumper), the windshield, both side
  windows (one per side, behind the A-pillar), the rear window, two head lamps, two tail lamps and the
  wheels show at their places. In the side view the head lamp shows as a sliver at the nose.
- **Proportion and recognition.** Side: a low, long hood, a raised cabin with a sloped windshield and a
  sloped rear window, a short level deck: a three-box compact saloon. The wheels sit inside the arches,
  tire bottoms below the body. Front and rear: the body is wider than tall (about 362 by 293 pixels
  including the roof), standing on its wheels. A person would call it a car. The style is simple
  (flat flanks, slab sides), which the rubric does not exclude.
- **Shared boundaries.** No gap, overlap or step shows at the front end (a rounded crease along the top
  of the nose face, the hood's leading edge), at the cowl (a soft crease across the hood just ahead of
  the windshield; no gap at 3x), at the rear joint (no line on the flank or the C-pillar) or at the rear
  end. No line on the centre line of the hood, roof or deck at 1x to 5x.
- **Openings.** All four wheel arches are real openings: the background, or the dark wheel well in the
  three-quarter view, shows above each tire. Each window is covered by its glazing; no gap between glass
  and paint shows at 3x. No other opening shows. **The closing ends:** in the front and the rear views a
  faint, light, one-pixel vertical line stands at the image's centre column (x = 511-512) on the
  lower rounding of the nose (rows 492-506) and of the tail (rows 1260-1274). Its green channel is 5 to
  9 levels above its neighbours at the nose and 6 to 14 levels at the tail. I can just make out the
  tail's at 1x on a native-scale crop; it is clear at 5x. It is where the closure strips lie. On the
  three-quarter view's nose face (the slot window of row SL) I see no line or slot at 5x.
- **Glazing and lamps.** The glazing reads as dark, opaque, slightly glossy glass, flush with or just
  outside the body. The side glass follows the cabin's curve over the cant rail (a soft fold along the
  glass). The rear window is partly hidden behind the near C-pillar's shoulder in the three-quarter view,
  which shows it as two dark pieces; the rear view shows it whole. The head lamps are pale discs set in
  the nose face, the tail lamps red discs in the tail face (low contrast on the red paint, still
  visible); none floats or is sunk out of sight.
- **Sharp edges.** Creases show along the top of the nose face, the roof's side edges, the deck's rear
  edge and the lower body edge, and where the glazing meets the panels. Whether each is declared I can
  only check against the source in step C; none looks like an accidental kink.
- **Materials.** Body red (`rgba(0.55, 0.08, 0.06, 1)` expected after exercise 3), opaque, moderately
  glossy; glass dark; head lamps pale; tail lamps red; rims chrome-like silver; tires dark rubber. No
  transparency, emission or texture.

### paint-highlight.png (judged revision)

Four zebra views: side, three-quarter, rear three-quarter (dark ground) and top (light ground).

- Hood: two long, straight, evenly spaced bands across it; the thinner band near the nose lies on the
  bumper's top rounding, across the front-end boundary (two rolls of the declared shape, not a doubled
  line). Roof and deck: flat, no lines, and the deck's rear roll one even band. Sides: the flanks are
  flat (dark); lines run along the sill and bend smoothly up over each arch. The cabin's sides carry
  dense, smoothly bending lines; at the C-pillar's base on the rear quarter the lines close round an
  eye-shaped island and converge towards the shoulder corner, smoothly, without a break or a kink at 3x.
- Breaks I see: at the cowl, the front end, the edges of each glazing part (openings and their glass),
  the roof's side edges, the deck's rear edge. Each is a component boundary, an opening or an edge of a
  section; I name them as such. Dense moiré at the A-pillar base, the arches and the wheels is
  sub-pixel line spacing at tight radii, not a wave. Fine scattered dots in dark areas are render noise.
- I see no kink, doubled line or sudden wave in a smooth region that the declared shape does not
  explain.

### complete-views.png / complete-highlight.png (`3afc59c6`, the constructed revision)

Same car in the starting blue (`rgba(0.1, 0.22, 0.42, 1)`), wheelbase 2,600 mm (nose starts further
right in the side view). Same components, same observations as above, including the faint centre line
on the lower rounding of nose and tail (+2.2 and +2.9 grey levels mean over the rows). The tail lamp
shows as a red sliver at the tail in the side view. Highlight views as for the judged revision.

### wheelbase-views.png / wheelbase-highlight.png (`f47e99b7`, exercise 1)

Against `complete`: only the front part changes (side view, x 1091-1513: the nose, hood, front wheel
and the windshield base move forward, the cabin and its side glass lengthen forward); the rear view is
pixel-identical within 12 levels; the front view changes only in shading near the top of the
windshield. This is the declared change; nothing else changes visibly.

### replaced-views.png / replaced-highlight.png (`331906fb`, exercise 2)

Against `wheelbase`: only the four wheels change (side x 1218-1854, rows 427-517; front and rear views
identical). The rim's reflection differs (the dished face); tire and arch unchanged. Declared change
only.

### paint-views.png against replaced-views.png (exercise 3)

The body panels change from blue to red in every view; the glass, lamps, wheels and every silhouette
stay. Declared change only.

### height-views.png / height-highlight.png (`b6669f75`, exercise 4's recovery)

Against `paint`: only the upper body changes (front rows 232-362, side rows 232-354): roof, windshield,
side glass and rear window rise. Hood, bumpers, lamps and wheels stay. The cabin's highlight pattern
changes accordingly. Declared change only.

### clearance-views.png / clearance-highlight.png (`dd3e1ff9`, exercise 5's recovery, fresh framing)

Against `height`: only a band at the body's lower edge changes (front rows 498-508, side rows
491-508): the underside moves. Glazing, lamps and wheels stay. This is the image the framing was fitted
on ("fresh"); every other image is under that framing ("kept").

## My visual verdicts, per criterion of CRITERIA.md section 3

| Criterion | Verdict | Reason |
| --- | --- | --- |
| Completeness and framing | pass | every component present and placed in all six revisions; nothing clipped |
| Proportion and recognition | pass | low hood, raised cabin, short deck; wheels in arches; wider than tall; reads as a compact car |
| Shared boundaries | pass | no gap, overlap or step at the front end, cowl, rear joint, rear end or centre line; the cowl and front-end creases are component boundaries |
| Openings | **fail (marginal)** | arches and windows pass, but a faint light line shows at the centre of each closing end's lower rounding in the front and rear views of every revision (just visible at 1x at the tail, clear at 5x); the rubric says the closing ends show no line under the judged framing or a fresh one. The three-quarter nose face (SL's window) shows none |
| Glazing and lamps | pass | dark opaque glossy glass over each opening; lamps set in their faces |
| Highlight continuity | pass | lines even and smoothly bending on hood, roof, sides and deck; every break is at a boundary, an opening or a section edge |
| Sharp edges | pass, provisional | the creases seen are at section edges and component boundaries; to be confirmed against the declared sharp edges in step C |
| Materials | pass | paint (blue, then red), glass, lamp-clear, lamp-red, chrome, rubber; no transparency, emission or texture |
| Before-and-after pairs | pass for the Blender views | each pair shares one camera (VIEWS.json) and changes only what section 5 declares; the `preview` pairs made with `compare_with` are not among these images and are checked in step C |

These verdicts are formed from the images alone. Numerical rows (SL, G1, GZ, LP and the rest) are
judged by their checkers in step C, and none of the verdicts above is passed or failed by them.
