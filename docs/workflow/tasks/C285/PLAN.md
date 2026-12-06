# C285 plan

The plan is the managed tracker
PLAN-20261206-4E26EF29
(`Implementation_Plans/Plan_measured-pilot-of-the-frozen-comparison-with-direct-blender_2026-12-06_4E26EF29/PLAN.md`),
ready at revision 3, canonical SHA-256
`fdbb739e2373f9db7074ac0ffbb114b7ead947a6fc216134e50bdb8df1417472`. This file does not restate it.
The tracker changes only on the owner's invocation of the plan skill (DEC-019). Execution evidence
lives in `task.json`, whose `plan` list carries TASK-001 to TASK-025 with their status and
artifacts, and in `docs/engineering/measured-pilot-c285/`.

## Phases, in order

| Phase | Title | Depends on | Estimate (hours) |
| --- | --- | --- | ---: |
| PHASE-001 | Selection, starting state and opening records | — | 0.5 |
| PHASE-002 | Requalification of the upgraded Mac on practice material | PHASE-001 | 0.75 |
| PHASE-003 | The scope's own programs, tested on practice material | PHASE-001 | 1.5 |
| PHASE-004 | The owner's decisions and the records before the first measured attempt | PHASE-002, PHASE-003 | 0.75 |
| PHASE-005 | The measured run | PHASE-004 | about 1 at the estimate, up to about 11.5 at the upper bound |
| PHASE-006 | Verdicts, analysis and the report | PHASE-005 | 1.25 |
| PHASE-007 | The review, the checks and the decision | PHASE-006 | 2 |
| PHASE-008 | Integration and closing | PHASE-007 | 0.5 |

About 8.25 hours at the pilot plan's estimate, all on 2026-12-06 (DEC-005). A wait for the usage
window that follows the preparation lies between PHASE-004 and the launch check (DEC-011).

## Stopping

The scope stops at the decision record and integration, at a concrete blocker, or under REQ-023: a
requalification that does not reproduce, a permission or authorization not given, a missing frozen
client, an exhausted box, a stopped sequence that is not resumed, or a review that does not accept.
On a miss the scope closes with the achieved result and the specific blocker, and the owner decides
what follows.
