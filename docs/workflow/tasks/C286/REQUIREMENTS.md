# C286 requirements

The requirements baseline is the approved
[TRD-20261206-1B10A61C](../../../../TRDs/trd_authoring-interface-repair-ontokin-author-0-3_2026-12-06.md),
revision 2, SHA-256 `d2d30e60541bb41057b78529f1b47bf90db4c30c320992ddd0ba420d522391dd`. The TRD
states each requirement in full, with its sources, acceptance criteria and dependencies, and this
file does not restate them. `task.json` carries REQ-001 to REQ-015 (59 acceptance lines) and records
their status and evidence.

The plan is PLAN-20261207-F8DC3C7B, ready at revision 3, with canonical SHA-256
`879459f7dc8f3f3586e73a5afa59741518034f761bed68bcd0c60c12a81adf35`. Its tasks TASK-001 to TASK-024
carry the TRD's acceptance lines (DEC-001), and `task.json` lists them under `plan`.

## Authority and selection

- **TRD.** The owner approved the requirements document on 2026-12-06: "I approve", for revision 1
  as presented. Revision 2 is its `trd_done` record.
- **Plan.** The owner approved the plan at revision 1 with DEC-001 to DEC-018 as written: "I
  approve". Revision 2 records that approval and revision 3 is the ready record.
- **Selection for execution (REQ-001, DEC-003).** On 2026-12-06 (America/Denver), at
  04:16:23Z on 2026-12-07 (21:16 local; the session record), the owner instructed:
  "/goal execute Implementation_Plans/Plan_authoring-interface-repair-ontokin-author-0-3_2026-12-07_F8DC3C7B/PLAN.md".
  No task record, branch, worktree, issue or pull request existed for this scope before that.
- **Decisions that stay with the owner** (the plan's execution authority). The instruction does
  not make them:
  - the authorization of the model attempts with their numbers and their ceiling, asked in one
    message once the scripted checks and the scope's programs are committed (TASK-017, DEC-010);
  - only if they arise: the decision to resume a stopped sequence, a phase on a third working day,
    a mandatory review finding closed by decision, and what follows a miss.

  Every answer is recorded in `docs/engineering/authoring-repair-c286/OWNER-DECISIONS.md` on the
  work branch, with its date and its words, before the action that it permits.

## The box

Two working days (REQ-001, DEC-005), a scope-control limit and not a forecast. A working day is a
calendar day (America/Denver) on which the scope's session works, counted from the day of the
owner's instruction (D284). The instruction came at 21:16 local time on 2026-12-06, so the first
working day is 2026-12-06 and the second 2026-12-07. `task.json` counts the days used under
`time_tallies`, with an estimate for each phase.
