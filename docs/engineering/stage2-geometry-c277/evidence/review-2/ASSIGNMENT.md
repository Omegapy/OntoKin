# C277 independent review 2: assignment (the completion)

Bounded worker assignment under [ROLE.md](../../../../../ROLE.md) and the
[worker template](../../../../workflow/templates/WORKER.md), for the completion's review (PHASE-012) of
PLAN-20261201-1DEE3381 and REQ-037 as it applies to the completion's integration.

## Identity and objective

- **Task and requirement IDs:** C277, the completion's review (PHASE-012); the review covers every
  requirement of TRD-20261130-6B197D3A, revision 3, in full (decision D05: all are due at
  completion), except the lines of REQ-038 that only the integration and the closing can meet,
  which the reviewer marks as not yet verifiable.
- **Assigning Director:** the C277 Director, owner token `c277-36f7503bdca7`.
- **Actual worker:** one subagent of the Claude desktop application (agent type
  `general-purpose`), started by the Director with the prompt that the launch records. Its
  identity is the one the application reports on return.
- **Role:** Reviewer, as ROLE.md defines it. The reviewer wrote no file of the candidate.
- **One bounded objective:** judge the exact completion candidate against those requirements,
  build the specimens and run the due checks itself, view the previews and the material test set,
  and write one review record with a verdict per requirement and findings marked mandatory or
  optional.
- **Completion and stopping:** the review record
  `docs/engineering/stage2-geometry-c277/evidence/review-2/REVIEW.md` is written and committed on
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

- **Repository:** Omegapy/OntoKin; the scope's base is main `95892ba5`; the checkpoint was
  integrated at `2c9606aa` (records `504d2ff0`, current main), which the branch contains.
  The completion's changes are `git diff 504d2ff0 CANDIDATE`; review 1's records are under
  `evidence/review-1/`.
- **Candidate:** the commit named in the Director's prompt, on `work/c277-stage2-geometry`.
- **Reviewer's checkout:** the worktree `../OntoKin-worktrees/c277-review` on the branch
  `work/c277-review`, moved to the candidate with its own `.venv`; the pinned Blender 5.2.5 is
  beside the clone (`../OntoKin-local/tools/blender-5.2.5-macos-arm64/`), and Node.js 22 is at
  `/opt/homebrew/opt/node@22/bin/node` with the viewer's packages in the main checkout's
  `tools/node_modules` (the visual-verification profile; read only).
- **Under review:** the completion, `git diff 504d2ff0 CANDIDATE`: the materials and the
  corrected specimens, the material set and its check, the normal comparison of the render path,
  the visual assessment, the construction action `instantiate` with its protocol cases, model
  sessions 2 to 4 and the account, the reuse and the tessellation budget, the static gate and the
  animated case, the outputs manifest and the regeneration, the report's completion section and
  the audit's part 2; and, for requirements that hold throughout, the whole scope against
  `95892ba5`.
- **Requirements:** `TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md` in the
  candidate; the plan's phases in the owner's main checkout,
  `/Volumes/P-SSD/Omegapy/OntoKin/Implementation_Plans/Plan_stage-2-geometry-and-basic-materials_2026-12-01_1DEE3381/`
  (read only).
- **Allowed reads:** the repository at any revision; the plan; the outputs beside the clone under
  `/Volumes/P-SSD/Omegapy/OntoKin-local/c277/` and `c276/`; GitHub read only.
- **Allowed writes:** the review record on the reviewer's branch; the reviewer's own outputs
  under `/Volumes/P-SSD/Omegapy/OntoKin-local/c277/review-2/` (outside every checkout).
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
  `OntoKin-local/c277/review-2/`:
  - the specimens built from source with their checks of REQ-011, REQ-014 and REQ-015:
    `.venv/bin/python -B docs/engineering/stage2-geometry-c277/checks/build_specimens.py --output
    /Volumes/P-SSD/Omegapy/OntoKin-local/c277/review-2/specimens` (it renders previews with the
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
  - the material set, `C277_MATERIAL_OUT=/Volumes/P-SSD/Omegapy/OntoKin-local/c277/review-2/material-set
    ONTOKIN_TOOLS=/Volumes/P-SSD/Omegapy/OntoKin/tools .venv/bin/python -B -m unittest -v
    docs/engineering/stage2-geometry-c277/checks/test_material_set.py`, and the normal comparison,
    `docs/engineering/stage2-geometry-c277/checks/test_render_normals.py`;
  - `instantiate` through the adapter with a scripted client, including one request it must refuse;
  - and it **views the previews** of the three specimens of its own build and the material set's
    Blender sheet and web-view screenshot, and says what it sees, judging the visual assessment's
    criteria (`evidence/VISUAL-ASSESSMENT.md`) for itself.
- **The reviewer judges for itself** at least: that the tessellation budget keeps the ordinary
  ceilings unchanged and that its limits were declared before they were tested; that the static
  gate is met at a quality where every bound holds, as REQ-027 requires; that the model sessions'
  records support the account (it may read the raw records under `OntoKin-local/c277/sessions/`
  read only); that `instantiate` stays within DEC-012; that the interface's version reasoning in
  the report holds under REQ-033; that the audit's evidence exists where it says; that the report's
  list of failed runs is complete as far as the records show; and that no test was weakened.
- **Not to be run by the reviewer:** the routine driver (about 28 minutes; the Director runs it
  at the candidate and records it in `evidence/CHECKS.json`) and any model session.
- **No conclusion is given to confirm.** The Director's audit
  ([REQUIREMENTS-AUDIT](../../REQUIREMENTS-AUDIT.md), part 2) is a self-review: it says where the
  evidence is, and it is not evidence for the verdict.
- **Return:** at most about 300 words: verdict, review commit, checks run, findings, blockers.
