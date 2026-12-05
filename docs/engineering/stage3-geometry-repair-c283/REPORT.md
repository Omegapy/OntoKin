# C283 report: stage 3's geometry repair and readiness evidence after C282

The report of TASK-040 (REQ-028, REQ-034, REQ-002, REQ-003), written on 2026-12-05 (America/Denver) by the scope's
Director, the local agent session (Claude Code, `claude-opus-5-5`). The decision is [DECISION.md](DECISION.md), and
the result table, built by script from the evidence files, is [RESULTS.md](RESULTS.md). Every number below names its
evidence file in [evidence/](evidence/).

**The result, as the evidence stands before the independent review:** every row passes at every accepted revision where
it applies, every decisive control fails as declared, all five exercises and the non-car task pass, the three
destinations record what they show, the regeneration reproduces the judged deliveries, and both evaluations of the
coverage matrix pass. Whether stage 3's gate passes is the decision's, after the independent review of the result
(DECISION.md).

**The decision** ([DECISION.md](DECISION.md)), after the independent review rebuilt and reran the result and accepted
the records ([evidence/review/REVIEW-2.md](evidence/review/REVIEW-2.md)): **stage 3's gate passes, and comparison
readiness is reached.** All eight areas pass for the Director and the reviewer, and all four parts of the resume
condition hold. The outcome is the first of REQ-029's three. The next unmet gate is the owner's selection of the next
scope; the decision recommends, as a proposal, that the planning of a formal comparison resume.

## Summary

**What C282 left.** C282's decision named three blockers: a faint line at both closing ends (C280's 0.6 mm
floor-centre slit), the control of row SL that did not fail where it had to, and the enclosure's deviation bound of
3.28 mm (4.32 mm widened) against 1.0 mm. Its audit also found lines that no record covered. This scope repaired the
first and third in what the host prepares, replaced SL by a geometric check (CB) and a qualified visual check (CV),
repaired a defect of the loft backend that the enclosure had avoided, and covered every check by one executable
matrix before any model session.

**The repairs.**

- **The closing ends** ([CLOSING-REPAIR.md](CLOSING-REPAIR.md)). Each bumper places a floor closure, a loft over its
  last four sections between the two halves' floor-centre iso-curves. The boundary check measures both closing ends
  closed to about 5 micrometres where C282 left 0.6 mm. A part of the prepared construction, made with the present
  joints and without a product change.
- **The seam** ([SEAM-REPAIR.md](SEAM-REPAIR.md)). An opening that begins at a closed profile's first knot raised
  `KeyError` in the loft's tessellation. The backend now builds the seam from the patches that stand; the
  specification's section 4.3 says such an opening is valid. A product change, specified first, with its regression
  case and its compatibility decision (a source that meets no repaired case keeps its bytes:
  [evidence/SEAM-CASES.json](evidence/SEAM-CASES.json)).
- **The enclosure** ([NONCAR-TASK.md](NONCAR-TASK.md)). The case at 13 by 13 divisions in place of 6 by 6: its
  independent bound is 0.70 mm assembled and 0.92 mm widened. Only the divisions differ from C282's project.
- **The checks.** The reusable boundary check (CB) for any declared boundary
  ([evidence/BOUNDARIES.json](evidence/BOUNDARIES.json)); the visual line measure (CV) with its synthetic tests and its
  two controls; the coverage matrix ([COVERAGE.md](COVERAGE.md)) with its evaluator; the deviation bound in the
  preparation of every prepared object.

**Readiness.** The scripted sequence (a scripted client of the public interface, no model session) reached every
configuration of the matrix. Its record passed all six results of REQ-017, after the owner's decision on CV's measure
(the two-sided contrast). The independent readiness review accepted it on its second reading, after the owner closed
its two mandatory findings by decision ([READINESS.md](READINESS.md);
[evidence/readiness-review/](evidence/readiness-review/)).

