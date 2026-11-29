# C274 requirements

The requirements baseline is the approved [TRD-20261129-85AE43D2](../../../../TRDs/trd_c253-agent-trial-preparation-and-admission_2026-11-29.md),
revision 4, SHA-256 `f153bad4a42ec0e3c02b15e7c6b4c6987b3864a0df5eef4faa0a225ba81f0bf2`.
It states each requirement, its sources, its acceptance criteria and its dependencies in
full. This file does not restate them; the titles below are the TRD's own headings, and
[task.json](task.json) records status and evidence. A session reads the TRD's sections for
the requirements of the step it carries out. The committed copy of the TRD is byte-identical
to the approved one (DEC-004). The plan names revision 2 (SHA-256 `e832fe3f…bbe9b80`); its one
quoted relative link failed the documentation verifier, and on the owner's choice the to-trd
helper made revision 3, which quotes `task.json` as code text and changes nothing else. The
owner approved revision 3 on 2026-11-29; revision 4 is its `trd_done` record.

## Authority and selection

- The owner approved the TRD's exact content on 2026-11-29 (state `trd_done`, revision 2), and
  approved the markup-only revision 3 on the same day (recorded as revision 4, `trd_done`).
- The owner approved PLAN-20261129-EA9AD717 with its decisions DEC-001 to DEC-015 as written
  and the plan as ready (revision 3, canonical SHA-256 `7606f777…df813a`) on 2026-11-29.
- On 2026-11-29 at 16:45Z the owner instructed: "execute
  Implementation_Plans/Plan_c253-agent-trial-preparation-and-admission_2026-11-29_EA9AD717/PLAN.md".
  Under DEC-003 this instruction is the selection of the scope that REQ-001 requires. No
  task record, branch, worktree, issue or pull request existed for the scope before it, and
  nothing was installed for it.
- That instruction does not give the decisions that stay with the owner inside the scope:
  the model and the method (REQ-004), the authorization of the method and the ceiling for
  billed use (REQ-007), keeping or amending the frozen plan (REQ-014), a real call on a toy
  task (REQ-030) and the invocations of the plan skill (REQ-035). Each is asked for at its
  task and recorded in task.json under `owner_decisions`.

## Base and later decisions

IR, the recommendation that the TRD captures, reviewed main
`a538296090391531f891ecb0c75dbcb2c0deccbd`. The branch starts at the same revision, read
from the remote with `git ls-remote --heads origin` at 2026-11-29T16:47Z as its only head;
no commit exists after it. The decisions after that revision on which this scope relies are
the TRD's approval, the plan's decisions DEC-001 to DEC-015 and readiness, and the
instruction to execute it. [START-STATE.json](../../../engineering/localized-repair-c274/START-STATE.json)
records the observation.

## Scope

One bounded scope in local mode on `work/c274-agent-trial-preparation`, in the worktree
`../OntoKin-worktrees/c274`. The TRD's "In scope" section and the plan's scope govern. Code
and committed evidence live in [localized-repair-c274](../../../engineering/localized-repair-c274/):
`runner/` for the runner, its adapters, the fake provider and the launch command; `inputs/`
for the task sheet, the reference packs and the tool definitions; `checks/` for the checking
additions and the controls; `evidence/` for published evidence. Working output lives in
`../OntoKin-local/c274/` beside the clone (DEC-002, DEC-012). The two workers use
`work/c274-inputs` and `work/c274-checks` in `../OntoKin-worktrees/c274-inputs` and
`../OntoKin-worktrees/c274-checks`.

Before the names were used on 2026-11-29 they were looked for and not found: no remote or
local branch `work/c274*`, no task directory C274, no engineering directory
`localized-repair-c274`, no issue or pull request with C274 in its title (the latest are
issue 290 and pull request 291, both of C273), no worktree under `../OntoKin-worktrees/`
(the directory was empty) and no `../OntoKin-local/c274`.

