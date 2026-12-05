# C283 readiness review: the author's response

The answer of the scope's Director (Claude Code, `claude-opus-5-5`, the author of the readiness record) to the
independent readiness review of `a14fc9b7` ([REVIEW.md](REVIEW.md), [REVIEW-RESULTS.json](REVIEW-RESULTS.json); view
notes [VIEW-NOTES.md](VIEW-NOTES.md) in `62e9d0c7`, the review in `1578295b`, both merged unchanged in `ad011572`).
The review gave each of REQ-017's six results a pass and did not accept the record while M1 and M2 were open. Both
needed the owner, who answered at about 16:40Z on 2026-12-05 ([OWNER-DECISIONS.md](../../OWNER-DECISIONS.md), "The
readiness review's mandatory findings"). The changes are in the commit that adds this response.

## Mandatory findings

| Finding | Closed by | What changed |
| --- | --- | --- |
| M1: "no view inconclusive" was not true of the whole-car views; REQ-010's "declared framing" against DEC-008 | The owner's decision ("Detail views (Recommended)") and a correction of the record | OWNER-DECISIONS.md records the decision: REQ-010's declared framings of CV are its three detail framings; the six whole-car views are rendered, measured and kept for the reading and decide nothing. CRITERIA.md section 8 cites it. READINESS.md's table now says "no judged view inconclusive", and its section on the visual check lists every whole-car state of run 2: both three-quarter views inconclusive at all 11 configurations, the fresh front view at `ex1`, `ex2` and `high`, the kept front view at `low`, both rear views passing at all 11 (26 inconclusive of 66, none failed). No camera, region, measure or threshold changed. |
| M2: no revision's mesh memory beside its limit | The owner's decision ("Add the values (Recommended)") and a change | `checks/readiness_sequence.py` keeps `mesh_memory_bytes` and `memory_limit` in every RS row; the record was assembled again from run 2's raw results (no run repeated), giving 16,071,552 bytes at each configuration. The new `checks/mesh_memory.py` measured the 14 partial revisions again from the run's kept bundles and deliveries, each checked to be the GLB that the record judged ([evidence/READINESS-MESH-MEMORY.json](../READINESS-MESH-MEMORY.json)): 1,762,152 bytes (front bumper alone) to 16,071,552 bytes. READINESS.md's resource table adds the row (largest 16,071,552 of 268,435,456 bytes). |

## Advisory findings

| Finding | Answer |
| --- | --- |
| A1 | Corrected: `ex1` and `ex2` are at 2,700 mm. |
| A2 | Corrected by a dated note under the measure's decision in OWNER-DECISIONS.md (`high` read +6.17 against 6.18 under the first measure, `low` +0.57 against 1.0); the owner was told in the message that put M1 and M2. |
| A3 | Stated in READINESS.md ("Known limits of the measure") and carried to the result record: a defect that only the rear detail could show rests on CB. |
| A4 | Stated in the same paragraph; the result record will report the controls' strengths at the judged revision. |
| A5 | READINESS.md now gives both: the largest result of a building action (2,612 bytes) and of an inspection (9,643 bytes), each against 16,384. |
| A6 | The arch remark now names row B2, and the highlight-line remark says what the images' scale can and cannot show. |
| A7 | Corrected before the freeze, text only: `checks/coverage.py`'s entry text (COVERAGE.json rebuilt; 11 entries' `check` text changed, nothing else), COVERAGE.md and `checks/controls.py`'s docstring now say "without its floor closures (C282's construction)". |
| A8 | The record now holds `raw_results_sha256` (`584f747d…`, equal to the digest that the review computed). |
| A9 | READINESS.md no longer gives the phase timings, which no committed file holds; the wall time stays. The two skipped session tests are expected before any session record exists. |

## Checks run after the changes

- `checks/` unit tests: 71 tests, OK; `sessions/`: 14 tests, OK, 2 skipped.
- `checks/coverage.py --check`: COVERAGE.json is the build's. `--evaluate readiness`: 524 entries, 491 passed,
  33 not applicable, none missing or failed; result passed.
- `checks/readiness_sequence.py --from-raw --measured-at 7c47125e --remeasure-views`: 491 passed, 33 not applicable;
  the views record's SHA-256 unchanged (`139746fe…`).
- `checks/mesh_memory.py`: passed; every partial revision is the judged GLB.

The reviewer is asked to read the changed parts again.

## The second reading

The reviewer read the changes at `5392177a` and accepted the record in `76f1429f` ([REVIEW-2.md](REVIEW-2.md),
[REVIEW-2-RESULTS.json](REVIEW-2-RESULTS.json)). M1 was closed by the owner's decision, M2 and A1 to A9 were closed. Two
new advisory findings were left open:

| Finding | Answer |
| --- | --- |
| N1: the partial revisions' mesh memory is in READINESS-MESH-MEMORY.json, which no matrix entry reads | Kept as it is: the matrix is frozen with the candidate, and READINESS-MESH-MEMORY.json is committed and named by READINESS.md. The sequence now writes the values into every RS row, so a later run needs no separate record. |
| N2: the result checks of `f2209a01` were not reviewed in this reading | They serve the judged result, not readiness: the freeze holds their hashes before the first session, and the independent review of the result (TASK-041) reads them with their output. |

The readiness gate is met: the six results pass, and the independent review accepts with no mandatory finding open.