**The sessions.** Five model sessions of the six authorized, with 157 tool calls, no intervention and no failure, on
the one frozen interface `ontokin.author/0.2` (served hash `sha256:f3172cca…1f86`). The contingency session was not
used ([ACCOUNT.md](ACCOUNT.md); [evidence/SESSIONS.json](evidence/SESSIONS.json)).

**The results** ([RESULTS.md](RESULTS.md)):

- **The rows.** Every row passes at every accepted revision of the car where it applies (the delivery rows at all 22;
  the rows of glazing, lamps and wheels from the first revision on which they stand; the whole exterior's rows at the
  nine whole revisions), and every row of the enclosure at its six revisions. The largest independent deviation bound
  is 0.8933 mm on the car and 0.92 mm on the enclosure ([evidence/RESULT-CHECKS.json](evidence/RESULT-CHECKS.json)).
- **The closing ends.** CB closes both ends to 0.005 mm at every whole revision; CV's three detail framings show no
  line where C282's construction shows one; the Director's reading finds no line or slot.
- **The exercises.** All five pass; exercises 1, 2 and 4 count toward the two structural successes
  ([evidence/EXERCISES.json](evidence/EXERCISES.json)).
- **The non-car task** passes, every revision within 1.0 mm ([evidence/NONCAR.json](evidence/NONCAR.json)).
- **Destinations.** Blender, the web viewer and Unreal 5.8.4 each record the extents, identities, material factors and
  how the glazing and lamps show ([evidence/DESTINATIONS.json](evidence/DESTINATIONS.json)).
- **The matrix.** The first evaluation, before any session, and the second, on every accepted revision, pass
  ([evidence/COVERAGE-READINESS.json](evidence/COVERAGE-READINESS.json),
  [evidence/COVERAGE-JUDGED.json](evidence/COVERAGE-JUDGED.json)). A wildcard entry takes the worst state of its
  matches, so a row's entry over all 22 revisions reads "not applicable" where some revisions are partial; RESULTS.md,
  "Where each row ran", gives the revisions at which each row passed.
- **The required checks.** The routine driver's `--full` run shows nothing new or worsened beside main's known
  failure, after one documentation link of this scope was fixed; conformance passes
  ([evidence/CHECKS.json](evidence/CHECKS.json)).

**Changes after the sessions.** Seven script files differ from the freeze, and no criterion, row, threshold,
configuration, interface or budget does ([evidence/FREEZE-CHECK.json](evidence/FREEZE-CHECK.json),
`checks/freeze_record.py --check`). Four frozen files changed, each under the owner's recorded decision
([OWNER-DECISIONS.md](OWNER-DECISIONS.md)), and each first run's record is kept:

- `checks/exercises.py`: the exercise judge matches each declared part to the model's only part of its component,
  because the model named the `SideGlazing` part `glazing` (the decision of about 17:22Z, "Match by class";
  [evidence/EXERCISES-FROZEN-JUDGE.json](evidence/EXERCISES-FROZEN-JUDGE.json));
- `checks/result_checks.py` and its tests `checks/test_result_checks.py`: the result judge keeps the placed wheel names
  after a `replace`, and loads the enclosure's bundle before measuring its resources (the decision of about 18:23Z,
  "Fix both, rerun"; [evidence/RESULT-CHECKS-RUN-1.json](evidence/RESULT-CHECKS-RUN-1.json));
- `checks/freeze_record.py`: `--check` names each change with its decision, as both decisions ask; `--write` and
  FREEZE.json are unchanged.

Three record writers were added after the sessions and have no decision of their own: `checks/write_revisions.py`,
`checks/write_outputs.py` and `checks/result_table.py`. Each writes a record from committed evidence and adds no
criterion, row, threshold, configuration or budget. The independent reviewer compared each change with
OWNER-DECISIONS.md by hand (finding P8: the decision table sits inside the checked script itself).

## What the host supplied and what the model constructed

