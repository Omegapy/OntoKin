# C275 requirements

The requirements baseline is the approved [TRD-20261129-22EAACD0](../../../../TRDs/trd_c253-measured-agent-trial-run-report-audit-and-next-action_2026-11-29.md),
revision 2, SHA-256 `00b3b5cd4ec94bd614b025b51e44300724c7985a5366a6879aea147f55abeb83`.
The TRD states each requirement, its sources, its acceptance criteria and its dependencies in
full. This file does not restate them. The titles below are the TRD's own headings, and
`task.json` records status and evidence. A session reads the TRD's sections for the
requirements of the step it carries out. The committed copy of the TRD is byte-identical to
the approved, untracked copy in the owner's main checkout (`cmp`, run between 03:29Z and 03:32Z on 2026-11-30), as
DEC-004 requires.

## Authority and selection

- The owner approved the TRD's content at revision 1 in conversation on 2026-11-29 with the
  words "I approve". Revision 2 is its `trd_done` record and differs only in its metadata block.
- During the TRD's capture the owner decided U02: "Yes, as the recommendation words it". The
  decision is recorded before the launch in
  `docs/engineering/localized-repair-c275/EFFICIENCY-DECISION.md` (REQ-007).
- The owner approved PLAN-20261130-28EBC13D with its decisions DEC-001 to DEC-014 as written,
  and the plan as ready (revision 3, canonical SHA-256 `52842474…c438d47`), on 2026-11-29.
- The owner then instructed, as a session goal: "execute
  Implementation_Plans/Plan_c253-measured-agent-trial-run-report-audit-and-next-action_2026-11-30_28EBC13D/".
  Under DEC-003 this instruction is the selection of the scope that REQ-001 requires. No task
  record, branch, worktree, issue or pull request existed for the scope before it, and nothing
  was installed for it.
- That instruction does not give the decisions that stay with the owner inside the scope:
  - the authorization of the measured run with its ceiling (REQ-004);
  - a correction after a refused launch (REQ-010);
  - a rerun of an attempt (REQ-009);
  - a further model call for counting (REQ-017);
  - the selection of the next scope (REQ-024);
  - a change of the client's configuration (DEC-006);
  - the place of the second copy of the raw records (DEC-008).

  Each is asked for at its task and recorded in `task.json` under `owner_decisions`.

## Base

IR, the recommendation that the TRD captures, reviewed main
`e4236225d383408f14af79cee5e2f9b7a0f95b9e`. The branch starts at the same revision. That
revision was read from the remote with `git ls-remote --heads origin` at 2026-11-30T03:28Z as
the only remote head, and no commit exists after it.

## Scope

One bounded scope in local mode on `work/c275-measured-agent-trial`, in the worktree
`../OntoKin-worktrees/c275` with its own `.venv`. That worktree is also the executing checkout
of the measured run (DEC-005). The TRD's "In scope" section and the plan's scope govern.
Committed files live in [localized-repair-c275](../../../engineering/localized-repair-c275/).
The only change outside that directory, this task directory and the shared closing records is
`authorization.measuredRun` in
[TRIAL-ADMISSION.json](../../../engineering/localized-repair-c274/TRIAL-ADMISSION.json).
Working output lives in `../OntoKin-local/c275/` beside the clone (DEC-002).

Before the names were used on 2026-11-30, the session looked for each of them and found none:

- a remote or local branch `work/c275*` (the only remote head is main);
- a task directory C275 or an engineering directory `localized-repair-c275`;
- an issue or pull request of C275 (the latest are issue 292 and pull request 293, both of
  C274 and closed);
- a worktree under `../OntoKin-worktrees/` (the directory was empty);
- `../OntoKin-local/c275`.

## Exclusions

The TRD's "Out of scope" section and the plan's out-of-scope list govern:

- no change under the launch command's bound paths;
- no second run;
- no work on the later study, the OpenUSD assessment, the agent interface, development memory
  M3 or M4, the C260 groups, receivers, the language, physics or main's known failing test;
- no API key and no paid execution;
- no raw run record in the repository;
- no claim of an advantage of either route.

## Requirements

| ID | Title (the TRD's heading) | Phase where it is met |
| --- | --- | --- |
| REQ-001 | Work starts in local mode, after the owner has selected the scope | PHASE-001 |
| REQ-002 | Nothing frozen or admitted changes | throughout; audited in PHASE-006 |
| REQ-003 | The executing checkout and environment match the admission before the first attempt and after the last | PHASE-002, PHASE-003 |
| REQ-004 | No measured attempt starts without the owner's recorded authorization and ceiling | PHASE-002 |
| REQ-005 | Budget figures are stated as what they are | PHASE-002, PHASE-005 |
| REQ-006 | The allowance and the host are prepared for a run that is mostly unattended | PHASE-002, PHASE-003 |
| REQ-007 | The owner's prospective decision on efficiency is recorded before the first measured attempt | PHASE-002 |
| REQ-008 | The 36 attempts run once, through the admitted launch command, in the frozen order | PHASE-003 |
| REQ-009 | An interruption is handled by the existing commands, and no attempt is replaced | PHASE-003 |
| REQ-010 | A refused launch is reported as a concrete problem and corrected only by a recorded change | PHASE-002, PHASE-003 |
| REQ-011 | The raw records of every started attempt are preserved unchanged and durably | PHASE-004, PHASE-005 |
| REQ-012 | The frozen scoring gives the official outcomes | PHASE-005 |
| REQ-013 | Every attempt is accounted for | PHASE-005 |
| REQ-014 | Final task success leads, and first-submission success carries its qualification | PHASE-005 |
| REQ-015 | Scoring mismatches are identified in both directions, beside the official scores | PHASE-005 |
| REQ-016 | Every refusal names what produced it | PHASE-005 |
| REQ-017 | The report shows what token use consists of | PHASE-005 |
| REQ-018 | Efficiency results of this run are reported as description | PHASE-005 |
| REQ-019 | The local agent follows the threads without taking part and reports how the model used each route | PHASE-003, PHASE-005 |
| REQ-020 | Setup and maintenance effort is reported apart from the effort of an attempt | PHASE-001, PHASE-005 |
| REQ-021 | The limits are visible, and results stay within them | PHASE-005 |
| REQ-022 | Failures stay visible | PHASE-003, PHASE-005 |
| REQ-023 | An independent reviewer audits the report against the raw records | PHASE-006 |
| REQ-024 | The measured result selects one next action | PHASE-005, PHASE-007 |
| REQ-025 | The conditions for the later study are carried forward as proposals | PHASE-005 |
| REQ-026 | Nothing is expanded during this experiment | throughout; audited in PHASE-006 |
| REQ-027 | The checks that the changed scope requires are run | PHASE-006 |
| REQ-028 | The reviewed work is integrated, and the scope closes on the local closing state | PHASE-007 |
| REQ-029 | The effort stays in proportion | throughout |