## Exclusions

The TRD's "Out of scope" section and the plan's out-of-scope list govern. In particular this
scope starts none of the 36 measured attempts; sends no request that asks a real model to act
on V1, V2 or N1 or on the keyed-rack design, and tunes no input against a real model's
answers; uses neither a chat thread that the owner opens nor a subagent of the local agent as
the trial's model; builds no second provider, general provider layer, multi-agent planner or
memory backend; adds no language feature, physics, backend, destination, corpus or model
training; changes nothing under `ontokin/`, none of C253's files, the C255 checker or its
contract, the files and evidence of C272 and C273 or any tolerance, except a versioned
amendment beside the unchanged run plan where the owner decides one; makes no OpenUSD-native
assessment; repairs none of main's known failures; and runs no hosted or paid execution that
the owner has not authorized.

## Constraints

- The task's own records are the acceptance ledger; the untracked plan tracker does not
  replace them, and a mismatch between the two is reported, not synchronized.
- The frozen files named above and the observer files of C256 to C267 keep their bytes; new
  records, checks and controls are new files (DEC-006).
- The code that computes or compares expected values imports nothing from the runner, the
  inputs or the OntoKin product; producer metadata of either route is an observed claim.
- New code uses the Python standard library only; the provider adapter uses the standard
  library's own client or starts a command-line client as a child process (DEC-006).
- No real model is called before the owner has authorized the method, no billed call before
  a ceiling is authorized; no credential, account name or home-directory path is written to
  a committed record (DEC-012).
- Run, check and control output goes to new directories outside every checkout.
- Each editing worktree has its own environment, created in place; the two workers and the
  Director write disjoint paths, and the Director is the one integrator of shared records.
- Development memory, the project's instruction files, the answers and the evaluator never
  enter a task sheet, a pack, a tool response or a request to the model (REQ-038).
- Independent review needs an actual separate worker; main is written only by the verified
  lease holder through a conditional, non-forced update or a protected expected-head merge.

## Requirements

