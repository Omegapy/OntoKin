# C283 readiness review (TASK-023, REQ-018)

The independent review of the readiness record before any model session. The machine-readable form is
[REVIEW-RESULTS.json](REVIEW-RESULTS.json); the reviewer's reading of the images, written and committed before any other
file of the record was opened, is [VIEW-NOTES.md](VIEW-NOTES.md) (commit `62e9d0c7`).

| | |
| --- | --- |
| Reviewer | A fresh-context Claude Code subagent, model Opus 5.5 (`claude-opus-5-5`). It wrote none of the work and did not consult the author. |
| Inspected commit | `a14fc9b7540fa2a5ac7d77a0b68c82035973b462` (`work/c283-geometry-repair`) |
| Worktree and branch | `OntoKin-worktrees/c283-readiness-review`, `work/c283-readiness-review`, with its own `.venv` made by `tools/bootstrap_local.py` (doctor: `core` and `python-verification` ready) |
| Large outputs | outside Git, `OntoKin-local/c283/readiness-review/` |
| Date | 2026-12-05 |

**Verdict: the six results hold on the evidence, but the record is not accepted yet.** Two mandatory findings (M1, M2)
are open. Both are about what the record states, not about the geometry; each can be closed by a record change, or by
the owner's recorded decision, without running the readiness sequence again.

## The six results

| Result (REQ-017) | Verdict | Reasons |
| --- | --- | --- |
| Correct closing construction | **pass** | CB passes at all 11 configurations (the widest closed boundary 5 micrometres, the closing sections; the lower rounding 0.0002 mm or less). CB's control (the floor closures removed: C282's construction) fails at both ends at all 11 (0.6 mm at the lower rounding). CV passes at all 11. Re-run here: CB on `ex5`'s candidate, C282 and open deliveries, and CV on copies of all 11 sets' images (below). The images agree (VIEW-NOTES.md). |
| Qualified visual check | **pass**, on the three judged detail framings (see **M1**) | In all 33 judged views (11 configurations by 3 detail views), both controls show a line and the candidate shows none; the weakest control is C282's construction in the three-quarter detail at `high` (−7.5 against a threshold of 1.0). The synthetic tests pass (bright and dark lines of 12 grey levels at widths 1 to 3, an undetected control inconclusive, a step edge no line). The requalification of the probe and occlusion sets reproduces. The six whole-car framings are measured in every set and are inconclusive in some (M1). |
| Certified geometry | **pass** | Car: T2 at most 0.8985 mm (`high`; re-run here: 0.89846 mm, `car.rear_quarter`), 0.8805 mm on every partial revision. Enclosure: 0.700, 0.922 and 0.922 mm in its three states. Every value under 1.0 mm. |
| Safe editing | **pass** | PR passes after exercises 1 to 3 and the recoveries of 4 and 5, every part as declared. The invalid edit is refused (`invalid_candidate`, `OKL-E-UNIT`) and the stale edit (`stale_revision`, naming the current revision), each with the accepted revision, source and GLB unchanged. The decisive rows' controls (B2, SB, GZ, LP, G1, PR, CV) re-run here identically. |
| Complete coverage | **pass** | `coverage.py --check`: the matrix is its build. `--evaluate readiness` re-run here gives a file byte-identical to COVERAGE-READINESS.json: 524 entries, 491 passed, 33 not applicable, none missing, failed, skipped or inconclusive. Every not-applicable reason was read and is true (below). |
| Acceptable resource use | **pass**, as a measure (see **M2**) | Largest request 98,870 operations (margin 1,130, 1.1 %; C282 95,176), largest 5,222.6 ms; all 44 actions and 25 revisions within RS's limits; tessellation 1,339,304 units, 742,732 triangles a scene, 193,140 for the cabin, GLB 18,789,584 bytes. The record omits the mesh memory that REQ-025 asks for at every revision (M2). |

## Findings

### Mandatory

**M1. "No view inconclusive" is not what the evidence shows; REQ-010's "every declared framing" is read as the three
detail framings without the owner's recorded decision.** READINESS.md's table says of the qualified visual check:
"CV's two controls detected in every judged view of every configuration; no view inconclusive". In every compared set
the six whole-car framings, which CRITERIA.md section 8 declares (cameras `kept` and `fresh`) and which are rendered and
measured, record their own verdicts: `kept-three-quarter` and `fresh-three-quarter` are inconclusive at all 11
configurations, `fresh-front` at `ex1`, `ex2` and `high`, and `kept-front` at `low` (READINESS-SEQUENCE.json,
`configurations.*.rows.CV.views`, `judged: false`). REQ-010 asks that "at every declared framing ... each deliberately
defective control ... is detected", that a framing at which a control is not detected has the state inconclusive in the
matrix, and REQ-017 asks for "no measurement inconclusive". DEC-008, which the owner approved, names the fixed front,
rear and three-quarter views under both framings among the framings on which the check is run. The criteria record
(committed before the first render) and CLOSING-REPAIR.md step 4 give a sound technical reason for judging only the
detail views (about 5 mm a pixel against a 0.6 mm slit), and nothing in CV passes on a whole-car view, so the purpose of
REQ-010 is kept. But the record does not say that the whole-car framings are inconclusive, and the narrowing of an
approved requirement's wording rests only on the author's criteria record. To close: correct the sentence in
READINESS.md (and the summary of the qualified visual check) to state the whole-car framings' states and that CV is
judged on the three detail framings by CRITERIA.md section 8; and record the owner's decision that REQ-010's and
REQ-017's "declared framing" means CV's three judged framings, or, if the owner does not agree, treat the visual check
as inconclusive.

