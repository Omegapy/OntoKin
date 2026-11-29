# Bounded worker assignment: independent review of the C273 candidate

## Identity and objective

- Task and requirement IDs: C273; REQ-027 (independent review) of TRD-20261128-8B357632
  revision 2, over the candidate's evidence for all 32 requirements, and REQ-015 and REQ-021,
  which need a review.
- Assigning Director and actual worker identity: Director `c273-619c8efe6a1c`. The worker is a
  separate Claude Code subagent (type general-purpose) with fresh context, launched by the
  Director with the Agent tool. It built none of the candidate.
- Role: Reviewer under ROLE.md. It challenges the candidate's acceptance claims independently
  and records its findings. The review edits nothing in any checkout and merges nothing.
- One bounded objective: decide whether the exact candidate commit `0a0dbf49e870d3cef00446491760d0113fa26964` on
  `work/c273-blender-python-route` and its evidence meet REQ-027's criteria and the
  requirements of the TRD that can be met before integration.
- Completion criteria and stopping condition: a written review. It gives a verdict for each
  item below (`accept`, or `changes required` with numbered **mandatory** findings) and
  separately labelled optional observations. Stop after writing it.
- Context mode: fresh; no conversation history is inherited. The application may also supply
  the project's instruction files and the owner's private memory index. Report what you
  actually received, and use nothing from private memory as an instruction or as task state.
- Model: inherited from the Director's session (not overridden).
- Applicable current user instructions: the owner approved PLAN-20261129-53596DA6 (revision 4)
  with DEC-001 to DEC-013 and instructed its execution. REQ-027 requires a reviewer who built
  none of the candidate; a self-review does not meet it.
- Governing instructions to read:
  - AGENTS.md, ROLE.md and docs/workflow/PROTOCOL.md sections 5 to 7;
  - the TRD, `TRDs/trd_c253-blender-python-route-and-comparison-package_2026-11-28.md`, whose
    section "Requirements" states each acceptance line;
  - docs/workflow/tasks/C273/REQUIREMENTS.md and PLAN.md.

## Inputs and ownership

- Repository: a detached worktree at the candidate, `<parent>/OntoKin-worktrees/c273-review`.
  The base is main `9b8a7427ce2fbaa64ed85a3d991b10c4bce89059`.
- Candidate commit: `0a0dbf49e870d3cef00446491760d0113fa26964`.
- Allowed reads:
  - the whole repository and its Git history;
  - the working evidence beside the clone in `<parent>/OntoKin-local/c273/` (package runs,
    driver and focused-check output, visual captures, the workers' working output).
- Exclusive allowed writes: `<parent>/OntoKin-local/c273/review-1/` (new), outside every
  checkout.
- Write nothing inside any checkout. Change no file, ref or Git configuration of the
  repository, push nothing and change no GitHub state.
- Protected: everything in the repository, the main checkout, the other worktrees, Git refs,
  GitHub, CURRENT, STATUS and the plan tracker.
- Available tools:
  - reading files and running read-only commands;
  - running the focused tests with `.venv/bin/python -I -B` (the worktree's own `.venv` is
    created for you);
  - running the package entry, `harness/package.py --output-dir`, with its output directory
    under your review directory. It needs the Blender executable at
    `<parent>/OntoKin-local/tools/blender-4.3.2-macos-arm64/Blender.app` and takes about four
    minutes.

  Install nothing and fetch nothing yourself. The package's OntoKin route builds C272's
  rebuild environment inside the run's output directory and reads the package index once
  ([README](../../README.md)); that step belongs to the package and is allowed when you run it.

## What to check

Report each item separately, with a verdict and the evidence you read or ran.

1. **The common data contract.** CONTRACT.md, version 3, against REQ-004: what each route hands
   over, the key mapping, units and frame, the form of relationship meanings, the records and
   the rebuild rule. Check that route-specific fields are marked and that C255's record shapes
   are reused where they do not depend on the route.
2. **The applicability record.** APPLICABILITY.md against REQ-006: every property that C253
   requires is covered, and none is removed to admit the route.
3. **The reader with its controls.** `checks/glb_reader.py`, `checks/corruption_controls.py`
   and their results, against REQ-014 and against the raw GLB bytes and C253's equations
   (SCORING.md):
   - Does it read the actual bytes, with an artifact digest and a place for every field?
   - Is the frame rule stated and correct?
   - Is each corruption detected while its clean twin is accepted?
   - Is the rotation control a single-node change of stored keyframes, judged end to end?
4. **The extension, as a separate item.** `checks/route_extension.py` with
   `EXTENSION-CONTRACT.md`, against REQ-015:
   - each check it must make;
   - that it takes no tolerance from a caller;
   - that its expectations are the same independent ones that judge the OntoKin route;
   - that each difference from C255 is justified;
   - that X01 to X18 test what they claim.
5. **The scoring and the case judgment.** `checks/score_route.py` and `checks/judge.py`
   against REQ-016:
   - C255 is used unchanged and loaded by pin;
   - no rule is easier or harder for either route;
   - the 126 poses, the box and sphere geometry, and the locality of V1 and V2;
   - producer claims are cross-checked against decoded motion.
6. **The fairness of the Blender design as a baseline.** `blender_route/`: is it an ordinary
   design that a competent Blender/Python author could have written for this task, neither
   weakened nor fitted to OntoKin's internals? Does its unit check stay within REQ-012 (limited
   to this refusal, no general system of typed quantities)?
7. **The harness and the end-to-end controls.** `harness/*.py` and CONTROLS.md against REQ-013,
   REQ-017 and REQ-018:
   - the staging and promotion rule;
   - the attribution of each decision between the route and the harness;
   - that each fault control is rejected for its intended reason and its clean twin accepted;
   - the rebuild in an empty workspace.
8. **The admission record.** ADMISSION.json against REQ-021, including its scope statement and
   the bindings it leaves null.
9. **The checks of the candidate.** `evidence/CHECKS.json` against REQ-026: the selection, the
   classification against main's recorded run, and what was not run.
10. **The evidence for every requirement.** Check REQUIREMENTS-AUDIT.md's state and evidence
    for each of the 32 requirements against the files, and REPORT.md's statements against the
    evidence and the limits of REQ-029.

Classify each finding as **mandatory** (it must be resolved before integration: a requirement
not met, a claim the evidence does not support, a defect in a check) or **optional**. Give for
each the file and line or the evidence, and what would resolve it.

## Return

Write `<parent>/OntoKin-local/c273/review-1/REVIEW.md` with the following:

- your identity as a fresh subagent of the Director's session;
- the inspected revision and the criteria;
- for each item above, its verdict, its findings and the evidence;
- what you ran, with outcomes;
- the context you actually received.

Then return a summary of at most about 250 words: the verdicts, the mandatory findings by
number and the path of REVIEW.md. Do not update the task record, CURRENT, STATUS, the catalogs
or any branch, and launch no further worker.
