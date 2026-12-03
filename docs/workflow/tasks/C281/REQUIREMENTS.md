# C281 requirements

The requirements baseline is the approved
[TRD-20261203-3B4BDCFD](../../../../TRDs/trd_stage-3-arch-correction-of-the-first-body-shell-after-c280_2026-12-03.md),
revision 2, SHA-256 `53297157abb0b838e8243947ca6384c54cdab8a93e4360c5f405eaea4d7ac4c5`. The TRD
states each requirement in full, with its sources, acceptance criteria and dependencies, and this
file does not restate them. `task.json` carries REQ-001 to REQ-020 and records their status and evidence.

The plan is PLAN-20261203-A98B2B14, ready at revision 4, with canonical SHA-256
`0028a6eb21c259d277e63c6d9c56357968aca43c54e33b48f8137af974e385fd`. Its tasks TASK-001 to TASK-022
carry the TRD's acceptance lines (DEC-001), and `task.json` lists them under `plan`.

## Authority and selection

- **Scope.** The owner selected the arch correction as the scope that follows C280's failed gate,
  on 2026-12-03 (America/Denver): "Arch correction (Recommended)". It is recorded in C280's
  `OWNER-DECISIONS.md`, section "At closing".
- **TRD content.** The owner settled the session split, "Two sessions (Recommended)", and the
  box, "1 day, cap 2 (Recommended)". The owner then approved the TRD: "Approve it".
- **Selection for execution (REQ-001, DEC-003).** The owner answered "Plan and execute it", and
  then "Approve and execute" for the plan's revision 1 with DEC-001 to DEC-006 as written. No task
  record, branch, worktree, issue or pull request existed for this scope before that.
- **Decisions that stay with the owner.** The instruction does not make them. They are asked for
  only if they arise:
  - a client or configuration that differs from the authorized one;
  - an extension of the box;
  - a change of a ceiling or of a budget;
  - a change of the representation;
  - what follows a failed gate, a failed session or an exhausted box;
  - a review finding closed by decision.

## Tolerances and rubric

C280's tolerance table (in `docs/workflow/tasks/C280/REQUIREMENTS.md`: 55 rows, 30 exclusions) and
its `RUBRIC.md` judge this scope unchanged (TRD REQ-015). No row is added, removed or relaxed. B2
is evaluated densely along the delivered arch boundary between the stations as well, with its own
tolerance (TRD REQ-006).
