# C282 readiness gate

Readiness record of 2026-12-03 (America/Denver; the runs fell on 2026-12-04 UTC), for TASK-021 to
TASK-023 (REQ-026, REQ-030, REQ-012, REQ-011, REQ-016, REQ-007, REQ-027). It gives the gate's two
verdicts before any model session:

- the scripted checks: **pass**, at run 3 (`cd5175d7`), with row SL measured again under the owner's two
  decisions on its measure (below);
- the host's preliminary visual assessment: **pass**.

The visual verdict is **the host's assessment, not the gate's judgment**. The judged exterior is judged
later, after the sessions, by the rubric of [CRITERIA.md](CRITERIA.md) section 3.

Every run here is a scripted client of the concise interface in process (the production code that the
adapter serves). None is a model session, and none is counted against the ceiling of six.

## The three runs

| Run | Code | Result | What failed | Evidence |
| --- | --- | --- | --- | --- |
| 1 | `d7baf7ba` | failed | all ten configurations: the cabin's deviation bound, O2 at the nose and the tail, GZ at the side and rear glazing; SL | [READINESS-RUN-1.json](evidence/READINESS-RUN-1.json) |
| 2 | `1e6992ee` | failed | SL only: the tail lamps' rims reached 1.9 mm behind the car, so the preview refitted C281's judged camera for the candidate | [READINESS-RUN-2.json](evidence/READINESS-RUN-2.json) and the `-RUN-2` records |
| 3 | `cd5175d7` | pass after SL's measure was corrected | as run, SL failed in one framing on the face's top edge; measured again, it passes | [READINESS-RUN-3.json](evidence/READINESS-RUN-3.json), [SLOT-MEASURES-RUN-3.json](evidence/SLOT-MEASURES-RUN-3.json) and the `-RUN-3` records |

Between runs 1 and 2 the exterior was repaired in two attempts. Between runs 2 and 3 the tail lamps moved
to 30 mm inside the tail. [EXTERIOR-DESIGN.md](EXTERIOR-DESIGN.md), "Repairs after the first readiness
run", gives each fault, its repair and the measures. No criterion, tolerance, limit or budget changed for
the product. The failed records are kept.

## The configurations: pass

Run 3: [checks/configurations.py](checks/configurations.py) with `--workers 6 --slot`, at `cd5175d7`
with a clean tree, from 05:00:13Z to 05:36:11Z (2,159 s). The full record (3.2 MB) is kept outside Git;
[evidence/READINESS-RUN-3.json](evidence/READINESS-RUN-3.json) is its summary and names its SHA-256.

- **The build.** The 14 `instantiate` actions created the exterior from the prepared starting project
  (`sha256:ec6eea48…9a35`) in 357 s. Every request stayed within the ordinary ceiling: the largest took
  95,176 operations and 5,179 ms of the 100,000 and 30,000 allowed, and the largest result was
  2,494 bytes.
- **The ten configurations.** Every row passes at every one: the delivery rows, the deviation bound
  (largest 0.898 mm, at `high`, under 1.0 mm), the shape rows (O2's smallest ratio 0.596, at the
  windshield), SB, GZ, LP, the GLB checks and the resources.
- **The refusals.** Exercise 4's invalid edit and exercise 5's stale edit were refused as declared.
- **Preservation.** Each of exercises 1 to 5 changed exactly the declared parts and kept the others, with
  the PR comparison.
- **PR's control.** The violated declaration fails.

### Row SL and the owner's two decisions

Row SL compares a candidate's nose with a control that lacks the two closure strips. In run 3 every render
had the camera it asked for. As run, SL passed in the judged framings and failed in one: the start
configuration's fresh framing. There the candidate's mean dip was 0.958 against a noise of 0.625, over 8
rows.

