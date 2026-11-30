# C275 implementation plan

- **Base:** `e4236225d383408f14af79cee5e2f9b7a0f95b9e`.
- **Branch:** `work/c275-measured-agent-trial`, in the worktree `../OntoKin-worktrees/c275`
  with its own `.venv`. This worktree is the executing checkout (DEC-005).
- **Owner token:** `c275-b06b2c512abb`. The same token serves the Director and the integration
  owner.

The steps, dependencies and acceptance criteria below are those of PLAN-20261130-28EBC13D at
revision 3 (canonical SHA-256
`52842474f773ecae750d6366b6e142639cc4477197ab32942f9168125c438d47`). The owner approved that
plan and instructed its execution on 2026-11-29.

The plan's tracker stays untracked in the owner's main checkout, because it is bound to that
project root (DEC-004). It is not changed while the plan runs, because its skill acts only on
the owner's explicit invocation. `task.json` is the acceptance ledger. A session that can read
both reports any mismatch and does not synchronize them.

Requirements: [REQUIREMENTS.md](REQUIREMENTS.md). The artifact names in `task.json` are
repository paths. The plan names some targets that are not repository paths, such as working
output beside the clone, a GitHub object or a reply to the owner. For those, `task.json` names
the repository record that cites them. The deviation table lists each case.

## Phases and estimates

The estimates are those of DEC-014. They are estimates, not commitments. If a phase takes more
than half again of its upper figure, the owner is told the reason and the options before it
continues (REQ-029).

| Phase | Title | Depends on | Estimate of session working time |
| --- | --- | --- | --- |
| PHASE-001 | Selection, starting state and task record | None | about 25 min |
| PHASE-002 | Before the launch: the decision, the specification, the authorization and the measurement | PHASE-001 | 60 to 90 min, plus the owner's answers |
| PHASE-003 | The measured run | PHASE-002 | Unattended. The attempt limits sum to 6 h. Time outside the model was about 10 min in C274's test run. The model's own time is unmeasured. Each of the two measurements takes about 5 min. |
| PHASE-004 | Preservation of the raw records | PHASE-003 | 30 to 45 min |
| PHASE-005 | Analysis, report and the next action | PHASE-004 | 2.5 to 3.5 h |
| PHASE-006 | Checks, audit and independent review | PHASE-005 | 90 to 120 min, of which the routine driver takes about 21 min of machine time |
| PHASE-007 | Integration and closing | PHASE-006 | 25 to 35 min |

Without the run, and without waiting for the owner, the sum is about six to eight hours.
Measured times are kept in [EFFORT.md](../../../engineering/localized-repair-c275/EFFORT.md).

## Order and dependencies