| Supplied by the host (the scope's Director and its reviewer) | Constructed by the model (`claude-opus-5-5`, effort `medium`) |
| --- | --- |
| **The design of every surface and component**: C282's generator with the floor closure added ([CLOSING-REPAIR.md](CLOSING-REPAIR.md)); the five panels, their shared sections, the windows as loft openings, the glazing, the lamps, the closure strips, C281's arches and wheel sets and the dished variant, all C282's | — |
| The starting project `examples/authoring/closed-exterior` with the car's named dimensions and paint and no part placed ([PREPARED-PROJECT.md](PREPARED-PROJECT.md)); its assembled copy | The exterior: 14 `instantiate` actions in sessions 1 and 2, each parameter bound to the car's values by the model |
| The enclosure `examples/authoring/instrument-enclosure-fine` at 13 by 13 divisions ([NONCAR-TASK.md](NONCAR-TASK.md)) | The enclosure: its construction, its width edit and its knob replacement (session 5) |
| The seam repair in the loft backend, the boundary check, the visual measure, the coverage matrix and the scripted sequence | — |
| The instructions and system text of each session ([sessions/](sessions/)); the stale revision's value in session 4's instructions | The five exercises' edits, the recoveries from both refusals, its previews and inspections |
| The criteria record, the configurations, the matrix and the exercises' declarations, frozen before the sessions ([CRITERIA.md](CRITERIA.md); [evidence/FREEZE.json](evidence/FREEZE.json)) | — |

The model designed no surface and no component. It assembled the host's components through the public tools, bound
their parameters and made the declared changes. That is constrained authoring, and it is reported as such.

## The steps

- **Opening** (`439b464e` on main; `4b9088eb`): the task record, the owner's four answers, the preservation baseline at
  `9f3fe480` ([evidence/BASELINE.json](evidence/BASELINE.json)), the effort record.
- **The repairs and the checks** (`702556ce` to `dcac7c7d`): the seam case specified and repaired, the boundary check,
  the closing repair's forms and the corrected projects, the coverage matrix, the corrected enclosure.
- **Readiness** (`97b0b252` to `1edd4d08`): the criteria record and the sequence before its first render; run 1
  stopped at its start on three defects of the sequence's own code; run 2 at `7c47125e`; the owner's decision on CV's
  measure; the readiness record (`a14fc9b7`); the independent review and its second reading (`76f1429f`).
- **The freeze and the sessions** (`97741598`; 16:50:19Z to 17:10:54Z on 2026-12-05).
- **Judgment.** The exercises (`8f016d5f`, `a5cccedd`, after the owner's decision on the part names); the result
  checks, run 1 at `62a4ea40` and run 2 at `a3121d14` after the owner's decision on the judge's two defects; the
  controls, the judged views, the closing views and the three destinations at `a3121d14`.
- **Outputs and checks** (`ea45fdaf` onward): the outputs manifest, the regeneration in a fresh checkout and
  the preservation record (`34faa7bb`); the routine driver's `--full` run, conformance and the authoring subset at
  `34faa7bb`; the plan link fixed (`5d087612`); the freeze check naming each change with its decision (`06269acc`);
  the second evaluation of the matrix, the result table, this report and the audit.

## The judged exterior

The judged revision is session 3's last, the paint edit, `sha256:6597917a…54cdb7` (CRITERIA.md section 5;
[evidence/REVISIONS.json](evidence/REVISIONS.json)). Session 4's two revisions are judged by the same rows.

### Delivery and the numerical rows

[checks/result_checks.py](checks/result_checks.py) replayed every accepted request of the five sessions through the
concise interface, delivered each accepted revision fresh and judged it by every row that applies to it
([evidence/RESULT-CHECKS.json](evidence/RESULT-CHECKS.json); run 2 at `a3121d14`, clean tree, 3,380.0 s):

- **The car's 22 accepted revisions.** The delivery rows (T2, T6, T8, T9, ID, DL, RS) pass at all 22. GZ passes from
  the first revision on which glazing stands (5), LP from the first lamps (6), T3 and B2 from the first wheel (8). The
  rows of the whole exterior (T1, T7, T10, E1, E2, B1, S1, O1, O2, G1, G2, SI, SB, MT, CB and CV) pass at the nine
  revisions on which every component stands (13 to 21) and do not apply, with that reason, at the 13 partial ones.
  [RESULTS.md](RESULTS.md), "Where each row ran", gives each row's revisions.
- **The largest independent deviation bound** is 0.8933 mm (revisions 20 and 21: the height of 1,500 mm, then the ground clearance of 150 mm), against 1.0 mm.
- **The closing ends.** CB measures every closed boundary of both ends within 0.005 mm (the threshold is 0.01 mm) at
  each of the nine whole revisions; CV's three detail framings pass at each, with both controls detected.
- **Every replayed revision equals the session's**, and every judged car GLB equals run 1's (run 1 recorded no enclosure GLB).

Run 1 (`62a4ea40`, kept as [evidence/RESULT-CHECKS-RUN-1.json](evidence/RESULT-CHECKS-RUN-1.json)) failed row ID at
revisions 15 to 21 and left the six enclosure revisions inconclusive, both on the judge's own defects; the owner's
decision allowed the fix and the second run (OWNER-DECISIONS.md).

### The exercises

All five pass, judged from the store and the delivered GLBs ([evidence/EXERCISES.json](evidence/EXERCISES.json)), and
each exercise's task passes in the result checks (tasks 2 to 6). Exercises 1 (the wheelbase, a declared dependency),
2 (the replacement, component structure) and 4 (the height after the refused unitless edit, a declared dependency)
count toward the two structural successes. Exercise 3 is one value; exercise 5's declaration names a path, not a
structure.

### Controls

Every decisive control fails as declared at the judged revision: B2, SB, GZ, LP, G1, PR and CV
([evidence/CONTROLS.json](evidence/CONTROLS.json), `all_controls_fail_as_declared` true), and CB's control (C282's construction, without the floor closures) fails as declared at each of the nine whole revisions
of the judged sessions (RESULT-CHECKS.json, `revisions[*].closing.controls.CB`) and at both closing ends at every
configuration of the readiness sequence. The readiness controls are kept as
[evidence/CONTROLS-READINESS.json](evidence/CONTROLS-READINESS.json).