**M2. The mesh memory of each revision is not in the readiness record.** REQ-025's acceptance asks that the readiness
record give, for every revision, "the tessellation units, the triangles, the mesh memory, the GLB size and the largest
tool result", each beside its limit of row RS (mesh memory 268,435,456 bytes). Neither READINESS.md's resource table nor
READINESS-SEQUENCE.json's RS rows (the 14 partial revisions and the 11 configurations) contain a mesh-memory value.
The check itself ran: `checks/configurations.py`'s `resources()` includes `mesh_memory_bytes <= memory_limit` in the
`within_limits` that every RS row reports, and the kept raw results hold 16,071,552 bytes at each of the 11
configurations. For the partial revisions the value was not kept. To close: write the values into the record (for the
configurations from `raw.pickle` with `--from-raw`; for the partial revisions by measuring their kept deliveries again)
and add the row to READINESS.md's table; or record the owner's decision that the boolean suffices.

### Advisory

**A1. Labels of `ex1` and `ex2`.** READINESS.md's CV table heads the row "`ex1`, `ex2` (2,600 mm)". Both are at
2,700 mm (CRITERIA.md section 7; the closing sets' front station is 4.4 m).

**A2. The owner was told that the first measure read about −0.4 everywhere but `ex5`.** OWNER-DECISIONS.md says "At
every other configuration the candidate measured about −0.4". Under the first (one-sided) measure, `high`'s
three-quarter detail measured **+6.17 against a threshold of 6.18**, the same silhouette step at the next ground
clearance, and passed by 0.01 grey level; `low` measured +0.57 and several others about +0.46. I reproduced both
measures on copies of all 11 sets and read the rows: at `ex5` and `high` the last path rows lie within a few columns
of the silhouette (grey about 40 on the underside's side, about 83 on the paint's), and the one-sided contrast reads the
step as +7 to +21 per row while the two-sided reads 0. So the near-miss supports the diagnosis and does not change the decision, but the record of
what the owner was told is inaccurate, and READINESS.md does not mention `high`'s near-miss. Correct OWNER-DECISIONS.md
by a dated note (the answer itself stays), and tell the owner in the same message as M1.

**A3. What the two-sided contrast gives up.** A column now counts only where it stands above, or below, both sides. On
a step edge a line of the same sign as the darker side cannot count, so in the silhouette rows a dark slit beside the
dark underside would not be read. On the qualification images candidate B's rear detail (a 0.175 mm opening) moved from
a narrow fail to a narrow pass (0.93 and 0.98 against 1.00); the set still fails in its other two judged views. The
record states this (CLOSING-REPAIR.md step 6). The consequence for the sessions: a defect at the tail that only the
rear detail could show now rests on CB, which stays the decisive geometric answer. Say so in the result record's
reading of CV.

**A4. The weakest control signal.** In the three-quarter detail at `ex5` and `high`, C282's construction is detected
from 4 to 6 path rows just above the silhouette (statistics −8.6 and −7.5; per-row values −8 to −30), because at
150 and 160 mm of ground clearance most of the lower rounding falls behind the silhouette from that camera. It is well
above the threshold, but it is the place where a further change of clearance or camera could make CV inconclusive.

**A5. "Largest tool result" in the resource table.** READINESS.md gives 2,612 bytes against "the interface's bound".
That is the largest result of a building action; the inspections, also tool results of the sequence, reach 9,643 bytes
(the car). Both are within 16,384 bytes; state the largest as 9,643 against 16,384, or say which results the row
counts.

**A6. The host's preliminary assessment.** It attributes the background visible between tyre and arch to "DEC-006's
intentional openings"; the arches are openings of their own, judged by B2, and DEC-006 names only the floor's centre
line. It also says highlight lines "run continuously across the panel boundaries ... no break or kink shows at a
boundary". In my reading of the same four highlight images the bands are dense and hard to read near the rear joint
and the C-pillar; I found no defect there, but I could not confirm continuity at every boundary at that scale
(VIEW-NOTES.md). Neither statement decides a row.

**A7. Wording of CB's control.** CRITERIA.md and the sequence use the exterior without its floor closures (C282's
construction). COVERAGE.md, the matrix entry `cfg/*/CB-control` and `checks/controls.py`'s docstring call it "the
exterior without its closing parts", which reads as the open exterior. The evidence is right; align the text when the
matrix is next rebuilt before the freeze (the entry's text is part of COVERAGE.json's build).

