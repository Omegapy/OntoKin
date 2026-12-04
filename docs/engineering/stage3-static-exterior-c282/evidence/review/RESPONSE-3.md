# C282: the Director's response to the review's third reading

Written on 2026-12-04 (America/Denver), after [REVIEW-3.md](REVIEW-3.md) (`25810cad`) was merged into
`work/c282-static-exterior` at `a2ea3e9a`. The third reading closed R3, accepted A10 and closed A11. It found R4,
which is mandatory, and the advisories A12 and A13.

## R4. Four statements of DECISION.md the files do not support

**Accepted.**

| Part | Answer |
| --- | --- |
| (a) The record rests on `evidence/CHECKS.json`, which did not exist at `adb0e62c` | CHECKS.json was committed after the reading's commit, at `0b5e0cec` (TASK-039). The result table's checks row now passes, and REPORT.md's "Checks of the candidate" states the result |
| (b) "STATUS, CURRENT and REPORT.md state this result and the next unmet gate" | REPORT.md now opens with the result and the next unmet gate. DECISION.md now says that STATUS and CURRENT state them in the closing records after the integration, which is when they change (PHASE-009) |
| (c) REQ-035 listed as unmet | Removed from DECISION.md's unmet requirements. A miss meets REQ-035 as a pass would. The audit's REQ-035 line now says so, and names its last line as due in the closing records (also A13) |
| (d) "Two of this scope's three blockers" against four listed | Now "two of the four blockers below", naming the first and the third |

## Advisories

| ID | Answer |
| --- | --- |
| A12 | Accepted. Blocker 2 now says where the control does not show the slot: at the judged revision in the fresh framing, at the wheelbase revision in the judged framing, and at the replaced revision in neither |
| A13 | Accepted. REQ-035's line in the audit names DECISION.md and what it contains |

## To read again

DECISION.md (the review bullet and row, blocker 2, the repairs' last paragraph, the unmet requirements, "What
follows"), REPORT.md's opening paragraph, the audit's REQ-035 line, and evidence/CHECKS.json with the result table's
checks row.
