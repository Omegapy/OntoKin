# C279 implementation plan

- **Base:** `dfe923caf2bc5a1c9cfd5b8e8ec2e909de279f29`.
- **Branches (DEC-002):** `work/c279-first-shell` in `../OntoKin-worktrees/c279`, for the
  opening records, the geometry, the interface, the prepared project, the sessions' records and
  the checkpoint. `work/c279-identity-comparison` in `../OntoKin-worktrees/c279-repair`, for the
  repair's pull request. Each worktree has its own `.venv`. Reviews work in
  `../OntoKin-worktrees/c279-review` and check runs in `../OntoKin-worktrees/c279-check`. No
  file is changed on both branches.
- **Owner token:** `c279-d2e0120f8aa7`. The same token serves the Director and the integration
  owner.
- **Working output:** `../OntoKin-local/c279/`, outside every checkout. It is listed in
  `docs/engineering/stage3-first-shell-c279/evidence/OUTPUTS.json`.

The steps, dependencies, acceptance criteria and verification come from PLAN-20261201-C5F03166 at
revision 3 (canonical SHA-256 `fe70c44972eef2bff421a3a33ceeab9a00ea48790d6d71c5b327c08bb4ab16ea`),
which the owner approved with DEC-001 to DEC-021. `task.json` carries them for each task.
`task.json` is the acceptance ledger. The plan's tracker stays untracked in the owner's main
checkout and is not changed while the plan runs (DEC-004). A mismatch between the two is reported,
not synchronized.

Requirements: [REQUIREMENTS.md](REQUIREMENTS.md).

## The four ordered steps and their inspectable results (REQ-003)

| Step | Phases | Inspectable result |
| --- | --- | --- |
| 1. Repair of large-assembly editing | PHASE-003, PHASE-004 | The merged repair pull request, with its counted runs before and after on the 103-part assembly |
| 2. Reliable shape control | PHASE-005 | The body section and the dated record of its three subjects (shape control, shared boundaries, wheel arch) |
| 3. Construction of the first shell | PHASE-006 to PHASE-008 | The shell the model assembled, with its two edits and its session account |
| 4. Judgment of the shell | PHASE-009, PHASE-010 | The views, the checked delivery, the destination evidence and the dated first-shell decision |

Three precedences bind: the repair is integrated before the recorded shell sessions; the body
section settles its three subjects before the whole shell is assembled; and the shell is judged
before any detail is added.

## Box (DEC-016)

The box is **three working days**. It is a scope-control proposal, not a measured duration and
not a promise. The first working day is 2026-12-01 (America/Denver). `task.json` lists the
working days actually used under `time_tallies`. When the box is exhausted, REQ-034 applies: the
inspectable result and the exact remaining gate are kept, and the owner decides what follows.
Inside the box, a smaller result reports these parts as not met, in this order: the Unreal import,
the web check, the engineering measures and the non-car check.

## Integrations (DEC-005)

1. **Opening records** (PHASE-001, PHASE-002). The declaration commit, the README summary, the
   reconciliation of issue #296, and the shared-record lines. These are integrated as one
   documentation-only change under the lease.
2. **Repair** (PHASE-003, PHASE-004). The pull request from `work/c279-identity-comparison`,
   with an independent review. It is integrated before any recorded shell session.
3. **Checkpoint** (PHASE-005 to PHASE-011). The geometry, the interface changes, the prepared
   project, the sessions' records, the judged delivery and the first-shell decision, with an
   independent review.

The task's repository paths are in `task.json` under `artifacts`, with the plan's own wording
under `planned_targets`. A target that is not a repository path is cited by the session
checkpoint (a reply to the owner, a branch, a worktree) or by
`docs/engineering/stage3-first-shell-c279/INTEGRATION.json` (the scope issue, a pull request, a
merge).
