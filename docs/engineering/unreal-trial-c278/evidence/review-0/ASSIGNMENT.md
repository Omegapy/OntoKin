# C278 review 0: assignment of the opening records' review

This follows the [worker template](../../../../workflow/templates/WORKER.md). An assignment
document does not prove that a worker was launched; the review record states what the worker
actually did.

## Identity and objective

- Task and requirement IDs: C278; REQ-001 and REQ-002 of TRD-20261130-E9091DAD (revision 3,
  SHA-256 `aedbac11979e11567c666ce411d2b080a3532e81f12adacbc481e62ff61fff88`); plan task TASK-006
  (DEC-005, DEC-015).
- Assigning Director and actual worker identity: the C278 Director's Claude Code session (owner
  token `c278-05a668fb02fb`). The worker is a separate subagent launched with the Agent tool, as
  the general-purpose type. The review record names it as launched.
- Role and required role/procedure paths: independent reviewer under `ROLE.md` and
  `docs/workflow/PROTOCOL.md` section 5.
- One bounded objective: review the exact candidate below against REQ-001 and REQ-002. This
  includes comparing the shared record's quotations, and its statement of who decided what, with
  the two requirements documents.
- Session phase, completion criteria and stopping condition: one review pass. It ends when
  `REVIEW.md` exists with a verdict for REQ-001 and REQ-002 and a list of findings, each marked
  mandatory or optional.
- Actual subagent capability and launch receipt: the Agent tool. The Director records the receipt
  in the review's response.
- Model/settings inheritance evidence: the subagent inherits the Director's model. No settings
  are supplied.
- Context mode and actual independence:
  - The worker starts fresh, without this conversation's history, and wrote no file of the
    candidate.
  - In the Claude desktop application a fresh subagent still receives the owner's private memory
    index of the project (memory-subagent-private-memory). This review is therefore fresh in
    conversation history, but not free of private memory.
- Applicable current user instructions supplied explicitly: the repository is public, so the
  review writes no account name, email address or home-directory path. It changes nothing
  outside its own review record.
- Full governing instructions to read for this assignment: `AGENTS.md`; `ROLE.md`;
  `docs/workflow/PROTOCOL.md` sections 4, 5 and 7; the TRD's sections REQ-001 and REQ-002 and
  "Captured user intent".

## Inputs and ownership

- Repository and observed base/main SHA: Omegapy/OntoKin. Main is at
  `209d56bb676fe78d691939b6ca98c25cb2432321`.
- Candidate commit: `6192532c26904e833b543934d0fe07460d705ff7` on `work/c278-opening`. The review
  worktree `../OntoKin-worktrees/c278-review` is checked out at that commit on its own branch
  `work/c278-review`, with its own `.venv`.
- Allowed reads: the whole candidate tree, `git log` and `git diff` against
  `95892ba5da8017b620b0c0cee13e5984041234b7` (the base) and against main.
- Exclusive allowed writes:
  `docs/engineering/unreal-trial-c278/evidence/review-0/REVIEW.md` in the review worktree only.
- Protected files and shared state: everything else, including STATUS, CURRENT, main, every
  branch, the other worktrees and GitHub.
- Dependencies and other workers' ownership: C277 (stage 2) owns the shared record
  `docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md`, which it wrote. C278
  writes no second one, and C277's own review 0 has already accepted it.
- Current integration owner; worker integration authority: the C278 Director, once it holds the
  lease. The worker has none.
- Available tools: reading files and running read-only commands in the review worktree.

## Delivery and checks

- Required artifact: `REVIEW.md`, containing:
  - the reviewer's identity as launched;
  - the inspected commit;
  - what context the reviewer actually received;
  - a verdict for REQ-001 and REQ-002, one per acceptance line;
  - findings, each marked mandatory or optional;
  - what the reviewer could not check.
- Applicable commands:
  - `.venv/bin/python -B docs/engineering/unreal-trial-c278/checks/verify_req002_record.py`
  - `.venv/bin/python -B tools/chat_workflow.py check`
  - `.venv/bin/python -B docs/maintenance/reorganization-2026-10-17/verify_reorganization.py`
  - `git diff --stat 209d56bb676fe78d691939b6ca98c25cb2432321 6192532c26904e833b543934d0fe07460d705ff7`
- One concrete way to inspect the result: compare the record's block quote and quoted spans
  with the TRD's "Captured user intent" section by hand or by a script of the reviewer's own.
- Known input limitations: RH2 is not a repository file. Both TRDs reproduce it, and that
  reproduction is the only source. The owner's selection instruction is quoted in
  `docs/workflow/tasks/C278/REQUIREMENTS.md`. It was read from the C277 Director's session
  record, which the reviewer cannot read.
