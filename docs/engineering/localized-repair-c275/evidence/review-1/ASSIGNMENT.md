# C275 independent review 1: assignment

Bounded worker assignment under [ROLE.md](../../../../../ROLE.md) and the
[worker template](../../../../workflow/templates/WORKER.md), for TASK-028 and REQ-023.

## Identity and objective

- **Task and requirement IDs:** C275, TASK-028, REQ-023. The acceptance lines of REQ-023 are in
  TRD-20261129-22EAACD0, revision 2.
- **Assigning Director:** the C275 Director, owner token `c275-b06b2c512abb`.
- **Actual worker:** one subagent of the Claude desktop application (agent type
  `general-purpose`), started by the Director with the prompt below. Its identity is the one the
  application reports on return.
- **Role:** Reviewer, as ROLE.md defines it. The reviewer took no part in the launch, the
  monitoring or the writing of the report.
- **One bounded objective:** check C275's report and its published evidence against the
  preserved raw records of the measured run, and write a review record with findings marked
  mandatory or optional.
- **Completion and stopping:**
  - **Completion:** the review record is written and committed on the reviewer's branch.
  - **Stopping:** stop after writing it. Do not edit any other file.
- **Context mode:** fresh. The subagent receives no conversation history of the Director. It does
  receive the project's instruction files (CLAUDE.md, AGENTS.md) and the owner's private memory
  index, which the application gives every subagent (memory record
  `memory-subagent-private-memory`). The review is therefore fresh in conversation history but
  not free of private memory, and it is not called a clean or repository-only test.
- **Model and settings:** inherited from the Director's session, as the application provides;
  not otherwise verified.
- **The owner's instructions given explicitly:** execute PLAN-20261130-28EBC13D. The review is
  an independent audit of the report against the raw records. No call to a real model through
  the trial's adapter, no API key, no paid execution.

## Inputs and ownership

- **Repository:** Omegapy/OntoKin, base main `e4236225d383408f14af79cee5e2f9b7a0f95b9e`.
- **Candidate:** `2732c263b1340ee66dae91660a29c9b6ef632dc7` on `work/c275-measured-agent-trial`.
- **Reviewer's checkout:** the worktree `../OntoKin-worktrees/c275-review`, on the branch
  `work/c275-review` made at the candidate, with its own `.venv`.
- **Raw records:** `../OntoKin-local/c275/measured/run-1`, the run directory, with the files
  beside it: `run-1.console.log`, `run-1.watch.json`, `run-1.started-at.txt`, and
  `../OntoKin-local/c275/launch/bindings-before.json` and `bindings-after.json`. The archive is
  `../OntoKin-local/c275/archive/c275-run-1-raw-records.tar.gz`.
- **Inventory:** `docs/engineering/localized-repair-c275/evidence/RAW-INVENTORY.json`.
- **Allowed reads:** the whole repository at the candidate, the raw records and the archive.
- **Exclusive allowed writes:**
  - `docs/engineering/localized-repair-c275/evidence/review-1/REVIEW.md`, and files under
    `docs/engineering/localized-repair-c275/evidence/review-1/` named `REVIEW-*`, in the
    reviewer's worktree;
  - scratch output in a new directory under `../OntoKin-local/c275/review-1/`.
- **Protected:** everything else, above all the run directory, the archive and its copy, which
  are only ever opened read-only. Also protected: the Director's branch, STATUS, CURRENT and the
  task record.
- **Integration authority:** none. The Director copies the review record into the candidate
  branch.

## Delivery and checks

- **Required artifact:** `REVIEW.md`, giving:
  - the reviewer;
  - the inspected revision;
  - the records it read;
  - what it ran, with commands and outcomes;
  - each finding, marked *mandatory* or *optional*;
  - what it could not check, and why.
- **What to check from the raw records (REQ-023):**
  1. All 36 slots are accounted for.
  2. Every attempt's hash chain verifies, and the run's files match the inventory.
  3. Each count and figure of `REPORT.md` follows from the official results and the attempt
     records.
  4. Each diagnostic annotation rests on the entries it names.
  5. Measured and estimated token figures are labelled correctly.
  6. No attempt was rerun, replaced, removed or judged again.
  7. The claims stay within the limits of REQ-021.
  8. The facts given for the recommended next action match the records.
- **One concrete way to inspect it:** the Director reads the record against the candidate and
  reruns any command it names.
- **Mandatory gate:** the scope is not integrated while a mandatory finding is open.

## Worker return

At most about 250 words: the verdict, the number of mandatory and optional findings, the
review record's path and commit, the checks run, and anything incomplete.
