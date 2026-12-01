# C277 independent review 0: assignment (opening records)

Bounded worker assignment under [ROLE.md](../../../../../ROLE.md) and the
[worker template](../../../../workflow/templates/WORKER.md), for TASK-007 of
PLAN-20261201-1DEE3381 and REQ-037 as far as it applies to the opening records.

## Identity and objective

- **Task and requirement IDs:** C277, TASK-007; the review covers REQ-001 and REQ-002 of
  TRD-20261130-6B197D3A, revision 3, and REQ-002 of the sibling document
  TRD-20261130-E9091DAD, revision 3, which the same record must satisfy.
- **Assigning Director:** the C277 Director, owner token `c277-36f7503bdca7`.
- **Actual worker:** one subagent of the Claude desktop application (agent type
  `general-purpose`), started by the Director with the prompt that the launch records. Its
  identity is the one the application reports on return.
- **Role:** Reviewer, as ROLE.md defines it. The reviewer wrote no file of the candidate.
- **One bounded objective:** compare the record of REQ-002 with the requirements documents'
  quotations and acceptance lines, check the task record's opening against REQ-001, and write one
  review record with a verdict per requirement and findings marked mandatory or optional.
- **Completion and stopping:** the review record
  `docs/engineering/stage2-geometry-c277/evidence/review-0/REVIEW.md` is written and committed on
  the reviewer's branch `work/c277-review`; then stop. Do not edit any other file. Do not push.
- **Context mode:** fresh. The subagent receives no conversation history of the Director. It does
  receive the project's instruction files (CLAUDE.md, AGENTS.md) and the owner's private memory
  index, which the application gives every subagent (record `memory-subagent-private-memory`).
  The review is therefore fresh in conversation history but not free of private memory, and it is
  not called a clean or repository-only test. The review record states what context it actually
  received.
- **Model and settings:** inherited from the Director's session, as the application provides;
  not otherwise verified.
- **The owner's instructions given explicitly:** execute PLAN-20261201-1DEE3381 and
  PLAN-20261201-74587994. No model session, no call to the client `claude`, no API key, no paid
  execution, no download or installation.

## Inputs and ownership

- **Repository:** Omegapy/OntoKin, base main `95892ba5da8017b620b0c0cee13e5984041234b7`.
- **Candidate:** `1b6d7ae67d56e9e4bd33e60ed65694aee54a9803` on `work/c277-stage2-geometry`.
- **Reviewer's checkout:** the worktree `../OntoKin-worktrees/c277-review` on the branch
  `work/c277-review`, made at the candidate, with its own `.venv` (doctor exit 0).
- **Under review:**
  - `docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md` (the record);
  - the one added link in `docs/engineering/direction-20261130/DECISION.md` and the link in
    `docs/README.md`;
  - `docs/workflow/tasks/C277/` (REQUIREMENTS.md, PLAN.md, task.json, SESSION.md);
  - `TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md` (must be byte-identical to the
    approved document, SHA-256 `f6c0b5a47d7a4fa8dc1a8576ff31cb44d64f537b80470c739987e9edb86b7dc9`);
  - `docs/engineering/stage2-geometry-c277/checks/check_approval_quotes.py`.
- **Requirements and acceptance lines:** REQ-001 and REQ-002 in the stage 2 TRD in the candidate;
  REQ-002 of the stage 1U TRD, which is not yet in the repository: read it from the owner's main
  checkout, `/Volumes/P-SSD/Omegapy/OntoKin/TRDs/trd_stage-1u-unreal-engine-5-8-4-feasibility-trial_2026-11-30.md`
  (SHA-256 `aedbac11979e11567c666ce411d2b080a3532e81f12adacbc481e62ff61fff88`), read-only.
- **Allowed reads:** the repository at any revision, the two TRDs, GitHub read-only.
- **Exclusive allowed writes:** the review record, on the reviewer's branch.
- **Protected:** every other file; the main checkout; the other worktrees; STATUS, CURRENT; the
  lease. No push, no merge.
- **Tools:** the session's shell, file and search tools; no other worker may be started.

## Delivery and checks

- **Required:** a verdict (met, not met, or not verifiable with the reason) for REQ-001 and
  REQ-002 of the stage 2 TRD (each acceptance line that is due now: for REQ-002, every line except
  the one about STATUS and CURRENT, which the integrator writes later and the reviewer may
  note as not yet verifiable), and for the acceptance lines of REQ-002 of the stage 1U TRD that
  the record itself must satisfy; each finding marked **mandatory** or **optional**; the
  inspected commit; what the reviewer could not check and why; the context it actually received.
- **The reviewer checks for itself:** that every quotation in the record equals the text of the
  stage 2 TRD's section "Captured user intent" (by its own comparison, not only by running the
  committed script); that the record says who decided what as the acceptance line requires; that
  no sentence presents the installation approval or one of the four answers as awaiting the
  owner; that `git diff 95892ba5 1b6d7ae6 -- docs/engineering/direction-20261130/DECISION.md`
  shows only the added link; that the TRD's bytes equal the approved hash; that the declaration
  commit `8614922e` changes neither STATUS.md nor CURRENT.json and nothing under ontokin/, tools/,
  tests/ or examples/; and that the documentation verifier and the workflow check pass in its
  worktree.
- **No conclusion is given to confirm.** The Director's own self-checks are not evidence for the
  verdict.
- **Return:** at most about 250 words: verdict, review commit, checks run, findings, blockers.
