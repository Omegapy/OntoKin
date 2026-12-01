# C278 review 1: assignment of the result's review

This follows the [worker template](../../../../workflow/templates/WORKER.md). An assignment
document does not prove that a worker was launched; the review record states what the worker
actually did.

## Identity and objective

- **Task and requirement IDs:** C278; REQ-001 to REQ-030 of TRD-20261130-E9091DAD (revision 3,
  SHA-256 `aedbac11979e11567c666ce411d2b080a3532e81f12adacbc481e62ff61fff88`); plan task TASK-029
  (DEC-015).
- **Assigning Director and actual worker identity:** the C278 Director's Claude Code session (owner
  token `c278-05a668fb02fb`). The worker is a separate subagent launched with the Agent tool, as the
  general-purpose type. The review record names it as launched.
- **Role:** independent reviewer under `ROLE.md` and `docs/workflow/PROTOCOL.md` section 5.
- **One bounded objective:** review the exact candidate below and its evidence against the TRD's
  requirements. In particular, check that:
  - the result's claims follow from the evidence;
  - each failure stays visible;
  - nothing claims support, accuracy or coverage beyond what ran;
  - the audit's verdicts hold when the cited records are opened.
- **Completion and stopping condition:** one review pass. It ends when `REVIEW.md` exists with:
  - a verdict per requirement;
  - findings, each marked mandatory or optional;
  - what the reviewer could not check.
- **Subagent capability and launch receipt:** the Agent tool. The Director records the receipt in
  `RESPONSE.md`.
- **Model and settings:** the subagent inherits the Director's model. No settings are supplied.
- **Context and independence:**
  - The worker starts fresh, without this conversation's history, and wrote no file of the
    candidate other than its review.
  - In the Claude desktop application a fresh subagent still receives the owner's private memory
    index of the project. This review is therefore fresh in conversation history, not free of
    private memory.
- **Current user instructions, supplied explicitly:**
  - The repository is public, so the review writes no account name, email address or
    home-directory path.
  - It starts no Unreal editor: the owner keeps editors of their own open, and every editor run
    can put a dialog on the owner's screen.
  - It changes nothing outside its own review record.
- **Governing instructions to read:**
  - `AGENTS.md`, `ROLE.md`, and `docs/workflow/PROTOCOL.md` sections 4, 5 and 7;
  - the TRD;
  - the plan as recorded in `docs/workflow/tasks/C278/task.json` (`plan`).

## Inputs and ownership

- **Repository and main:** Omegapy/OntoKin. Main is at `8b489fc212c33e6d8a0849dcec6a95c0be0d44e6`.
- **Candidate:** the commit named in the review request, on `work/c278-unreal-trial`. The review
  worktree `../OntoKin-worktrees/c278-review` is checked out at that commit on its own local branch
  `work/c278-review`, with its own `.venv`.
- **Allowed reads:**
  - the whole candidate tree;
  - `git log` and `git diff` against the base `95892ba5` and against main;
  - the run outputs under `../OntoKin-local/c278/` (read only; location labels in the records).
- **Exclusive allowed write:** `docs/engineering/unreal-trial-c278/evidence/review-1/REVIEW.md`, in
  the review worktree only.
- **Protected:** everything else, including:
  - STATUS, CURRENT, main and every branch;
  - the other worktrees and GitHub;
  - the engine installation, the Unreal projects and the run outputs.
- **Integration authority:** the worker has none. The C278 Director integrates under the lease.
- **Available tools:** reading files and running read-only commands, and the checks below, in the
  review worktree.

## Delivery and checks

- **Required artifact:** `REVIEW.md`, containing:
  - the reviewer's identity as launched;
  - the inspected commit;
  - the context actually received;
  - a verdict per requirement;
  - findings marked mandatory or optional;
  - what the reviewer could not check.
- **Applicable commands, in the review worktree:**
  - `.venv/bin/python -B docs/maintenance/reorganization-2026-10-17/verify_reorganization.py`
  - `.venv/bin/python -B tools/chat_workflow.py check`
  - `.venv/bin/python -B tools/chat_workflow.py knowledge-summary --check`
  - `.venv/bin/python -B -m unittest discover -s docs/engineering/unreal-trial-c278/compare`, and the
    same for `reference` and `scripts/editor`
  - `.venv/bin/python -B docs/engineering/unreal-trial-c278/scripts/host/verify_outputs.py --base <the directory that holds OntoKin-local>`
  - the comparison commands of `RERUN.md` on the recorded captures, for example
    `compare/compare.py falling-box` and `compare/compare.py pendulum` on a judged run's
    `capture.json`, `compare/compare.py replay`, and `scripts/host/check_timeline.py`
  - `git diff --name-status 8b489fc2...HEAD`
- **Ways to inspect the result:**
  - recompute a judged check from a recorded capture and compare it with `RUNS.json`;
  - open the cited records behind a sample of the audit's verdicts.
- **Known limits of the inputs:**
  - The owner's words are quoted from the C277 Director's session transcript, which the reviewer
    cannot read.
  - The engine's behaviour can only be judged from the recorded runs: the review starts no editor.
