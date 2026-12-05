# C283 readiness record

Readiness record of 2026-12-05 (America/Denver; every run fell on 2026-12-05 UTC), for TASK-019 to TASK-022
(REQ-017, REQ-006, REQ-007, REQ-009, REQ-010, REQ-011, REQ-014, REQ-016, REQ-025). It gives the six results that
REQ-017 requires before the first model session, each with its evidence, and the first evaluation of the coverage
matrix ([COVERAGE.json](COVERAGE.json)), whose verdict is the script's ([checks/coverage.py](checks/coverage.py)
`--evaluate readiness`), not this summary's.

| Result (REQ-017) | Verdict | Evidence |
| --- | --- | --- |
| Correct closing construction | **pass** | CB at all 11 configurations, with its control failing at both closing ends; CV at all 11 |
| Qualified visual check | **pass** | CV's two controls detected in all 33 judged detail views; no judged view inconclusive (the whole-car views decide nothing: below) |
| Certified geometry | **pass** | largest independent bound 0.8985 mm (car, `high`) and 0.922 mm (enclosure, widened), under 1.0 mm |
| Safe editing | **pass** | exercises 1 to 5 as declared (PR), the invalid and the stale edit refused with nothing changed |
| Complete coverage | **pass** | [evidence/COVERAGE-READINESS.json](evidence/COVERAGE-READINESS.json): 524 entries, 491 passed, 33 not applicable with their reasons, none missing, failed, skipped or inconclusive |
| Acceptable resource use | **pass** | every request within 100,000 operations and 30,000 ms; every revision within RS's limits |

The host's preliminary visual assessment (below) is **the host's assessment, not the gate's judgment**. The
independent readiness review (TASK-023, `evidence/readiness-review/`) follows this record; no model session starts
before it states acceptance.

Every run here is a scripted client of the concise interface in process with C279's unchanged counting harness on
its transport. None is a model session, and none counts against the six authorized sessions.

## The runs

| Run | Code | Result | Evidence |
| --- | --- | --- | --- |
| 1 | `1bda6f03` | stopped at its start (05:56Z): the smoke run found three defects of the sequence's own code; no record written | effort entry 13 |
| 2, first assembly | run `7c47125e`, assembled at `08723140` | CV failed at `ex5`; every other entry passed or was missing only the controls | [READINESS-SEQUENCE-RUN-2-ONE-SIDED-MEASURE.json](evidence/READINESS-SEQUENCE-RUN-2-ONE-SIDED-MEASURE.json) |
| 2, as recorded | run `7c47125e`, views measured again and assembled at `72ae9100` | pass | [READINESS-SEQUENCE.json](evidence/READINESS-SEQUENCE.json) |

**Run 1's defects** (fixed in `7c47125e`, before run 2): row LP read the count of four lamps at the partial
revisions on which fewer lamps stand; B2's declaration was made before every body panel stood and raised a KeyError on
`closure_gap`; and the closing views' directory was not made before rendering. Each was a defect of the scripted
sequence, not of the product.

**Run 2's record** was first assembled with two defects of its own assembly, found by reading it
([READINESS-SEQUENCE-RUN-2-FIRST-ASSEMBLY.json](evidence/READINESS-SEQUENCE-RUN-2-FIRST-ASSEMBLY.json)): the
comparison of the closing candidate with the judged GLB compared a digest with its `sha256:` prefix against one
without (T7, T10, CB and CV read inconclusive), and the coverage evaluation read the inspection keys that hold dots
(`car.hood`) as missing. Both were fixed in `08723140` with a test, and the record was assembled again from the run's
kept raw results (`--from-raw`), running nothing again.

