# C276 independent review 1: the Director's response

Review: [REVIEW.md](REVIEW.md), of candidate `398080a3`, committed by the reviewer as `56f34df0`
on `work/c276-review` and copied here unchanged. Response by the C276 Director (owner token
`c276-05ef773d873b`). The changed candidate is `caf2b649`; the changed parts go back to the same
reviewer for re-review.

## Mandatory

| Finding | Disposition | Where |
| --- | --- | --- |
| **M1** A reconciled edit does not name its own resulting revision (REQ-015 line 2, REQ-011) | **Fixed.** Accepted edit results, their reconciliation and a cancel's target carry `edit_revision`, the revision the edit produced, beside `accepted_revision`, the project's revision when the result is made. A late reconciliation after another accepted edit says so in `next`. The specification's result table names both. New test `test_a_reconcile_after_a_later_edit_names_the_edits_own_revision` reconciles after a later accepted edit. The V1 result grows to 1,493 to 1,495 bytes, still under 2,048. | `caf2b649`: `ontokin/authoring/interface.py`, `SPECIFICATION.md`, `tests/test_authoring_refusals.py`, `tests/test_authoring_interface.py` |

## Optional

| Finding | Disposition |
| --- | --- |
| O1 STATUS and CURRENT stale | Updated on the branch with the candidate's state; the closing update follows integration. |
| O2 sessions' interface code | Recorded in ACCOUNT.md and REPORT.md (`sha256:21f82e34…`, commits `cdb1436f` and `b949b629`) with what changed since. The launcher now records the repository revision and the interface code of later sessions. |
| O3 stray cancel refuses the next preview | **Fixed** in `caf2b649`: each preview clears the flag at its start; render check `test_a_cancel_with_nothing_running_does_not_refuse_the_next_preview`. |
| O4 diagnostics handle tested only with an injected response | Said plainly in REPORT.md's limits and in the audit. |
| O5 JSON-RPC errors without a next action | **Fixed** in `caf2b649`: every JSON-RPC error carries `data.next`; the protocol cases assert it. |
| O6 recorded sizes predate `7b7a14be` | Updated: card 2,236 bytes, `ontokin/authoring/` 2,042 lines (adapter 247), measures rerun at `caf2b649` beside the earlier runs. |
| O7 interrupted and failed driver runs | Listed in REPORT.md's failure table and in CHECKS.json with their causes and the baseline classification. |
| O8 three-quarter framing clips compact objects | **Recorded as a known limit** in the registry (card and `discover`), the specification and the report. A fix changes every image and its binding and would invalidate the sessions' and the controls' recorded sheets; it is left to the next stage that touches the preview. |
| O9 limits of the import and normal checks and of the executable pin | Named in REPORT.md's limits. |
| O10 render limit override and adapter wait | **Fixed** in `caf2b649`: the adapter waits for the GLB wait, the render limit and a margin; the render limit used is recorded in each preview's binding record; the specification says so. |
| O11 the reason came after the second edit | Already stated in ACCOUNT.md; README's wording stays within it. |
| O12 weak sidecar assertion; fault flags on the production entry | **Fixed** in `caf2b649`: the test requires the accepted revision in the sidecar; `--fault-plan` and `--render-fault` need `ONTOKIN_AUTHOR_EXECUTED_CASES=1`, with a test. |

## Checks after the changes

The routine driver runs again at `caf2b649` in the clean worktree; the protocol cases (13 passed)
and the measures were rerun at `caf2b649`; the render checks, the focused subset and the
regeneration comparison run at `caf2b649` as recorded in [CHECKS.json](../CHECKS.json).

## Re-review

[REVIEW-2.md](REVIEW-2.md), of `caf2b649` with the records at `5445ef3a`, committed by the reviewer
as `05df54bd` and copied here unchanged: **the candidate is accepted**; M1 is closed (the reviewer
ran a late reconciliation through the adapter itself), the code fixes are verified, O8 is accepted
as a known limit, and REQ-015, REQ-041, REQ-042 and REQ-047 are met. Two new optional findings:

| Finding | Disposition |
| --- | --- |
| N1 CHECKS.json named main's run as 5,042 tests | **Corrected**: the run at `3b723bd4` is the file's `candidate` entry (5,077 tests, log `b00d5ede…`); CHECKS.json now cites it. Its failure and skips are the same as the earlier entry's, so the classification is unchanged. |
| N2 a cancel in the milliseconds before a render starts is dropped | Recorded as a known limit in REPORT.md: that preview renders and is correctly bound; nothing false is shown. |
