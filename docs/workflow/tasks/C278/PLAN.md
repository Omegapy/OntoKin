# C278 implementation plan

- **Base:** `95892ba5da8017b620b0c0cee13e5984041234b7`.
- **Branch:** `work/c278-unreal-trial`, in the worktree `../OntoKin-worktrees/c278`, which has
  its own `.venv`. The independent review works in `../OntoKin-worktrees/c278-review`.
- **Owner token:** `c278-05a668fb02fb`. The same token serves the Director and the integration
  owner.

The steps, dependencies and acceptance criteria come from PLAN-20261201-74587994 at revision 3
(canonical SHA-256 `121912376eaeae7a2b51e9342e2685a5d72816c06cf2378cae0d6901704bdf38`). The
owner approved that plan with its decisions DEC-001 to DEC-015 and instructed its execution on
2026-11-30.

The plan's tracker stays untracked in the owner's main checkout, because it is bound to that
project root (DEC-004). It does not change while the plan runs, because its skill acts only when
the owner invokes it. `task.json` is the acceptance ledger. A session that can read both reports
any mismatch and does not synchronize them. At closing, the session reports the tracker's state
and asks the owner for one invocation: retire the plan, with a reason that names this ledger.

Requirements: [REQUIREMENTS.md](REQUIREMENTS.md).

The artifact names in `task.json` are repository paths. Each step also keeps the plan's own
wording of its targets under `planned_targets`. When a target is not a repository path,
`task.json` names the repository record that cites it instead:

| Target | Record that cites it |
| --- | --- |
| A reply to the owner, the branch or the worktree | The session checkpoint |
| The scope issue, a pull request or a merge | `docs/engineering/unreal-trial-c278/INTEGRATION.json` |
| The engine | `docs/engineering/unreal-trial-c278/evidence/UNREAL-DEPENDENCY.json` |
| Working output in `../OntoKin-local/c278/` | `docs/engineering/unreal-trial-c278/evidence/OUTPUTS.json` |

A directory target names that directory's `README.md` or `main.ok`.

## Integrations (DEC-005)

1. **Opening records** (PHASE-001, PHASE-002). This is the declaration commit with the task
   record and the unchanged TRD. Once the record of REQ-002 is on main, it is integrated as a
   documentation-only change under the lease, after a short independent review. The lease holder
   adds the scope's lines in STATUS and CURRENT then. C277 wrote the record of REQ-002 and
   integrates it itself, so this scope verifies and cites it and writes no second one.
2. **Result** (PHASE-003 to PHASE-009). This covers the trial's sources, declarations, scripts,
   reference calculations, comparison code, result tables, manifests, report and boundary
   document. It is integrated in one step after the independent review of the candidate and its
   evidence. If the trial ends at a blocker or with a named smaller result, that result is
   integrated the same way, as what it is.

## Phases and estimates

The estimates come from DEC-008. They are estimates, not measurements, and the box of two
prepared-environment days governs PHASE-005 to PHASE-007.

| Phase | Title | Depends on | Tasks | Estimate of session time |
| --- | --- | --- | --- | --- |
| PHASE-001 | Selection, starting state and task record | None | TASK-001, TASK-002, TASK-003, TASK-004 | about one hour |
| PHASE-002 | The approval record and the opening of the scope on main | PHASE-001 | TASK-005, TASK-006 | one to two hours |
| PHASE-003 | Host inspection and the installation of the engine | PHASE-001 | TASK-007, TASK-008, TASK-009 | two to four hours beside the download and the owner's steps |
| PHASE-004 | The trial's inputs, declarations and references | PHASE-001 | TASK-010, TASK-011, TASK-012, TASK-013 | four to six hours |
| PHASE-005 | The editor project, the import and the capture route | PHASE-003, PHASE-004 | TASK-014, TASK-015, TASK-016, TASK-017 | five to eight hours |
| PHASE-006 | The falling box, the pendulum and the replay | PHASE-005 | TASK-018, TASK-019, TASK-020, TASK-021 | four to seven hours |
| PHASE-007 | Three runs, the result and the boundary document | PHASE-006 | TASK-022, TASK-023, TASK-024, TASK-025 | three to five hours |
| PHASE-008 | Report, checks, audit and independent review | PHASE-007 | TASK-026, TASK-027, TASK-028, TASK-029 | two to three hours |
| PHASE-009 | Integration and closing | PHASE-002, PHASE-008 | TASK-030, TASK-031, TASK-032 | about one hour |

PHASE-003's host inspection (TASK-007) and PHASE-004 need no engine. They run while PHASE-002
waits for the record of REQ-002 to reach main. The download (TASK-008) waits for that record.

## Places (DEC-002, DEC-013)

- **Engine:** `../OntoKin-local/tools/unreal-engine-5.8.4/`, if the installer allows the location
  to be chosen. A location that the installer forces is recorded with that reason.
- **Working output:** `../OntoKin-local/c278/`, which holds the project, its derived data and
  caches, the captures, logs and renders, and the delivered inputs, each in a directory of its
  own.
- **Committed records:** they hold names, sizes, hashes and location labels, never a machine path.
- **Second copy of the captures:** on another disk, at a place the owner names when asked.
