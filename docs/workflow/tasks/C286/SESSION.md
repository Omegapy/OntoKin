# C286 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-12-07 (America/Denver), working day 2, after the second after-measurement (TASK-021); the Director, a Claude Code session (claude-opus-5-5, client 2.1.335) in the Claude desktop application. The first checkpoint was the opening, on 2026-12-06.
- Task: C286, Authoring interface repair: ontokin.author/0.3; owner token in `task.json`.
- Execution mode: `local`, from the owner's instruction to execute the ready plan PLAN-20261207-F8DC3C7B; recorded in `task.json`.
- Worktree and branch: `../OntoKin-worktrees/c286-authoring-repair` on `work/c286-authoring-repair`, created from the opening commit on main.
- Objective: execute PLAN-20261207-F8DC3C7B up to the decision record, integration and closing.

## Context loaded

- Read-set: AGENTS.md, CLAUDE.md, LOCAL-START-HERE.md, ROLE.md, GOAL.md, CURRENT.json, STATUS.md (lease), PROTOCOL.md, HANDOFF.md at `7bba2214`; the TRD in full and the plan with its eight phases in full; C285's opening task record as a template.
- Recall: pending, at the start of TASK-002 in the worktree.

## Source

- Base: main `7bba2214`, the revision that the requirements document and the plan cite; the opening commit on main above it.

## Work

- Done: TASK-001 to TASK-023. The specification's entry for 0.3 and its sections D1 to D12 were each committed
  before their code, with one exception that the specification states: the rule of D1 that a next step names only
  listed operations (1341aed3) was written about 36 minutes after the code that already followed it (081e4b07). The
  changes are in `ontokin/authoring/` only. The owner's authorization of the model attempts was recorded before any
  attempt (539dd832).
- Every figure of a measurement below is an engineering measurement on development cases that the interface was
  tuned on (C284's spent variants, run before by C285). The figures state no advantage of either route and no
  outcome of C284's frozen rule.
- The first after-measurement, A01 to A30 on edc05a91, missed the exit measure on construction (46,402 against
  40,659) and is a development measurement. D12 (e0a8da8d, then de223570) and D15 and D16 followed. The new candidate
  39f57ea6's checks show no new or worsened failure.
- The second after-measurement, B01 to B30 on 39f57ea6, meets the exit measure on all five kinds: construction 1.27,
  local-edit 1.56, dependent-change 1.25, replacement 1.33 and recovery 1.60, with 30 of 30 attempts successful
  (`BEFORE-AND-AFTER.md`). The scope has spent 1,840,974 counted tokens of the ceiling of 12,000,000.
- The separate review (74476fb6, at 1e2e711e) recomputed every figure two ways and rescored all 76 attempts with no
  difference, and accepted on condition of F1 and F2. Both were corrected in the final candidate d93b9638 (two test
  files under tests/; `ontokin/authoring` tree unchanged, 8063d6fc), and one further reading closed them and accepted
  (REREAD.md, 1b80cdec). The routine driver and the other checks on d93b9638 show main's known failures only
  (`evidence/CHECKS.json`).
- `REQUIREMENTS-AUDIT.md`: 59 lines, 50 met, 6 met with a note, 1 not met (REQ-014 line 6: four check runs announced
  only after they had started), 2 pending (the integration and the closing). `DECISION.md` proposes the second
  measurement as a later scope and selects nothing.
- Next: TASK-024, the PR, the main integration lease, the merge, the checks of the resulting main and the closing.

## Coordination

- Workers: the Director only so far. The lease is acquired and released by the opening commit.

## Delivery

- Not integrated.
