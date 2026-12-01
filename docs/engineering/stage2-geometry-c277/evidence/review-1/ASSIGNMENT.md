# C277 independent review 1: assignment (the checkpoint)

Bounded worker assignment under [ROLE.md](../../../../../ROLE.md) and the
[worker template](../../../../workflow/templates/WORKER.md), for TASK-034 of
PLAN-20261201-1DEE3381 and REQ-037 as it applies to the checkpoint's integration.

## Identity and objective

- **Task and requirement IDs:** C277, TASK-034; the review covers the requirements of
  TRD-20261130-6B197D3A, revision 3, that are due at the checkpoint or hold throughout: REQ-001 to
  REQ-016, REQ-019 for the new geometry, the first acceptance line of REQ-021, REQ-024, REQ-025,
  REQ-030 to REQ-036 and REQ-039 to REQ-041 (decision D05 of the TRD says which lines are due).
- **Assigning Director:** the C277 Director, owner token `c277-36f7503bdca7`.
- **Actual worker:** one subagent of the Claude desktop application (agent type
  `general-purpose`), started by the Director with the prompt that the launch records. Its
  identity is the one the application reports on return.
- **Role:** Reviewer, as ROLE.md defines it. The reviewer wrote no file of the candidate.
- **One bounded objective:** judge the exact checkpoint candidate against those requirements,
  build the specimens and run the due checks itself, and write one review record with a verdict
  per requirement and findings marked mandatory or optional.
- **Completion and stopping:** the review record
  `docs/engineering/stage2-geometry-c277/evidence/review-1/REVIEW.md` is written and committed on
  the reviewer's branch `work/c277-review`; then stop. Do not edit any other file. Do not push.
- **Context mode:** fresh. The subagent receives no conversation history of the Director. It does
  receive the project's instruction files (CLAUDE.md, AGENTS.md) and the owner's private memory
  index, which the application gives every subagent (record `memory-subagent-private-memory`).
  The review is therefore fresh in conversation history but not free of private memory. The
  review record states what context it actually received.
- **Model and settings:** inherited from the Director's session, as the application provides;
  not otherwise verified.
- **The owner's instructions given explicitly:** execute PLAN-20261201-1DEE3381 and
  PLAN-20261201-74587994. No model session, no call to the client `claude`, no API key, no paid
  execution, no download or installation, no hosted CI.

## Inputs and ownership

- **Repository:** Omegapy/OntoKin; the scope's base is main `95892ba5`; current main is
  `3be43f89`, merged into the branch.
- **Candidate:** the commit named in the Director's prompt, on `work/c277-stage2-geometry`.
- **Reviewer's checkout:** the worktree `../OntoKin-worktrees/c277-review` on the branch
  `work/c277-review`, moved to the candidate with its own `.venv`; the pinned Blender 5.2.5 is
  beside the clone (`../OntoKin-local/tools/blender-5.2.5-macos-arm64/`), and Node.js 22 is at
  `/opt/homebrew/opt/node@22/bin/node` with the viewer's packages in the main checkout's
  `tools/node_modules` (the visual-verification profile; read only).
- **Under review:** everything that `git diff 95892ba5 CANDIDATE` shows outside C278's paths
  (C278's opening records reached the branch only through the merge of main): `ontokin/parametric/`,
  the changed files of `ontokin/authoring/`, `ontokin/syntax02.py`, `ontokin/construction.py`,
  `pyproject.toml`, the new and changed tests, `tools/verify_parametric_glb.py`,
  `tools/parametric_deviation_bound.py`, `tools/check_authoring.py`, `examples/authoring/` (new
  directories), `docs/engineering/parametric-geometry/`, the interface's documents, and
  `docs/engineering/stage2-geometry-c277/` with its evidence.
- **Requirements:** `TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md` in the
  candidate; the plan's phases in the owner's main checkout,
  `/Volumes/P-SSD/Omegapy/OntoKin/Implementation_Plans/Plan_stage-2-geometry-and-basic-materials_2026-12-01_1DEE3381/`
  (read only).
- **Allowed reads:** the repository at any revision; the plan; the outputs beside the clone under
  `/Volumes/P-SSD/Omegapy/OntoKin-local/c277/` and `c276/`; GitHub read only.
- **Allowed writes:** the review record on the reviewer's branch; the reviewer's own outputs
  under `/Volumes/P-SSD/Omegapy/OntoKin-local/c277/review-1/` (outside every checkout).
- **Protected:** every other file; the main checkout; the other worktrees, in particular
  `../OntoKin-worktrees/c277-check`, where the Director's routine driver may be running; STATUS,
  CURRENT; the lease. No push, no merge.
- **Tools:** the session's shell, file and search tools; no other worker may be started.

## Delivery and checks

- **Required:** a verdict (met, not met, or not verifiable with the reason) for each requirement
  above, acceptance line by acceptance line where a line is due; each finding marked
  **mandatory** or **optional**; the inspected commit; the checks the reviewer ran, with their
  commands and results; what it could not check and why; the context it actually received.
- **The reviewer runs for itself**, in its worktree, with outputs under
  `OntoKin-local/c277/review-1/`:
  - the specimens built from source with their checks of REQ-011, REQ-014 and REQ-015:
    `.venv/bin/python -B docs/engineering/stage2-geometry-c277/checks/build_specimens.py --output
    /Volumes/P-SSD/Omegapy/OntoKin-local/c277/review-1/specimens` (it renders previews with the
    pinned Blender; a few minutes). The reviewer's worktree has no `tools/node_modules`; set
    `ONTOKIN_TOOLS=/Volumes/P-SSD/Omegapy/OntoKin/tools` so that the Khronos and Three.js check
    loads the pinned packages of the main checkout (read only);
  - the two refusals of REQ-019 with a scripted client through the adapter: an invalid dimension
    and a stale revision on a specimen, each refused with the accepted revision named and
    unchanged (the committed protocol cases in `tests/test_authoring_mcp_cases_parametric.py` are
    one way; the reviewer may also write its own client in its output directory);
  - the focused subset `.venv/bin/python tools/check_authoring.py`, the documentation verifier
    `.venv/bin/python docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` and
    `.venv/bin/python tools/chat_workflow.py check`;
  - and it **views the previews** of the three specimens (the PNG files of its own build) and says
    what it sees: whether each object is complete in every view, whether openings read as
    openings, and anything that looks wrong.
- **The reviewer judges for itself** at least: that a source without the profile line compiles
  and delivers as at the base (the entry boundary and the two shared files); that no specimen-
  specific branch exists in the code; that the deviation-bound checker is independent of the
  tessellation code; that the openings are real and their loops closed; that shared boundaries are
  identical value for value; that the audit's evidence exists where it says; that the report's
  list of failed runs is complete as far as the records show; and whether the changed existing
  tests weaken anything.
- **Not to be run by the reviewer:** the routine driver (about 28 minutes; the Director runs it
  at the candidate and records it in `evidence/CHECKS.json`) and any model session.
- **No conclusion is given to confirm.** The Director's audit
  ([REQUIREMENTS-AUDIT](../../REQUIREMENTS-AUDIT.md)) is a self-review: it says where the
  evidence is, and it is not evidence for the verdict.
- **Return:** at most about 300 words: verdict, review commit, checks run, findings, blockers.
