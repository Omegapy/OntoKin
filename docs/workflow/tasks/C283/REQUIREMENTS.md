# C283 requirements

The requirements baseline is the approved
[TRD-20261204-09AA7216](../../../../TRDs/trd_stage-3-geometry-repair-and-readiness-evidence-after-c282_2026-12-04.md),
revision 2, SHA-256 `5d9422e55cd85260882e94ef3d2a2672bdddb69dc90e72050fb8bf1eb87b493f`. The TRD
states each requirement in full, with its sources, acceptance criteria and dependencies, and this
file does not restate them. `task.json` carries REQ-001 to REQ-034 and records their status and evidence.

The plan is PLAN-20261205-5026EB14, ready at revision 3, with canonical SHA-256
`345fc376022ba88a9a1046ada2799c32a9b8aa32310726671cec1df72a1426c9`. Its tasks TASK-001 to TASK-044
carry the TRD's acceptance lines (DEC-001), and `task.json` lists them under `plan`.

## Authority and selection

- **TRD.** The owner approved the requirements document on 2026-12-04: "I approve". Revision 2 is
  its `trd_done` record.
- **Plan.** The owner approved the plan at revision 1 with DEC-001 to DEC-019 as written: "I
  approve". Revision 2 records that approval and revision 3 is the ready record.
- **Selection for execution (REQ-001, DEC-003).** On 2026-12-04 (America/Denver), at about
  04:29Z on 2026-12-05, the owner instructed: "execute
  Implementation_Plans/Plan_stage-3-geometry-repair-and-readiness-evidence-after-c282_2026-12-05_5026EB14/PLAN.md".
  No task record, branch, worktree, issue or pull request existed for this scope before that, and
  issue 314 had not been touched.
- **The one message of TASK-002.** The model, client, settings, split and ceilings of the sessions,
  the contingency session, the second copy of the raw session records and the notices for the long
  runs. The answers are in
  `docs/engineering/stage3-geometry-repair-c283/OWNER-DECISIONS.md` on the work branch.
- **Decisions that stay with the owner.** The instruction does not make them. They are asked for
  only if they arise:
  - a client, model, effort or configuration that differs from the authorized one at a launch;
  - a product change for the closing repair (DEC-005);
  - a change of a camera, a region or the measure after the first render;
  - a change of the criteria after the first judged session;
  - a change of a limit, a ceiling or a budget;
  - a review finding closed by decision;
  - what follows each outcome, a miss, an exhausted box or an exhausted session allowance.

## The box

Three working days (REQ-002, DEC-016), a scope-control limit and not a forecast. A working day is
a calendar day (America/Denver) on which the scope's session works. The first is 2026-12-04, on
which the selection came at about 21:29 local time. `task.json` counts the days used under
`time_tallies`.
