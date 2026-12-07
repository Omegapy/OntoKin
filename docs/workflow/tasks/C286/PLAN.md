# C286 plan

The plan is the managed tracker
PLAN-20261207-F8DC3C7B
(`Implementation_Plans/Plan_authoring-interface-repair-ontokin-author-0-3_2026-12-07_F8DC3C7B/PLAN.md`),
ready at revision 3, canonical SHA-256
`879459f7dc8f3f3586e73a5afa59741518034f761bed68bcd0c60c12a81adf35`. This file does not restate it.
The tracker changes only on the owner's invocation of the plan skill (DEC-017). Execution evidence
lives in `task.json`, whose `plan` list carries TASK-001 to TASK-024 with their status and
artifacts, and in `docs/engineering/authoring-repair-c286/`.

## Phases, in order

| Phase | Title | Depends on | Estimate (hours) |
| --- | --- | --- | ---: |
| PHASE-001 | Selection, starting state and opening records | — | 1 |
| PHASE-002 | The specification of 0.3 before its code | PHASE-001 | 1.25 |
| PHASE-003 | The identifier, the bounds and the two views | PHASE-002 | 4 |
| PHASE-004 | Construction in one change, the lean set, pages, results and help | PHASE-003 | 4 |
| PHASE-005 | What 0.3 keeps, shown by scripted clients, and the scope's programs | PHASE-004 | 3 |
| PHASE-006 | Authorization, development round and the fixed candidate | PHASE-005 | 1.75 beside the owner's answer |
| PHASE-007 | The after-measurement and the exit measure | PHASE-006 | 1.25 at one round |
| PHASE-008 | Review, decision record, integration and closing | PHASE-007 | 2.25 |

About 18.5 hours (DEC-005), over two working days: 2026-12-06, from the owner's instruction at
21:16 local time, and 2026-12-07. The plan's aim that the first day reach the end of phase 4 cannot
hold with under three hours of that day left; at its end the session reports to the owner which
changes are done and whether the rest fits.

## Order of the changes

If the box runs short, the eight changes are built in the order of DEC-006: the design view, the
component view, several parts in one change, the lean tool set, fitted pages and short cursors,
short change results with bounds, the literal form, and help examples from the open project. A
change that does not fit is named as unmet under REQ-001 and not delivered half-done.

## Stopping

The scope stops at the decision record and integration, at a concrete blocker, or under DEC-018:
an authorization not given, an exhausted box, a stopped sequence that is not resumed, a missed
exit measure that is not revised, or a review that does not accept. On a miss the scope closes
with the achieved result and the specific blocker, and the owner decides what follows.
