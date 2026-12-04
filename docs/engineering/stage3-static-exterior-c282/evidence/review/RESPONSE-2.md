# C282: the Director's response to the review's second reading

Written on 2026-12-04 (America/Denver), after [REVIEW-2.md](REVIEW-2.md) (`1ae9f358`) was merged into
`work/c282-static-exterior` at `6a888049`. The second reading closed R1 and R2 and found R3, which is mandatory,
and two advisories.

## R3. Four sentences the files do not support

**Accepted.** Each sentence is corrected:

| Part | Where | Correction |
| --- | --- | --- |
| (a) | REPORT.md, "The views" | It now says that the author's assessment first passed every criterion and fails Openings after R1, and that the reviewer's verdicts agree |
| (b) | REQUIREMENTS-AUDIT.md, REQ-030, line 3 | It now says that the author called no line a defect at first, and that the review then found the line at the closing ends, so Openings fails on it |
| (c) | REQUIREMENTS-AUDIT.md, REQ-034, and "After the review" | REQ-034 now gives the reviewer, the order of its commits, the rebuild, the reruns and the readings. It stays open until the last reading closes every mandatory finding. "After the review" names REQ-030 and REQ-034 |
| (d) | REPORT.md, finding 13; RESPONSE.md, A9 | The largest replayed answer is 2,228 bytes (MEASURES.json), not 5,628, which is the largest readiness inspection. RESPONSE.md's A9 is corrected in place, with a note that gives the first figure |

## Advisories

| ID | Answer |
| --- | --- |
| A10 | Recorded. `every_call` numbers calls by their place in the stream, and `session_calls` through a dictionary keyed by the tool-call ID. They agree when no ID repeats, which holds in all five streams. The judge is not changed again |
| A11 | Accepted. REPORT.md, "The exercises", now names the `inspect` (call 14) between the refusal and the recovery |

## The decision record

RESPONSE.md pointed to DECISION.md for the choice about the floor slit. That file is TASK-043's. It is written and
committed with this response, so the reviewer can read it in the third reading.

## What the reviewer is asked to read again

REPORT.md ("The views", "The exercises", finding 13), REQUIREMENTS-AUDIT.md (REQ-030, REQ-034, "After the review"),
RESPONSE.md (A9) and DECISION.md. The result table reads the last reading's results
(`REVIEW-3-RESULTS.json` when it exists).
