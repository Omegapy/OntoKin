# C280 implementation plan

- **Base:** `423be7ac514e93895dd998da3a613ba107432b7e`, the revision that RH4 reviewed.
- **Branch (DEC-002):** `work/c280-shell-correction` in `../OntoKin-worktrees/c280`, with its own
  `.venv`. Reviews work in `../OntoKin-worktrees/c280-review` and check runs in
  `../OntoKin-worktrees/c280-check`, each with its own environment.
- **Owner token:** `c280-5f013f5b23d0`. The same token serves the Director and the integration
  owner.
- **Working output:** `../OntoKin-local/c280/`, outside every checkout. It is listed in
  `docs/engineering/stage3-shell-correction-c280/evidence/OUTPUTS.json`.

The steps, dependencies, acceptance criteria and verification come from PLAN-20261202-A349EE38 at
revision 3 (canonical SHA-256 `22da3233a2fc43fe369b1389be351939c65e15c9d7071c3355b0624ad2cafc51`),
which the owner approved with DEC-001 to DEC-022. `task.json` carries them for each task and is
the acceptance ledger. The plan's tracker is committed unchanged in the declaration commit and is
not changed while the plan runs (DEC-004). A mismatch between the two is reported, not
synchronized.

Requirements: [REQUIREMENTS.md](REQUIREMENTS.md).

## The six ordered steps and their inspectable results (REQ-003)

| Step | Phases | Inspectable result |
| --- | --- | --- |
| 1. Reconcile and freeze the failure controls | PHASE-001, PHASE-002 | The task record, the baseline record with hashes, and the opening records on main |
| 2. Declare the checks and the compatibility decision | PHASE-003 | DECLARATION.md, COMPATIBILITY.md, the tolerance rows and the specification's text, committed before the code they judge |
| 3. Prove the replacement on small geometry | PHASE-004 | The option in the product with its readers, the focused cases with independent expected values, the byte comparison and the non-car example |
| 4. Correct the whole shell without a model | PHASE-005 | The host's engineering copy checked at eight configurations, its views, READINESS.md and the new starting project |
| 5. Run fresh model sessions | PHASE-006, PHASE-007 | The pre-session record with the cumulative ledger, the sessions' records and the account |
| 6. Regenerate, inspect, review and close | PHASE-008 to PHASE-010 | The fresh delivery, the views and destinations, the independent review and FIRST-SHELL-DECISION.md |

Four precedences bind whatever else is arranged: the declaration is committed before the
implementation that it judges (REQ-006); the small cases are settled before the corrected whole
shell is built (REQ-012); the readiness gate passes before any model session (REQ-021); and the
shell is judged before any detail is added (REQ-035, REQ-042).

## Box (DEC-017)

The box is **two working days as the target and three as the hard cap**. It is a scope limit,
not a forecast or a promise. The first working day is 2026-12-02 (America/Denver); with C279's one
working day the cumulative figure starts at two. `task.json` lists the working days actually used
under `time_tallies`. The cap is extended only by the owner's recorded decision. When the box is
exhausted, REQ-035 applies: the inspectable result and the exact remaining gate are kept, and the
owner decides what follows. Inside the box a smaller result reports these parts as not met, in
this order: the Unreal import, the inspection in the web viewer, the engineering measures and the
non-car checks.

## Integrations (DEC-005)

1. **Opening records** (PHASE-001, PHASE-002). The declaration commit with the task record, the
   TRD, the plan's tracker and the indexes; the baseline record; the corrected sentence of STATUS;
   and the shared-record lines that name the scope. Documentation only, integrated at once under
   the lease.
2. **Checkpoint** (PHASE-003 to PHASE-010). The declaration and the specification, the option with
   its readers, the new checks, the focused cases, the corrected sources, the prepared project, the
   sessions' records, the judged delivery and the first-shell decision, after the independent
   review.

The task's repository paths are in `task.json` under `artifacts`, with the plan's own wording
under `planned_targets`. A target that is not a repository path is cited by the session
checkpoint or by `docs/engineering/stage3-shell-correction-c280/INTEGRATION.json`.