**A8. The raw results' digest.** The record was assembled twice from `OntoKin-local/c283/readiness-2/raw.pickle`
(`--from-raw`), whose SHA-256 (`584f747d…160c`) appears in no committed record. The views records' digests are bound
(`139746fe…9a1f` and `07194815…c7b6`, both confirmed here). Recording the raw file's digest would bind the
re-assemblies to their input.

**A9. Not verifiable from the record.** The phase timings of run 2 (1,583 s to build, 1,915 s for the partial
revisions) come from no committed file; the wall time (3,626.9 s, 06:54:36Z to 07:55:03Z) does. Two session tests are
skipped because the sessions' raw records do not yet exist, as expected before any session.

## What I read

The project instructions; `docs/development/LOCAL-SETUP.md`; the plan (`PLAN.md`; DEC-001 to DEC-011 and the task
list) and the requirements document (REQ-005 to REQ-019 and REQ-025); in the scope: CRITERIA.md, CLOSING-REPAIR.md,
READINESS.md, OWNER-DECISIONS.md, EFFORT.md, COVERAGE.md and COVERAGE.json; the evidence READINESS-SEQUENCE.json and
its two kept earlier assemblies, CONTROLS.json, COVERAGE-READINESS.json, READINESS-VIEWS.json, ENCLOSURE-ASSEMBLY.json,
CLOSING-REQUALIFY-TWOSIDED.json and CLOSING-PROBES.json (summary fields); the check scripts `readiness_sequence.py`
(the closing, re-measure, RS and assembly parts), `coverage.py`, `closing_views.py`, `line_visibility.py` (with the
diff of the owner's change), `controls.py` (header), `boundary_declaration.py`, `configurations.py` (`resources`), and
the header of `tools/parametric_boundary_check.py`; the commit messages and diffs from `97b0b252` to `a14fc9b7`. Outside
Git: `readiness-2/CLOSING-VIEWS.json`, `CLOSING-VIEWS-MEASURE-1.json` and `raw.pickle` (structure and resources).

Images, at full size (VIEW-NOTES.md lists them): the whole-car and highlight views of `low` and `high`, and the 45
detail images of the candidate and both controls at `start`, `ex3`, `ex5`, `low` and `high`.

## What I ran, and what I did not

All with this worktree's `.venv/bin/python -B` and the resolved temporary directory; outputs outside Git.

| Run | Result |
| --- | --- |
| `unittest discover -s S/checks` | 60 tests, OK (28.8 s) |
| `unittest discover -s S/sessions` | 14 tests, OK, 2 skipped (no session raw records yet) |
| `coverage.py --check`; `--evaluate readiness --output` (outside Git) | the matrix is its build; the evaluation file is byte-identical to COVERAGE-READINESS.json |
| `closing_views.measure_set` on copies of all 11 sets' `views/` | every measure and verdict identical to CLOSING-VIEWS.json; every image's SHA-256 as recorded; CV passes at all 11 |
| the same with the first measure's contrast (patched in process, not in the file) | identical to CLOSING-VIEWS-MEASURE-1.json; `ex5` fails, the rest pass |
| per-row contrasts at `ex5`, `high` and `start` (three-quarter detail) | the first measure's `ex5` line is the silhouette step; `high` passed by 0.01 (A2) |
| `closing_views.py --measure-only` on a copy of the occlusion qualification directory | identical to the two-sided requalification record |
| `boundary_declaration.py --wheelbase 2700`; `tools/parametric_boundary_check.py` on `ex5`'s three deliveries | declaration equal to the run's; candidate passes (5 micrometres), C282 fails (0.6 mm at the lower rounding of both ends), open fails (0.26 and 0.6 mm) |
| `tools/parametric_deviation_bound.py` on `high`'s sidecar | passes, largest bound 0.89846 mm |
| `checks/controls.py --views readiness-2/CLOSING-VIEWS.json --set ex3` | 200.6 s; all controls fail as declared; every control's result identical to CONTROLS.json |
| digests | CLOSING-VIEWS.json `139746fe…`, the first measure's `07194815…`; `ex5`'s candidate GLB is the configuration's |
| scan of the scope's committed files at the candidate | no home-directory or machine path, credential, account name or email address in a record; the only hits are scripts' guards against such paths. Outside the scope, the plan's `root_hint` (committed on main earlier, by the plan tool) holds the clone's absolute path. |

Not re-run: the one-hour readiness sequence, any Blender render or import check, the readiness views, the enclosure's
assembly, the Khronos validator and the Three.js loader. Their results are taken from the record, and the images were
read as rendered.

## Acceptance

Not accepted. The readiness record states the geometry, editing, coverage and resource results faithfully, and every
check I re-ran reproduced it exactly. Acceptance needs M1 and M2 closed (REQ-018): each by a change of the record that
I then read again, or by the owner's recorded decision. The advisory findings need no action before a session; A1, A2
and A5 are one-line corrections that fit with M1.
