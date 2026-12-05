# C283 decision: stage 3's gate passes, and comparison readiness is reached

The one decision record of C283 (TASK-042; REQ-029, with REQ-027 and REQ-015). It was written on 2026-12-05
(America/Denver) by the scope's Director, a Claude Code session (`claude-opus-5-5`). It rests on:

- the result table ([RESULTS.md](RESULTS.md));
- the report ([REPORT.md](REPORT.md));
- the requirements audit ([REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md));
- the required checks ([evidence/CHECKS.json](evidence/CHECKS.json));
- the independent result review ([evidence/review/](evidence/review/)).

## The decision

**Stage 3's gate passes, and comparison readiness is reached.** Every area of CRITERIA.md section 1 passes, by the
Director and by the independent reviewer separately. The review rebuilt and reran the result and accepts the records.
All four parts of the resume condition hold. The outcome is the first of REQ-029's three: stage 3 and the non-car
condition pass.

The review's path to acceptance:

- the first reading ([evidence/review/REVIEW.md](evidence/review/REVIEW.md), on `f4281af7`) passed all eight areas and
  found P1 to P9, two of them mandatory (P1, P2: two statements of the report and the audit);
- the Director's answer ([evidence/review/RESPONSE.md](evidence/review/RESPONSE.md), `142ec3f0`) corrected them;
- the second reading ([evidence/review/REVIEW-2.md](evidence/review/REVIEW-2.md), `28778237`, on `142ec3f0`) closed P1 to P7, recorded P8 and P9 for a later scope, found nothing new, and accepts (REVIEW-2-RESULTS.json: `accepts` true, no mandatory finding open);
- the third reading ([evidence/review/REVIEW-3.md](evidence/review/REVIEW-3.md), `65751e0f`) read this record and the
  changes after the second reading, and accepts with no mandatory finding open; its advisory findings P10 to P12 are
  corrected here (RESPONSE.md, "After the third reading").

Acceptance means that the records state the result faithfully. The gate's pass rests on the areas, and the review's
acceptance is one of its conditions (REQ-029).

What the pass covers is stated in [REPORT.md](REPORT.md), "Limits":
- one car exterior and one small non-car object;
- one model (`claude-opus-5-5`) in five sessions, on one host;
- the model assembled and edited the host's prepared components through the public interface and designed no surface.

It is not a claim of general authoring support, of any untested destination, or of an advantage over another workflow.

## The eight areas

The Director's verdicts rest on the evidence named. The reviewer's are from
[evidence/review/REVIEW.md](evidence/review/REVIEW.md), section 5, and confirmed in the second and third readings ([evidence/review/REVIEW-2-RESULTS.json](evidence/review/REVIEW-2-RESULTS.json), [REVIEW-3-RESULTS.json](evidence/review/REVIEW-3-RESULTS.json)).

