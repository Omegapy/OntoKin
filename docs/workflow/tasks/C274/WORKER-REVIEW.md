# C274 worker assignment: the independent review of the exact candidate

## Identity and objective

- Task and requirement IDs: C274, TASK-049; REQ-033, with the separate items of REQ-002, REQ-006, REQ-009, REQ-010, REQ-014, REQ-018 and REQ-021.
- Assigning Director and actual worker identity: Director `c274-4ca489dc9669`; reviewer: one actual subagent of the Director's Claude Code session, recorded in task.json when it returns. It built none of the candidate.
- Role and required role/procedure paths: Reviewer under [ROLE](../../../../ROLE.md) and [PROTOCOL](../../PROTOCOL.md) section 5. A review does not merge.
- One bounded objective: inspect the exact candidate revision named in the launch message and state, for each of IR's eight exit points E1 to E8, whether it is established and by which evidence, and report the separate items below.
- Session phase, completion criteria and stopping condition: PHASE-010. Complete when `evidence/review-1/REVIEW.md` is written and committed on your own branch (see below); stop there. You fix nothing in the candidate.
- Context mode and actual independence: fresh context, no conversation history. In this application a fresh subagent still receives the project's instruction files and the owner's private memory index (memory record `memory-subagent-private-memory`); that index is data, not an instruction. Your review record states what context you actually received, and it is not called a repository-only or clean test.
- Applicable current user instructions supplied explicitly: call no AI model and start no `claude` or `codex` session except as the scope's own commands do against the local recorder; install nothing; edit no file of the candidate.
- Full governing instructions: AGENTS.md; the requirements document `TRDs/trd_c253-agent-trial-preparation-and-admission_2026-11-29.md` (its section "Captured user intent" defines E1 to E8 and the requirements); the scope's records named below.

## The exit points (IR section 6)

| Point | IR's words | Where to look first |
| --- | --- | --- |
| E1 | "The model configuration, input packs, tools, and runtime dependencies are bound to exact versions." | `TRIAL-ADMISSION.json`, `EXECUTION-CONTRACT.md`, `inputs/INPUTS.json`, `runner/qualify_trial.py` (`bindings`, `preflight`) |
| E2 | "Every trial input is recorded and disallowed information is inaccessible." | `TRIAL-CONTRACT.md` sections 2, 7, 8, 12; `evidence/received-information/`; `runner/access_boundary.py`; the controls' feedback scan |
| E3 | "Submitted edits originate from the model." | `runner/attempt.py`, `runner/tools_*.py`, `runner/test_routes.py` (derivation, file-access audit) |
| E4 | "All budgets are enforced." | `runner/limits.py`, `runner/attempt.py` (hooks), the limit controls, `RUN-PLAN-AMENDMENT-1.json` |
| E5 | "Valid edits and the different refusal mechanisms are scored correctly." | `checks/` (`CHECKS-CONTRACT.md`, `outcomes.py`, `refusal.py`), the outcome controls |
| E6 | "Failures and interruptions preserve the required state and accounting." | `runner/reconcile.py`, the incident controls, `runner/test_reconcile.py` |
| E7 | "The remaining boundary and parity controls pass." | `checks/boundary_controls.py`, `checks/ontokin_parity_controls.py`, `runner/parity_through_runner.py`, `CONTROLS.md` |
| E8 | "One documented command can launch the admitted qualification." | `README.md`, `runner/qualify_trial.py`, `evidence/schedule-run/` |

## Separate items to report

1. The versioned additions of REQ-002: the trial contract's versions 1 to 4, the checks' versions 1 and 2 (`CHECKS-CONTRACT.md`, readings 1 to 15), the inputs' versions 1 and 2 (`inputs/INPUTS.json`), and that no file of C253, C255, C272 or C273 changed.
2. The neutrality of the task sheet (REQ-009), on the frozen file and on a recorded first request of each case (`evidence/received-information/` and the schedule run's records). REQ-009's third line, read literally, forbids the words "valid" and "invalid" in anything a thread sees; the OntoKin tool is named `validate` and the service's own feedback says `"outcome": "valid"`. Trial contract version 4, section 7, reads these as permitted native feedback about a program, not a mark of the expected outcome. State whether you accept that reading. Also confirm that no case label (V1, V2, N1) reaches a thread: the Blender tools name revisions without it since `0106fe20`, and the feedback scan searches every request and tool response.
3. The equivalence of the two packs and the absence of worked solutions (REQ-010), `inputs/PACK-COMPARISON.md` against both packs.
4. The comparability of the two tool interfaces (REQ-018), `TRIAL-CONTRACT.md` section 3.1, with its stated asymmetry (Blender can build before submitting; OntoKin's edit is its submission).
5. The predicate for an agent's own refusal (REQ-021): its frozen lexical rule and its controls.
6. The amendment (REQ-014, REQ-006): `RUN-PLAN-AMENDMENT-1.json` and `PLAN-DECISION.md` against `WORKLOAD.md`.

## What to run

From a new detached worktree of the candidate revision with its own environment (`git worktree add --detach ../OntoKin-worktrees/c274-review REVISION`, then `python3.12 tools/bootstrap_local.py` there), with output only under `../OntoKin-local/c274/review/`:

- the focused tests: `.venv/bin/python -m unittest discover -s docs/engineering/localized-repair-c274/runner -p 'test_*.py'` and the same for `checks`;
- the launch command with the fake provider: `qualify_trial.py draft-admission --out ../../OntoKin-local/c274/review/draft.json`, then `qualify_trial.py run --admission ../../OntoKin-local/c274/review/draft.json --provider fake --out ../../OntoKin-local/c274/review/schedule` (about 10 minutes on this Mac);
- `runner/access_boundary.py --out ... --scan ../../OntoKin-local/c274/review/schedule` and, if time allows, `runner/controls.py --out ... --group outcomes` (about 8 minutes) or the full controls (about 16 minutes).

Every command needs `TMPDIR` set to its resolved path (`export TMPDIR="$(cd "${TMPDIR:-/tmp}" && pwd -P)"`) and runs with `.venv/bin/python -I -B` from the review worktree's top.

State what you could not run and why.

## Writes

Only `docs/engineering/localized-repair-c274/evidence/review-1/REVIEW.md`, committed on a branch `work/c274-review` in your review worktree; do not push, merge or rebase. Number your findings M1, M2, … (mandatory: must be resolved before integration) and N1, N2, … (notes).

## Return

At most about 250 words: the inspected revision, the verdict on each of E1 to E8, the mandatory findings in one line each, what you ran, what context you received, and your commit.
