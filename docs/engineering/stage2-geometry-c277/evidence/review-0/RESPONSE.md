# C277 review 0: the Director's response

[REVIEW.md](REVIEW.md) is the reviewer's record, copied unchanged from its commit `812f1b36` on
`work/c277-review` (inspected candidate `1b6d7ae6`). Each finding and what the Director changed:

| Finding | Kind | Change |
| --- | --- | --- |
| M1: the record said the stage 1U TRD is "committed on that scope's branch", which was on no ref | mandatory | The sentence now says that scope C278 commits TRD-20261130-E9091DAD with its own task record. |
| M2: the record said the approval "does not cover other software", leaving Epic's installer or launcher to a renewed question | mandatory | The paragraph now states the coverage as REQ-006 of the stage 1U TRD does: Unreal Engine 5.8.4, or a stable 5.8.x patch pinned under RH2's rule with its reason, with the components of its installation and the installer or launcher that Epic's distribution requires; none asked again. Other software, such as Xcode, is not installed under it and a need for it is a technical blocker; in-person steps stay the owner's. |
| O1: the quotation check skipped renamed tables and spans across line breaks | optional, taken | `checks/check_approval_quotes.py` now fails on a table that is neither in the TRD nor listed as the record's own, on a span across a paragraph break or an odd count of straight quotes, and on any typographic double quote; quotes inside inline code are protected while pairing. It passes on the record (28 quotations, 0 problems), and four controls on scratch copies fail with exit 1: a changed block quote; a renamed table header with a changed row; a typographic opening quote; a quotation split by a paragraph break. |
| O2: "It satisfies REQ-002" claimed the result before integration | optional, taken | Now: "It is the record that REQ-002 of both approved requirements documents requires". |
| O3: the ledger lagged the checkpoint | optional, taken | `task.json`: TASK-001 to TASK-006 done with evidence, TASK-007 in progress, the checks run so far, the owner's three decisions, the scope issue, the next action; the `shared_contracts` wording no longer says that both task records exist. |
| O4: decisions after the base omitted RH2's own | optional, taken | `sources.decisions_after_base` now opens with RH2 and the decisions it reports, with the record. |
| O5: no record stated GOAL's wording as treated approved | optional, taken | `task.json` `sources.goal_wording` and SESSION.md state it, citing C276's OWNER-DECISIONS. |

The changed files are re-reviewed by the same reviewer (REVIEW-2.md).

## Round 2

[REVIEW-2.md](REVIEW-2.md), copied unchanged from the reviewer's commit `c1ef6840` on
`work/c277-review`, inspected `5bfb182f` and **accepts** the opening records for integration:
M1, M2 and O1 to O5 resolved. Two new optional findings:

| Finding | Kind | Disposition |
| --- | --- | --- |
| N1: the quotation check compares block quotes and table rows as substrings and does not check that a table is complete | optional, not taken now | The record is correct by two independent comparisons (the reviewer's own and the script's). The script is a helper for later edits of the record, not the acceptance evidence; a stricter form (whole-line equality and table completeness) is left for any later change of the record. |
| N2: the four controls of round 1 have no durable log | optional, not taken now | The controls were run on scratch copies outside the repository and are described in the table above; the reviewer re-ran its own controls in round 2. No later step depends on them. |
