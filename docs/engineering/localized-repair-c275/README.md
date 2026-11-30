# C275: the measured C253 agent trial

This directory holds the record of the first measured run of the frozen C253 comparison:
`claude-opus-5-5` through Claude Code on the owner's subscription, at effort `medium`, on the
OntoKin route and the direct Blender/Python route, with the 36 attempts of the plan in force
run once by C274's admitted launch command. Nothing frozen or admitted changes.

- Task record: [docs/workflow/tasks/C275](../../workflow/tasks/C275/).
- Requirements: [TRD-20261129-22EAACD0](../../../TRDs/trd_c253-measured-agent-trial-run-report-audit-and-next-action_2026-11-29.md),
  revision 2.
- Plan: PLAN-20261130-28EBC13D, revision 3.

The result is a qualification on one public, previously used assembly family with three
cases. It can show consistency, failure modes and interaction costs on those cases. It cannot
support a claim that either route is better.

## What is here

The files of this table are added as the plan's steps make them. A row whose file does not
exist yet names the step that will make it.

| Place | Holds | Step |
| --- | --- | --- |
| [EFFORT.md](EFFORT.md) | The scope's working time and model usage, and how each is taken | TASK-003 onward |
| `EFFICIENCY-DECISION.md` | The owner's decision of U02 on efficiency, recorded before the launch | TASK-006 |
| `ANALYSIS-SPEC.md` | How every table, part of token use and annotation is made, fixed before the launch | TASK-007 |
| `launch/` | The measuring script, the wrapper with its halt rule, and their tests | TASK-008 |
| `LAUNCH-RECORD.md` | The owner's authorization and answers, the allowance observation, the notices, the exact command line, and what happened at the launch | TASK-009 to TASK-015 |
| `analysis/` | The preservation script and the analysis scripts, with their tests | TASK-016, TASK-018 |
| `evidence/` | Published evidence: the measurements, the inventory and preservation record, the run's tables, the token parts, the accounts, the annotations, the scan, the checks and the review | TASK-011 onward |
| `REPORT.md` | The report, with the recommended next scope | TASK-023, TASK-024 |
| `REMAINING-REQUIREMENTS.md` | What a later study still requires, beside C274's unchanged list | TASK-024 |
| `REQUIREMENTS-AUDIT.md` | The audit of every requirement and every changed file | TASK-027 |
| `INTEGRATION.json` | The lease, the merge, the checks of the resulting main and the disposition of branches and worktrees | TASK-029, TASK-030 |

## Places outside the repository

| Label | Place beside the clone | Holds |
| --- | --- | --- |
| executing checkout | `../OntoKin-worktrees/c275`, on `work/c275-measured-agent-trial` | The worktree from which the run is launched, with its own `.venv` (DEC-005) |
| working output | `../OntoKin-local/c275/` | The measurements, the run directories (`measured/run-1`, and a new numbered directory for any further launch), the console logs, the archive and the driver output |

The raw records of the run are not committed. They hold home-directory paths and can hold the
account's email address, and the repository is public (DEC-008). What is published here is
derived from them, cleaned of host paths and scanned.
