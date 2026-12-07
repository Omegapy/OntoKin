# C286 opening record

Task C286, Authoring interface repair: `ontokin.author/0.3`. Execution mode `local`. Scope issue:
[Omegapy/OntoKin#322](https://github.com/Omegapy/OntoKin/issues/322).

## Selection

- The owner's instruction `/goal execute Implementation_Plans/Plan_authoring-interface-repair-ontokin-author-0-3_2026-12-07_F8DC3C7B/PLAN.md`
  arrived at 04:16:23Z on 2026-12-07 (21:16 America/Denver on 2026-12-06; the session record). It is the
  selection under the plan's DEC-003.
- Requirements: TRD-20261206-1B10A61C, revision 2, SHA-256
  `d2d30e60541bb41057b78529f1b47bf90db4c30c320992ddd0ba420d522391dd`; 15 requirements, 59 acceptance lines.
- Plan: PLAN-20261207-F8DC3C7B, revision 3, ready, canonical SHA-256
  `879459f7dc8f3f3586e73a5afa59741518034f761bed68bcd0c60c12a81adf35`.
- Before the instruction no task record, branch, worktree or issue of C286 existed; the workflow
  check of the base revision named no C286, and `git ls-remote` showed no branch of the scope.

## The base revision and the cited files

- Base revision: `7bba221489cf896628b412ff6853faf3c4770388`, main as `git ls-remote` observed it before
  the opening commit (recorded in `task.json`, `base_observation`). The requirements document and the
  plan cite this same revision, so **there is no difference between the base revision and
  `7bba2214` in any file that the requirements document cites**.
- The opening commit `d7f68104` on main (parent `7bba2214`) added the opening records only: the
  requirements document, the plan tracker with its phases, `plan.json` and the two indexes, the task
  record (`docs/workflow/tasks/C286/`), and the new C286 entries of `STATUS.md` and
  `docs/workflow/CURRENT.json`. Of these, the requirements document cites `STATUS.md` and
  `CURRENT.json` as workflow records that only the lease holder writes; it cites none of their content
  that the opening commit changed. No file under `ontokin/`, `tests/`, `pyproject.toml` or the records
  directories of C283, C284 and C285 changed; `evidence/BASELINE.json` records their identities at the
  base revision.
- The work branch `work/c286-authoring-repair` starts from `d7f68104`.

## The lease

The main integration lease was acquired and released in the opening commit `d7f68104` (owner token in
`task.json`), which was pushed without force against the observed head `7bba2214` and read back.

## Worktree and environment

- Worktree `../OntoKin-worktrees/c286-authoring-repair` on `work/c286-authoring-repair`, with its own
  `.venv` created in place by `python3.12 tools/bootstrap_local.py`.
- `tools/doctor_local.py`: profiles `core` and `python-verification` ready; CPython 3.12.13 on
  macOS 27.2.1 arm64.
- Output of runs goes to `../OntoKin-local/c286/`, outside every checkout.

## The box and the phase estimates

The box is two working days in America/Denver: 2026-12-06, from 21:16, and 2026-12-07 (DEC-005). The
plan's estimates, about 18.5 hours in all:

| Phase | Title | Estimate (hours) |
| --- | --- | ---: |
| PHASE-001 | Selection, starting state and opening records | 1 |
| PHASE-002 | The specification of 0.3 before its code | 1.25 |
| PHASE-003 | The identifier, the bounds and the two views | 4 |
| PHASE-004 | Construction in one change, the lean set, pages, results and help | 4 |
| PHASE-005 | What 0.3 keeps, shown by scripted clients, and the scope's programs | 3 |
| PHASE-006 | Authorization, development round and the fixed candidate | 1.75 beside the owner's answer |
| PHASE-007 | The after-measurement and the exit measure | 1.25 at one round |
| PHASE-008 | Review, decision record, integration and closing | 2.25 |

The plan's aim that the first day reach the end of phase 4 cannot hold with under three hours of that
day left at the instruction; at the end of the first day the session reports to the owner which changes
are done and whether the rest fits.

## Programs copied or kept

- `records/effort.py` is copied from C285's `records/effort.py`; only its categories differ (EFFORT.md).
- `checks/baseline/` holds the four scripts that produced `evidence/BASELINE.json`,
  `evidence/BEFORE.json` and `REQUIREMENTS-MAP.json` (`baseline.py`, `build_before.py`,
  `count_calls.py`, `build_map.py`), byte-identical to the copies run from
  `../OntoKin-local/c286/baseline/tools/`. BASELINE.json and BEFORE.json name the SHA-256 of the first
  three; `build_map.py` (SHA-256 `59c320b11d7ca6660c2cefb476448ee553ce0ad281adf552f43e2b74f8841dcc`)
  wrote the first form of REQUIREMENTS-MAP.json, which `records/requirements_map.py check` checks. C285's
  `checks/breakdown.py` was run unchanged from its own directory.
- C284's scripted reference, C283's replay and C285's driver are copied in PHASE-005 and listed here
  then.
