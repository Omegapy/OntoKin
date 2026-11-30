# C276 implementation plan

- **Base:** `7f8459ede6707f3cb44d1aab9eb47e6730988440`.
- **Branch:** `work/c276-authoring-loop`, in the worktree `../OntoKin-worktrees/c276` with its
  own `.venv`.
- **Owner token:** `c276-05ef773d873b`. The same token serves the Director and the integration
  owner.

The steps, dependencies and acceptance criteria are those of PLAN-20261130-50B5C661 at
revision 3 (canonical SHA-256
`de460b6d88b9a6077e5ef8fbc0b68e7d3321912805d7d6d65cd0a4fc6f89c8fa`). The owner approved that
plan with its decisions DEC-001 to DEC-017 and instructed its execution on 2026-11-30.

The plan's tracker stays untracked in the owner's main checkout, because it is bound to that
project root (DEC-004). It is not changed while the plan runs, because its skill acts only on
the owner's explicit invocation. `task.json` is the acceptance ledger. A session that can read
both reports any mismatch and does not synchronize them.

Requirements: [REQUIREMENTS.md](REQUIREMENTS.md). The artifact names in `task.json` are
repository paths. The plan names some targets that are not repository paths, such as working
output beside the clone, a GitHub object or a reply to the owner. For those, `task.json` names
the repository record that cites them: the session checkpoint for replies, the branch and the
worktree, and `docs/engineering/authoring-loop-c276/evidence/OUTPUTS.json` for working output
in `../OntoKin-local/c276/`.

## Phases and estimates

The estimates are those of DEC-016. They are estimates, not measurements; the time box of three
working days governs, not the estimates. Their sum of roughly 27 to 41 hours fills or exceeds
the box. The working loop on the rack is kept first; the four process items, and then the
second object, are the first parts that a smaller result would report as not met.

| Phase | Title | Depends on | Estimate of session time |
| --- | --- | --- | --- |
| PHASE-001 | Selection, starting state and task record | None | about 40 min |
| PHASE-002 | The decision record and the current records | PHASE-001 | 1.5 to 2 h |
| PHASE-003 | GOAL.md in wording that the owner approved | PHASE-002 | about 1 h and the owner's answer |
| PHASE-004 | The concise authoring interface | PHASE-002 | 5 to 8 h |
| PHASE-005 | The production adapter | PHASE-004 | 3 to 5 h |
| PHASE-006 | The rendered preview | PHASE-002 | 5 to 8 h |
| PHASE-007 | The model's loop, its account, the measures and the outputs | PHASE-005, PHASE-006 | 3 to 5 h |
| PHASE-008 | The process items beside the loop | PHASE-001 | 2 to 3 h |
| PHASE-009 | The documents of the delivered loop and the report | PHASE-007 | 2 to 3 h |
| PHASE-010 | Checks, audit and independent review | PHASE-008, PHASE-009 | 3 to 4 h, of which about 30 min machine time |
| PHASE-011 | Integration and closing | PHASE-003, PHASE-010 | about 1 h |

## Steps

The 48 steps TASK-001 to TASK-048, with their phase, requirements, dependencies, target
artifacts and verification, are listed in `task.json` under `plan` in the plan's order. The
plan's phase files give each step's acceptance criteria in full.

## Owner checkpoints

The session asks the owner once after the startup report, in one message, for the approvals
and choices that can be asked then (DEC-017): the Blender download, the model with its client
and authorization, the visual profile's preparation and the place of the second copy of the
raw session records. It shows the GOAL wording when it is drafted, tells the owner the cost
before the routine driver starts, reports at the end of each working day, after the review and
at closing, and asks otherwise only when a case arises that the requirements keep with the
owner. Each open item holds back only the tasks that need it.

## Deviations from the plan's target names

| Plan target | Recorded as |
| --- | --- |
| Startup report, closing report and other replies to the owner | `SESSION.md` |
| Branch, worktree and environment | `SESSION.md` |
| Scope issue and pull request | `task.json` `scope_issue` and `completion.pull_request` |
| Working output in `../OntoKin-local/c276/` | `docs/engineering/authoring-loop-c276/evidence/OUTPUTS.json` |
| The pinned renderer in `../OntoKin-local/tools/blender-5.2.5-macos-arm64/` | `docs/engineering/authoring-loop-c276/evidence/BLENDER-DEPENDENCY.json` |
| `tools/node_modules` and Playwright's browser in the owner's main checkout | `docs/engineering/authoring-loop-c276/evidence/NODE.json` |