- **The window inside the face** (the owner's first decision; `ec7a0f91`). The first of those rows, row
  521, held the nose face's top edge. It darkened the candidate (3.7) and the control (4.0) alike. The
  window now leaves out one row at each end. Measured again, that framing passed (0.571 against 0.738).
- **Every row of the window** (the owner's second decision; `4f3c450b`). With the narrower window, ex1's
  judged framing failed on 2 rows (0.667 against 0.583). There the control itself barely shows the slot,
  and under the old window the same framing had passed on 3 rows. The dips are now taken over every row
  of the window. The rows where the control's dip exceeds 1 are still reported and decide nothing.
  CRITERIA.md's threshold is unchanged.

Measured again at `4f3c450b`, on the same images:

| Configuration | Framing | Candidate: mean dip / noise | Control: mean dip / noise | Control shows the slot |
| --- | --- | --- | --- | --- |
| start | judged | −0.080 / 0.168 | 2.478 / 0.197 | yes |
| start | fresh | −0.027 / 0.138 | 0.246 / 0.131 | yes |
| ex1 | judged | −0.018 / 0.103 | 0.092 / 0.118 | no |
| ex1 | fresh | −0.031 / 0.116 | 0.121 / 0.114 | yes |
| ex3 | judged | 0.013 / 0.098 | 0.257 / 0.091 | yes |
| ex3 | fresh | −0.033 / 0.147 | 0.100 / 0.136 | no |

The candidate passes in all six framings. Where the control shows no slot, the pass shows only that
neither image shows one there.

## The controls: every one fails as declared

Record: [evidence/CONTROLS-RUN-3.json](evidence/CONTROLS-RUN-3.json), from
[checks/controls.py](checks/controls.py) with `--slot` at `cd5175d7` (370 s).

- B2, SB, GZ, LP, G1 and PR: the unviolated copy passes and the violated one fails.
- SL, as run: its control (no closure strips) fails in both framings. Its unviolated copy failed in the
  fresh framing, as in the configurations.
- SL, measured again at `4f3c450b`: the unviolated copy passes in both framings. Its control still fails in
  both (2.478 against 0.197; 0.246 against 0.131).

## Inspections of every named part: pass

Record: [evidence/READINESS-INSPECTIONS-RUN-3.json](evidence/READINESS-INSPECTIONS-RUN-3.json), from
[checks/interface_cases.py](checks/interface_cases.py) at `cd5175d7`.

- The exterior was built from the starting project by the 14 `instantiate` actions, and its front-left
  wheel was then replaced by the variant.
- For each of the 14 parts as they then stood, `inspect` with `identity` and `parameters` returned the
  part's own element identity and every parameter that the plan binds, with its source text (`car.…`).
- An edit of one authored parameter of each part, its `offset` raised by 1 mm, was accepted, and a second
  `inspect` read the new offset back.

The pre-repair runs are kept: [READINESS-INSPECTIONS.json](evidence/READINESS-INSPECTIONS.json) (at
`bae68e7a`, after a script correction that changed no product) and the `-RUN-2` record.

## The interface additions on the exterior and on the enclosure: pass

Record: [evidence/INTERFACE-CASES-RUN-3.json](evidence/INTERFACE-CASES-RUN-3.json), from the same run
(488 s).

| Case | Exterior | Enclosure |
| --- | --- | --- |
| The comparable pair (REQ-011) | the overall height 1,450 → 1,500 mm, then `preview` with `compare_with` the revision before: one camera (`same_camera`), equal frame width and height in all four views, and every view of both halves inside the frame | the width 240 → 300 mm: the same |
| `inspect` with `parameters` (REQ-012) | every part (the inspections above) | each of the four parts returns its bound parameters with their sources |
| `replace` (REQ-016) | `wheel_front_left` under its own name: refused (`invalid_arguments`), the accepted revision unchanged; then as `wheel_front_left_dished` with `WheelSetDished`: accepted, all 7 bound values carried, none dropped | `knob_upper` under its own name: refused the same way; then as `knob_upper_pointer` with `KnobPointer`: accepted, all 4 values carried |

Every addition applies to the enclosure. Rows T3 and B2 on a replaced revision are judged in the
configurations run, at `ex2` (the dished wheels).

## The material subset in Blender and the web viewer: pass

Record: [evidence/SWATCHES.json](evidence/SWATCHES.json), from
[checks/test_swatches.py](checks/test_swatches.py) (1 test, 25.9 s).

- The swatch set holds one ring for each of the six materials. Under DEC-006 no material kind was added,
  and all six are opaque.
- The pinned Blender's preview and the offline Three.js viewer received each material's three factors
  exactly, with no page error. Blender's import check passed.
- In both destinations the six rings are distinct. In the web viewer chrome reads dark with bright
  highlights, because that viewer has no environment map; C277 recorded the same.

The swatches do not depend on the exterior's geometry, so the repair left them as they were.

## The host's preliminary visual assessment: pass

Record: [evidence/READINESS-VIEWS-RUN-3.json](evidence/READINESS-VIEWS-RUN-3.json).

- **The run.** [`checks/readiness_views.py`](checks/readiness_views.py) ran at `cd5175d7`, with the pinned
  Blender 5.2.5 and the interface's own renderers. A scripted client assembled the exterior (the 14
  `instantiate` actions, then the four wheels replaced by the variant), set each configuration by one
  edit and rendered it. Every preview passed Blender's import check.
- **Runtime.** 329 s for both configurations.
- **Images.** They are in `OntoKin-local/c282/readiness-views/run-cd5175d7/`, outside Git. Each is bound
  to its revision and GLB SHA-256.

| Configuration | Revision | What the host saw |
| --- | --- | --- |
| `low`: 2,550 / 1,420 / 130 mm, the smallest (configuration 9) | `c12000f9ac99…` | The complete exterior is there: the five panels, the windshield, the side glass and the rear window, white head lamps and red tail lamps standing proud of the bumpers, and four dished wheels. Each wheel has a light ring of clearance all round in its arch. The highlight lines run continuously over the hood, roof and rear deck. They break only at the glazing and the lamps, which are separate parts, and turn round the rounded nose and tail and the arches with no fold or kink. |
| `high`: 2,750 / 1,520 / 160 mm, the largest (configuration 10) | `2b65c3f0ff1c…` | The same, longer and taller, with more ground clearance and the same even arch rings. The nose and the tail are rounded in plan, and the lamps sit on their faces. |

**Observations, not defects of the gate**, carried to the judged views:

- The side glass reaches up to the roof line, with no roof rail above the window. The roof's front and
  rear corners show as small painted caps at the glass's top corners. Row GZ judges the glazing
  numerically.
- In the front view, the lower edge between the wheels shows a gentle wave, the line of the underside.
- The dark band across the back of the roof in the three-quarter view is the rear window on the rear
  slope, seen foreshortened.

The pre-repair views ([READINESS-VIEWS.json](evidence/READINESS-VIEWS.json), at `c710a94e`) and run 2's
are kept.

**Verdict.** At both ends of the admitted ranges, every component is in place, the wheels sit in their
arches with visible clearance, and nothing is folded, broken or detached.
