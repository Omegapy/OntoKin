# C276 independent review 1, re-review of the changed parts

The same reviewer as [REVIEW.md](REVIEW.md) (one `general-purpose` subagent of the Claude desktop
application, model `claude-opus-5-5` as the environment names it, no agent identifier shown),
continuing the same session; the coordinator's re-review request was its only new input. The
context is otherwise as REVIEW.md states, the owner's private memory index included. This record
does not merge.

- **Inspected:** candidate code `caf2b64975aa9f0e360bc78ba80fb51895f3bfa9`, records head
  `5445ef3ae2148154724c52cd87c50126b7b291da` (merged into `work/c276-review` as `2841cb5d`; my
  REVIEW.md is identical on both sides). Interface code identity at `caf2b649`:
  `sha256:5211c4c3…ffe4`.
- **Read:** [RESPONSE.md](RESPONSE.md); `git diff 398080a3 caf2b649 -- ontokin/authoring tests
  docs/engineering/authoring-interface docs/engineering/authoring-loop-c276/checks
  docs/engineering/authoring-loop-c276/sessions`; `git diff caf2b649 5445ef3a` of REPORT.md,
  ACCOUNT.md, MEASURES.md, STATUS.md, CURRENT.json, README.md and REQUIREMENTS-AUDIT.md; CHECKS.json
  in full; PROTOCOL-CASES.json; the driver logs at `caf2b649` and main's recorded run at `3b723bd4`.
- **Runs:** `../OntoKin-local/c276/review-2/` (`review2_run.py`, `run/calls.jsonl`,
  `focused/output.txt`). No model call, download, push or merge; no write in the repository except
  this file.

## M1: closed

