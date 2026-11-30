# C276 independent review 1: assignment

Bounded worker assignment under [ROLE.md](../../../../../ROLE.md) and the
[worker template](../../../../workflow/templates/WORKER.md), for TASK-045 and REQ-042.

## Identity and objective

- **Task and requirement IDs:** C276, TASK-045, REQ-042; the review covers REQ-001 to REQ-047 of
  TRD-20261130-430113A4, revision 2.
- **Assigning Director:** the C276 Director, owner token `c276-05ef773d873b`.
- **Actual worker:** one subagent of the Claude desktop application (agent type `general-purpose`),
  started by the Director with the prompt that the launch records. Its identity is the one the
  application reports on return.
- **Role:** Reviewer, as ROLE.md defines it. The reviewer wrote no file of the candidate.
- **One bounded objective:** inspect the exact candidate against the requirements, exercise the
  adapter itself, view the contact sheets, and write one review record with a verdict per
  requirement and findings marked mandatory or optional.
- **Completion and stopping:** the review record `docs/engineering/authoring-loop-c276/evidence/review-1/REVIEW.md`
  is written and committed on the reviewer's branch; then stop. Do not edit any other file.
- **Context mode:** fresh. The subagent receives no conversation history of the Director. It does
  receive the project's instruction files (CLAUDE.md, AGENTS.md) and the owner's private memory
  index, which the application gives every subagent (record `memory-subagent-private-memory`).
  The review is therefore fresh in conversation history but not free of private memory, and it is
  not called a clean or repository-only test. The review record states what context it actually
  received.
- **Model and settings:** inherited from the Director's session, as the application provides;
  not otherwise verified.
- **The owner's instructions given explicitly:** execute PLAN-20261130-50B5C661. No model session,
  no call to the client `claude`, no API key, no paid execution, no download or installation.

## Inputs and ownership

- **Repository:** Omegapy/OntoKin, base main `7f8459ede6707f3cb44d1aab9eb47e6730988440`.
- **Candidate:** `398080a3371acb8893bef0f2e4f3bb3fee4d915e` on `work/c276-authoring-loop` (the
  code-final revision; later commits of the Director add check records only, and are named to the
  reviewer if they exist when it finishes).
- **Reviewer's checkout:** the worktree `../OntoKin-worktrees/c276-review` on the branch
  `work/c276-review`, made at the candidate, with its own `.venv` (doctor exit 0).
- **Requirements:** `TRDs/trd_authoring-loop-on-the-keyed-rack-and-direction-adoption_2026-11-30.md`
  in the candidate. Task record: `docs/workflow/tasks/C276/`. Report:
  `docs/engineering/authoring-loop-c276/REPORT.md`; self-audit: `REQUIREMENTS-AUDIT.md` beside it.
- **Outputs outside Git that it may read:** `../OntoKin-local/c276/` (measures, protocol cases,
  render checks with the contact sheets, sessions, regeneration reference, archive) and the
  pinned renderer `../OntoKin-local/tools/blender-5.2.5-macos-arm64/`.
- **Allowed reads:** everything above, the repository at any revision, and GitHub read-only.
- **Exclusive allowed writes:** the review record, on the reviewer's branch, and new directories
  under `../OntoKin-local/c276/review-1/` for its own runs.
- **Protected:** every other file of the candidate; the main checkout; the other worktrees;
  STATUS, CURRENT, the task record; C275's places; the lease. No push to main, no merge.
- **Tools:** the session's shell, file and search tools; no other worker may be started.

## Delivery and checks

- **Required:** a verdict (met, not met, or not verifiable with the reason) for each of REQ-001 to
  REQ-047, each finding marked **mandatory** or **optional**, the inspected commit, and what the
  reviewer could not check and why.
- **The reviewer exercises the adapter itself:** start `python -m ontokin.authoring serve` with
  the scripted client `ontokin.authoring.mcp_client.StdioClient` (or its own JSON-RPC lines) on a
  new store of the keyed rack: the steps of the loop (card, inspect, a valid edit, a preview with
  `--blender` set to the pinned executable, a second edit), the two refusals of REQ-014 (N1's
  `0.75[kg]` and an edit against a replaced revision), and one failed render (for example
  `--blender /usr/bin/true` or `--render-timeout 3`); and it views at least one contact sheet it
  rendered and one of the sessions' sheets.
- **A concrete way for the Director to inspect the result:** the review record, and the reviewer's
  run directories under `../OntoKin-local/c276/review-1/`.
- **Known limitations:** the routine driver's run at the candidate may still be in progress when
  the review starts; its record is `evidence/CHECKS.json` once written.

## Worker return

At most about 250 words: the record's path and commit, the verdicts not met, the mandatory
findings, and what could not be checked.