| Area | Director | Reviewer | Evidence |
| --- | --- | --- | --- |
| Exterior completeness | **pass** | **pass** | Every component of section 2 stands at the judged revision (`paint`, `6597917a`): 5 panels, 3 glazing, 2 lamps, 4 wheels, each placed by an accepted `instantiate` of the model in sessions 1 and 2 ([evidence/RESULT-CHECKS.json](evidence/RESULT-CHECKS.json) `tasks.1`). The rubric's checks 1 to 3 pass in both readings ([VISUAL-ASSESSMENT.md](VISUAL-ASSESSMENT.md); [evidence/review/VIEW-NOTES.md](evidence/review/VIEW-NOTES.md)). No line or slot shows at either closing end in the detail framings, where C282's construction shows its line |
| Geometry | **pass** | **pass** | Every row passes at every accepted car revision where it applies, and at the eleven readiness configurations. The largest deviation bound is 0.8933 mm against 1.0 mm. CB closes both ends to 0.005 mm against 0.01 mm. CV passes in the three detail framings with both controls detected. Every decisive control (B2, SB, GZ, LP, G1, PR, CV, and CB at the nine whole revisions) fails as declared ([evidence/CONTROLS.json](evidence/CONTROLS.json); CB's at the nine whole revisions in RESULT-CHECKS.json `revisions[*].closing.controls.CB`). The reviewer reproduced CB, CV, T2 and the controls at the judged revision |
| Preservation | **pass** | **pass** | Row PR after each of the five exercises against its declaration ([evidence/EXERCISES.json](evidence/EXERCISES.json)); PR's control fails. The judge matches parts by component class under the owner's decision; the frozen judge failed only on the part's name ([evidence/EXERCISES-FROZEN-JUDGE.json](evidence/EXERCISES-FROZEN-JUDGE.json)). Rerun by the reviewer with the same outcomes |
| Agent control | **pass** | **pass** | 157 tool calls in five sessions, every one an adapter call. No intervention and no manual repair. One interface in every session, and each within its ceilings ([evidence/SESSIONS.json](evidence/SESSIONS.json)). Five of the six authorized sessions used |
| Delivery | **pass** | **pass** | Each accepted revision delivered fresh. The reviewer rebuilt 22 of 22 car revisions and 6 of 6 enclosure revisions, each equal by SHA-256 to the record and the store. The regeneration in a fresh checkout reproduces the four projects ([evidence/REGENERATE.json](evidence/REGENERATE.json)). Blender 5.2.5, the web viewer and Unreal 5.8.4 record the extents, identities, material factors and how the glazing and lamps show ([evidence/DESTINATIONS.json](evidence/DESTINATIONS.json)). Unreal's captures show streaks and banding that the other two do not show on the same GLB (REPORT.md, "Destinations") |
| Resources | **pass** | **pass** | Every replayed request within the unchanged limits: the largest is 98,868 operations against 100,000, the slowest 5,059.6 ms against 30,000 ms. Every revision within RS: at most 1,375,405 tessellation units; the cabin has 193,140 triangles against 200,000. No limit raised ([evidence/PRESERVATION.json](evidence/PRESERVATION.json)) |
| Evidence | **pass** | **pass** | The account lists every session, call, error (4), refusal (2) and rejected candidate (1) ([ACCOUNT.md](ACCOUNT.md); SESSIONS.json). The archive's digest holds. [evidence/OUTPUTS.json](evidence/OUTPUTS.json) lists every kept output: the reviewer matched each of its 1,643 entries at `f4281af7` and, after it was written again, recomputed the whole `review/` (293 files) and `checks/` (22,472 files) listings. The result table and the matrix's second evaluation reproduce byte for byte |
| Review | **pass** | **pass** | A fresh-context reviewer, in its own worktree and environment, committed its notes on the views first (`fc21c6fa`). It then rebuilt the delivered result and reran CB, CV, T2, the exercises, the controls, the matrix, the freeze check and the result table. Every number that differed is reported. Its first record did not accept (P1 and P2 mandatory); the second reading closed both and accepts, and the third, of this record, accepts |

## The resume condition

C282's DECISION.md, "The resume condition", names four parts.

| Part | Director | Reviewer | Evidence |
| --- | --- | --- | --- |
| The model constructs the static car | **held** | **held** | In sessions 1 and 2 the model built the complete exterior from a starting project that holds no placed part, with 14 accepted construction requests, every row passing (`tasks.1`). This is constrained authoring: the model placed and bound the host's components and designed no surface |
| At least two meaningful edits preserving unrelated parts | **held** | **held** | Three structural successes, exercises 1, 2 and 4, each with PR (below) |
| The non-car task | **held** | **held** | In session 5 the model built the instrument enclosure, widened it and replaced a knob. Each of the six revisions stays within 1.0 mm (0.70 mm, then 0.92 mm after the width edit) ([evidence/NONCAR.json](evidence/NONCAR.json); `tasks.7`). It is a transfer check on one small object |
| A stable interface | **held** | **held** | One interface, `ontokin.author/0.2`, in all five sessions: served hash `sha256:f3172cca…1f86` and code hash `sha256:4ff2b7fd…b75a` equal in each. `ontokin/` did not change after the freeze |

Comparison readiness needs the gate and all four parts. It is **reached**.

## The edits of the sequence

From [evidence/EXERCISES.json](evidence/EXERCISES.json), judged from the store and the delivered GLBs, with each
revision's rows in [evidence/RESULT-CHECKS.json](evidence/RESULT-CHECKS.json) (`tasks` 2 to 6):

| # | Edit | Revisions | Outcome | Counts toward the two |
| --- | --- | --- | --- | --- |
| 1 | Dependent dimension change: `wheelbase` 2.6 → 2.7 m | `74af3150` → `40520d95` | passed; the declared dependents follow (the front components, the cabin, the glazing and the front wheels), and the declared must-stay parts are unchanged | yes: a declared dependency |
| 2 | Component replacement: the four wheel sets by `WheelSetDished` | `40520d95` → `1c0a16f7` | passed; each old wheel ends and each successor has its own identity; the body, the glazing and the lamps are unchanged | yes: component structure |
| 3 | Localized appearance change: the paint to red | `1c0a16f7` → `6597917a` | passed; the painted panels change only their material; the glazing, the lamps and the wheels are unchanged | no: one value, no dependent change |
| 4 | Invalid edit and recovery: a unitless height refused (`OKL-E-UNIT`, session 4, call 4), then 1,500 mm | `6597917a` → `29db844c` | passed; the refusal left the accepted revision unchanged; the height's dependents follow | yes: a declared dependency |
| 5 | Stale revision and recovery: refused (`OKL-E-REVISION`, session 4, call 11), then the clearance against the named revision | `29db844c` → `51957683` | passed | no: the declaration names its path, not a structure |

Three successful edits exercised a declared dependency or component structure: 1, 2 and 4
(EXERCISES.json `structural_successes`). The exercise judge matched parts by component class under the owner's decision
of 2026-12-05 ([OWNER-DECISIONS.md](OWNER-DECISIONS.md), "The exercise judge's part names"). The frozen judge's
record is kept: [evidence/EXERCISES-FROZEN-JUDGE.json](evidence/EXERCISES-FROZEN-JUDGE.json), in which all five
failed only on the name of the `SideGlazing` part.

## The criteria, the scripts and the interface after the sessions

[evidence/FREEZE-CHECK.json](evidence/FREEZE-CHECK.json) is `checks/freeze_record.py --check` against the record of
[MODEL-SESSIONS.md](MODEL-SESSIONS.md), "The freeze" ([evidence/FREEZE.json](evidence/FREEZE.json)). The criteria
record, the matrix, the declarations and the configurations are unchanged. Seven script files differ, and each change
has its decision (`every_change_has_its_decision` true):

| File | Change | Decision |
| --- | --- | --- |
| `checks/exercises.py` | parts matched by component class | the owner's, about 17:22Z on 2026-12-05: "Match by class"; the frozen judge's record is EXERCISES-FROZEN-JUDGE.json |
| `checks/result_checks.py`, `checks/test_result_checks.py` | the wheels' names after the replacement; the enclosure's bundle loaded for RS | the owner's, about 18:23Z on 2026-12-05: "Fix both, rerun"; the first run's record is RESULT-CHECKS-RUN-1.json |
| `checks/freeze_record.py` | `--check` names each change with its decision | the two decisions above, which ask for it; `--write` and FREEZE.json are unchanged |
| `checks/result_table.py`, `checks/write_outputs.py`, `checks/write_revisions.py` | added after the sessions | writers of records from committed evidence; none adds a criterion, row, threshold, configuration or budget |

Both judge corrections failed safe: each frozen judge reported a failure or an inconclusive result, never a pass, where its own measure passed. No criterion,
tolerance, threshold, limit or rule was added, removed or loosened after the first judged session. The interface's
hashes are the same in all five sessions (served `sha256:f3172cca…1f86`, code `sha256:4ff2b7fd…b75a`;
[evidence/SESSIONS.json](evidence/SESSIONS.json)), so no interface change arises.

## Repairs for one object or check, C282's and this scope's

REQ-029 and REQ-015 ask for every repair made for one particular object or check, each as a repair of the product, of a
check or of one prepared object, with its cause.

**C282's** (C282's DECISION.md, "Repairs for one object or task"):

