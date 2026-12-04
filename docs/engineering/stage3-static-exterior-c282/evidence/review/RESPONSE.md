# C282: the Director's response to the independent review

Written on 2026-12-04 (America/Denver), after the review's records were merged into `work/c282-static-exterior`
at `172b98bc`. The review is [REVIEW.md](REVIEW.md), its machine record
[REVIEW-RESULTS.json](REVIEW-RESULTS.json), and its notes on the views, committed first,
[VIEW-NOTES.md](VIEW-NOTES.md). Each finding is answered below with the change that closes it, or with the reason
it is recorded and not changed. Two rules bind every answer:

- the judged exterior and the sessions' records are not changed after the sessions;
- a failed record is kept beside its correction.

## Mandatory findings

### R1. The closing ends show a line that the visual assessment says does not show

**Accepted.** The Director looked again at the reviewer's crops (`OntoKin-local/c282/review/crops/`,
`paint-front-bottom.png`) and at the controlled renders (`OntoKin-local/c282/review/floorslit/rear-crops.png`).
A light one-pixel line stands at the centre of each closing end's lower band, and its brightness follows the
floor-centre gap's width.

Changes:

- [../VISUAL-ASSESSMENT.md](../VISUAL-ASSESSMENT.md) keeps its text and adds "After the review: the line at the
  closing ends". It states the line and what it is. The author's verdict on Openings is corrected to **fail**, and
  so is the verdict on check 3. Shared boundaries keeps its pass, and the wrong last sentence of its reason is
  marked.
- [../../REPORT.md](../../REPORT.md): the views' summary and "What fails" state the line, its cause, and that row SL
  does not see it.
- [../../REQUIREMENTS-AUDIT.md](../../REQUIREMENTS-AUDIT.md): REQ-004 is not met, with the reason.
- The result table reads the reviewer's `visual.exterior_completeness`, so Exterior completeness fails there
  already.

The slit is C280's floor construction, kept unchanged by this scope's generator. It is not narrowed or covered
now. That would change the judged exterior after its sessions. Narrowing, covering or carrying the slit as a
known limit is a choice for a later scope, set out in [../../DECISION.md](../../DECISION.md).

### R2. The exercise check drops inspect and state calls

**Accepted.** `checks/exercises.py` now reads every tool call of the session for `calls_between` (function
`every_call`; commit `d6611679`). The judge ran again at `d6611679` with a clean tree. The first record is kept as
[../EXERCISES-RUN-1.json](../EXERCISES-RUN-1.json).

The only difference from the first record is in exercise 5: `refusal.calls_between` is now
`[{"call": 14, "tool": "inspect"}]`. `code_revision`, `tree_clean` and `wall_seconds` also differ, as on every
run. Every outcome and both structural-success fields are the same.
[../../EXERCISES.md](../../EXERCISES.md) states the path again (finding 3), with call 14.

## Advisory findings

| ID | Answer |
| --- | --- |
| A1 | Accepted. REQ-029's line in the audit now says that PR's control runs on the assembled copy, not on the judged revision |
| A2 | Accepted, as a limit. REPORT.md says that SL reads one window on the nose's face and detects dark lines only, which is why R1's light line was not seen by the row. The row's definition is part of the frozen criteria and is not changed |
| A3 | Accepted. REQ-004's line now qualifies SL's pass with its control's result |
| A4 | Accepted. REQ-033's line names `evidence/review/REVIEW-RESULTS.json` |
| A5 | Accepted. REPORT.md's summary now says what the fresh-checkout regeneration covers: the four prepared projects and the judged revision with its views. It names the reviewer's rebuild of all 28 revisions for the rest |
| A6 | Recorded. The pairs were judged from the views of [../VIEWS.json](../VIEWS.json) under one framing, not from the model's `compare_with` images, and exercise 5 has no preview of its own. The model's previews are its working views, and their use is in ACCOUNT.md. This is how the criteria judge the pairs, so nothing changes |
| A7 | Accepted. The result table now labels an exercise's fields by its index in `exercises` |
| A8 | Accepted. The result table now also reads each control's `unviolated_passes`. All seven are true in CONTROLS.json, so no outcome changes. `controls.py` itself is not changed, and the table carries the check |
| A9 | Recorded. An answer's `result_bytes` holds the output directory's absolute path, so it depends on the host's path length (5 bytes here). The largest replayed answer is 2,228 bytes against 16,384 (MEASURES.json), so no outcome depends on it. *(Corrected after the second reading, R3 (d); the first answer gave 5,628 bytes, the largest readiness inspection.)* It is a finding for the interface and is listed in REPORT.md's findings |

## What the reviewer is asked to read again

The changed parts are:

- `checks/exercises.py`, with `evidence/EXERCISES.json` and `EXERCISES-RUN-1.json`;
- EXERCISES.md, finding 3;
- VISUAL-ASSESSMENT.md, "After the review";
- REPORT.md's summary and findings;
- REQUIREMENTS-AUDIT.md's lines REQ-004, REQ-029 and REQ-033 and its "After the review";
- `checks/result_table.py`, with RESULTS.md and RESULTS.json.

The reviewer's answer is REVIEW-2.md, with REVIEW-2-RESULTS.json for the result table.
