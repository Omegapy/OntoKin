# C277 implementation plan

- **Base:** `95892ba5da8017b620b0c0cee13e5984041234b7`.
- **Branch:** `work/c277-stage2-geometry`, in the worktree `../OntoKin-worktrees/c277` with its
  own `.venv`.
- **Owner token:** `c277-36f7503bdca7`. The same token serves the Director and the integration owner.

The steps, dependencies and acceptance criteria are those of PLAN-20261201-1DEE3381 at revision
3 (canonical SHA-256 `5ecb19b879f718fcc98ace8551195925e0af9243bf19ce978fa3a51716ba0e2c`). The owner approved that plan with its decisions DEC-001 to
DEC-021 and instructed its execution on 2026-11-30.

The plan's tracker stays untracked in the owner's main checkout, because it is bound to that
project root (DEC-004). It is not changed while the plan runs, because its skill acts only on
the owner's explicit invocation. `task.json` is the acceptance ledger. A session that can read
both reports any mismatch and does not synchronize them.

Requirements: [REQUIREMENTS.md](REQUIREMENTS.md). The artifact names in `task.json` are
repository paths; each step also keeps the plan's own wording of its targets under
`planned_targets`. For targets that are not repository paths (working output beside the clone,
a GitHub object, a reply to the owner), `task.json` names the repository record that cites them:
the session checkpoint for replies, the branch and the worktree, `docs/engineering/stage2-geometry-c277/INTEGRATION.json` for
pull requests and merges, and `docs/engineering/stage2-geometry-c277/evidence/OUTPUTS.json` for working output in `../OntoKin-local/c277/`.

## Tiers and integrations (DEC-005)

1. **Opening records** (PHASE-001, PHASE-002): integrated at once as a documentation-only change.
2. **Checkpoint** (PHASE-003 to PHASE-008): the three specimens, the exit decision and the
   estimate; integrated on its own when the exit decision is to continue or to narrow with a
   coherent retained subset.
3. **Completion** (PHASE-009 to PHASE-013): planned from RH2's requirements as they stand and
   confirmed or revised after the exit decision through the tracker on the owner's invocation.

## Phases and estimates

The estimates are those of DEC-016. They are estimates, not measurements; the box of three
working days governs the checkpoint. No duration is stated for PHASE-009 to PHASE-013 before the
exit decision.

| Phase | Title | Depends on | Estimate of session time |
| --- | --- | --- | --- |
| PHASE-001 | Selection, starting state and task record | None | about 1 h |
| PHASE-002 | The approval record and the opening of the scope on main | PHASE-001 | 1 to 2 h |
| PHASE-003 | Tolerances, entry boundary and the contract of the representation | PHASE-001 | 4 to 6 h |
| PHASE-004 | The export diagnosis at the base revision and the preview framing | PHASE-001 | 4 to 6 h |
| PHASE-005 | The geometry operations and their delivery | PHASE-003 | 8 to 12 h |
| PHASE-006 | The reach of the interface and the three specimens | PHASE-005 | 6 to 9 h |
| PHASE-007 | The model on prepared specimens, the static measurement and the exit decision | PHASE-004, PHASE-006 | 3 to 5 h |
| PHASE-008 | The checkpoint's checks, review and integration | PHASE-002, PHASE-007 | 3 to 4 h, of which about 30 min machine time |
| PHASE-009 | Basic materials and the normal check | PHASE-008 | after the exit decision |
| PHASE-010 | The construction action and the model's full exercise | PHASE-008 | after the exit decision |
| PHASE-011 | Export optimization, the static gate and the animated case | PHASE-008 | after the exit decision |
| PHASE-012 | Report, checks, audit and independent review | PHASE-009, PHASE-010, PHASE-011 | after the exit decision |
| PHASE-013 | Integration, handover and closing | PHASE-012 | after the exit decision |

## Steps

The 53 steps TASK-001 to TASK-053, with their phase, requirements, dependencies,
target artifacts and verification, are listed in `task.json` under `plan` in the plan's order.
Inside the checkpoint the three specimens with their contract and accuracy method come first;
the remaining cases of the preview correction, then the static assembly's measurement, then
the model's session are the parts that a smaller result would report as not met, in that order.
