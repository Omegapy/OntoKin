# C284 plan

The plan is the managed tracker
PLAN-20261206-F7AFD82A
(`Implementation_Plans/Plan_runnable-comparison-with-direct-blender-python-on-unfamiliar_2026-12-06_F7AFD82A/PLAN.md`),
ready at revision 3, canonical SHA-256
`7c152e818c800d6ee4cbc7cfbbae21461249a60b20d30f6cfaeef5003be463c4`. This file does not restate it.
The tracker changes only on the owner's invocation of the plan skill (DEC-019). Execution evidence
lives in `task.json`, whose `plan` list carries TASK-001 to TASK-033 with their status and
artifacts, and in `docs/engineering/route-comparison-c284/`.

## Phases, in order

| Phase | Title | Depends on | Estimate (hours) | Planned day |
| --- | --- | --- | ---: | --- |
| PHASE-001 | Selection, starting state and opening records | — | 1.5 | 1 |
| PHASE-002 | The design of the comparison, before anything is built | PHASE-001 | 1.5 | 1 |
| PHASE-003 | The assemblies' specifications, the tasks and the manifest | PHASE-002 | 2 | 1 |
| PHASE-004 | The two routes prepared | PHASE-003 | 5 | 2 |
| PHASE-005 | The runner and the scorer | PHASE-003 | 5 | 2 |
| PHASE-006 | Scripted references and limits | PHASE-004, PHASE-005 | 2 | 3 |
| PHASE-007 | Practice attempts and the workload | PHASE-006 | 4 | 3 |
| PHASE-008 | The rule, the analysis, the freeze and the admission | PHASE-007 | 2 | 3 |
| PHASE-009 | Records, checks, the closing review and the decision | PHASE-008 | 5 | 4 |
| PHASE-010 | Integration and closing | PHASE-009 | 1 | 4 |

The estimates rest on C283's 553 recorded minutes and on C273 and C274, each of which built one half
of the earlier comparison in one scope (DEC-005). TASK-011 and TASK-012 write disjoint files and may
run in parallel in separate worktrees with their own environments (DEC-018).

## Stopping

The scope stops at its readiness statement and integration, at a concrete blocker, or when the box
of four working days or the practice allowance of 30 attempts is exhausted (REQ-028). No measured
attempt starts in this scope. On a miss the scope closes with the achieved result and the specific
blocker, and the owner decides what follows.
