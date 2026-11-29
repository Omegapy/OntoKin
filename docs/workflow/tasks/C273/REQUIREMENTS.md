# C273 requirements

The requirements baseline is the approved [TRD-20261128-8B357632](../../../../TRDs/trd_c253-blender-python-route-and-comparison-package_2026-11-28.md),
revision 2, SHA-256 `739570686d3b5933d6091d4f6251261c6f813455cd318e032131bab529edd351`.
It states each requirement, its sources, its acceptance criteria and its dependencies in
full. This file does not restate them; the titles below are the TRD's own headings, and
[task.json](task.json) records status and evidence. A session reads the TRD's sections for
the requirements of the step it carries out.

## Authority and selection

- The owner approved the TRD's exact content on 2026-11-28 (state `trd_done`).
- The owner approved PLAN-20261129-53596DA6 with its decisions DEC-001 to DEC-013 as
  written and the plan as ready (revision 4) on 2026-11-28.
- On 2026-11-28 (America/Denver; 2026-11-29 UTC) the owner instructed: "execute
  Implementation_Plans/Plan_c253-blender-python-route-and-comparison-package_2026-11-29_53596DA6/PLAN.md".
  Under DEC-003 this instruction is the selection of the scope that REQ-001 requires. No
  task record, branch, worktree, issue or pull request existed for the scope before it,
  and nothing was installed for it.
- In the same session, before anything was downloaded, the owner approved both downloads
  that the plan names: Blender 4.3.2 for macOS arm64 as DEC-005 describes (the official
  disk image `blender-4.3.2-macos-arm64.dmg`, 320,758,177 bytes, accepted only on its
  published SHA-256, placed outside every checkout) and the pinned visual tools in the
  c273 worktree as DEC-010 describes. This is the approval that REQ-007 and REQ-019 name.

## Base and later decisions

The reviewed recommendation that the TRD captures names main
`a3975b0ca6085384a17c5d4a479ade6fb121b7e3` as its base. The branch starts at the observed
main `9b8a7427ce2fbaa64ed85a3d991b10c4bce89059`, read from the remote with
`git ls-remote --heads origin` at 2026-11-29T03:27:24Z and again when
[START-STATE.json](../../../engineering/localized-repair-c273/START-STATE.json) was written;
it is the head at which the plan was made. The four commits after the recommendation's base
merge PR289, which adds recall at three moments of the work to the session and learning
skills and to MEMORY-POLICY, and record the lease. The decisions after that base on which
this scope relies are the TRD's approval, the plan's decisions and readiness, the
instruction to execute it, the two approved downloads, and the recall rule of PR289.

## Scope

