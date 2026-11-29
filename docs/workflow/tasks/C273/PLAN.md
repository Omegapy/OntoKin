# C273 implementation plan

Base: `9b8a7427ce2fbaa64ed85a3d991b10c4bce89059`. Branch:
`work/c273-blender-python-route`, in the worktree `../OntoKin-worktrees/c273` with its own
`.venv`. Director and integration owner token: `c273-619c8efe6a1c`. Scope issue:
[290](https://github.com/Omegapy/OntoKin/issues/290).

The steps, dependencies and acceptance criteria below are those of PLAN-20261129-53596DA6,
revision 4, which the owner approved and instructed to execute on 2026-11-28 (America/Denver).
That plan's tracker stays untracked in the owner's main checkout, because it is bound to that
project root (DEC-004), and it is not mutated while the plan runs: its skill acts only on the
owner's explicit invocation. [task.json](task.json) is the acceptance ledger; a session that
can read both reports a mismatch and does not synchronize them. Requirements:
[REQUIREMENTS.md](REQUIREMENTS.md). The artifact names in task.json are this task's concrete
names for the plan's proposed target artifacts.

## Order and dependencies

| Step | Phase | Title | Requirements | Depends on |
| --- | --- | --- | --- | --- |
| TASK-001 | PHASE-001 | Reconcile the starting state and report it | REQ-001 | None |
| TASK-002 | PHASE-001 | Create the branch, the worktree and its environment | REQ-001 | TASK-001 |
| TASK-003 | PHASE-001 | Create the task record and the declaration commit | REQ-001, REQ-024 | TASK-002 |
| TASK-004 | PHASE-001 | Publish the declaration checkpoint | REQ-001 | TASK-003 |
| TASK-005 | PHASE-001 | Recall memory and review the records the work relies on | REQ-025 | TASK-003 |
| TASK-006 | PHASE-002 | Prepare Blender as approved and record its identity | REQ-007 | TASK-004 |
| TASK-007 | PHASE-002 | Write the coverage record against C272 and the reuse table | REQ-003, REQ-032 | TASK-004 |
| TASK-008 | PHASE-002 | Agree and commit the common data contract | REQ-004, REQ-010, REQ-013, REQ-018 | TASK-006, TASK-007 |
| TASK-009 | PHASE-002 | Record the Blender route's applicability property by property | REQ-006 | TASK-008 |
| TASK-010 | PHASE-002 | Assign the three responsibilities and prepare the workers | REQ-005 | TASK-009 |
| TASK-011 | PHASE-003 | Write the reusable definitions and the assembly entry | REQ-008 | TASK-010 |
| TASK-012 | PHASE-003 | Add the animation, the relationship meanings and the export of the delivery | REQ-010, REQ-006 | TASK-011 |
| TASK-013 | PHASE-003 | Add the route's own unit check | REQ-012, REQ-008 | TASK-011 |
| TASK-014 | PHASE-003 | Freeze the starting states, the endpoints and the invalid candidate | REQ-009, REQ-023 | TASK-012, TASK-013 |
| TASK-015 | PHASE-004 | Write the reader of the Blender route's delivered GLB | REQ-014 | TASK-010 |
| TASK-016 | PHASE-004 | Qualify the reader with corruption controls on artifact bytes | REQ-014, REQ-017 | TASK-015 |
| TASK-017 | PHASE-004 | Write the extension for the Python route's source and revision checks | REQ-015 | TASK-010 |
| TASK-018 | PHASE-004 | Assemble the Blender route's observation for the shared expectations | REQ-016 | TASK-015, TASK-017 |
| TASK-019 | PHASE-005 | Write the staging, revision and promotion harness with its records | REQ-013 | TASK-010 |
| TASK-020 | PHASE-005 | Write the clean-rebuild procedure for the Blender route | REQ-018 | TASK-010 |
| TASK-021 | PHASE-006 | Integrate the three streams and verify the frozen starting states | REQ-009, REQ-014, REQ-016 | TASK-014, TASK-016, TASK-018, TASK-019, TASK-020 |
| TASK-022 | PHASE-006 | Run V1 and V2 on the Blender route | REQ-011, REQ-013, REQ-016 | TASK-021 |
| TASK-023 | PHASE-006 | Run N1 on the Blender route | REQ-012, REQ-013 | TASK-021 |
| TASK-024 | PHASE-006 | Rebuild each accepted delivery of the Blender route | REQ-018 | TASK-022 |
| TASK-025 | PHASE-006 | Run the deliberate-fault and positive controls through the Blender route | REQ-017, REQ-012 | TASK-023, TASK-024 |
| TASK-026 | PHASE-007 | Assemble the documented entry that runs both routes | REQ-020, REQ-002, REQ-003, REQ-018 | TASK-025 |
| TASK-027 | PHASE-007 | Validate the Blender route's GLB files and inspect one playback | REQ-019 | TASK-026 |
| TASK-028 | PHASE-007 | Write the route admission record | REQ-021 | TASK-026 |
| TASK-029 | PHASE-007 | Write the exact list of remaining trial requirements | REQ-022 | TASK-028 |
| TASK-030 | PHASE-007 | Write the manifest that separates trial-facing material from answers | REQ-023 | TASK-026 |
| TASK-031 | PHASE-008 | Run the checks that the changed scope requires and classify failures against main | REQ-026, REQ-032 | TASK-027, TASK-029, TASK-030 |
| TASK-032 | PHASE-008 | Publish the evidence and write the report | REQ-020, REQ-024, REQ-029, REQ-031, REQ-005, REQ-003, REQ-010 | TASK-028, TASK-029, TASK-030, TASK-031 |
| TASK-033 | PHASE-008 | Audit every requirement and every changed file | REQ-002, REQ-005, REQ-030, REQ-031, REQ-032 | TASK-032 |
| TASK-034 | PHASE-008 | Obtain the independent review of the exact candidate | REQ-027 | TASK-033 |
| TASK-035 | PHASE-009 | Integrate under the lease and verify the resulting main | REQ-028, REQ-026 | TASK-034 |
| TASK-036 | PHASE-009 | Resolve the branches and the worktrees | REQ-028 | TASK-035 |
| TASK-037 | PHASE-009 | Close the scope: memory reconciliation, records and closing report | REQ-025, REQ-028, REQ-029 | TASK-036 |

Phase gates: each phase follows the ones it depends on. PHASE-003 (design worker), PHASE-004
(checking worker) and PHASE-005 (Director) run in parallel after PHASE-002, each in its own
worktree on its own branch from the contract's commit (DEC-006). The owner is told what the
contract and the applicability record fix after PHASE-002 and waits only in the three cases
of DEC-007; after PHASE-006 the owner is told the results and the work waits if a case failed
or a rebuild differed (DEC-013). Integration (PHASE-009) waits for the independent review of
the exact candidate (TASK-034).

## Ownership

The Director owns the task record, `STATUS.md`, `CURRENT.json`, the coverage record, the
common data contract, the applicability record, the harness and rebuild code, the end-to-end
controls, the package, all shared records, the index and commits of this branch, the main
integration lease and all publication. The design worker owns only
`docs/engineering/localized-repair-c273/blender_route/` on `work/c273-design`; the checking
worker owns only `docs/engineering/localized-repair-c273/checks/` on `work/c273-checks`
(assignments in this directory once TASK-010 writes them). The independent reviewer inspects
and reports and changes nothing (DEC-006).

## Deviations from the approved plan

| Step | Plan | What was done | Reason |
| --- | --- | --- | --- |
| None yet | | | |