| ID | TRD title | Plan steps |
| --- | --- | --- |
| REQ-001 | Work starts in local mode, after the owner has selected the scope | TASK-001, TASK-002, TASK-003, TASK-004 |
| REQ-002 | What is frozen keeps its bytes, and every necessary change is a versioned addition | TASK-008, TASK-026, TASK-043, TASK-048, TASK-049 |
| REQ-003 | The qualified staging, rebuild, reading and checking components are reused | TASK-008, TASK-020, TASK-023, TASK-030 |
| REQ-004 | The execution contract is settled with the owner before provider-specific code is written | TASK-011, TASK-012, TASK-036, TASK-037, TASK-044 |
| REQ-005 | One exact model with one configuration serves both routes | TASK-011, TASK-012, TASK-021, TASK-036, TASK-043 |
| REQ-006 | A setting that the provider does not support is recorded and resolved before attempts, never invented | TASK-011, TASK-012, TASK-021, TASK-036, TASK-041, TASK-048, TASK-049 |
| REQ-007 | No real model is called without the owner's authorization, and no cost is stated before its inputs are known | TASK-011, TASK-012, TASK-038, TASK-040, TASK-042, TASK-048 |
| REQ-008 | Each attempt is a separate, independent conversation that the runner starts | TASK-018, TASK-030, TASK-036 |
| REQ-009 | A neutral task sheet states each requested change without its solution | TASK-013, TASK-016, TASK-044, TASK-049 |
| REQ-010 | Each route has a frozen reference pack that gives equivalent access to useful information | TASK-014, TASK-015, TASK-016, TASK-044, TASK-049 |
| REQ-011 | The access boundary of an attempt is tested, not assumed | TASK-019, TASK-030, TASK-032, TASK-037, TASK-042 |
| REQ-012 | What a model actually receives is recorded in full and checked | TASK-009, TASK-018, TASK-021, TASK-032, TASK-037 |
| REQ-013 | The real token and time workload is measured before the limits are judged | TASK-039 |
| REQ-014 | The owner's decision to keep or amend the frozen plan is recorded before admission | TASK-041, TASK-049 |
| REQ-015 | The runner enforces every admitted limit and stops at the first one exhausted | TASK-009, TASK-020, TASK-022, TASK-031 |
| REQ-016 | Usage is accounted completely, and missing usage never becomes zero | TASK-009, TASK-011, TASK-012, TASK-022, TASK-027, TASK-031 |
| REQ-017 | Every submitted candidate comes from the model's own output | TASK-019, TASK-020, TASK-023, TASK-033, TASK-043 |
| REQ-018 | A restricted tool interface gives both routes the same kinds of action | TASK-009, TASK-019, TASK-020, TASK-032, TASK-044, TASK-049 |
| REQ-019 | One versioned attempt record holds every request, response, call, submission, usage figure and outcome | TASK-009, TASK-021, TASK-026 |
| REQ-020 | Failures and interruptions keep the accepted state, and nothing is retried without a record | TASK-009, TASK-024, TASK-034 |
| REQ-021 | An agent's own refusal has a record form and a checking path | TASK-009, TASK-026, TASK-033, TASK-049 |
| REQ-022 | The four mechanisms of refusal stay distinct in records and results | TASK-009, TASK-026, TASK-033, TASK-042, TASK-043 |
| REQ-023 | Valid edits and every class of outcome are scored by the frozen rules | TASK-027, TASK-033 |
| REQ-024 | Timeouts and infrastructure incidents are exercised through the complete runner | TASK-027, TASK-034, TASK-035 |
| REQ-025 | The tolerance boundaries are exercised through the complete checking path | TASK-028, TASK-035 |
| REQ-026 | The OntoKin route has end-to-end controls for a changed default and a missing dependency pin | TASK-029, TASK-035 |
| REQ-027 | The local agent can follow every thread without taking part | TASK-025, TASK-030 |
| REQ-028 | How the model used OntoKin can be reported from the record | TASK-025, TASK-030, TASK-038 |
| REQ-029 | The runner stays small | TASK-017, TASK-036, TASK-048 |
| REQ-030 | The runner is tested with a fake provider, and no frozen case reaches a real model in this scope | TASK-017, TASK-036, TASK-038, TASK-048 |
| REQ-031 | One documented command launches the admitted qualification | TASK-042, TASK-043 |
| REQ-032 | A reviewed admission record fills the run plan's open fields beside the plan | TASK-044 |
| REQ-033 | An independent reviewer establishes the eight exit points on the exact candidate | TASK-049 |
| REQ-034 | The list of what a trial still requires is brought up to date | TASK-045 |
| REQ-035 | The plan tracker of C273 is reconciled through its own workflow | TASK-007, TASK-052 |
| REQ-036 | The OpenUSD tools on the owner's Mac are verified, and the inventory is corrected | TASK-006, TASK-045, TASK-048 |
| REQ-037 | Setup effort is recorded as it is incurred, apart from per-attempt effort | TASK-003, TASK-016, TASK-038, TASK-047 |
| REQ-038 | Development uses the released memory, and no thread receives it | TASK-005, TASK-014, TASK-015, TASK-018, TASK-048, TASK-052 |
| REQ-039 | The checks that the changed scope requires are run, and main's known failures are classified | TASK-046, TASK-050 |
| REQ-040 | The reviewed work is integrated, and the scope closes on the local closing state | TASK-050, TASK-051, TASK-052 |
| REQ-041 | Results are described within their limits | TASK-047 |
| REQ-042 | No measured attempt is started and nothing is expanded | TASK-048, TASK-052 |
| REQ-043 | Failures stay visible | TASK-047 |
| REQ-044 | The effort stays in proportion | TASK-003, TASK-047, TASK-048 |
