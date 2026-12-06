# C285 session checkpoint

## Identity

- Checkpoint time and author identity: 2026-12-06 (America/Denver), working day 1; the Director, a Claude Code session (claude-opus-5-5, client 2.1.337) in the Claude desktop application.
- Task: C285, Measured pilot of the frozen comparison with direct Blender/Python; owner token in `task.json`.
- Execution mode: `local`, from the owner's instruction to execute the ready plan PLAN-20261206-4E26EF29; recorded in `task.json`.
- Worktree and branch: `../OntoKin-worktrees/c285-measured-pilot` on `work/c285-measured-pilot`, created from the opening commit on main.
- Objective: execute PLAN-20261206-4E26EF29 up to the decision record, integration and closing.

## Context loaded

- Read-set: AGENTS.md, CLAUDE.md, LOCAL-START-HERE.md, ROLE.md, STATUS.md (current workflow and lease), CURRENT.json and PROTOCOL at `b6304a40`; the TRD and the plan with its eight phases (phases 1 to 4 in full); C284's task record and opening commit as templates.
- Recall: pending, at the start of PHASE-002 in the worktree.

## Source

- Base: main `b6304a40`, the revision that the requirements document and the plan cite; the opening commit on main above it.

## Work

- Requirements: none completed yet.
- Next: TASK-002 and TASK-003, then PHASE-002 and PHASE-003.

## Coordination

- Workers: the Director only so far. The lease is acquired and released by the opening commit.

## Delivery

- Not integrated.

## Closing checkpoint

- Time: 2026-12-06, working day 1 of 1 (America/Denver); the Director, the same Claude Code session, after two compactions of its context. The checkpoint above was not updated between the opening and this closing; the task record, the commits and the effort record carry the work in between.
- Delivered: the requalification of the upgraded Mac on practice material; the scope's driver, ledger, account, cost breakdown, contamination search and records' scripts, tested; the owner's decisions D1 to D3 before the first measured attempt; the launch check; the 60 measured attempts once and in order (22:19:43Z to 22:48:49Z, no stop, 60 of the 66 launches the ceiling allowed); the account, the frozen analysis (outcome 5), the breakdown, the report, the separate review (accepted after two record corrections) and the decision record ([DECISION.md](../../../engineering/measured-pilot-c285/DECISION.md)).
- Requirements: 116 acceptance lines; 106 met, 7 met with a note, 3 not met (REQ-011 line 6, REQ-017 line 4, REQ-024 line 4), none pending ([audit](../../../engineering/measured-pilot-c285/REQUIREMENTS-AUDIT.md)).
- Checks: the routine driver at 6f2a232b (code equal to the final candidate's and main's) shows main's known baseline only; the focused tests (29, 3, 12), the workflow check, the freeze and admission checks passed at 88cc7019; the documentation verifier fails only by main's known TRD link ([CHECKS.json](../../../engineering/measured-pilot-c285/evidence/CHECKS.json)).
- Integration: lease c3247d5d, PR321 merged at a2666e4a against the head a7b8524c, read back; the resulting main's checks as above ([INTEGRATION.json](../../../engineering/measured-pilot-c285/INTEGRATION.json)). The closing commit releases the lease.
- Branches and worktrees: work/c285-measured-pilot deleted on the remote at the merge and locally; work/c285-review (local, never pushed) merged into the work branch and deleted; the four worktrees of the scope removed.
- Next: the owner's direction. The proposal is FOLLOW-UPS row 1 (the repair of the authoring interface, then a second measurement with fresh reserved tasks). The learning closeout follows as a separate records commit.

## Learning closeout and a correction of the closing commit

- Disposition `updated`: four new lessons, memory-c285-usage-without-a-result-event-is-a-lower-bound (F1), memory-c285-write-the-manifest-after-the-last-rewrite (F2), memory-c285-prepare-after-run-scripts-before-a-measured-run (REQ-011 line 6) and memory-c285-gate-a-commit-on-the-check-exit-status, validated with memory-apply against the catalogs' expected digests. memory-c281-notice-before-a-long-run-is-its-own-message stays applicable; this scope did not apply it to the review (REQ-024 line 4).
- The closing commit 918a9517 was made although the workflow check had failed (its exit status was hidden by a pipe): the task record said done while its 26 requirements still said not_done, and the opening's documentation check said failed. This records commit corrects it: each requirement is done with the audit's verdict beside it (three not met), the closing checks are recorded, and the opening's documentation check is classified as main's known baseline, with its first result kept in its note.