One bounded scope in local mode on `work/c273-blender-python-route`, in the worktree
`../OntoKin-worktrees/c273`, tracked by [scope issue 290](https://github.com/Omegapy/OntoKin/issues/290).
The TRD's "In scope" section and the plan's scope govern. Code and committed evidence live
in [localized-repair-c273](../../../engineering/localized-repair-c273/): `blender_route/`
for the design, `checks/` for the reader and the extension, `harness/` for the staging,
rebuild and package code, `evidence/` for published evidence. Working output lives in
`../OntoKin-local/c273/` beside the clone, and the Blender application in
`../OntoKin-local/tools/blender-4.3.2-macos-arm64/` (DEC-002, DEC-005, DEC-012). The two
workers use `work/c273-design` and `work/c273-checks` in `../OntoKin-worktrees/c273-design`
and `../OntoKin-worktrees/c273-checks`.

Before the names were used on 2026-11-29 (UTC) they were looked for and not found: no
remote or local branch `work/c273*`, no task directory C273, no engineering directory
`localized-repair-c273`, no issue or pull request with C273 in its title, no worktree
`../OntoKin-worktrees/c273`, `c273-design` or `c273-checks`, no `../OntoKin-local/c273` and
no `../OntoKin-local/tools`.

## Exclusions

The TRD's "Out of scope" section governs. In particular this scope runs no model session,
trial attempt or comparison with actual agents and fills no null field of the frozen run
plan; builds no model-facing trial runner, task sheet, reference pack or fixed context;
builds no general Blender integration, converter between the routes or adapter from
OntoKin to Blender, and does no work on Blender as a receiving destination; adds no
language feature, shape syntax, physics, protocol version, transport, destination or
backend; changes none of C253's files, the C255 checker or its contract, the C210 proof
files, the keyed-rack fixture, C272's evidence or any tolerance; and repairs none of main's
known failures.

## Constraints

- The task's own records are the acceptance ledger; the untracked plan tracker does not
  replace them, and a mismatch between the two is reported, not synchronized.
- The existing observer files of C256 to C267 and C272's machinery keep their bytes; new
  readers, checks and controls are new files.
- The code that computes or compares expected values imports nothing from the Blender
  design and nothing from the OntoKin product; producer metadata of either route is an
  observed claim and never its own proof.
- The Blender design's build path imports no OntoKin module and reads no output of the
  OntoKin route.
- No change under `ontokin/` is planned. A product defect found here is retained with its
  evidence and put to the owner as separate work.
- Run, check and validation output goes to new directories outside every checkout;
  committed records hold no credential, account name or home-directory path.
- Each editing worktree has its own environment, created in place; the two workers and the
  Director write disjoint paths, and the Director is the one integrator of shared records.
- The owner is told in plain words after PHASE-002, after PHASE-006 and at closing
  (DEC-013); the work waits only in the stated cases (DEC-007, DEC-013).
- Independent review needs an actual separate worker; main is written only by the verified
  lease holder through a conditional, non-forced update or a protected expected-head merge.

## Requirements

| ID | TRD title | Plan steps |
| --- | --- | --- |
| REQ-001 | Work starts in local mode, after the owner has selected the scope | TASK-001, TASK-002, TASK-003, TASK-004 |
| REQ-002 | The frozen C253 basis, the C255 checker and the recorded evidence keep their bytes | TASK-026, TASK-033 |
| REQ-003 | The OntoKin qualification is the reference, and earlier evaluation work is reused | TASK-007, TASK-026, TASK-032 |
| REQ-004 | A small common data contract is agreed before the independent parts are built | TASK-008 |
| REQ-005 | The three responsibilities are kept apart | TASK-010, TASK-032, TASK-033 |
| REQ-006 | The Blender route's applicability is recorded property by property before it is qualified | TASK-009, TASK-012 |
| REQ-007 | Blender is prepared on the owner's Mac only with the owner's approval, and its exact identity is recorded | TASK-006 |
| REQ-008 | An ordinary, editable Blender/Python design builds the assembly directly | TASK-011, TASK-013 |
| REQ-009 | Equivalent starting states for the three cases are frozen and independently verified | TASK-014, TASK-021 |
| REQ-010 | The Blender route delivers its recorded animation and the required meaning in a checkable form | TASK-008, TASK-012, TASK-032 |
| REQ-011 | V1 and V2 on the Blender route change the intended occurrence and nothing else | TASK-022 |
| REQ-012 | N1 is refused by the Blender route itself before acceptance, and the accepted state is untouched | TASK-013, TASK-023, TASK-025 |
| REQ-013 | One staging, revision and promotion rule serves both routes, and its protection is credited to neither | TASK-008, TASK-019, TASK-022, TASK-023 |
| REQ-014 | An independently qualified reader measures the Blender route's actual artifact | TASK-015, TASK-016, TASK-021 |
| REQ-015 | The Python route has its own source and revision checks in a separately reviewed extension | TASK-017 |
| REQ-016 | Both routes are judged against the same expectations and the same required properties | TASK-018, TASK-021, TASK-022 |
| REQ-017 | Deliberate wrong outputs are detected on the Blender route | TASK-016, TASK-025 |
| REQ-018 | Each route rebuilds its own accepted delivery from its declared inputs | TASK-008, TASK-020, TASK-024, TASK-026 |
| REQ-019 | The Blender route's delivered animation is validated, and one playback is inspected | TASK-027 |
| REQ-020 | A documented command runs both routes on the three cases: the comparison package | TASK-026, TASK-032 |
| REQ-021 | A route admission record fills the route-level bindings outside the frozen run plan | TASK-028 |
| REQ-022 | The package lists exactly what a trial with actual agents still requires | TASK-029 |
| REQ-023 | What a trial agent may see is kept apart from answers and from evaluator internals | TASK-014, TASK-030 |
| REQ-024 | The setup effort of each route is recorded as it is incurred | TASK-003, TASK-032 |
| REQ-025 | Development uses the released memory, and the records it relies on are reviewed | TASK-005, TASK-037 |
| REQ-026 | The checks that the changed scope requires are run, and main's known failures are classified | TASK-031, TASK-035 |
| REQ-027 | An independent reviewer checks the exact candidate | TASK-034 |
| REQ-028 | The reviewed work is integrated, and the scope closes on the local closing state | TASK-035, TASK-036, TASK-037 |
| REQ-029 | Results are described within their limits | TASK-032, TASK-037 |
| REQ-030 | No trial is started and nothing is expanded | TASK-033 |
| REQ-031 | Failures stay visible | TASK-032, TASK-033 |
| REQ-032 | The effort stays in proportion | TASK-007, TASK-031, TASK-033 |
