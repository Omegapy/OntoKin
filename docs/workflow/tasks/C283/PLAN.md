# C283 plan

The plan is the managed tracker
[PLAN-20261205-5026EB14](../../../../Implementation_Plans/Plan_stage-3-geometry-repair-and-readiness-evidence-after-c282_2026-12-05_5026EB14/PLAN.md),
ready at revision 3, canonical SHA-256
`345fc376022ba88a9a1046ada2799c32a9b8aa32310726671cec1df72a1426c9`. This file does not restate it.
The tracker changes only on the owner's invocation of the plan skill (DEC-015). Execution evidence
lives in `task.json`, whose `plan` list carries TASK-001 to TASK-044 with their status and
artifacts, and in `docs/engineering/stage3-geometry-repair-c283/`.

## Phases, in order

| Phase | Title | Depends on |
| --- | --- | --- |
| PHASE-001 | Selection, starting state and opening records | — |
| PHASE-002 | The coverage matrix and the design of the repairs | PHASE-001 |
| PHASE-003 | The product repair: an opening at a closed profile's first knot | PHASE-002 |
| PHASE-004 | The checks and the corrected prepared projects | PHASE-002 |
| PHASE-005 | Criteria, the scripted sequence and readiness | PHASE-003, PHASE-004 |
| PHASE-006 | The frozen candidate and the judged sessions | PHASE-005 |
| PHASE-007 | Judged delivery, every row on every accepted revision, views and destinations | PHASE-006 |
| PHASE-008 | Records, checks, review and decision | PHASE-007 |
| PHASE-009 | Integration and closing | PHASE-008 |

PHASE-003 and PHASE-004 write disjoint files and may run in parallel in separate worktrees with
their own environments (DEC-018). The candidate is frozen at one recorded commit of the branch
before the first judged session (REQ-019).

## Stopping

The scope stops at its decision and integration, at a concrete blocker, or when the box of three
working days or the allowance of six sessions is exhausted (REQ-030). If readiness does not pass,
PHASE-006 and PHASE-007 do not start and the decision is made on the readiness evidence (DEC-015).
On a miss the scope closes with the achieved result and the specific blocker, and the owner
decides what follows.