| Repair | Kind | Object | Cause |
| --- | --- | --- | --- |
| The cabin's section divisions 29 → 37 | one prepared object | the car | the cabin's deviation bound over 1.0 mm |
| Rounding sections at the nose and tail; equal x at the closing knots | one prepared object | the car | O2's sag at the closing ends; a first attempt failed Blender's 0.1° import check |
| Eleven side-glazing points; the rear glazing past the opening's edge | one prepared object | the car | GZ: the glazing cut into the panel or left edge vertices uncovered |
| The tail lamps 30 mm inside the tail | one prepared object | the car | the lamps' rims outside the car's length |
| `knotwise` joints at the case's uneven stations; the case's profile starting at its back | one prepared object | the enclosure | folded triangles; the seam defect (repaired here, below) |
| SL's window inside the face; SL over all window rows | a check, for the car's nose | row SL | the face's top edge in the window; the control's weakness (SL is replaced here) |
| DEC-016's narrow repair: the candidate's compilation handed to the identity comparison | the product, general | every edit | the wheelbase edit counted 113,186 operations against 100,000 |

**This scope's:**

| Repair | Kind | Object | Cause | Where |
| --- | --- | --- | --- | --- |
| The seam: the loft's seam collected only from patches that exist | the product, general (`ontokin/parametric/backend.py`) | any closed profile with an opening at its first knot | `KeyError` → `OKA-E-INTERNAL` for an opening that the validation admits | SEAM-REPAIR.md |
| The floor closure: a loft over each bumper's last four sections between the halves' floor-centre iso-curves | one prepared object | the car | C280's 0.6 mm floor-centre slit at both closing ends, C282's blocker 1; it costs about 3,100 operations per request | CLOSING-REPAIR.md |
| The case at 13 by 13 divisions | one prepared object | the enclosure | its deviation bound 3.28 mm (4.32 mm widened) against 1.0 mm, C282's blocker 3 | NONCAR-TASK.md |
| The boundary check CB, from declared boundaries | a check, general | any declared boundary | row SL could not show that it discriminates (C282's blocker 2); no check read the opening's geometry | CRITERIA.md section 8 |
| The visual measure CV: lines of either sign, the controls' detection, then the two-sided contrast | a check, general in its measure; its cameras and path are the car's | the car's closing ends | SL detected dark lines only; the open slit shows bright; a silhouette step edge read as a line at `ex5` (the owner's decision) | CLOSING-REPAIR.md, READINESS.md |
| The deviation bound in the preparation's own sequence | a check, general | every prepared object | C282's enclosure assembly ran the GLB checker but not T2 | REQ-014; READINESS.md |
| The readiness sequence's three defects (LP's lamp count, B2's early declaration, the views' directory) and the record's two (a `sha256:` prefix, dotted keys) | checks of this scope | the car's sequence | found by the smoke run and by reading the first assembly | READINESS.md |
| The exercise judge's part names (by component class) | a check, after the sessions | the car's exercises | the model named the `SideGlazing` part `glazing` (the owner's decision) | OWNER-DECISIONS.md |
| The result judge's wheel names and the enclosure's loaded bundle | a check, after the sessions | the car's replacements; the enclosure's RS | two defects of the judge (the owner's decision) | OWNER-DECISIONS.md |

## The outcome

**The first outcome applies: stage 3 and the non-car condition pass.** Every area passes for the Director and the
reviewer, the review accepts, and all four parts of the resume condition hold. The reasons against the other two
follow. The third is weighed with the evidence that could point to it, because REQ-029 selects it whenever the evidence
shows it.

**Why not the second (a specific local defect remains, with a demonstrated bounded repair).** No defect is open:
- every row passes at every accepted revision where it applies;
- every decisive control fails as declared;
- every destination records its observations;
- none of the review's findings concerns the geometry, the delivered files or the model's work.

Two margins are narrow, and they are reasons to watch, not defects. The wheel replacement's largest request counts
98,868 operations, 1.1 % under 100,000. The cabin's 193,140 triangles are 3.4 % under 200,000. Neither limit was
changed.

**Why not the third (success continues to require substantial object-specific surface repairs or unreliable
checking).** Three kinds of evidence bear on it.

1. *Object-specific repairs.* Across C282 and this scope, the prepared objects needed seven repairs of their own (the
   tables above):
   - five for the car: the cabin's divisions, the rounding sections and closing knots, the side glazing, the tail
     lamps' place, and the floor closure;
   - two for the enclosure: the joints and the profile's start, and the 13 by 13 divisions.

   Each was made in the preparation, before the freeze. Each closed a named blocker and was shown by its check:
   - CB and CB's control for the floor closure;
   - T2 in the preparation's own sequence for the divisions.

   From the freeze to the result, no prepared object, component or bundle changed (FREEZE-CHECK.json). The judged run
   needed no further repair: the model's construction and its five edits passed on the frozen preparation.

   The product's one change in this scope is general: the seam, for any closed profile with an opening at its first
   knot. The reviewer found no code path in `ontokin/` that serves one object only (REQ-015,
   [evidence/review/REVIEW.md](evidence/review/REVIEW.md)).

   RH6's closing names the point to reconsider the representation as repeated special treatment for each object
   that the bounded correction still requires. This bounded correction did not require it in the judged run.
2. *The checks' reliability.*
   - The decisive checks discriminate. CB fails as declared on C282's construction at every whole revision and passes
     on the candidate. CV detects both controls in every detail framing. The reviewer reproduced both, fresh.
   - Three checks were corrected after their first use, each by the owner's recorded decision and with its first
     result kept:
     - CV's measure, after the first render and before the sessions;
     - the exercise judge's part names, after the sessions;
     - the result judge's wheel names and the enclosure's bundle, after the sessions.

     The two corrections after the sessions were defects of naming and loading in the scope's own judges, not in a
     measure. Each frozen judge reported a failure or an inconclusive result, never a pass, where its measure passed, so each failed safe. The reviewer
     reproduced the corrected outcomes and compared each change with the owner's decisions.
   - The review's advisory findings P8 and P9 concern how the freeze check certifies its own exceptions and how the
     matrix shows a row that does not apply at the partial revisions. They change no outcome, and they are left for a
     later scope (below).
   - These corrections show that the checks need review before they are relied on. They do not show that the checking
     is unreliable.
3. *What the prepared components carry.* The car's surfaces were designed in the host's preparation, and the model
   placed and bound them. That is a limit of what this result shows, and REPORT.md states it. It is not evidence that
   success needs further object-specific repairs. DR's conditions on the next study, with fresh task families and a
   small construction task, are where it is to be tested.

The third outcome is therefore not selected. Two things would make it the right reading of a later result:
- the next objects needing new surface repairs of their own before they pass;
- the decisive checks needing further correction after their use.

**The recommendation for the first outcome (a proposal).** Resume the planning of a formal comparison, as DR's resume
condition provides. The material for that scope's own requirements is:
- RH6's section 5, the comparison that should follow a pass, as the requirements document records it
  ([TRD-20261204-09AA7216, "RH6 on what follows a pass (section 5)"](../../../TRDs/trd_stage-3-geometry-repair-and-readiness-evidence-after-c282_2026-12-04.md#rh6-on-what-follows-a-pass-section-5));
- DR's conditions on the next study
  ([direction of 2026-11-30, "The pause of formal comparison"](../direction-20261130/DECISION.md#the-pause-of-formal-comparison-rh-sections-1-2-and-9)).
  These are fresh task families or held-out requirements, comparable budgets, a predeclared acceptance rule and a new,
  separately identified admission.

The two narrow margins above and the review's later-scope findings belong in that scope's preparation. The choice and
its requirements are the owner's.

## The review's findings left for a later scope

Each finding is advisory and changes no verdict ([evidence/review/RESPONSE.md](evidence/review/RESPONSE.md)):

- **P5, in part.** The matrix entry `control/CB` reads CB's control at the readiness configuration `ex3`; the result
  table now also reads it at the nine whole revisions of the judged sessions. Pointing the frozen matrix entry at the
  judged revision is for a later scope.
- **P8.** `checks/freeze_record.py --check` takes each change's decision from a table inside the checked script.
  Keeping that table outside the script is for a later scope; the reviewer compared each entry with
  OWNER-DECISIONS.md by hand, and they agree.
- **P9.** A wildcard entry of the matrix takes the worst state of its matches. Evaluating it over the revisions where
  the row applies is for a later scope; RESULTS.md, "Where each row ran", gives each row's revisions.

The second reading found no new finding; the third found P10 to P12, corrected in this record. After it, two defects of the scope's own writers were corrected and are
answered in RESPONSE.md, "After the second reading": the result table's note on Unreal cited a field
(`unreal.observed`) that DESTINATIONS.json names `unreal.glazing_and_lamps.observed`, and `freeze_record.py --check`
listed the added writers in an order that varied from run to run. Neither changes an outcome.

## Unmet requirements

None at this decision except the line that falls due at the integration:
- **REQ-033** (the integration under the lease, with the outputs outside Git) is met by the closing records after the
  merge;
- **REQ-030** is not triggered: readiness passed within the box, and the box and the session allowance are not
  exhausted (two of three working days, five of six sessions).

The audit's verdicts at this decision are in [REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md), "At the decision".

## What follows

The owner selects what comes next, with its own requirements, and nothing here starts that work. Under DR's resume
condition, the planning of a formal comparison may resume, as recommended above. The next unmet gate is **the owner's
selection of the next scope**: under this recommendation, the planning and the new admission of the formal comparison.

REPORT.md states this result and that gate. STATUS and CURRENT state them in the scope's closing records, after the
integration (TASK-044).
