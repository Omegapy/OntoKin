# MEMORY-M2-20261128 implementation plan

Base: `47e0194d32acbb4c95311d04815884042b1f15c6`. Branch: `work/memory-m2-recall-and-maintenance`, in the worktree
`../OntoKin-worktrees/memory-m2` with its own `.venv`. Director and integration owner token:
`memory-m2-f77915067a9f`. Scope issue: [287](https://github.com/Omegapy/OntoKin/issues/287).

The steps, dependencies and acceptance criteria are those of PLAN-20261128-C8D6C4DD, revision 3
(canonical SHA-256 `341ed350d06e0b34bf3902503fd13744857f591cba9521242e1642b5c598ae6e`), PHASE-006 to PHASE-008. [task.json](task.json) is the acceptance
ledger. Requirements: [REQUIREMENTS.md](REQUIREMENTS.md).

## Order and dependencies

| Step | Phase | Title | Requirements | Depends on | State |
| --- | --- | --- | --- | --- | --- |
| TASK-021 | PHASE-006 | Start the M2 task from the main that holds M1 | REQ-001, REQ-002, REQ-004 | TASK-020 | done |
| TASK-022 | PHASE-006 | Freeze the retrieval evaluation set and measure the literal baseline | REQ-044, REQ-045 | TASK-021 | done |
| TASK-023 | PHASE-006 | Add the ranked mode beside the literal lookup | REQ-005, REQ-028, REQ-029, REQ-034 | TASK-022 | done |
| TASK-024 | PHASE-006 | Bound the default recall and add navigation by exact ID | REQ-022, REQ-030, REQ-032 | TASK-023 | done |
| TASK-025 | PHASE-006 | Extend snapshot selection and the read-only guarantee to every read command | REQ-031, REQ-033 | TASK-024 | done |
| TASK-026 | PHASE-007 | Add the recorded recall at session start | REQ-005, REQ-028, REQ-035 | TASK-024 | done |
| TASK-027 | PHASE-007 | Extend the closeout procedure in the skills and the protocol | REQ-005, REQ-036, REQ-037, REQ-039, REQ-042 | TASK-025 | done |
| TASK-028 | PHASE-007 | Generate the guide's capability summary with a drift check | REQ-038 | TASK-021 | done |
| TASK-029 | PHASE-007 | Exercise reconciliation, no-change and repeated closeout | REQ-036, REQ-037 | TASK-027, TASK-028 | done |
| TASK-030 | PHASE-007 | Exercise stale-input detection and an interrupted update | REQ-040, REQ-041 | TASK-025 | done |
| TASK-031 | PHASE-007 | Revise the policy document for retrieval, capture and publication | REQ-005, REQ-007, REQ-022, REQ-030, REQ-040, REQ-041 | TASK-027, TASK-030 | done |
| TASK-032 | PHASE-008 | Measure the upgraded retrieval and publish the comparison | REQ-044, REQ-045 | TASK-029, TASK-031 | done |
| TASK-033 | PHASE-008 | Assemble the first-release acceptance table and evidence set | REQ-004, REQ-006, REQ-020, REQ-042, REQ-043 | TASK-026, TASK-032 | done |
| TASK-034 | PHASE-008 | Run the M2 candidate checks and classify failures | REQ-046, REQ-047, REQ-052 | TASK-033 | done |
| TASK-035 | PHASE-008 | Review the M2 candidate independently | REQ-048 | TASK-034 | in progress |
| TASK-036 | PHASE-008 | Integrate M2 and verify the resulting main | REQ-049 | TASK-035 | not done |
| TASK-037 | PHASE-008 | Close the first release | REQ-004, REQ-036, REQ-039, REQ-050, REQ-051, REQ-052 | TASK-036 | not done |

Phase gates: the evaluation fixture is committed before any commit that adds or tunes ranking
(TASK-022, DEC-008); its held-back part is written by a separate worker, kept outside the checkout
and opened only after the commit that freezes the ranking. Integration (TASK-036) waits for the
independent review of the exact candidate (TASK-035).

## Ownership

The Director owns the task record, `STATUS.md`, `CURRENT.json`, the catalogs as their canonical
writer, the commits of this branch, the main-integration lease and all publication. Workers own only
the paths assigned to them. The reviewer inspects and reports and changes nothing (DEC-009).

## Deviations from the approved plan

- The code of TASK-023 to TASK-025 and the tool parts of TASK-028 (the summary generator) and TASK-030
  (the digest-guarded `memory-apply`) landed in one commit, `b62912c8`, because they share
  `tools/workflow_memory.py`, `tools/chat_workflow.py` and `tests/test_workflow_memory.py`. Each step
  keeps its own acceptance evidence; the rendered summary, the exercises and the records follow in
  their own commits.
- GOAL.md is edited in one phrase, against DEC-012's choice to change nothing in it: the owner approved the
  proposed wording in this session on 2026-11-28 (commit `74c7ff93`), and the three entries bound to GOAL.md
  were re-reviewed. The independent re-review covers the edit.
- The default context budget is 20,000 characters, not the brief's starting value of 12,000, after
  the check against the real entries recorded in `LIMITS-CHECK.json` (REQ-003, REQ-030).
