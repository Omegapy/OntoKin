# C283 result review, second reading (TASK-041; REQ-027, REQ-015)

| Item | Value |
| --- | --- |
| Reviewer | the same fresh-context Claude Code subagent as [REVIEW.md](REVIEW.md), model `claude-opus-5-5`; it wrote no file of the candidate |
| Inspected commit | `142ec3f0` (the Director's answer, directly on the review's `4943049b`), fast-forwarded into `work/c283-result-review` |
| Worktree | `OntoKin-worktrees/c283-readiness-review`, the worktree's `.venv` (Python 3.12.13), `TMPDIR` resolved |
| Date | 2026-12-05; times in REVIEW-2-RESULTS.json |

## What was read

[RESPONSE.md](RESPONSE.md) and the whole diff `4943049b..142ec3f0`: REPORT.md, REQUIREMENTS-AUDIT.md,
VISUAL-ASSESSMENT.md, `checks/result_table.py`, RESULTS.md, evidence/RESULTS.json and evidence/FREEZE-CHECK.json.
No other file changed. I checked each correction against the evidence (RESULT-CHECKS.json, FREEZE-CHECK.json,
OWNER-DECISIONS.md, VIEW-NOTES.md, CRITERIA.md) and against my first review's reruns. I also searched the scope's
prose for the superseded statements: "two frozen", "two check scripts", "every judged GLB", "revision 21, ground" and
1,339,304 used as a maximum. None remains outside the review's own files and the readiness records, where 1,339,304
is correctly the readiness sequence's figure.

## What was rerun

| Check | Result |
| --- | --- |
| `checks/result_table.py`, run before this reading's files were added | RESULTS.md (`52225fc9…614c`) and evidence/RESULTS.json (`9ac05c2a…54c5`) came out **byte-identical** to the committed files. `git status` was clean afterwards |
| `checks/freeze_record.py --check` against evidence/FREEZE-CHECK.json | Exit 0. The output has the same seven changes as the record, with equal `file`, `frozen`, `now` and `decision`, and equal `unchanged` and `every_change_has_its_decision`. The one difference is the order of two entries (`write_outputs.py` and `result_table.py`), not their content. `checks/result_table.py` now hashes `b641c813…71bd`, as recorded |
| Documentation verifier; `tools/chat_workflow.py check` | 29 sources, no failure; 27 tasks passed |

## The findings

| ID | Severity | Status | Reading |
| --- | --- | --- | --- |
| P1 | mandatory | **closed** | REPORT.md, "Measures and resources", now reads "at most 1,375,405 tessellation units (revisions 15 to 17, with plain and dished wheel sets together; 1,339,304 at the judged revision)". This agrees with RESULT-CHECKS.json and with my first review. The sentence's other maxima are unchanged and still correct: 742,732 triangles, 193,140 in the cabin, 16,504,776 bytes of mesh memory and an 18,789,528-byte GLB |
| P2 | mandatory | **closed** | REPORT.md, "Changes after the sessions", and REQUIREMENTS-AUDIT.md (REQ-019 line 3 and the closing paragraph) name the same seven files as FREEZE-CHECK.json and my rerun. Four frozen files changed, each with the decision that covers it: `exercises.py` under the 17:22Z decision, "Match by class"; `result_checks.py` and `test_result_checks.py` under the 18:23Z decision, "Fix both, rerun"; `freeze_record.py` under both, whose "Permits" column names `freeze_record.py --check`. Three writers were added, each with no decision and no criterion: `write_revisions.py`, `write_outputs.py` and `result_table.py`. The quoted answers match OWNER-DECISIONS.md lines 75 and 92 |
| P3 | advisory | closed | REPORT.md: "revisions 20 and 21: the height of 1,500 mm, then the ground clearance of 150 mm"; both are 0.8932866 mm |
| P4 | advisory | closed | REPORT.md: "every judged car GLB equals run 1's (run 1 recorded no enclosure GLB)" |
| P5 | advisory | closed; the matrix entry is recorded for later | The Geometry row of RESULTS.md now reads `revisions[*].closing.controls.CB` = "9 passed of 9", and REPORT.md's "Controls" cites it. This agrees with the record and with my rerun at the judged revision. The added reading in `result_table.py` reports a frozen check's own record and adds no criterion. Pointing the frozen matrix entry `control/CB` at the judged revision is left to a later scope, as RESPONSE.md says |
| P6 | advisory | closed | REPORT.md, "Destinations", adds the near-black rims, the dark mark ahead of the front arch and the banding on the front bumper. They are attributed to the reviewer and cite VIEW-NOTES.md. Leaving DESTINATIONS.json as the record of its run is acceptable |
| P7 | advisory | closed | VISUAL-ASSESSMENT.md, "The images", states the substitution of two renders under one stored camera and scale for `preview` with `compare_with` |
| P8 | advisory | recorded for later | REPORT.md states the finding. The decision table outside the checked script is left for a later scope. My hand comparison still holds for the unchanged decision texts |
| P9 | advisory | recorded for later | The frozen evaluator is unchanged. RESULTS.md, "Where each row ran", compensates. Evaluating a wildcard over its applicable revisions is left for a later scope |

**New findings:** none. The changes made nothing wrong and nothing newly unsupported, as far as I can find:
- The ragged line wrapping in a few changed REPORT.md and VISUAL-ASSESSMENT.md paragraphs is cosmetic.
- REPORT.md's opening phrase "as the evidence stands before the independent review" and RESULTS.md's Review row (now `fail`, from REVIEW-RESULTS.json) describe the state before this reading. `result_table.py` reads the latest `REVIEW-n-RESULTS.json`, so the Director's regeneration after this commit updates the row. That is the recorded process, not a defect.

## Verdicts

The eight areas stay as in REVIEW.md: every one **pass**. The corrections change prose and one added reading, not
evidence. The four parts of the resume condition stay **held**.

**Open mandatory findings:** none.

**accepts: true.** The records now state the rebuilt and rerun result faithfully: every figure I compared equals the
evidence, and P1 and P2 are corrected. P8, P9 and the matrix entry of P5 are recorded for a later scope. Acceptance is
about the faithfulness of the result's records. It does not judge whether stage 3's gate passes; that is the
decision's (REQ-029).