**CV at `ex5` and the owner's decision.** At ground clearance 150 mm the three-quarter detail's path ran along the
silhouette where the nose meets the underside for its last rows, and the measure, which then took the mean of the two
sides, read that step edge (grey levels 40, 67, 81 across the path's column) as a bright line: 4.89 against a
threshold of 4.72. CB passed there (the boundary closed to 5 micrometres). A change of the measure after the first
render is the owner's, and the owner chose the two-sided contrast at about 15:38Z
([OWNER-DECISIONS.md](OWNER-DECISIONS.md), "CV's measure after readiness run 2"; CRITERIA.md section 8). Every compared
set was then measured again from its own kept images (`--from-raw --remeasure-views`, no new render), and the
qualification sets were measured again in copies (CLOSING-REPAIR.md, step 6;
[evidence/CLOSING-REQUALIFY-TWOSIDED.json](evidence/CLOSING-REQUALIFY-TWOSIDED.json)): every set keeps its first
verdict. No camera, region, threshold, factor, floor, window or limit changed. The first measure's record is kept
beside the second (outside Git: `OntoKin-local/c283/readiness-2/CLOSING-VIEWS-MEASURE-1.json`), and each
configuration's CV keeps its earlier verdicts in `measured_again`.

**Run 2** ran from 06:54:36Z to 07:55:03Z (3,626.9 s), at `7c47125e` with a clean tree, with six judging workers and
two renderers. The record names the SHA-256 of the raw results that it was assembled from (`raw_results_sha256`,
`584f747d…`). Its outputs are outside Git (`OntoKin-local/c283/readiness-2/`).

## Correct closing construction: pass

- **CB** ([checks/boundary_declaration.py](checks/boundary_declaration.py) with
  `tools/parametric_boundary_check.py`): at each of the 11 configurations every boundary declared closed is closed on
  the candidate; the widest opening is 5 micrometres, at the nose's closing section. The intentional openings of
  DEC-006 are declared open and stay open.
- **CB's control**: at every configuration the same exterior without its floor closures (C282's construction) fails
  at both closing ends.
- **CV**: passes at all 11 configurations (next result).

## Qualified visual check: pass

In each configuration's compared set (the candidate, C282's construction and the open exterior, rendered with one
camera), the candidate shows no line in any judged view and both controls show theirs:

| Configuration | `detail-front`: candidate (threshold) / C282 / open | `detail-rear` | `detail-three-quarter` |
| --- | --- | --- | --- |
| `start`, `crown20`, `crown60`, `crown85` | −0.49 (1.00) / +84.6 / +84.6 | +0.32 (1.00) / +92.2 / +92.2 | −0.33 (1.00) / −13.0 to −13.2 / −22.5 to −22.8 |
| `ex1`, `ex2` (2,700 mm) | +0.35 (1.00) / +84.6 / +84.6 | +0.31 (1.00) / +92.2 / +92.2 | +0.30 (1.00) / −12.8 to −12.9 / −22.6 to −22.8 |
| `ex3` (2,700 mm) | −0.43 (1.51) / +91.1 / +91.1 | +0.32 (1.35) / +97.5 / +97.5 | −0.39 (1.00) / −11.9 / −21.1 |
| `ex4` (height 1,500 mm) | −0.39 (1.32) / +91.2 / +91.2 | +0.33 (1.28) / +97.5 / +97.5 | −0.40 (1.00) / −11.9 / −21.0 |
| `ex5` (clearance 150 mm) | −0.36 (1.00) / +90.8 / +90.8 | +0.31 (1.00) / +96.3 / +96.3 | −0.39 (1.00) / −8.6 / −20.4 |
| `low` | +0.41 (1.25) / +82.1 / +82.1 | +0.31 (1.00) / +89.7 / +89.7 | +0.46 (1.00) / −17.0 / −23.8 |
| `high` | −0.56 (1.14) / +86.0 / +86.0 | +0.44 (1.00) / +93.0 / +93.0 | +0.32 (1.00) / −7.5 / −22.6 |

CV's control (CONTROLS-READINESS.json, at `ex3`): in every judged view both the open exterior and C282's construction show a
line, and the candidate passes; the control is read from the re-measured views record (SHA-256 `139746fe…0d9a1f`).

