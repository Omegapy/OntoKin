# C283 independent result review (TASK-041; REQ-027, REQ-015)

## Who, what, where

| Item | Value |
| --- | --- |
| Reviewer | a fresh-context Claude Code subagent, model `claude-opus-5-5`; it wrote no file of the candidate and did not consult the author's reasoning beyond the committed files |
| Inspected commit | `f4281af7e0aac2714bd70cd8952ea37a9f54986b` (`work/c283-geometry-repair`) |
| Worktree and branch | `OntoKin-worktrees/c283-readiness-review`, branch `work/c283-result-review` (created at the inspected commit) |
| Notes on the views | [VIEW-NOTES.md](VIEW-NOTES.md), committed alone in `fc21c6fa5813d6c770ce8f6767268d53b0afefe7` before any of VISUAL-ASSESSMENT.md, RESULT-VIEWS.json, REPORT.md, REQUIREMENTS-AUDIT.md, RESULTS.md or the commit messages after `a3121d14` were read |
| Environment | the worktree's own `.venv` (Python 3.12.13, made by `tools/bootstrap_local.py`), macOS arm64; the pinned Blender 5.2.5 under `OntoKin-local/tools/`; Node 22 (`v22.23.5`); every command with `TMPDIR` resolved (`pwd -P`) |
| Date | 2026-12-05; 20:34:03Z to the end time in REVIEW-RESULTS.json |
| Outputs | `OntoKin-local/c283/review/` (outside Git) |

