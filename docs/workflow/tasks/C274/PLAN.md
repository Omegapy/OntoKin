# C274 implementation plan

Base: `a538296090391531f891ecb0c75dbcb2c0deccbd`. Branch:
`work/c274-agent-trial-preparation`, in the worktree `../OntoKin-worktrees/c274` with its own
`.venv`. Director and integration owner token: `c274-4ca489dc9669`. Scope issue:
[292](https://github.com/Omegapy/OntoKin/issues/292).

The steps, dependencies and acceptance criteria below are those of PLAN-20261129-EA9AD717,
revision 3 (canonical SHA-256 `7606f77772979486ab1d37407963ee57f2deb3c9d0d426bd2e0b9af682df813a`),
which the owner approved and instructed to execute on 2026-11-29. That plan's tracker stays
untracked in the owner's main checkout, because it is bound to that project root (DEC-004),
and it is not mutated while the plan runs: its skill acts only on the owner's explicit
invocation. [task.json](task.json) is the acceptance ledger; a session that can read both
reports a mismatch and does not synchronize them. Requirements:
[REQUIREMENTS.md](REQUIREMENTS.md). The artifact names in task.json are the plan's proposed
target artifacts; where a task gives a concrete name that differs, the deviation table says so.

## Phases and estimates

The estimates are those of DEC-015, taken from C273's recorded effort. They are estimates,
not commitments. A phase that takes more than half again of its upper figure is reported to
the owner with the reason and the options before it continues (REQ-044).

| Phase | Title | Depends on | Estimate of session working time |
| --- | --- | --- | --- |
| PHASE-001 | Selection, starting state and task record | None | about 20 min |
| PHASE-002 | Trial contract, reuse record and responsibilities | PHASE-001 | 30 to 45 min |
| PHASE-003 | Execution contract: the facts and the owner's choice | PHASE-001 | 20 to 30 min, and the owner's decision |
| PHASE-004 | The inputs of a thread | PHASE-002 | 60 to 90 min, side by side with PHASE-005 and PHASE-006 |
| PHASE-005 | The runner with a fake provider | PHASE-002 | 60 to 90 min, side by side |
| PHASE-006 | Checking additions and the open controls | PHASE-002 | 60 to 90 min, side by side |
| PHASE-007 | Integration of the streams and the executed controls | PHASE-004, PHASE-005, PHASE-006 | 45 to 60 min |
| PHASE-008 | Provider connection, workload and the decision on the plan | PHASE-003, PHASE-007 | 30 to 45 min, and the owner's decision |
| PHASE-009 | The launch command, the admission record and the lists | PHASE-008 | about 30 min |
| PHASE-010 | Checks, report and independent review | PHASE-009 | 75 to 100 min, of which about 21 for each run of the routine driver |
| PHASE-011 | Integration and closing | PHASE-010 | 20 to 30 min |

The sum is about five and a half to seven and a half hours, without the time spent waiting
for the owner. Measured times are kept in
[SETUP-EFFORT.md](../../../engineering/localized-repair-c274/SETUP-EFFORT.md).

## Order and dependencies

| Step | Phase | Title | Requirements | Depends on |
| --- | --- | --- | --- | --- |
| TASK-001 | PHASE-001 | Reconcile the starting state and report it | REQ-001 | None |
| TASK-002 | PHASE-001 | Create the branch, the worktree and its environment | REQ-001 | TASK-001 |
| TASK-003 | PHASE-001 | Create the task record and the declaration commit | REQ-001, REQ-037, REQ-044 | TASK-002 |
| TASK-004 | PHASE-001 | Publish the declaration checkpoint | REQ-001 | TASK-003 |
| TASK-005 | PHASE-001 | Recall memory and review the records the work relies on | REQ-038 | TASK-003 |
| TASK-006 | PHASE-001 | Verify the OpenUSD tools and record the inventory | REQ-036 | TASK-004 |
| TASK-007 | PHASE-001 | Report the mismatch of C273's plan tracker | REQ-035 | TASK-004 |
| TASK-008 | PHASE-002 | Write the reuse record against C272 and C273 | REQ-002, REQ-003 | TASK-004 |
| TASK-009 | PHASE-002 | Agree and commit the trial contract and the tool definitions | REQ-012, REQ-015, REQ-016, REQ-018, REQ-019, REQ-020, REQ-021, REQ-022 | TASK-008 |
| TASK-010 | PHASE-002 | Assign the three responsibilities and prepare the workers |  | TASK-009 |
| TASK-011 | PHASE-003 | Gather the facts for the execution contract | REQ-004, REQ-005, REQ-006, REQ-007, REQ-016 | TASK-004 |
| TASK-012 | PHASE-003 | Put the comparison before the owner and record the choice and the authorization | REQ-004, REQ-005, REQ-006, REQ-007, REQ-016 | TASK-011 |
| TASK-013 | PHASE-004 | Write the neutral task sheet | REQ-009 | TASK-010 |
| TASK-014 | PHASE-004 | Write the OntoKin route's reference pack | REQ-010, REQ-038 | TASK-010 |
| TASK-015 | PHASE-004 | Write the Blender/Python route's reference pack | REQ-010, REQ-038 | TASK-010 |
| TASK-016 | PHASE-004 | Set the packs side by side and freeze the inputs by hash | REQ-009, REQ-010, REQ-037 | TASK-013, TASK-014, TASK-015 |
| TASK-017 | PHASE-005 | Write the provider interface and the fake provider | REQ-029, REQ-030 | TASK-010 |
| TASK-018 | PHASE-005 | Write the request composer and the start of a thread | REQ-008, REQ-012, REQ-038 | TASK-017 |
| TASK-019 | PHASE-005 | Write the attempt workspace and the Blender route's tools | REQ-011, REQ-017, REQ-018 | TASK-017 |
| TASK-020 | PHASE-005 | Write the OntoKin route's tools over the Agent/0.2 service | REQ-003, REQ-015, REQ-017, REQ-018 | TASK-017 |
| TASK-021 | PHASE-005 | Write the attempt record | REQ-005, REQ-006, REQ-012, REQ-019 | TASK-017 |
| TASK-022 | PHASE-005 | Write the limit counters and the usage accounting | REQ-015, REQ-016 | TASK-021 |
| TASK-023 | PHASE-005 | Carry each submission into the qualified staging, rebuild and judgment | REQ-003, REQ-017 | TASK-019, TASK-020, TASK-021 |
| TASK-024 | PHASE-005 | Write the reconciliation after an interruption | REQ-020 | TASK-023 |
| TASK-025 | PHASE-005 | Write the read-only monitor and the usage account | REQ-027, REQ-028 | TASK-021 |
| TASK-026 | PHASE-006 | Write the checker of the attempt record, the mechanisms and the agent's refusal | REQ-002, REQ-019, REQ-021, REQ-022 | TASK-010 |
| TASK-027 | PHASE-006 | Write the scoring of every class of outcome and the usage recomputation | REQ-016, REQ-023, REQ-024 | TASK-026 |
| TASK-028 | PHASE-006 | Write the end-to-end boundary controls for both routes | REQ-025 | TASK-010 |
| TASK-029 | PHASE-006 | Write the OntoKin route's end-to-end controls for a changed default and a missing pin | REQ-026 | TASK-010 |
| TASK-030 | PHASE-007 | Integrate the three streams and run both routes with the fake provider | REQ-003, REQ-008, REQ-011, REQ-027, REQ-028 | TASK-016, TASK-022, TASK-023, TASK-024, TASK-025, TASK-027, TASK-028, TASK-029 |
| TASK-031 | PHASE-007 | Drive an attempt to each limit and exercise missing usage | REQ-015, REQ-016 | TASK-030 |
| TASK-032 | PHASE-007 | Test the access boundary and the permitted feedback | REQ-011, REQ-012, REQ-018 | TASK-030 |
| TASK-033 | PHASE-007 | Exercise authorship, the mechanisms of refusal and every class of outcome | REQ-017, REQ-021, REQ-022, REQ-023 | TASK-030 |
| TASK-034 | PHASE-007 | Exercise timeouts, incidents and interruptions through the complete runner | REQ-020, REQ-024 | TASK-030 |
| TASK-035 | PHASE-007 | Run the boundary and parity controls on the integrated path and write the controls table | REQ-024, REQ-025, REQ-026 | TASK-031, TASK-032, TASK-033, TASK-034 |
| TASK-036 | PHASE-008 | Write the provider adapter for the chosen method | REQ-004, REQ-005, REQ-006, REQ-008, REQ-029, REQ-030 | TASK-012, TASK-030 |
| TASK-037 | PHASE-008 | Check what a thread actually receives on the chosen method | REQ-004, REQ-011, REQ-012 | TASK-036 |
| TASK-038 | PHASE-008 | Make the connectivity check on a toy task, where it is needed and authorized | REQ-007, REQ-028, REQ-030, REQ-037 | TASK-036 |
| TASK-039 | PHASE-008 | Measure the token and time workload | REQ-013 | TASK-036, TASK-016, TASK-030 |
| TASK-040 | PHASE-008 | Write the priced proposal | REQ-007 | TASK-039 |
| TASK-041 | PHASE-008 | Put the workload before the owner and record the decision to keep or amend | REQ-006, REQ-014 | TASK-039, TASK-040 |
| TASK-042 | PHASE-009 | Write the launch command and its README | REQ-007, REQ-011, REQ-022, REQ-031 | TASK-041 |
| TASK-043 | PHASE-009 | Run the complete schedule with the fake provider and C273's scripted package | REQ-002, REQ-005, REQ-017, REQ-022, REQ-031 | TASK-042 |
| TASK-044 | PHASE-009 | Write the trial admission record | REQ-004, REQ-009, REQ-010, REQ-018, REQ-032 | TASK-043 |
| TASK-045 | PHASE-009 | Bring the list of remaining trial requirements up to date | REQ-034, REQ-036 | TASK-044, TASK-006 |
| TASK-046 | PHASE-010 | Run the checks that the changed scope requires and classify failures against main | REQ-039 | TASK-045 |
| TASK-047 | PHASE-010 | Publish the evidence and write the report | REQ-037, REQ-041, REQ-043, REQ-044 | TASK-046 |
| TASK-048 | PHASE-010 | Audit every requirement and every changed file | REQ-002, REQ-006, REQ-007, REQ-029, REQ-030, REQ-036, REQ-038, REQ-042, REQ-044 | TASK-047 |
| TASK-049 | PHASE-010 | Obtain the independent review of the exact candidate | REQ-002, REQ-006, REQ-009, REQ-010, REQ-014, REQ-018, REQ-021, REQ-033 | TASK-048 |
| TASK-050 | PHASE-011 | Integrate under the lease and verify the resulting main | REQ-039, REQ-040 | TASK-049 |
| TASK-051 | PHASE-011 | Resolve the branches and the worktrees | REQ-040 | TASK-050 |
| TASK-052 | PHASE-011 | Close the scope: memory reconciliation, records, tracker readback and closing report | REQ-035, REQ-038, REQ-040, REQ-042 | TASK-051 |

Phase gates: each phase follows the ones it depends on. PHASE-004 (inputs worker), PHASE-005
(Director) and PHASE-006 (checking worker) run side by side after PHASE-002, each in its own
worktree on its own branch from the contract's commit (DEC-005). The provider phase,
PHASE-008, waits for the owner's choice of model and method (PHASE-003) and for PHASE-007.

## Owner decisions inside the scope

The owner's instruction to execute the plan does not give these decisions (DEC-003); each is
asked for at its task and recorded in [task.json](task.json) under `owner_decisions`:

| Decision | Requirement | Asked at |
| --- | --- | --- |
| The model and the method | REQ-004 | TASK-012 |
| The authorization of the method and, for billed use, the ceiling | REQ-007 | TASK-012 |
| A real call on a toy task, if one is needed | REQ-030 | TASK-038 |
| Keeping or amending the frozen plan | REQ-014 | TASK-041 |
| The invocations of the plan skill | REQ-035 | TASK-007 and TASK-052 |

The session reports in plain words after PHASE-002, after PHASE-007 and at closing (DEC-008).

## Ownership

The Director owns the task record, `STATUS.md`, `CURRENT.json`, the reuse record, the trial
contract with the tool definitions, the execution contract, the runner with its adapters, the
fake provider, the controls that run through the runner, the launch command, the admission
record, all shared records, the index and commits of this branch, the main integration lease
and all publication. The inputs worker owns only
`docs/engineering/localized-repair-c274/inputs/` except `inputs/tools/`, on `work/c274-inputs`;
the checking worker owns only `docs/engineering/localized-repair-c274/checks/` on
`work/c274-checks` (assignments in this directory once TASK-010 writes them). The independent
reviewer inspects and reports and changes nothing (DEC-005).

## Deviations from the approved plan

| Step | Plan | What was done | Reason |
| --- | --- | --- | --- |
| DEC-001, DEC-004 | The TRD's revision 2 is the baseline and is committed unchanged | Revision 4 is committed: the owner's markup-only revision 3 with its `trd_done` record | Revision 2's quoted link `[task.json](task.json)` fails the documentation verifier from `TRDs/`; the owner chose the to-trd fix and approved revision 3 (2026-11-29). No requirement changed. |
| PHASE-003 to PHASE-008 order | TASK-036 and TASK-038 follow PHASE-007 | The adapter (TASK-036), the capture against the local recorder (part of TASK-037) and the toy task (TASK-038) were done during PHASE-005, after the execution contract's commit | The owner's choice of a client method changed the provider interface (contract version 3); building and checking the adapter early kept the runner's design right. REQ-004's order holds: the first provider-specific commit (`a66004b3`) follows the owner's recorded choice (`09006be4`). |
| None (owner's direction) | No README change | A note under the README's tagline that the project trains no AI model and builds a tool that AI uses to create 3D shapes and animations | The owner asked for it on 2026-11-29 during PHASE-007; documentation only |
| TASK-010 | Lists no requirement | Mapped to REQ-033 in task.json | The workflow check requires each step to name one; the assignment of the responsibilities keeps the reviewer apart from the builders, which REQ-033 needs. |
