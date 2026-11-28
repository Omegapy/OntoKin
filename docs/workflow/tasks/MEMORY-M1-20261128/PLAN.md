# MEMORY-M1-20261128 implementation plan

Base: `816a668bd0288b0f841c903c3e62ec3592dad562`. Branch: `work/memory-m1-evidence-foundation`, in the worktree
`../OntoKin-worktrees/memory-m1` with its own `.venv`. Director and integration owner
token: `memory-m1-8c221f286adc`. Scope issue: [285](https://github.com/Omegapy/OntoKin/issues/285).

The steps, dependencies and acceptance criteria below are those of PLAN-20261128-C8D6C4DD,
revision 3 (canonical SHA-256 `341ed350d06e0b34bf3902503fd13744857f591cba9521242e1642b5c598ae6e`), which the owner approved and instructed to
execute on 2026-11-28; M1 is its PHASE-001 to PHASE-005. The plan's tracker is operated in
the owner's main checkout, because it is bound to that project root (DEC-004).
[task.json](task.json) is the acceptance ledger; a session that can read both reports a
mismatch and does not synchronize them. Requirements: [REQUIREMENTS.md](REQUIREMENTS.md).

## Order and dependencies

| Step | Phase | Title | Requirements | Depends on | State |
| --- | --- | --- | --- | --- | --- |
| TASK-001 | PHASE-001 | Reconcile the starting state and report it | REQ-001 | None | done |
| TASK-002 | PHASE-001 | Preserve the local records and bring the main checkout up to date | REQ-001 | TASK-001 | done |
| TASK-003 | PHASE-001 | Create the M1 branch, worktree and environment | REQ-002, REQ-046 | TASK-002 | done |
| TASK-004 | PHASE-001 | Create the M1 task record with the requirements document on the branch | REQ-001, REQ-002, REQ-003, REQ-004 | TASK-003 | done |
| TASK-005 | PHASE-001 | Publish the M1 declaration checkpoint | REQ-002 | TASK-004 | done |
| TASK-006 | PHASE-002 | Record the baseline inventory of both catalogs | REQ-009, REQ-023 | TASK-005 | done |
| TASK-007 | PHASE-002 | Finalize and write the version-2 contract | REQ-003, REQ-005, REQ-006, REQ-007, REQ-010, REQ-011, REQ-012, REQ-013, REQ-015, REQ-016, REQ-017, REQ-018, REQ-022, REQ-042 | TASK-006 | done |
| TASK-008 | PHASE-002 | Implement the readers and validators for both versions | REQ-008, REQ-010, REQ-011, REQ-012, REQ-013, REQ-022, REQ-023, REQ-026 | TASK-007 | done |
| TASK-009 | PHASE-003 | Implement the byte checks of source bindings | REQ-011, REQ-012, REQ-018, REQ-020, REQ-033, REQ-034 | TASK-008 | done |
| TASK-010 | PHASE-003 | Implement the computed assessments, the diagnostics and the reverse map | REQ-010, REQ-013, REQ-014, REQ-015, REQ-016, REQ-017, REQ-019 | TASK-009 | done |
| TASK-011 | PHASE-003 | Add the audit command with snapshot selection | REQ-005, REQ-021, REQ-031, REQ-033 | TASK-010 | done |
| TASK-012 | PHASE-004 | Implement the migration with its mapping report | REQ-009, REQ-024, REQ-040 | TASK-006, TASK-009 | done |
| TASK-013 | PHASE-004 | Migrate both catalogs and publish the mapping | REQ-009, REQ-024, REQ-026, REQ-040 | TASK-011, TASK-012 | done |
| TASK-014 | PHASE-004 | Review, bind and classify the priority records | REQ-010, REQ-011, REQ-015, REQ-019, REQ-025 | TASK-013 | done |
| TASK-015 | PHASE-004 | Correct the guide's hinge guidance | REQ-027 | TASK-005 | done |
| TASK-016 | PHASE-005 | Assemble the M1 acceptance table and evidence set | REQ-006, REQ-020, REQ-026, REQ-042, REQ-043 | TASK-013, TASK-014, TASK-015 | done |
| TASK-017 | PHASE-005 | Run the M1 candidate checks and classify failures | REQ-046, REQ-047, REQ-052 | TASK-016 | done |
| TASK-018 | PHASE-005 | Review the M1 candidate independently | REQ-048 | TASK-017 | in progress |
| TASK-019 | PHASE-005 | Integrate M1 and verify the resulting main | REQ-026, REQ-049 | TASK-018 | not done |
| TASK-020 | PHASE-005 | Close the M1 task and report to the owner | REQ-004, REQ-050, REQ-051 | TASK-019 | not done |

Phase gates: each phase follows the one before it. The contract documents (TASK-007) exist
before any commit that migrates catalog data, and the readers and validators (TASK-008)
precede the migration commit (REQ-023). Integration (TASK-019) waits for the independent
review of the exact candidate (TASK-018). At the close of M1 the session gives the closing
report; CURRENT then names M2 as the next step of the same selection (DEC-003).

## Ownership

The Director owns the task record, `STATUS.md`, `CURRENT.json`, the catalogs as their
canonical writer, the index and commits of this branch, the main-integration lease and all
publication. Workers own only the paths assigned to them and return results to the
Director. The independent reviewer inspects and reports and changes nothing (DEC-009).

## Deviations from the approved plan

None in the order or content of the steps. The independent review of `a048bb3e` required changes,
and so did the re-review of `5c5b2144`; under TASK-018 the changes were made. The checks of the
changed candidate and the further re-review are recorded as they happen
([response](../../../engineering/development-memory-20261128/m1/review/RESPONSE.md)). A deviation is recorded here with the step, what the plan says, what was done
and the reason.
