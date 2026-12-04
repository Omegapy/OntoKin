# C282 independent review of the complete static exterior

The review record of REQ-034 (TASK-042 of PLAN-20261203-80D8687F), written on 2026-12-04 (America/Denver).
Results in machine form: [REVIEW-RESULTS.json](REVIEW-RESULTS.json). Notes on the views, written first:
[VIEW-NOTES.md](VIEW-NOTES.md).

## Reviewer, candidate and order

- **Reviewer.** A fresh-context Claude Code subagent, model Claude Opus 5.5 (`claude-opus-5-5`, as reported to
  it by its environment), started by the scope's Director for this review. It wrote no file of the candidate
  and has not seen the author's work sessions. It worked in its own worktree (`OntoKin-worktrees/c282-review`,
  branch `work/c282-review`, made at the candidate) with that worktree's own `.venv`, run as
  `.venv/bin/python -B` with macOS's resolved temporary directory. Its large outputs are under
  `OntoKin-local/c282/review/` (outside Git).
- **Inspected commit.** `ee2e32b3213e37f943aeceba9ff2879eb1fc9dc9` (branch `work/c282-static-exterior`);
  base `69b5bbfd`; 63 commits. No file under `ontokin/` or `tools/` changes between `824ae439` (the last
  checkpoint before the judged checks) and the candidate; the product code is unchanged since `30c1c378`.
- **Order.** VIEW-NOTES.md was committed alone in `d15f42b1`, before the reviewer opened
  `evidence/VISUAL-ASSESSMENT.md`, `REPORT.md`, `REQUIREMENTS-AUDIT.md`, `RESULTS.md` or `READINESS.md`.
  VIEW-NOTES.md lists what was read before it (CRITERIA.md, VIEWS.json, parts of EXTERIOR-DESIGN.md and the
  twelve images). This record and REVIEW-RESULTS.json follow together in the next commit on the same branch.
- **Scope of the reviewer's writing.** Only `docs/engineering/stage3-static-exterior-c282/evidence/review/`.
  Every check script was pointed at `OntoKin-local/c282/review/`; the one script that rewrites candidate files
  in place (`checks/result_table.py`) was run and its output compared and restored (`git status` clean before
  the commit). Nothing was pushed or installed, no network was used, no model session or Unreal editor was
  started. The sessions' stores were copied before they were read (car `77e333df…a6ff`, enclosure
  `4090ab34…0fd3`, each identical to its original), and the checks read a mirror of the session directories
  pointing at those copies. The `--full` run in `OntoKin-worktrees/c282-check` was not touched.
- **The criteria record.** CRITERIA.md, CONFIGURATIONS.md, NONCAR-TASK.md and MODEL-SESSIONS.md's declared
  digests (`3b8d9294…`, `09bbe8ec…`, `1210bf31…`, `79689761…`) equal the files at the candidate.

## The rebuild and its byte comparison

Script: `OntoKin-local/c282/review/` `rebuild.py` (record `REBUILD.json`). It reads each accepted revision's
stored source (`sources.raw`) from the store copies and creates a new project from it through the public concise
interface (`AuthoringInterface.create_project(store, name, bundle, outputs=...)`, `accepted()`,
`call("artifact", {"kind": "glb"})`, `call("artifact", {"kind": "semantic"})`, `close()`), three at a time.

| What | Revision | GLB SHA-256 | Sidecar SHA-256 | Against the records |
| --- | --- | --- | --- | --- |
| `evidence/judged-bundle.json` (file `344f44a2…24ec`), delivered twice | `3dc401e0…cfaa` | `abb80e81…f0bf` (18,771,080 bytes) both times | `ffa460fc…c643` both times | byte-identical pair; equal to EXTERIOR-CHECKS.json `s3-paint-red-055` |
| The judged bundle against the store | — | — | — | the bundle parses to exactly the stored source of `3dc401e0…` |
| The 22 accepted revisions of the car (sessions 1 to 4), once each | each equal to its recorded revision | each equal to EXTERIOR-CHECKS.json | each equal to the record | **22 of 22** |
| The 6 accepted revisions of the enclosure (session 5), once each | each equal | each equal to NONCAR-CHECKS.json | each equal | **6 of 6** |