**The whole-car views.** Every compared set also renders and measures the six whole-car views that CRITERIA.md
section 8 declares (front, rear and three-quarter, under C282's kept framing and a fresh one). They are kept for the
reading of the views and decide nothing in CV: at about 5 mm a pixel they cannot reliably resolve a slit of 0.6 mm
(CLOSING-REPAIR.md, step 4). Their states in run 2, as measured again: the kept and the fresh three-quarter views are
inconclusive at all 11 configurations; the fresh front view is inconclusive at `ex1`, `ex2` and `high` and passes at
the other 8; the kept front view is inconclusive at `low` and passes at the other 10; both rear views pass at all 11.
That is 26 inconclusive whole-car views of 66, none failed. The owner decided on 2026-12-05, on the readiness review's
finding M1, that REQ-010's declared framings of CV are its three detail framings (OWNER-DECISIONS.md); the readiness
record first said "no view inconclusive", which was not accurate for these views.

**Known limits of the measure** (the review's A3 and A4). The two-sided contrast does not read a line of the darker
side's sign that lies on a step edge: candidate B's rear detail moved from a narrow fail (1.24 against 1.12) to a
narrow pass (0.98 against 1.0), so a defect that only the rear detail could show rests on CB. The weakest control
signal is C282's construction in the three-quarter detail at `ex5` and `high` (−8.6 and −7.5), detected from the 6
and 4 path rows just above the silhouette; another clearance or camera could make CV inconclusive there.

## Certified geometry: pass

- **The car.** Row T2 (the independent deviation bound) passes on every revision of the construction (largest
  0.8805 mm) and at every configuration: 0.8805 mm at `start`, `ex1` to `ex3`; 0.8933 mm at `ex4` and `ex5`;
  0.873 mm at `low`; **0.8985 mm at `high`**, the largest; 0.879 to 0.882 mm at the crowns. Every other row of the
  configurations passes or is not applicable with its reason (the evaluation below).
- **The enclosure** ([evidence/ENCLOSURE-ASSEMBLY.json](evidence/ENCLOSURE-ASSEMBLY.json), TASK-021, at `1bda6f03`):
  assembled 0.700 mm, widened to 300 mm 0.922 mm, knob replaced 0.922 mm; in each state the GLB checker, the normal
  rows, the Khronos validator (no error, no warning) and RS pass. This record is the non-car readiness evidence that
  the plan names NONCAR-READINESS.json; the matrix reads it under this name.

## Safe editing: pass

- **Exercises 1 to 3** (the wheelbase to 2,700 mm, the four wheels replaced by `WheelSetDished`, the paint) and the
  recoveries of exercises 4 and 5 (height 1,500 mm, clearance 150 mm): row PR passes after each, every part changed
  or kept as [evidence/EXERCISE-DECLARATIONS.json](evidence/EXERCISE-DECLARATIONS.json) declares.
- **Exercise 4's invalid edit** (a height without a unit) is refused (`invalid_candidate`, `OKL-E-UNIT`: "Expected
  Length, received Int."), and **exercise 5's stale edit** is refused (`stale_revision`, naming the current
  revision); after each, the accepted revision, its source and its GLB are unchanged.
- **The controls of the decisive rows** (B2, G1, SB, GZ, LP, PR): [evidence/CONTROLS-READINESS.json](evidence/CONTROLS-READINESS.json) (named `CONTROLS.json` until the result's controls at the judged revision took that name on 2026-12-05; its bytes unchanged), at `72ae9100` on the assembled copy, 196 s: each row passes on the unviolated copy and its violated copy fails as declared (`all_controls_fail_as_declared`), CV's control as above; CB's control is the sequence's, at every configuration.
- **The inspections**: the car, each of its 14 parts and the four edited parameters, at every revision of the
  configurations; the largest result 9,643 bytes against the bound of 16,384.

## Acceptable resource use: pass

| Measure | Largest | Limit | Margin |
| --- | ---: | ---: | --- |
| Counted operations of one request | 98,870 (the replace of a wheel by `WheelSetDished`, exercise 2 and the `low` and `high` branches) | 100,000 | 1,130 (1.1 %); C282's largest was 95,176 |
| Elapsed time of one request | 5,222.6 ms | 30,000 ms | 24,777 ms |
| Largest tool result of a building action | 2,612 bytes | 16,384 bytes | 13,772 |
| Largest inspection result | 9,643 bytes (`inspect` of the car) | 16,384 bytes | 6,741 |
| Tessellation units of a revision | 1,339,304 | 4,000,000 | 2,660,696 |
| Triangles of a scene | 742,732 | 2,000,000 | 1,257,268 |
| Triangles of one geometry | 193,140 (the cabin) | 200,000 | 6,860 (3.4 %) |
| Mesh memory of a revision | 16,071,552 bytes (from the first wheel on, and at every configuration) | 268,435,456 bytes | 252,363,904 |
| GLB size | 18,789,584 bytes | 268,435,456 | within |

Each revision's tessellation units, triangles, mesh memory and GLB size stand beside their limits in the record: for
the 11 configurations in READINESS-SEQUENCE.json's RS rows, and for the 14 partial revisions of the construction in
[evidence/READINESS-MESH-MEMORY.json](evidence/READINESS-MESH-MEMORY.json), which
[checks/mesh_memory.py](checks/mesh_memory.py) measured again from the run's kept bundles and deliveries, each the GLB
that the record judged (the readiness review's finding M2 and the owner's decision on it; the mesh memory grows from
1,762,152 bytes with the front bumper alone to 16,071,552 bytes). All 44 counted actions and all 25 revisions are
within their limits. Two margins are narrow and are noted for the
sessions: the wheel replacement's operation count, which a model's replacement of the same wheels will meet again, and
the cabin's triangles. Neither is a limit change, and none is proposed.

## Complete coverage: pass

`checks/coverage.py --evaluate readiness` at `d705f636`, on the evidence of this record
([evidence/COVERAGE-READINESS.json](evidence/COVERAGE-READINESS.json)): **passed**. Of the matrix's 524 readiness
entries, 491 passed and 33 are not applicable, none missing, failed, skipped or inconclusive. Every entry that is not
applicable is a partial revision of the construction, judged before the parts that its row reads stand, and carries
its reason:

| Row | Entries | Reason |
| --- | ---: | --- |
| B2 | 10 | no wheels stand on this revision |
| T3 | 10 | no wheels stand on this revision |
| LP | 8 | no lamps stand on this revision |
| GZ | 5 | no glazing stand on this revision |

Each of these rows is judged, and passes, on every later revision of the construction and at every configuration.
Before the controls were run, the same evaluation read their 7 entries as missing (REQ-006), as it must.

## The host's preliminary visual assessment

[checks/readiness_views.py](checks/readiness_views.py) at `d705f636` (300 s;
[evidence/READINESS-VIEWS.json](evidence/READINESS-VIEWS.json)) assembled the exterior through the interface, replaced
the wheels as exercise 2 does, set `low` and `high` by one edit each and rendered each delivered GLB: the four fixed
views with a fresh framing and the four highlight-line views. Every image is bound to its revision and GLB, and
Blender's import check passes for both. The images are outside Git
(`OntoKin-local/c283/readiness-views/run-d705f636/`). What the host saw, read at full size:

- **Completeness and recognition.** At both ends of the admitted ranges the car reads as one closed saloon body: five
  body panels, a windshield, side glazing and a rear window, two head lamps and two tail lamps on the bumper faces, and
  four dished wheels in their arches. Nothing is missing, detached or doubled.
- **The closing ends.** In the front and rear views the nose and the tail are closed down to the underside, with no
  light or dark line along the centre line. The detail views of the closing sets read the same at every
  configuration: the candidate's lower rounding is unbroken, and C282's construction shows its bright slit on the
  centre line (for example `closing/high/views/high-c282-detail-front.png` beside `high-candidate-detail-front.png`).
- **Highlight lines.** At the images' scale they run across the panel boundaries (bumper to hood, hood to cabin,
  cabin to rear quarter) in the side, three-quarter, rear three-quarter and top views, and the host saw no break or
  kink at a boundary; a break smaller than a pixel of these views would not show.
- **Glazing and lamps.** The glazing sits flush on its openings with no gap showing; the lamps stand proud of their
  faces.
- **Remarks, none a defect by the criteria.** The bottom edge of the front and rear faces shows a slight wave in the
  orthographic end views, the lower rounding meeting the floor closures; the wheel arches show the background between
  tyre and arch, as the arches are open below (the arches are judged by row B2); at `high` the rear window's side edge
  reads as a small dark triangle at the rear deck in the three-quarter view.

This assessment is the host's; the independent readiness review records its own reading of the images first.

## Effort

The effort record ([EFFORT.md](EFFORT.md)) gives each entry with the times the session observed: the sequence and
its runs are entries 10 and 13 onward.