### The views

The Director's reading is [VISUAL-ASSESSMENT.md](VISUAL-ASSESSMENT.md) (observations first, then verdicts;
[evidence/RESULT-VIEWS.json](evidence/RESULT-VIEWS.json)). The rubric's checks 1 to 4 pass: a compact car in every
view, even highlight bands with breaks only at openings and component boundaries, no line or slot at either closing end
in the detail framings (where C282's construction shows its line), and each exercise's pair showing its declared change
and nothing else visible. The images are outside Git (`OntoKin-local/c283/views-judged/`, `closing-judged/`).

### Destinations

[evidence/DESTINATIONS.json](evidence/DESTINATIONS.json), in the required order, on the judged GLB (`3a2d575b…a6a5`):

- **Blender 5.2.5**: extents, identities, material factors, and how the glazing and the lamps show: passed.
- **The offline web viewer** (Three.js): the same four observations, passed; the viewer loaded the delivered GLB.
- **Unreal Engine 5.8.4**, one import through C278's route: the same four observations, passed. Its rear capture shows
  streaks that Blender and the web viewer do not show on the same GLB, as in C280 to C282. The independent reviewer also
  saw, in the same captures, rims that read nearly black, a small dark mark on the body's side ahead of the front arch
  in the three-quarter capture, and on the front bumper's face the same faint vertical banding as on the tail's
  ([evidence/review/VIEW-NOTES.md](evidence/review/VIEW-NOTES.md); finding P6). The editor rewrote the
  project's `DefaultEngine.ini` (`project_unchanged` false), as in C282. No engine physics ran.

The glazing is delivered opaque, as in C282.

### Measures and resources

Every replayed request is within the unchanged limits: the largest counted 98,868 operations against 100,000 (the
replacement of the rear right wheel by `WheelSetDished`; C282's largest was 95,176) and the slowest took 5,059.6 ms
against 30,000 ms. Every revision is within RS: at most 1,375,405 tessellation units (revisions 15 to 17, with plain and dished wheel sets
together; 1,339,304 at the judged revision), 742,732 triangles in a scene,
193,140 in one geometry (the cabin, against 200,000), 16,504,776 bytes of mesh memory and an 18,789,528-byte GLB. The
operation margin of the wheel replacement (about 1.1 %) and the cabin's triangles (3.4 %) are narrow, as the readiness
record noted; neither is a limit change.

### Outputs, regeneration and preservation

- **Outputs.** Every kept output is under `OntoKin-local/c283/`, listed with its size, SHA-256, command and revision in
  [evidence/OUTPUTS.json](evidence/OUTPUTS.json). No binary output is tracked.
- **Regeneration.** `regenerate.py` in a fresh detached checkout at `ea45fdaf` with its own environment reproduces the
  three prepared projects and the judged exterior byte for byte, and the judged views' bindings
  ([evidence/REGENERATE.json](evidence/REGENERATE.json)).
- **C282 at the candidate.** C282's unchanged `regenerate.py --no-views` delivers C282's judged revision with GLB
  `abb80e81…f0bf` and sidecar `ffa460fc…c643`, as R282 records them.
- **Preservation.** C279 to C282's records, every existing example and the limits are unchanged against `9f3fe480`;
  `dependencies = []` at both ([evidence/PRESERVATION.json](evidence/PRESERVATION.json)).

## The non-car task

Session 5 built the enclosure (`instrument-enclosure-fine`), widened it to 300 mm and replaced the upper knob
([evidence/NONCAR.json](evidence/NONCAR.json)). Its six accepted revisions pass T2, the GLB checker, the normal rows,
the Khronos validator and RS: the largest bound is 0.70 mm before the width edit and 0.92 mm after it, against 1.0 mm;
the largest request counted 17,503 operations. A transfer check on one small object; it claims no general support.

## Plan targets and the files that hold them

The plan names some target files that this scope did not create under those names. The task record's `plan_targets`
keeps the plan's names beside the files that hold the evidence:

| Task | The plan's target | The file that holds it |
| --- | --- | --- |
| TASK-019 | READINESS-RUN.json, READINESS-INSPECTIONS.json, READINESS-MEASURES.json, BOUNDARY-CHECKS.json | evidence/READINESS-SEQUENCE.json (the run, the inspections, the measures and CB), READINESS-MESH-MEMORY.json |
| TASK-020 | CLOSING-VIEWS.json | evidence/READINESS-VIEWS.json and the CV rows of READINESS-SEQUENCE.json |
| TASK-021 | NONCAR-READINESS.json | evidence/ENCLOSURE-ASSEMBLY.json and READINESS-SEQUENCE.json |
| TASK-031 | EXTERIOR-CHECKS.json, DEVIATION-BOUNDS.json, MEASURES.json | evidence/RESULT-CHECKS.json (rows, bounds and measures in one record) |
| TASK-032 | EXERCISES.md | evidence/EXERCISES.json; ACCOUNT.md |
| TASK-033 | evidence/VISUAL-ASSESSMENT.md | VISUAL-ASSESSMENT.md, beside the other records |
| TASK-035 | NONCAR.md, NONCAR-CHECKS.json | evidence/NONCAR.json and RESULT-CHECKS.json `enclosure_revisions` |


## Effort

The effort record is [EFFORT.md](EFFORT.md), rendered from [evidence/EFFORT.json](evidence/EFFORT.json). Each entry
was written when its work ended, with its start and end as the session's tool calls observed them; none is
reconstructed from commit times.

| Category | Minutes, as recorded before the independent review |
| --- | ---: |
| `capability`: reusable capability | 13 |
| `preparation`: one object only | 27 |
| `dimension-corrections`: when the object's dimensions change | 0 |
| `model`: the model's execution and recovery, with the freeze and the launches | 24 |
| `validation`: checks, readiness, reviews, records and administration | 440 |
| Total | 504 |

The entries are as the Director classified each piece of work when it ended, and some pieces mixed categories: the
visual measure and the coverage evaluator, which are reusable, were built inside entries recorded as `validation`
(TASK-013, TASK-007), so the `capability` figure understates the reusable work and the `validation` figure holds it.
No dimension change of either object needed a correction (the floor closure binds the bumper's values and follows the
wheelbase and the ground clearance). The reviewers' own times are in their records; the Director copies the result
reviewer's entry when it ends. The time between 08:00Z and 15:39Z on 2026-12-05, while the owner's decision on CV's
measure was awaited, is no entry.

The model's own time is the sessions' 1,164.91 s in all ([ACCOUNT.md](ACCOUNT.md)); the `model` category also holds
the freeze and the launches around them. No category is a measure of productivity, and no ratio between them is
drawn: the Director's work ran beside long runs, so the minutes of one entry are elapsed time, not effort alone.

**What can be reused, and what serves one object.**

| Work of this scope | Reusable for another object | Serves one object |
| --- | --- | --- |
| The seam repair in `ontokin/parametric/backend.py` and its specification | yes: any closed profile with an opening at its first knot | — |
| The boundary check (`checks/boundary_declaration.py`'s measure, CB) | yes: any declared boundary of a delivered GLB and sidecar | the declaration of the car's closing ends |
| The visual line measure (`checks/line_visibility.py`, CV) and its controls | the measure and its synthetic tests: yes | the cameras and paths of the car's closing ends |
| The coverage matrix's builder and evaluator (`checks/coverage.py`) | the evaluator: yes | the matrix's entries are the car's and the enclosure's |
| The deviation bound in the preparation of every object | yes | — |
| The floor closure (`FloorClosure` in the car's generator) | — | the car: it covers the slit that C280's construction leaves |
| The enclosure's 13 by 13 divisions | — | the enclosure |
| The scripted sequence, the result judge, the exercise judge and the declarations | the structure: in part | the car's components, exercises and configurations |

## Limits

- **What was tried.** One car exterior and one small non-car object; one model (`claude-opus-5-5` at effort `medium`
  through Claude Code 2.1.332) in five sessions; one host. The model assembled and edited components whose surfaces
  the host designed.
- **What is not claimed.** No advantage of the approach over another, no destination support beyond the three
  observed imports of one GLB, no exact geometry (the deliveries are tessellations within 1.0 mm of their declared
  surfaces), no release and no general construction of new forms. The non-car task is a transfer check on one small
  object and claims no general support.
- **The views.** About 5 mm a pixel for the whole car and about 0.23 mm a pixel for the closing details; a defect
  smaller than that cannot show. The six whole-car framings of the closing ends decide nothing (the owner's decision
  on M1).
- **Unreal.** One import through C278's route; its rear capture shows streaks that Blender and the web viewer do not
  show on the same GLB, as in C280 to C282. Unreal rewrote the project's `DefaultEngine.ini`, as in C282.
- **Isolation.** The client adds the account's identity to every thread, so isolation of the sessions from it is not
  established (MODEL-SESSIONS.md).
- **Nothing deferred started.** No file of this scope starts the formal comparison, a Boolean kernel, engine physics,
  another destination or another object class.

## C282's records

C282's records keep their bytes ([evidence/PRESERVATION.json](evidence/PRESERVATION.json)). Its missing preparation
times and its missed notice stay as C282's records state them; this scope adds nothing to them.

## Pins

| What | Value |
| --- | --- |
| Base | `9f3fe480` (C282's closing records on main) |
| Freeze and sessions | `97741598` |
| Judged code | `a3121d14` |
| Python | the owner's prepared `.venv` |
| Blender | 5.2.5 (macOS arm64), the pinned executable under `OntoKin-local/tools/` |
| Node | 22, with the committed visual lock |
| Unreal Engine | 5.8.4, C278's route |
| Model and client | `claude-opus-5-5`, effort `medium`; Claude Code `2.1.332 (Claude Code)` |
