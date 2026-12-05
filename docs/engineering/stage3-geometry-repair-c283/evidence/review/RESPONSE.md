# C283: the Director's response to the result review

The Director's answer to the findings of [REVIEW.md](REVIEW.md) (TASK-041; reviewed commit `f4281af7`, the review's
commits `fc21c6fa` and `4943049b`), written on 2026-12-05 (America/Denver). The review's verdicts and records are
unchanged: they are the reviewer's. Each finding was checked against the evidence before it was answered.

| Finding | Severity | Checked | Correction |
| --- | --- | --- | --- |
| P1 | mandatory | RESULT-CHECKS.json `revisions[*].rows.RS.tessellation_units`: 1,375,405 at revisions 15, 16 and 17; 1,339,304 at the judged revision. Mesh memory's 16,504,776 bytes is also at 15 to 17, as stated | REPORT.md, "Measures and resources": "at most 1,375,405 tessellation units (revisions 15 to 17, with plain and dished wheel sets together; 1,339,304 at the judged revision)" |
| P2 | mandatory | FREEZE-CHECK.json: four frozen files changed (`exercises.py`, `result_checks.py`, `test_result_checks.py`, `freeze_record.py`) and three writers added (`write_revisions.py`, `write_outputs.py`, `result_table.py`) | REPORT.md, "Changes after the sessions", names all seven: the four with the owner's decision that covers each (about 17:22Z; about 18:23Z; both for `freeze_record.py`), the three writers as having no decision of their own and adding no criterion. REQUIREMENTS-AUDIT.md, REQ-019 line 3 and the closing paragraph, say the same |
| P3 | advisory | T2 is 0.8932866 mm at revisions 20 (`h1500-mm`) and 21 (`gc150-current`) | REPORT.md: "revisions 20 and 21: the height of 1,500 mm, then the ground clearance of 150 mm" |
| P4 | advisory | Run 1 kept no enclosure GLB | REPORT.md: "every judged car GLB equals run 1's (run 1 recorded no enclosure GLB)" |
| P5 | advisory | RESULT-CHECKS.json `revisions[*].closing.controls.CB` is `passed` (the control fails as declared) at all nine whole revisions | REPORT.md, "Controls", cites it beside the readiness controls. `checks/result_table.py` reads it in the Geometry row ("9 passed of 9"); RESULTS.md and RESULTS.json are rebuilt from it, twice with equal bytes. The matrix entry `control/CB` stays as frozen; pointing it at the judged revision is for a later scope |
| P6 | advisory | VIEW-NOTES.md, "Unreal Engine" | REPORT.md, "Destinations", adds the three observations as the reviewer's, citing VIEW-NOTES.md. DESTINATIONS.json is the record of the run at its commit and is left as it was |
| P7 | advisory | CRITERIA.md section 3, "Before-and-after pairs"; VIEWS.json `pairs` | VISUAL-ASSESSMENT.md, "The images", states the substitution: two renders of the delivered GLBs under one stored camera and scale, in place of one `preview` with `compare_with` |
| P8 | advisory | `checks/freeze_record.py` `DECIDED` | Not changed after the sessions beyond what is recorded. REPORT.md states the finding; a decision table outside the checked script is for a later scope |
| P9 | advisory | `checks/coverage.py`, the wildcard rule | Not changed: the evaluator is frozen. RESULTS.md, "Where each row ran", gives each row's revisions; evaluating a wildcard over its applicable revisions is for a later scope |

`checks/result_table.py` changed for P5, so `checks/freeze_record.py --check` was run again: seven changes, each named
with its decision, and only the writer's hash differs from the earlier output
([../FREEZE-CHECK.json](../FREEZE-CHECK.json)).

The reviewer is asked to read the changed text again and to say whether P1 and P2 are closed.

## After the second reading

The second reading ([REVIEW-2.md](REVIEW-2.md), `28778237`) closed P1 to P7, recorded P8 and P9 for a later scope and
accepts. Two defects of the scope's own writers were then corrected, neither changing an outcome:

- `checks/result_table.py`: the Delivery row's note cited `DESTINATIONS.json, unreal.observed`; the field is
  `unreal.glazing_and_lamps.observed`. RESULTS.md and RESULTS.json were rebuilt twice with equal bytes; every row passes.
- `checks/freeze_record.py --check` listed the writers added after the sessions in the order of a Python set, so the
  order varied from run to run (the second reading saw two entries swapped). They are now listed sorted; the output is
  byte-identical under three hash seeds, and [../FREEZE-CHECK.json](../FREEZE-CHECK.json) is written again: seven
  changes, each with its decision. This is part of the change to `--check` that both owner decisions ask for.

DECISION.md was written after the second reading; the reviewer is asked to read it with these two changes.

## After the third reading

The third reading ([REVIEW-3.md](REVIEW-3.md), `65751e0f`), of DECISION.md and the changes after the second reading,
accepts with no mandatory finding open. Its three advisory findings were corrected in DECISION.md:

| Finding | Checked | Correction |
| --- | --- | --- |
| P10 | OUTPUTS.json at `f4281af7` and as written again at `28778237`: the reviewer's 1,643 are the entries it matched then; the counts changed when the manifest was written again | The Evidence row says what was matched: each of the 1,643 entries at `f4281af7`, and the whole `review/` (293 files) and `checks/` (22,472 files) listings after the rewrite |
| P11 | RESULT-CHECKS.json `revisions[*].closing.controls.CB`: `passed` at the nine whole revisions | The Geometry row cites it beside CONTROLS.json |
| P12 | RESULT-CHECKS-RUN-1.json: the six enclosure revisions' RS inconclusive, not failed | Both places say "a failure or an inconclusive result, never a pass" |

P8 and P9 stay recorded for a later scope.