**28 of 28 rebuilt revisions match on revision, GLB and sidecar.** The views bound in VIEWS.json have the
SHA-256 digests it records (twelve images, checked in step B).

**The line of revisions.** In the car store copy the requests table, in sequence order, holds 22 accepted
requests, contiguous from the prepared starting revision `ec6eea48…` (OUTPUTS.json's `starting`): 23 sources
with `accepted_once` 1 (the start and the 22) and one never accepted (the unitless height edit's candidate). The
enclosure store holds 6 accepted requests from `119b4867…` and 7 accepted sources.

**The tool calls, counted again.** From each session's `stream.jsonl` independently of `sessions/session_counts.py`:
37, 40, 36, 16 and 30 calls, 159 in all; 7 answers with `is_error`, of them 3 refusals and 1 `not_found`; every
call answered; every call an adapter tool. This equals SESSIONS.json and ACCOUNT.md.

## The checks the reviewer reran

All from the reviewer's worktree on the store copies, outputs under `OntoKin-local/c282/review/`
(`$R`). Differences were computed field by field (`jdiff.py`), ignoring only `code_revision`, `seconds`,
`wall_seconds` and elapsed times.

| # | Command (from the worktree root) | Result | Differences from the committed record |
| --- | --- | --- | --- |
| 1 | `rebuild.py` (above) | 28 of 28 revisions reproduce revision, GLB and sidecar; the judged bundle twice, byte-identical | none |
| 2 | `C/checks/judged_checks.py --sessions $R/sessions-mirror --output-dir $R/judged/out --tools <the clone's tools> --checks-out $R/judged/EXTERIOR-CHECKS.json --bounds-out $R/judged/DEVIATION-BOUNDS.json --measures-out $R/judged/MEASURES.json --noncar-out $R/judged/NONCAR-CHECKS.json --bundle-out $R/judged/judged-bundle.json --workers 5` (3,644 s; the record's run took 3,111 s) | `passed` true: every row at the nine whole revisions, and DL, ID, RS and the delivery checks (structure, normals, deviation, Khronos, the sidecar naming its GLB) at all 22; largest deviation bound 0.8933 mm (`s4-height-1500mm`) against 1.0 mm; the non-car deliveries fail T2 (3.2822 mm, then 4.3239 mm) | EXTERIOR-CHECKS.json: 18 differences, all `largest_request_elapsed_ms` of the fresh deliveries' timed requests (e.g. the judged revision's 4,433.7 against 4,407.0 ms). DEVIATION-BOUNDS.json: none. NONCAR-CHECKS.json: none. judged-bundle.json: byte-identical. MEASURES.json: 47 timing differences (largest request 4,681.1 ms in the record, 4,743.3 ms here, against a 30,000 ms ceiling) and `result_bytes` of all 28 replays 5 bytes smaller (the replay's answer holds the absolute path of its output directory, and the record's directory name is 5 characters longer; finding A9). Operations equal (largest 95,176 against 100,000); every flag equal |
| 3 | `C/checks/controls.py --output-dir $R/controls --record $R/CONTROLS.json --slot --bundle C/evidence/judged-bundle.json` | B2, SB, GZ, LP, G1 and PR fail as declared and pass unviolated; SL's control fails in the judged framing only (0.257 against 0.091; fresh 0.10 against 0.136), `failed` false; `all_controls_fail_as_declared` false | none apart from `code_revision` |
| 4 | `C/checks/exercises.py --sessions $R/sessions-mirror --output $R/EXERCISES.json` | exercises 1 to 5 pass; structural successes `[1, 2, 4]` | none apart from `code_revision` (the shared defect is finding R2) |
| 5 | `C/checks/noncar.py --sessions $R/sessions-mirror --noncar-checks C/evidence/NONCAR-CHECKS.json --output $R/NONCAR-committed-checks.json` (the reviewer's NONCAR-CHECKS.json equals the record, so this is also the result on the rerun) | construction, width edit and replacement pass; `deliveries` false on T2 | none apart from `code_revision` |
| 6 | `C/checks/slot_visibility.py --bundle complete=… --bundle wheelbase=… --bundle replaced=… --bundle paint=… --bundle height=… --bundle clearance=…` (the bundles exported by run 2) `--output-dir $R/slot --record $R/SLOT-VISIBILITY.json` | SL's candidate passes at all six revisions in both framings, `passed` true | none apart from `code_revision`: all 24 renders byte-identical to the recorded digests |
| 7 | `C/checks/result_table.py` (rewrites `C/RESULTS.md` and `C/evidence/RESULTS.json` in place; compared, then nothing to restore) | the same table | both files byte-identical to the candidate's |
| 8 | the reviewer's count of tool calls from each `stream.jsonl`; the store copies' requests and sources tables | 159 calls; 22 and 6 accepted requests on one line each | none against SESSIONS.json and ACCOUNT.md |
| 9 | `C/checks/slot_visibility.py` on two copies of the judged bundle with the floor-centre knots moved (`OntoKin-local/c282/review/floorslit/`) | below, "The controlled test" | (the reviewer's own test) |
| 10 | a search of `ontokin/` at the candidate for every class, component and parameter name of both projects, and of the product diff since `69b5bbfd` for object-specific literals | REQ-027, below | — |

Not rerun by the reviewer: the ten readiness configurations (READINESS-RUN-3.json), the destinations (Blender's
import check, the web viewer, Unreal), the regeneration in a fresh checkout and `tools/check_local.py`. Run 2
used the clone's `tools/` directory read-only for its installed Khronos validator, as the scripts declare.

## SL, its control and the line at the closing ends

**The control, rerun.** SL's control (the judged source without its two `closure_strip` parts) fails in the
judged framing (mean dip 0.257 against noise 0.091) and does not fail in the fresh framing (0.10 against 0.136),
as CONTROLS.json records. The declared rule (`checks/controls.py`) needs it to fail in both, so
`controls.SL.failed` is false and SL is not a checked row at the judged revision. The reviewer agrees with the
records here: Geometry fails on it (REQUIREMENTS-AUDIT.md, REQ-029).

**What SL cannot see.** SL measures a dark one-pixel column (`dip` = the neighbours' mean minus the pixel) in a
window on the nose's front face of the three-quarter panel. A light line is a negative dip and always passes, and
nothing below the window or on the tail is measured.

**The line the reviewer saw (VIEW-NOTES.md, Openings).** In the front and rear views of every revision a faint
light one-pixel line stands at column 511 on the lower rounding of the nose and the tail, from the closing
section's floor down to the body's lower edge (front-view heights about 145 to 218 mm). Measured in the green
channel over the 16 rows above the body's lower edge (column against its neighbours two pixels away):

| Image | Front: column 511 | Front: other columns | Rear: column 511 | Rear: other columns |
| --- | ---: | ---: | ---: | ---: |
| `complete-views.png` (bound, kept framing, blue) | +1.44 | 0.44 | +1.94 | 0.69 |
| `paint-views.png` (bound, judged revision, red) | +3.94 | 1.12 | +6.84 | 2.47 |
| `clearance-views.png` (bound, its own fresh framing) | +2.41 | 0.78 | +3.94 | 1.44 |
| SL's candidate at `paint`, C281's judged camera | +3.03 | 1.03 | +5.75 | 2.06 |
| SL's candidate at `paint`, fresh framing | +2.72 | 1.16 | +8.69 | 3.00 |

It shows under the judged framing and under a fresh one, and in SL's candidate (with the strips) as well as its control, so it
is not the slot the strips close.

**What it is.** The halves of every body panel meet the centre plane at the floor through the knot
`floor-centre` at `x = 0.3 mm` (C280's construction, unchanged): the delivered GLB's floor-centre vertices of
the hood, cabin, rear quarter and both bumpers stand at `x = ±0.3 mm`, so the underside is open by 0.6 mm along
the centre line. At the nose and the tail the floor rises over the lower rounding (`floor-centre` at
`0.255 mm, 0.5 · ground_clearance + 110 mm` and `+ 120 mm`) to the closing section's floor at 220 mm and 240 mm,
where the closure strip begins. Below the strip the slit narrows from 0.6 to 0.25 mm and faces the front and
rear cameras, and the light ground shows through it.

**The controlled test.** Copies of the judged bundle with only the `floor-centre` knots' `x` changed (27
knots; the closing sections' `closure_gap / 2` kept), rendered by `checks/slot_visibility.py` under the same two
cameras (`OntoKin-local/c282/review/floorslit/`, bundles `e51ec506…` and `583620e8…`):

| Floor-centre `x` (slit) | Front, judged camera | Rear, judged camera | Rear, fresh framing |
| --- | ---: | ---: | ---: |
| 0.13 mm (0.26 mm) | +0.91 | +1.19 | +1.62 |
| 0.3 / 0.255 mm (0.6 mm), as delivered | +3.03 | +5.75 | +8.69 |
| 3 / 2.55 mm (6 mm) | +39.22 | +43.91 | +47.59 |

The line's brightness follows the slit's width at the same column under the same camera: it is the floor-centre
slit, seen through the lower rounding of the closing ends. It is a property of C280's floor construction, not of
this scope's strip. No row of section 4 reads whether it shows: every row passed with it in place.

**Bearing on the verdicts.** The rubric's Openings criterion says "No other opening shows. The closing ends show
no line or slot under the judged framing or a fresh one." A line shows at both closing ends under both. It is
faint (about 1 to 9 grey levels; at 1x the tail's is just visible to the reviewer, at 4x both are clear), but the
criterion has no threshold of visibility, and REQ-009 asks that a favorable camera not decide.
The reviewer's verdict on Openings is therefore **fail (marginal)**, and with it Exterior completeness. A
narrower floor slit (knots at 0.13 mm, accepted by the product) dims it to about one grey level
(+0.9 to +1.2 against noise 0.4 to 0.5); whether that closes the criterion is for the author and the decision,
not for this review.

## The reviewer's reading of the views against VISUAL-ASSESSMENT.md

The reviewer's verdicts were formed in VIEW-NOTES.md before the author's assessment was opened.

| Criterion | Reviewer | Author | Agreement |
| --- | --- | --- | --- |
| Completeness and framing | pass | pass | agree |
| Proportion and recognition | pass | pass | agree |
| Shared boundaries | pass | pass | agree; the front-end and cowl creases are component boundaries for both |
| Openings | **fail (marginal)** | pass, with the SL control finding | **disagree**: the author writes "No line or slot shows on the nose's or the tail's centre line in any view of any revision"; the reviewer sees and measures one at both closing ends in every revision (above; finding R1) |
| Glazing and lamps | pass | pass, with an observation | agree, including the low contrast of the red tail lamps on red paint |
| Highlight continuity | pass | pass | agree |
| Sharp edges | pass | pass | agree. The provisional verdict of VIEW-NOTES.md is confirmed: the judged source declares sharp knots only in the head and tail lamps' profiles and the closure strip's box, none on a body panel; the creases seen are the panel boundaries, the openings' edges and the separate parts' edges, as the author says |
| Materials | pass | pass | agree |
| Before-and-after pairs | pass | pass | agree on the bound Blender pairs. The `compare_with` previews the model made in the sessions (session 3 calls 10, 33 and 36; session 4 call 12) all have `same_camera` true and show the declared changes; there is none for exercise 5. The pairs were judged from the host's renders, not from those previews (finding A6) |

The author's assessment measured the nose's face in the three-quarter view by SL's own window and recorded
the control's weakness at 2,700 mm. That is correct as far as it goes; it does not look below the window or at
the tail, where the line stands.

## The eight areas: the reviewer's verdicts

| Area | Verdict | Evidence the reviewer checked |
| --- | --- | --- |
| Exterior completeness | **fail** | The components exist: the judged revision holds 31 nodes, each with an identity equal to the sidecar's (rerun), every component of CRITERIA.md section 2 added by the model (store read). The views fail the rubric's Openings criterion (above). The other eight criteria pass |
| Geometry | **fail** | Rerun 2: every row passes at the nine whole revisions and the delivery rows at all 22, largest bound 0.8933 mm, identical to the records. But SL's control does not fail as declared in the fresh framing (rerun 3, identical to CONTROLS.json), so SL is not a checked row; no slot render exists at `crown20`, `crown85`, `low`, `high` or 2,600 / 1,450 mm with a 60 mm crown (REQ-009); and at the 13 partial revisions only the delivery rows ran. So the area's condition, every row of section 4 at every accepted revision and configuration, is not shown. The ten readiness configurations were not rerun by the reviewer |
| Preservation | **pass** | Row PR rerun (`checks/exercises.py`): exercises 1 to 5 pass against their declarations on the stored source and the delivered GLB; identical to EXERCISES.json. PR's control fails as declared (CONTROLS.json rerun). PR's control runs on the assembled copy, not the judged revision (finding A1) |
| Agent control | **pass** | Session records and the reviewer's count: 159 calls, all adapter tools; no intervention; every accepted revision on one line from the prepared start; the refusals left the accepted revision unchanged (store copy). Exercises 1, 2 and 4 count toward the two structural successes. EXERCISES.md's account of exercise 5's path is wrong (finding R2); the outcome stands |
| Delivery | **pass** | The reviewer's rebuild: 28 of 28 revisions reproduce their GLB and sidecar; the judged revision twice, byte-identical. Rerun 2: DL and the delivery checks (structure, normals, deviation, Khronos, the sidecar naming its GLB) pass at all 22 car revisions, identical to the records. The destinations (Blender, the web viewer, Unreal 5.8.4) were not rerun by the reviewer; DESTINATIONS.json records them passing, with their losses |
| Resources | **pass** | Rerun 2's MEASURES.json: every replay of the sessions' 28 accepting requests reaches the session's revision; every request within the ceiling (largest 95,176 operations against 100,000, 4,743.3 ms against 30,000 ms); every answer within 16,384 bytes; RS (tessellation and output, fresh delivery requests) passes at all 22. Only timings and the path-length difference of A9 differ from the record |
| Evidence | **pass** | The account lists every session, tool call, error, refusal, retry and the one rejected candidate, and the reviewer's own count agrees. The result table regenerates byte for byte from the evidence (`checks/result_table.py`, both outputs unchanged). Finding R2 is a wrong statement in EXERCISES.md, not a missing event: ACCOUNT.md records the call |
| Review | **pass** | This record: the rebuild matched (28 of 28, judged revision twice), and the decisive checks were rerun (above), with every difference listed |

`accepts` is **false** in REVIEW-RESULTS.json: findings R1 and R2 are mandatory and open. This is not the
stage's outcome; the records already state that Geometry fails and that the non-car task fails T2.

With this record present, `checks/result_table.py` (run, then restored) gives Exterior completeness **fail**
(`visual.exterior_completeness`), Geometry **fail**, Review **fail** (it reads `accepts`) and the other five areas
**pass**. The Review row's outcome follows the gate's rule that the review must accept; the reviewer's own
verdict on the area, that the rebuild and the reruns were done, is the one above.

## The reviewer's reading of REQUIREMENTS-AUDIT.md and REPORT.md

Each line below was checked against the files it cites.

- **REQ-004 (met).** The identity rows and the readiness inspections are as cited. The line says the boundary
  rows "(SB, B1, S1, G1, G2, SI, SL, GZ, LP, B2, T3) pass at the judged revision"; SL passes there, but its
  control does not fail as declared at that revision (REQ-029's line says so; this one does not; finding A3). Its
  last acceptance, "The views show no unintended gap, overlap or shading step there", rests on the author's
  visual verdict, which the audit marks as the author's. With R1 the reviewer cannot confirm "met" for the
  closing ends; the line should stand at least as open until R1 is answered.
- **REQ-009 (not met)** and **REQ-026 (not met).** Correct: no slot renders at `crown20`, `crown85`, `low`,
  `high` or at the 2,600 / 1,450 mm configuration with a 60 mm crown. R1 adds a second reason: the closing
  ends show a line that SL's window does not read.
- **REQ-027 (not met).** Correct: T2 fails at all six enclosure revisions (3.2822 mm, then 4.3239 mm, against
  1.0 mm), reproduced. The review's part of its acceptance (no code path serving only this object or the car):
  a search of `ontokin/` at the candidate for every class, component and parameter name of both projects found
  none, apart from generic words and `Enclosure` in `reach_numeric.py` in its numeric sense; the product diff
  since `69b5bbfd` adds no object-specific literal. The help text of the `materials` topic in
  `ontokin/authoring/registry.py` (lines 244 and 245) names "the car's paint parameter" as an example; that is documentation, not a code
  path, and is already a recorded finding.
- **REQ-029 (not met).** Correct, and reproduced: `controls.SL.failed` false. The line does not say that PR's
  control runs on the assembled copy rather than the judged revision (`pr_subject` in CONTROLS.json; finding A1).
- **REQ-030 (open).** Correct that the area's verdict is the decision's. The reviewer's verdicts are in this
  record; they differ on Openings.
- **REQ-033 (open).** The line names `evidence/review/REVIEW.json`; the table reads
  `evidence/review/REVIEW-RESULTS.json` (finding A4).
- **REQ-034 (open).** Now this record.
- **The other lines.** The met lines REQ-001 to 003, 006, 007, 010, 011, 014 to 019, 023, 025 and 032 cite
  files that exist and say what the line says where the reviewer checked them (the criteria record's digests,
  the session counts, the line of revisions, the deliveries, the measures). The not-met lines 005, 008, 012,
  021, 024 and 031 name a missing record each; the reviewer found none of those records either.
- **REPORT.md.** Its numbers agree with the records and the reruns: 159 calls, 7 errors, 3 refusals, one
  rejected candidate, no intervention; structural successes 1, 2 and 4; the largest request 95,176 operations (4,681.1 ms in its run, 4,743.3 ms in the reviewer's); the largest deviation bound 0.8933 mm; T2 at 3.2822 and 4.3239 mm; SL's control figures. Two statements go
  further than the evidence: "A fresh checkout reproduces every judged delivery and view byte for byte"
  (REGENERATE.json regenerated the judged revision's delivery and views and the four prepared projects, not every
  revision's delivery or the other five revisions' views; finding A5), and the views' summary, which carries the
  assessment's "no line or slot" (R1).

## Findings

### Mandatory

**R1. The closing ends show a line that the visual assessment says does not show.** Where:
`evidence/VISUAL-ASSESSMENT.md`, "The closing ends", "Seen", and the Openings row; REPORT.md's views summary;
REQUIREMENTS-AUDIT.md, REQ-004. The assessment says "No line or slot shows on the nose's or the tail's centre
line in any view of any revision". In the front and rear views of all six revisions, under the kept framing, the
clearance revision's fresh framing and both of SL's cameras, a light one-pixel line stands on the lower rounding
of each closing end, below the closure strip. The reviewer's controlled renders show that it is C280's open
floor-centre slit (0.6 mm, narrowing to 0.25 mm), seen through. It is faint, but the rubric's Openings criterion
("No other opening shows. The closing ends show no line or slot under the judged framing or a fresh one") has
no threshold. To close: the assessment and the report state the line and what it is; the Openings verdict and
Exterior completeness follow the rubric; REQ-004's line is revised accordingly. Whether to narrow the floor slit,
cover it, or carry it as a known limit is the author's and the decision's choice.

**R2. The exercise check drops inspect and state calls, so EXERCISES.md misstates exercise 5's path.** Where:
`checks/exercises.py` (it collects only `instantiate`, `replace`, `edit` and `reconcile` calls, so
`calls_between` cannot hold an `inspect` or a `state`); `evidence/EXERCISES.json`
`exercises[5].refusal.calls_between` = `[]`; EXERCISES.md, finding 3, "The model made no call between the
refusal and the recovery". Session 4's stream shows call 14, an `inspect` of `car.ground_clearance` at the
revision the refusal named (`b6669f75…`), between the refusal (call 13) and the recovery (call 15). ACCOUNT.md
records it correctly. A check that reports a list of calls must list every call, since CRITERIA.md describes
the recovery as `reconcile` (or `state`) then the edit. The outcome does not change: the recovery is against
the current revision, the result is as declared, and exercise 5 does not count toward the two. To close: list
every call in `calls_between`, rerun, and correct finding 3 (the model inspected the value at the named
revision, then sent the edit; neither `reconcile` nor `state`).

### Advisory

**A1. PR's control runs on an assembled copy.** CONTROLS.json `pr_subject`: the PR control's violation is
applied to an assembled copy, not to the judged revision. REQ-029's line and CONTROLS.md do not say so. Worth a
sentence where the control is cited.

**A2. SL reads only dark lines in one window.** `checks/slot_visibility.py`: the candidate passes whenever its
mean dip is negative (a light line), and nothing below the window or at the tail is read. R1's line is light
and outside the window. A later scope's slot measure should read `|dip|`, both closing ends and the lower
rounding.

**A3. REQ-004's line cites SL as passing without its control.** REQUIREMENTS-AUDIT.md, REQ-004: add that SL's
control does not fail as declared at the judged revision (as REQ-029's line says).

**A4. REQ-033's line names the wrong file.** REQUIREMENTS-AUDIT.md, REQ-033: `evidence/review/REVIEW.json`
should be `evidence/review/REVIEW-RESULTS.json`, the file `checks/result_table.py` reads.

**A5. REPORT.md's regeneration sentence says more than REGENERATE.json.** REPORT.md, "Regeneration": "every
judged delivery and view" was regenerated in the fresh checkout only for the judged revision (and the four
prepared projects). The reviewer's rebuild reproduces all 28 deliveries, so the deliveries hold; the views of
the other five revisions were not regenerated by anyone.

**A6. The pairs were judged from the host's renders.** VISUAL-ASSESSMENT.md judges the five pairs from the
Blender images bound in VIEWS.json, which share one camera. The `compare_with` previews the model made are not
used, and exercise 5 has none. Not a defect of the rubric's criterion (it asks for one framing per pair); worth
stating in the assessment.

**A7. Cosmetic: the result table's exercise labels.** `checks/result_table.py` labels exercise rows
`exercises[N]` with the exercise number, while EXERCISES.json's `exercises` is a list indexed from 0.

**A8. `all_controls_fail_as_declared` ignores `unviolated_passes`.** `checks/controls.py`: every control's
unviolated run passes today, so nothing changes; the summary should require both.

**A9. A replay's answer size depends on where the check runs.** MEASURES.json `replays.*.result_bytes`: the
answer holds the absolute path of the replay's output directory, so the reviewer's values are 5 bytes smaller
than the record's for every replay. Every value stays far below 16,384 bytes; the record should say the figure
includes a host path, or measure it without one.
