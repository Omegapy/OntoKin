# C282 plan

The plan is the managed tracker
[PLAN-20261203-80D8687F](../../../../Implementation_Plans/Plan_stage-3-complete-static-exterior-and-verified-edits_2026-12-03_80D8687F/PLAN.md),
ready at revision 4, canonical SHA-256
`079cdca0ec0963d8f92fe28ca8b92b2f2ebd446812236e386017f58e30b1c425`. This file does not restate it.
The tracker changes only on the owner's invocation of the plan skill (DEC-014). Execution evidence
lives in `task.json`, whose `plan` list carries TASK-001 to TASK-045 with their status and
artifacts, and in `docs/engineering/stage3-static-exterior-c282/`.

## Phases, in order

| Phase | Title | Depends on |
| --- | --- | --- |
| PHASE-001 | Selection, starting state and opening records | — |
| PHASE-002 | Design notes, the interface specification and the early measurement | PHASE-001 |
| PHASE-003 | The interface additions | PHASE-002 |
| PHASE-004 | The prepared projects and the checks | PHASE-002 |
| PHASE-005 | Criteria, declarations and readiness | PHASE-003, PHASE-004 |
| PHASE-006 | The judged sessions | PHASE-005 |
| PHASE-007 | Judged delivery, preservation, views and destinations | PHASE-006 |
| PHASE-008 | Records, checks, review and decision | PHASE-007 |
| PHASE-009 | Integration and closing | PHASE-008 |

PHASE-003 and PHASE-004 may run in parallel in separate worktrees with their own environments
(DEC-017). The interface is frozen at one recorded commit of the branch before the first judged
session (DEC-004).

## Stopping

The scope stops at its decision and integration, at a concrete blocker, or when the box of three
working days or the ceiling of six sessions is exhausted (REQ-036). On a miss it closes with the
achieved result and the specific blocker, and the owner decides what follows.
