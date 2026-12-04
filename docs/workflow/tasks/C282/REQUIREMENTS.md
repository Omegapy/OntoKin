# C282 requirements

The requirements baseline is the approved
[TRD-20261203-9A2988F6](../../../../TRDs/trd_stage-3-complete-static-exterior-and-verified-edits_2026-12-03.md),
revision 2, SHA-256 `a4750d4b01e61ad86828a1d263a4f4b9b3ba32d0fd25928c37af70fa26a89026`. The TRD
states each requirement in full, with its sources, acceptance criteria and dependencies, and this
file does not restate them. `task.json` carries REQ-001 to REQ-040 and records their status and evidence.

The plan is PLAN-20261203-80D8687F, ready at revision 4, with canonical SHA-256
`079cdca0ec0963d8f92fe28ca8b92b2f2ebd446812236e386017f58e30b1c425`. Its tasks TASK-001 to TASK-045
carry the TRD's acceptance lines (DEC-001), and `task.json` lists them under `plan`.

## Authority and selection

- **TRD.** The owner approved the requirements document as presented at revision 1: "I approve".
  Revision 2 is its `trd_done` record, with the same body.
- **Plan.** The owner approved the plan at revision 2 with DEC-001 to DEC-017 as written: "I
  approve". Revision 3 records that approval and revision 4 is the ready record.
- **Selection for execution (REQ-001, DEC-003).** On 2026-12-03 (America/Denver), at about
  23:55Z, the owner instructed: "execute
  Implementation_Plans/Plan_stage-3-complete-static-exterior-and-verified-edits_2026-12-03_80D8687F".
  No task record, branch, worktree, issue or pull request existed for this scope before that.
- **The one message of TASK-002.** The model, client, settings, split and ceilings of the sessions,
  the contingency session, the second copy of the raw session records and the notices for the long
  runs. The answers are in
  `docs/engineering/stage3-static-exterior-c282/OWNER-DECISIONS.md` on the work branch.
- **Decisions that stay with the owner.** The instruction does not make them. They are asked for
  only if they arise:
  - a client or configuration that differs from the authorized one;
  - a change of the criteria after the first judged session;
  - Manifold on a demonstrated closed-solid Boolean need;
  - a change of a limit, a ceiling or a budget (DEC-016's narrow repair included);
  - a product change for the closing slot (DEC-007);
  - a review finding closed by decision;
  - what follows a miss, an exhausted box or an exhausted session ceiling, and what follows a pass.

## The box

Three working days (REQ-002, DEC-015), a scope-control limit and not a forecast. A working day is
a calendar day (America/Denver) on which the scope's session works. `task.json` counts the days
used under `time_tallies`.