| Step | Phase | Title | Requirements | Depends on |
| --- | --- | --- | --- | --- |
| TASK-001 | PHASE-001 | Reconcile the starting state and report it | REQ-001 | None |
| TASK-002 | PHASE-001 | Create the branch, the worktree and its environment | REQ-001, REQ-003 | TASK-001 |
| TASK-003 | PHASE-001 | Create the task record and the declaration commit | REQ-001, REQ-020, REQ-029 | TASK-002 |
| TASK-004 | PHASE-001 | Publish the declaration checkpoint | REQ-001 | TASK-003 |
| TASK-005 | PHASE-001 | Recall memory and review the records the work relies on | REQ-001 in `task.json` (design basis: session skill) | TASK-003 |
| TASK-006 | PHASE-002 | Record the owner's decision on efficiency | REQ-007 | TASK-004 |
| TASK-007 | PHASE-002 | Write the analysis specification | REQ-009, REQ-011, REQ-013 to REQ-018, REQ-024 | TASK-004 |
| TASK-008 | PHASE-002 | Write the two launch helpers and their tests | REQ-003, REQ-009 | TASK-004 |
| TASK-009 | PHASE-002 | Obtain and record the owner's authorization, the allowance and the notices | REQ-004, REQ-005, REQ-006 | TASK-004 |
| TASK-010 | PHASE-002 | Commit and publish the records that precede the launch | REQ-002, REQ-004, REQ-007 | TASK-005 to TASK-009 |
| TASK-011 | PHASE-002 | Measure before the launch and report go or no-go | REQ-003, REQ-010 | TASK-010 |
| TASK-012 | PHASE-003 | Launch the measured run | REQ-003, REQ-004, REQ-008, REQ-010 | TASK-011 |
| TASK-013 | PHASE-003 | Follow the run without taking part | REQ-003, REQ-006, REQ-008, REQ-019, REQ-027 | TASK-012 |
| TASK-014 | PHASE-003 | Handle a refused launch, a halt or an interruption by the existing rules | REQ-002, REQ-009, REQ-010, REQ-022 | TASK-011 |
| TASK-015 | PHASE-003 | Measure again after the last attempt | REQ-003, REQ-019 | TASK-013, TASK-014 |
| TASK-016 | PHASE-004 | Write the preservation script and test it | REQ-011 | TASK-015 |
| TASK-017 | PHASE-004 | Make the inventory, the archive and its second copy | REQ-011 | TASK-016 |
| TASK-018 | PHASE-005 | Write the analysis scripts and test them on the earlier test run's records | REQ-013, REQ-014, REQ-016, REQ-017, REQ-018 | TASK-017 |
| TASK-019 | PHASE-005 | Build the official and derived tables from the measured records | REQ-008, REQ-011 to REQ-014, REQ-016, REQ-018 | TASK-018 |
| TASK-020 | PHASE-005 | Break down the token use of each route | REQ-017 | TASK-018 |
| TASK-021 | PHASE-005 | Produce the accounts of how the model used each route | REQ-019 | TASK-017 |
| TASK-022 | PHASE-005 | Annotate the scoring mismatches in both directions | REQ-015 | TASK-019 |
| TASK-023 | PHASE-005 | Write the report | REQ-004 to REQ-007, REQ-012 to REQ-022, REQ-026 | TASK-019 to TASK-022 |
| TASK-024 | PHASE-005 | Recommend one next scope and bring the list of remaining requirements up to date | REQ-007, REQ-024, REQ-025 | TASK-023 |
| TASK-025 | PHASE-005 | Scan and commit the evidence and the report | REQ-011 | TASK-024 |
| TASK-026 | PHASE-006 | Run the checks that the changed scope requires | REQ-027 | TASK-025 |
| TASK-027 | PHASE-006 | Audit every requirement and every changed file | REQ-002, REQ-021, REQ-025, REQ-026, REQ-029 | TASK-026 |
| TASK-028 | PHASE-006 | Obtain the independent audit of the report against the raw records | REQ-023 | TASK-027 |
| TASK-029 | PHASE-007 | Integrate under the lease and verify the resulting main | REQ-027, REQ-028 | TASK-028 |
| TASK-030 | PHASE-007 | Resolve the branches and the worktrees | REQ-028 | TASK-029 |
| TASK-031 | PHASE-007 | Close the scope: learning, records, tracker readback and closing report | REQ-024, REQ-028 | TASK-030 |

TASK-005 carries no requirement in the plan. The workflow check asks every step to name one,
so `task.json` lists REQ-001 for it: the recall is part of starting under the existing
repository workflow. This adds no acceptance line.

## Deviations of names from the plan's target artifacts

| Step | Plan's target | Record in `task.json` |
| --- | --- | --- |
| TASK-001 | Startup report in the session's reply to the owner | `SESSION.md`, which records the report's content |
| TASK-002 | Branch and worktree | `SESSION.md` and the scope's `README.md`, which name them |
| TASK-004 | Remote branch, scope issue, draft pull request | `SESSION.md`; the issue and the pull request are linked in `task.json` |
| TASK-010 | Commits on the branch | `SESSION.md` |
| TASK-011 | `../OntoKin-local/c275/launch/bindings-before.json` | Kept outside the checkout as planned. A copy without host paths is published after the run as `evidence/launch/BINDINGS-BEFORE.json`, because nothing is committed between the two measurements (DEC-005) |
| TASK-012, TASK-013 | The run directory and the console log beside it | `LAUNCH-RECORD.md`, and a copy of the run's preflight record without host paths published after the run as `evidence/launch/PREFLIGHT.json` |
| TASK-014 | Records under `../OntoKin-local/c275/` | `LAUNCH-RECORD.md` and the report's table of failures |
| TASK-015 | `../OntoKin-local/c275/launch/bindings-after.json` | Kept outside the checkout; a copy without host paths is published as `evidence/launch/BINDINGS-AFTER.json` |
| TASK-017 | The archive and its copy | `evidence/PRESERVATION.json`, which names their identity and a location label |
| TASK-021 | `evidence/accounts/` | `evidence/accounts/README.md`, with the accounts beside it |
| TASK-025, TASK-029 | The candidate commit; the merge commit | `PUBLICATION-SCAN.json`; `INTEGRATION.json` |

## Verification and integration

The checks are those of DEC-012:

- the focused tests of `launch/` and `analysis/`;
- the documentation verifier;
- the workflow check and the knowledge summary's drift check;
- the routine driver once, at the code-final revision, in a clean detached worktree. The owner
  is told its cost before it starts.

Integration follows PROTOCOL section 7 under the lease, as C274's
[integration record](../../../engineering/localized-repair-c274/INTEGRATION.json) shows. The
independent review follows DEC-011.
