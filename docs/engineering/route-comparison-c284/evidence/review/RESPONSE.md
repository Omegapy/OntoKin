# C284: the Director's response to the closing review

The Director's answer to the findings of [REVIEW.md](REVIEW.md) (TASK-030; reviewed commit `cfcd0d1c`, the review's
commit `1d3c342e`, merged in `a4855217`), written on 2026-12-05 (America/Denver). The review's verdicts and records
are unchanged: they are the reviewer's. Each finding was checked against the evidence before it was answered.

| Finding | Severity | Checked | Correction |
| --- | --- | --- | --- |
| F1 | mandatory | C283's DECISION.md names, as what would make its third outcome the right reading, "the next objects needing new surface repairs of their own before they pass"; its seven repairs include the cabin's divisions and the enclosure's 13 by 13 divisions. R001 (REPAIRS.md) is a repair of that kind, made before T2 passed (6.24 mm against 1.0 mm) | REPORT.md, "D283's two signs", quotes both of D283's signs as D283 words them. The first is "shown once, on a small scale": one of the two new objects, one route, a setting of the prepared project made with the existing product before the freeze; whether it carries weight is left to DECISION.md. The second is stated in D283's words and is unchanged in substance; the report now cites the review's section 7 for it |
| F2 | advisory | E037 and the history of `records/closing.py`: the reading of the session record was corrected while the record was being written, before `evidence/RESERVATION.json` was first committed (`38ba9e95`) | REPAIRS.md row R007 (`shared`, `check`), and its closing paragraph. REPORT.md's repairs table and the correction's sentence name R007; "Six repairs" is now "Seven repairs" |
| F3 | advisory | `evidence/EFFORT.json` `corrected_from`; `cfcd0d1c` committed at 05:41:08Z | E037's end is corrected to 05:41:08Z, with the reason kept. The audit's REQ-017 line 1 is now "met, with a note" naming the corrected and the minute-precision entries. REPORT.md states that its totals round the unrounded sums, and EFFORT.md's the rounded entries. The reviewer's own effort is E038, and this answer is E039 |
| F4 | advisory | ATTEMPTS.md, "What the practice shows"; DECISION-RULE.md section 10 | ATTEMPTS.md now gives each route's token total and points to WORKLOAD.md for calls, times and tokens, with no comparative wording. `records/closing.py`'s pattern is widened to the comparative words of counts and times and to the reading of a threshold; the search holds with every hit judged, and its `found_and_repaired_before` names this finding. DECISION-RULE.md is adopted and frozen and is not changed; DECISION.md reads section 10's sentence as precision planning only |
| F5 | advisory | `runner/test_boundary.py` `targets()`; the reviewer's window check printed booleans and counts only | `evidence/RESERVATION.json` `disclosed_uses` names the boundary test's use of `tasks/reserved/WB-S2/declaration.json` as a target, with REQ-006 and the suggestion of a planted mark for the pilot. The record was rewritten with both session records, the Director's and the reviewer's, and the reviewer's attempts R01 and R02: it holds |
| F6 | advisory | the three records' `code_revision` and commit history | The records are evidence and stay as they were. REPORT.md, "Limits", states the provenance of each and that the reviewer's runs at the candidate reproduce all three |
| F7 | advisory | `routes/ontokin/reference/help/` (frozen with the served hash); the product's registry, unchanged since C283 | REPORT.md, "Limits", states that the OntoKin route's `parametric` and `materials` help topics give the car's examples. The frozen text and REFERENCE-COMPARISON.md are not changed |
| F8 | advisory | DECISION-RULE.md section 11; `analysis/analyze.py` `MIN_VARIANTS_WITH_PAIR` | DECISION.md records the reading: "fewer than six of the ten scored variants with an included pair" is a condition that outcomes 5 and 6 require, as the analysis applies it. The header's wording is part of the adopted, byte-identical text and stays |

## Other changes made with this answer

- `evidence/LEDGER.json` has the reviewer's attempts R01 and R02 as rows of use `reviewer`: 22 started, 8 of the 30
  remaining. REPORT.md says so, and ACCOUNT.md notes it.
- `evidence/NOTICES.json` has N018 (the reviewer's runs without a model) and N019 (its two attempts). Both were
  announced in one message of its own at 05:42:52Z, before the reviewer started.
- `REPORT.md`, "What remains", names the second reading and the entry of the acceptance.

Nothing frozen changed: the corrections touch records, `records/closing.py` and `records/audit.py`, none of which the
freeze holds. The reviewer is asked to read the changed text again and to say whether F1 is closed.