Not done, as instructed: no push, merge or pull request; no `npm ci`; no `tools/check_local.py --full`; no Unreal start.
The worktree has no `tools/node_modules`, so the one Khronos/Three.js run below used the main clone's installed
`tools/` packages read-only (as the candidate's own `--tools ../OntoKin/tools` does).

## 1. What was rebuilt (REQ-027; T282 REQ-034)

**Every accepted revision, fresh, through the public interface.** A script of the reviewer's
(`rebuild.py`, outside Git) read the five sessions' requests with `checks/result_checks.py`'s own `sessions()` reader
from `OntoKin-local/c283/sessions/`, copied each project's last store, read each accepted revision's stored bundle
(`result_checks.stored`), created a new project from it with `AuthoringInterface.create_project` and fetched the GLB
and the semantic sidecar by handle. Four worker processes. Record: `review/rebuild/REBUILD.json`
(SHA-256 `7a4f0c09…15cb`).

| Compared | Count | Equal |
| --- | ---: | ---: |
| Car revisions: accepted revision id reproduced | 22 | 22 |
| Car revisions: fresh GLB SHA-256 = RESULT-CHECKS.json `revisions[*].judged.glb_sha256` | 22 | 22 |
| Car revisions: fresh GLB = the GLB the session's own store exported | 22 | 22 |
| Car revisions: fresh sidecar = the result run's kept sidecar (`result-2/construction/*` or `result-2/configurations/*`) | 22 | 22 |
| Enclosure revisions: the same four comparisons | 6 × 4 | 6 × 4 |
| Judged revision `paint` (`sha256:6597917a…54cdb7`): GLB `3a2d575b…a6a5` (18,789,528 bytes), sidecar `4a2d08fc…73ff` | 1 | equal to VIEWS.json, DESTINATIONS.json, OUTPUTS.json and the Unreal and destination inputs |
| `evidence/judged-bundle.json` = the store's bundle of the judged revision | 1 | equal |
| OUTPUTS.json: every listed file (path and SHA-256) against `OntoKin-local/c283/` | 1,643 | 1,643 |

**Regeneration.** `regenerate.py --output review/regenerate --no-views`: closed-exterior,
closed-exterior-engineering, instrument-enclosure-fine and the judged exterior all reproduce OUTPUTS.json's revision,
GLB and sidecar (`passed` true). C282's unchanged `regenerate.py --no-views` at the candidate delivers C282's judged
GLB `abb80e81…` and sidecar `ffa460fc…` (`passed` true), as REGENERATE.json records.

**Every accepted request replayed** (`review/replays/REPLAYS.json`, `06ba52c3…518d`): each of the 28 requests from
its base revision under C279's counting harness (`result_checks.replay`), two workers. All 28 reach the session's
revision from the session's base. Counted operations, tessellation units, outcome and both ceiling flags equal the
record in every case; the largest is 98,868 operations (`replace-wrr-dished`), as recorded. Two non-deterministic
fields differ, as expected: elapsed time (largest 4,636.3 ms here against 5,059.6 ms recorded) and `result_bytes`
(+4 bytes in every replay here, +3 in the separate paint replay: the result carries an output path whose length
depends on the working directory). All within 100,000 operations, 30,000 ms and 16,384 bytes.

## 2. The decisive checks, rerun by the reviewer

| Check | Command (from the worktree) | Result | Against the record |
| --- | --- | --- | --- |
| **CB**, candidate | `boundary_declaration.py --wheelbase 2700 --output review/cb/decl-2700.json`; `tools/parametric_boundary_check.py <rebuilt paint GLB> --declaration review/cb/decl-2700.json` | exit 0, passed: closing sections 0.004999943 mm (all four), lower roundings 0.00016 mm (front), 3.5e-15 mm and 1.1e-16 mm (rear); intentional openings 0.6 mm (hood, cabin, rear quarter) and 0.0 mm (bumpers' underside) reported, not judged | every number equal to RESULT-CHECKS.json `revisions[paint].rows.CB`; the declaration equals BOUNDARIES.json's `2700` entry and the one `readiness_sequence.closing` writes |
| **CB's control**, C282's construction (floor closures removed) | the same tool on the control delivered by `readiness_sequence.closing` (GLB `d8f40363…09b1`) | exit 1: every lower rounding 0.599972 mm, failing at both ends; closing sections 0.005 mm | equal to `revisions[paint].closing.controls.CB`; control GLB and revision equal to the record's |
| CB on the open exterior | the same tool (GLB `f096c290…dbf`) | exit 1: closing sections 0.26 mm, lower roundings 0.599972 mm | — (reported for completeness) |
| **CV**, fresh render | `readiness_sequence.closing("paint-review", judged-bundle.json, …)` with the revision's own configuration: three deliveries, nine views each, pinned Blender 5.2.5 | set `passed`: detail-front candidate −0.43 (threshold 1.51), controls 91.13; detail-rear 0.32 (1.35), controls 97.46; detail-three-quarter −0.39 (1.0), C282 −11.91, open −21.07. Whole-car: kept/fresh three-quarter inconclusive (decide nothing) | every statistic and threshold of all 27 measures equal to CLOSING-VIEWS-JUDGED.json `sets.paint` exactly (the PNG bytes differ, the pixels' measures do not); Blender's import check passed (25 objects, 0.0 m) |
| **CV**, kept images | `closing_views.py --measure-only --output-dir review/kept-copy` on a copy of `closing-judged/` | `passed`, same verdicts | every statistic and threshold equal to the record exactly |
| **T2**, judged revision | `tools/parametric_deviation_bound.py <rebuilt paint sidecar> --glb <rebuilt paint GLB>` | passed, 36 regions, largest 0.8805168 mm | equal to `revisions[paint].rows.T2.largest_bound_m` |
| T2, enclosure | the same tool on the six rebuilt enclosure deliveries | passed: 0.70 mm (00 to 03), 0.9219 mm (04, 05) | equal to `enclosure_revisions[*].rows.T2` |
| **All 27 rows at the judged revision** | `configurations.judge_config` and `readiness_sequence.config_rows` on the store's bundle, with the reviewer's replay and closing run (reviewer's driver `judge_paint.py`) | 26 rows passed; DL read failed on two defects of the reviewer's driver, not of the candidate: the building store's digest was passed with a `sha256:` prefix (the rebuild above shows the fresh GLB equals the store's), and the worktree has no `tools/node_modules`. Run directly: C277's `verify_three.mjs` with the main clone's packages on the rebuilt GLB: validator 2.0.0-dev.3.10, 0 errors, 0 warnings, 36 meshes loaded | every value of the 26 rows equal to `revisions[paint].rows`; DL equal once the two driver defects are removed |
| **Exercises** | `checks/exercises.py --sessions OntoKin-local/c283/sessions --output review/EXERCISES.json` | all five passed; structural successes [1, 2, 4] | identical to evidence/EXERCISES.json except `code_revision` and `wall_seconds` |
| **Controls** | `checks/controls.py --bundle evidence/judged-bundle.json --views OntoKin-local/c283/closing-judged/CLOSING-VIEWS.json --set paint` | B2, SB, GZ, LP, G1, PR and CV: unviolated passes, violated fails; `all_controls_fail_as_declared` true | identical to evidence/CONTROLS.json except `code_revision` and `seconds`; `bundle_sha256` and the base delivery (`3a2d575b…`, `4a2d08fc…`) equal |
| **Matrix**, second evaluation | `checks/coverage.py --evaluate result --output review/COVERAGE-JUDGED.json` | `passed`: 64 entries, 44 passed, 20 not applicable | byte-identical to evidence/COVERAGE-JUDGED.json (`06085dc4…9d45`) |
| Matrix, build | `checks/coverage.py --check` | "COVERAGE.json is the build's" | — |
| **Freeze** | `checks/freeze_record.py --check` | `unchanged` false, `every_change_has_its_decision` true; 7 files differ | equal to FREEZE-CHECK.json's list; each decision compared with OWNER-DECISIONS.md below |
| Result table | `checks/result_table.py` | writes RESULTS.md and evidence/RESULTS.json | byte-identical to the committed files (`aac53a62…`, `6cf737f7…`) |
| Documentation verifier and workflow check | `verify_reorganization.py`; `tools/chat_workflow.py check` | 29 sources, no failure; 27 tasks passed | — |

**The freeze check against OWNER-DECISIONS.md.** `checks/exercises.py`: the decision of about 17:22Z ("Match by
class"), present. `checks/result_checks.py` and `checks/test_result_checks.py`: the decision of about 18:23Z ("Fix
both, rerun"), present; both changes are the two that decision names (placed wheel names in `follow()`; the loaded
program for the enclosure's resources). `checks/freeze_record.py`: both decisions' "Permits" column names
"`freeze_record.py --check` names the change with this decision", so the change is within them; note that the
`--check` table that names each decision (`DECIDED`) lives in the changed script, so the comparison above was made by
hand. `checks/write_outputs.py`, `write_revisions.py`, `result_table.py`: added after the sessions with no owner
decision; each writes a record from committed evidence and adds no criterion, row, threshold, configuration or budget
(read), so CRITERIA.md's rule is not engaged. No criterion file, matrix, declaration, bundle or session tool differs
from the freeze.

**The sessions.** From each raw `stream.jsonl`: 36, 47, 28, 13 and 33 tool calls (157); every call answered; 4
error answers (three `service_error`, one `result_too_large`), 2 refusals (session 4), 28 accepted requests (22 car,
6 enclosure); model `claude-opus-5-5`, Claude Code 2.1.332, 13 tools, all of the session's one MCP server; output and
cache-read tokens equal ACCOUNT.md's. Every session's `given.json` names revision `97741598` (committed 16:50:05Z,
first session 16:50:19Z) and the served hash `f3172cca…1f86`, equal to FREEZE.json. The archive
`c283-sessions.tar.gz` has SHA-256 `150653ee…5093`, as recorded.

## 3. REQ-015: the product code

Searched under `ontokin/` (whole-word, `*.py`, `*.json`, `*.md`, `*.ok`, `*.txt`): 193 names, every class, object,
part, parameter, curve, section and stable identifier of `examples/authoring/closed-exterior`,
`closed-exterior-engineering` and `instrument-enclosure-fine`, and the names the objects assign (`wheelbase`,
`overall_height`, `CarExterior`, `knob_upper_pointer`, …). Hits: 33 names, every one a generic word of the language
or of other subsystems (`width`, `height`, `offset`, `side`, `end`, `case`, `paint`, …), a comment (`closing` in
`backend.py`'s seam comment; `outer_radius` in a C2xx comment), or help text (`ontokin/authoring/registry.py`: the
material set's help names "the car's paint parameter", and an inspect example names `wheel_tire.tire.outer_radius`;
`ontokin/parametric/catalog.py`: help examples `knot("crown", …)`, `revolve("tire", …)`). No car- or enclosure-specific
name selects a code path. The diff of `ontokin/` from `9f3fe480` to the candidate is the seam repair alone
(`ontokin/parametric/backend.py`, +6 −1): the seam is built only over spans where both the first and the last
segment's patches exist. It names no object and applies to any closed profile. `dependencies = []` in
`pyproject.toml`. **No code path serves only one of the objects.**

## 4. The records read against the evidence

Read: REPORT.md, REQUIREMENTS-AUDIT.md (line by line), RESULTS.md (rebuilt byte for byte), ACCOUNT.md,
OWNER-DECISIONS.md, READINESS.md (its claims spot-checked: 98,870 operations; 1,339,304 tessellation units in
readiness), CHECKS.json, DESTINATIONS.json, PRESERVATION.json, REGENERATE.json, OUTPUTS.json, EFFORT.json,
VISUAL-ASSESSMENT.md.

Numbers confirmed: 22 car and 6 enclosure revisions; 13 partial (0–12), 9 whole (13–21); GZ from 5, LP from 6, T3
and B2 from 8; largest operations 98,868 and slowest 5,059.6 ms (recorded run); 742,732 triangles; 193,140 in the
cabin; 16,504,776 bytes of mesh memory; 18,789,528-byte GLB; largest car bound 0.8933 mm; enclosure 0.70 and
0.92 mm; 17,503 operations; CB 0.005 mm at the nine whole revisions, and CB's control passing (failing as declared)
at all nine (`revisions[*].closing.controls.CB`); session seconds sum 1,164.91; effort totals 13, 27, 0, 24, 440
(503.7) minutes; matrix 580 entries, 33 not applicable, 491 + 33 readiness, 44 + 20 result.

Differences and gaps are the findings in section 6. The REQUIREMENTS-AUDIT's verdicts are supported line by line
except where P2 names it (REQ-019's count of changed scripts). The limits of REQ-034 hold: no claim of advantage,
exact geometry, release or destination support beyond the three observed imports was found.

**The Director's reading against mine.** VISUAL-ASSESSMENT.md agrees with VIEW-NOTES.md on every observation that
both make, including the Unreal streaks beside the right tail lamp. My notes add: the soft "frown" shading of the
lower rounding in the front and rear views (shape, not a line), the faint vertical banding of the bumper faces and
the near-black rims in Unreal, and a small dark mark ahead of the front arch in Unreal's three-quarter capture
(P6).

## 5. Verdicts

### The eight areas (CRITERIA.md section 1)

| Area | Verdict | Reasons |
| --- | --- | --- |
| Exterior completeness | **pass** | Every component of section 2 stands at the judged revision, each placed by an accepted `instantiate` of the model in sessions 1 and 2 (store read; tasks.1); my reading of the views meets the rubric's checks 1 to 3 (VIEW-NOTES.md). |
| Geometry | **pass** | All 22 car revisions rebuild to the recorded GLBs; at the judged revision every row's values reproduce (26 rows directly, DL with the two driver defects removed); CB 0.005 mm with its control failing at both ends; CV passes in the three detail framings, fresh and re-measured, with both controls showing a line; T2 0.8805 mm; every decisive control fails as declared. The other revisions and the readiness configurations rest on the record, whose GLBs I reproduced but whose rows I did not all recompute. |
| Preservation | **pass** | exercises.py reproduces EXERCISES.json: all five pass, PR against the declarations; PR's control fails. The judge's part-name matching is the owner's decision; the frozen judge failed only on the model's name `glazing` for `SideGlazing` (EXERCISES-FROZEN-JUDGE.json), and the glazing changed exactly where `side_glazing` is declared to. The views' pairs show only the declared changes. |
| Agent control | **pass** | 157 calls, all of the adapter's tools, none of the client's own; no intervention; each accepted revision is a model's request that replays to the same revision; one interface hash in all five sessions; within every ceiling. |
| Delivery | **pass** | Fresh deliveries are byte-identical to the session stores' and to the records; the regeneration reproduces the four projects; Khronos 0 errors; Blender's import check 0.0 m; the destinations record extents, identities, factors and how glazing and lamps show, with Unreal's streaks reported (P6 adds observations). |
| Resources | **pass** | Every replay within 100,000 operations, 30,000 ms and 16,384 bytes; every revision within RS (largest tessellation 1,375,405 units against 4,000,000; P1 corrects the report's figure); no limit raised (PRESERVATION.json). |
| Evidence | **pass** | The raw records give the account's counts; the archive's digest holds; OUTPUTS.json matches 1,643 files; the result table and the matrix's second evaluation are reproduced byte for byte. The report's misstatements (P1, P2) are prose errors, not missing evidence. |
| Review | **pass** | This review: own worktree and environment; notes on the views committed first; the delivered result rebuilt; CB, CV, T2, the exercises, the controls, the matrix script, the freeze check and the result table rerun; every differing number reported. |

### The resume condition (C282's DECISION.md)

| Part | Verdict | Reason |
| --- | --- | --- |
| The model constructs the static car | **held** | Sessions 1 and 2: the model's 14 accepted construction requests (car revisions 0 to 13; REPORT.md counts 14 `instantiate` actions) give the complete exterior, every row passing; each replays and rebuilds here. It is constrained authoring: the model placed and bound the host's components and designed no surface (REPORT.md says so). |
| At least two meaningful edits preserve unrelated parts | **held** | Exercises 1 (wheelbase), 2 (four replacements) and 4 (height, after the refused unitless edit) pass with PR; rerun here. |
| The non-car task | **held** | Session 5: construction, width edit and replacement pass (NONCAR.json; task 7); the six revisions rebuild and stay within 1.0 mm (0.92 mm). A transfer check on one small object. |
| A stable interface | **held** | One frozen interface (`ontokin.author/0.2`, served hash `f3172cca…1f86`) served all five sessions; its code did not change after the freeze (`ontokin/` unchanged since `a3121d14`; the only product change precedes the freeze). |

## 6. Findings

| ID | Severity | File | Finding and exact correction |
| --- | --- | --- | --- |
| P1 | mandatory | REPORT.md, "Measures and resources" | "Every revision is within RS: at most 1,339,304 tessellation units" is contradicted by RESULT-CHECKS.json: revisions 15, 16 and 17 (`replace-wfl-dished`, `replace-wfr-dished`, `replace-wrl-dished`, mixed wheel sets) have 1,375,405 units (and 16,504,776 bytes of mesh memory, which the sentence does give). Correct it to "at most 1,375,405 tessellation units (revisions 15 to 17, with plain and dished wheel sets together; 1,339,304 at the judged revision)". |
| P2 | mandatory | REPORT.md, "Changes after the sessions"; REQUIREMENTS-AUDIT.md, REQ-019 line 3 | Both say two frozen check scripts changed after the sessions. FREEZE-CHECK.json (and my `freeze_record.py --check`) lists four frozen scripts changed: `checks/exercises.py`, `checks/result_checks.py`, `checks/test_result_checks.py` and `checks/freeze_record.py`, plus three record writers added (`write_outputs.py`, `write_revisions.py`, `result_table.py`). Correct both to name the four changed files with the decision that covers each (the 17:22Z decision; the 18:23Z decision for `result_checks.py` and its test; both decisions' "`freeze_record.py --check` names the change" for `freeze_record.py`) and the three added writers as having no owner decision because they add no criterion. |
| P3 | advisory | REPORT.md, "Delivery and the numerical rows" | "0.8933 mm (revision 21, ground clearance 150 mm)": revisions 20 and 21 both read 0.8932866 mm. Say "revisions 20 and 21". |
| P4 | advisory | REPORT.md, "Delivery and the numerical rows" | "every judged GLB equals run 1's" holds for the 22 car revisions; run 1 recorded no GLB for the six enclosure revisions (inconclusive). Say "every judged car GLB"; the enclosure's GLBs are reproduced by this review against run 2 and the session store. |
| P5 | advisory | COVERAGE.json `control/CB`; RESULTS.md, Geometry | Both read CB's control from the readiness configuration `ex3`, not from the judged revision, while REQ-023 asks for each control at the judged revision. The evidence exists and passes (`RESULT-CHECKS.json revisions[*].closing.controls.CB` at all nine whole revisions; reproduced here). Cite it in RESULTS.md and REPORT.md's "Controls" (and, in a later scope, point the matrix entry at it). |
| P6 | advisory | evidence/DESTINATIONS.json `unreal.glazing_and_lamps.observed`; REPORT.md "Destinations" | Unreal's captures also show the rims nearly black (chrome with no environment) and a small dark mark on the body side just ahead of the front arch in the three-quarter capture; the faint vertical banding is recorded only for the tail's face, but the front face shows it too. Add them to the observations. |
| P7 | advisory | VISUAL-ASSESSMENT.md, check 4; evidence/VIEWS.json | CRITERIA.md section 3 says each pair "is one `preview` with `compare_with`". The judged pairs are separate renders under one stored camera, which meets the purpose (one camera and scale) but not the wording. Say so where the pairs are described. |
| P8 | advisory | checks/freeze_record.py | `--check` takes each change's justification from a table inside the changed script, so a reader must compare it with OWNER-DECISIONS.md by hand (done here: they agree). Keep the decision table in a file of the freeze or the decision record in a later scope. |
| P9 | advisory | evidence/COVERAGE-JUDGED.json; RESULTS.md | In the second evaluation 20 wildcard entries (for example `result/revisions/T1`, `T3`, `T7`, `T10`, `E1`, each over 22 revisions) read "not applicable": a wildcard takes the worst state of its matches, and the partial revisions are not applicable, so the entry hides that the row passed at every whole revision. The records disclose it and RESULTS.md "Where each row ran" compensates; no correction is required now. In a later scope, evaluate such entries over the revisions where the row applies. |

**Open mandatory findings:** P1, P2.

## 7. Acceptance

**accepts: false.** The rebuilt result and the rerun decisive checks reproduce the recorded result: every number
compared is equal, apart from elapsed times, a path-dependent result size and two defects of my own driver, each
explained above. All eight areas pass in my judgment and all four parts of the resume condition hold. The records
still state two things the evidence does not support (P1, P2). Once both are corrected and the changed parts are read
again, nothing in this review stands against acceptance. "accepts" is about the records stating the result
faithfully; it is not a claim that stage 3's gate passes, which is the decision's (REQ-029).