`_edit_result` now sets `edit_revision` (the revision the edit produced) for every accepted
outcome, beside `accepted_revision` (the project's revision when the result is made), and its
`next` says so when they differ. The specification's result table names both. I exercised it
myself through the adapter with a scripted client on a new store of the keyed rack:

| Step | Observed |
| --- | --- |
| edit `r2-a` (0.75 m) against r0 | accepted; `edit_revision` = `accepted_revision` = `c77d102a…`; result 1,466 bytes, envelope 3,199 |
| edit `r2-b` (0.70 m) against `c77d102a…` | accepted; `edit_revision` `56033f4d…` |
| reconcile `r2-a` | `outcome: accepted`, **`edit_revision: c77d102a…`**, **`accepted_revision: 56033f4d…`**, `next: "This edit was accepted as edit_revision; a later edit is now accepted_revision."`, GLB handle of `c77d102a…` marked `stale` |
| cancel `r2-a` (already completed) | target carries `edit_revision: c77d102a…` |
| reconcile `r2-b` | `edit_revision` = `accepted_revision` = `56033f4d…` |
| N1 and a stale edit afterwards | both refused, naming `56033f4d…`, with no `edit_revision` |

The new test `test_a_reconcile_after_a_later_edit_names_the_edits_own_revision` asserts the same.
**M1 is closed; REQ-015 is met.** REQ-011 and REQ-012 stay met: the V1 result grows to about 1.5 KB
(1,466 in my run, 1,480 to 1,495 in the scope's runs), under the 2,048-byte target.

## The code fixes

| Finding | Verdict | Evidence |
| --- | --- | --- |
| O3 stray cancel | **closed** | each preview clears the flag at its start. Through the adapter: a cancelled cached preview (no response sent for it), then `preview {fresh_framing: true}` rendered normally (`current`, framing `fresh`, about 20 s); render check `test_a_cancel_with_nothing_running_does_not_refuse_the_next_preview` passes |
| O5 JSON-RPC errors | **closed** | parse error, unknown method, unknown tool, arguments not an object, unsupported per-request version and a message over the bound each carried `data.next` in my run; the protocol cases assert it |
| O10 render limit and adapter wait | **closed** | the adapter now waits for the GLB wait plus the render limit plus 15 s (`preview_wait`); each preview's index and binding record carry `render_timeout_s` (180.0 in my two previews); the specification says so |
| O12 weak test; fault flags | **closed** | the sidecar test now requires the accepted revision; `serve --fault-plan …` and `serve --render-fault abort` without `ONTOKIN_AUTHOR_EXECUTED_CASES=1` exit 2 with the message naming the switch (run by me); the test harnesses set the switch |

## The records

| Finding | Verdict | Evidence |
| --- | --- | --- |
| O1 | closed | STATUS records the approved GOAL wording, what is delivered on the branch and the next step (this re-review, then integration); CURRENT's summary and `suggested_task` agree |
| O2 | closed | ACCOUNT.md and REPORT.md name interface code `21f82e34…` (commits `cdb1436f`, `b949b629`) and what changed since; the launcher records the repository revision and interface code of later sessions |
| O4 | closed | REPORT.md's limits say the diagnostics handle is tested only with an injected response, and why |
| O6 | closed | card 2,236 bytes, `ontokin/authoring/` 2,042 lines, adapter 247 lines: I measured the same at the candidate; MEASURES.md adds runs at `caf2b649` beside the earlier ones |
| O7 | closed | the interrupted driver run at `b4c93eb3` and the failing unit steps at `398080a3` and `caf2b649` are in REPORT.md's failure table and in CHECKS.json with causes and classification |
| O8 | accepted as a known limit | recorded in the registry (card and `discover`), the specification and the report, with `fresh_framing` as the remedy; a fix would change every image's binding, so leaving it to a later scope is proportionate |
| O9 | closed | the limits of the import check, the normal comparison and the executable pin are in REPORT.md's limits |
| O11 | unchanged, acceptable | already stated in ACCOUNT.md |

## REQ-041 and REQ-047, now that CHECKS.json exists

- **REQ-041: met.** CHECKS.json records each check with its revision, executor, command, result and
  what was not run, and decides with reasons that the Agent/0.5 cohort and the exporter and viewer
  checks do not apply. I checked the driver logs. At `caf2b649` the driver ran 5,159 unit tests
  without a `TMPDIR` override (`TMPDIR: resolved`). They gave one failure,
  `test_force_contract…test_original_corpus_and_author_remain_byte_identical`, and three skips
  ("Retained exact Node/readback dependencies are unavailable"). Every other step passed. Main's
  recorded run at `3b723bd4`, an ancestor of the base with no change to `ontokin/`, `tests/`,
  `tools/check_local.py` or `pyproject.toml` before `7f8459ed`, shows the same failure with the same
  reason and the same three skips. C272's qualification passed at `caf2b649` (V1, V2, N1; 24 of 24
  controls). The regeneration in a clean tree was byte-identical. The documentation verifier and the
  workflow check pass at `5445ef3a` (rerun by me).
- **REQ-047: met.** The report lists the interrupted driver run with its cause, the failing unit
  steps as main's baseline and review 1's findings. No expectation or historical record changed.
- **REQ-033, REQ-034, REQ-036:** their pending record lines now exist in CHECKS.json (regeneration
  identical at `398080a3` and `caf2b649`; driver steps `TMPDIR: resolved`; focused subset 562 s
  beside the driver's 1,670 s). The verdicts stay met.

## Requirement verdicts that change

| Req. | Review 1 | Now | Reason |
| --- | --- | --- | --- |
| REQ-015 | not met | **met** | M1 closed, executed by me |
| REQ-041 | not verifiable | **met** | CHECKS.json and the logs, above |
| REQ-047 | not verifiable | **met** | REPORT failure table and CHECKS.json |
| REQ-042 | not met | **met** | my one mandatory finding is closed by a change, the changed parts are reviewed again here, and the review is not a self-review |

REQ-043 stays **not met**: integration, the resulting-main checks and closing are still to come.
Every other verdict of REVIEW.md stands.

## New findings (both OPTIONAL)

- **N1 (CHECKS.json).** `classification.main_run` names revision `3b723bd4` with `ran: 5042`.
  The driver log of `3b723bd4` shows 5,077 tests. The 5,042 is the main side of the classification
  file that the earlier scope made against `3b723bd4`. The classification itself holds: the same
  failing test and reason, and the same skips. Correct the count, or name the revision that the
  5,042 belongs to.
- **N2 (`preview.py`).** Clearing the cancel flag when `preview()` begins drops a cancel that
  arrives before that point, after the tool call started (a window of milliseconds). That render
  then completes and registers a correctly bound image, and no response is sent. Nothing false is
  presented. Binding a cancel to its request would remove the window; this is not needed for this
  scope.

## What I ran

| What | Result |
| --- | --- |
| `review-2/review2_run.py` through the adapter (M1, refusals, O3, O5, O10, O12) | all as described above; `run/calls.jsonl` |
| `tools/check_authoring.py` at the merged head | **passed**: 72 interface/adapter tests (306.4 s) and 13 render checks (271.7 s), 578.1 s in all, run while my adapter run shared the CPU |
| `python -m ontokin.authoring docs docs/engineering/authoring-interface --check`; card size; line counts | exit 0; 2,236 bytes; 2,042 and 247 lines |
| `verify_reorganization.py`; `tools/chat_workflow.py check` | passed; passed (20 tasks) |

## What I could not check

As in REVIEW.md: the Director's conversation and the owner's answers; the second copy of the raw
records on the internal disk. I did not rerun the routine driver, C272's qualification or the
regeneration; I read their logs and records. I did not repeat the timeout, lost-response and
cancellation protocol cases by hand; they pass inside the focused subset.

## Decision

**I accept the candidate `caf2b649`, with records at `5445ef3a`, for integration.** No mandatory
finding remains open. REQ-043 is the remaining gate, and it belongs to integration and closing.
