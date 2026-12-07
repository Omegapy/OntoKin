# C286 response to the separate review

This answers the separate review at `74476fb6` ([REVIEW.md](REVIEW.md), [REVIEW-RESULTS.json](REVIEW-RESULTS.json)),
which inspected `1e2e711e`. It answers under REQ-015 and the plan's DEC-013 and DEC-015. The review accepted on
condition that F1 and F2 are corrected; F3 to F7 are advisory. The corrections are in `d93b9638`, which is the
final candidate.

## What the corrections change, and what they do not

`d93b9638` adds two test files under `tests/` and corrects records under `docs/`. Nothing under `ontokin/`,
`tools/`, `examples/` or `pyproject.toml` changes against the measured candidate `39f57ea6`. The `ontokin/authoring`
tree stays `8063d6fc`, so the interface's code identity stays `sha256:310720c0…3da7`.

Under DEC-013, only a change of `ontokin/authoring/` would make the second after-measurement a development
measurement. None was made, so that measurement stays the measurement of the exit measure. Under DEC-015, a file
under `tests/` did change after TASK-019, so the routine driver and the other required checks ran again on
`d93b9638`, after a notice to the owner: [../CHECKS.json](../CHECKS.json). The checks of the measured candidate
`39f57ea6` are kept as [../CHECKS-MEASURED.json](../CHECKS-MEASURED.json).

## The findings

| Finding | Severity | Answer | Where |
| --- | --- | --- | --- |
| F1 | mandatory | **Corrected** (see below). | `tests/test_authoring_mcp_cases_components.py` (`d93b9638`); the protocol-case record at the final candidate, in [../CHECKS.json](../CHECKS.json) |
| F2 | mandatory | **Corrected.** The statement now stands beside the figures in each passage the review named: SESSION.md (one statement that covers its figures), the three evidence entries of task.json, and the preamble of the specification's section D12. No figure changed. | `d93b9638` |
| F3 | advisory | **Corrected.** Three tests check the bounds of D10. An offset of 160 characters is accepted and one of 161 is refused as `invalid_arguments`, with the accepted revision unchanged. The source shown for one value is cut at 160 characters with `…`. The default listing offers nine operations. | `tests/test_authoring_declared_bounds.py` (`d93b9638`) |
| F4 | advisory | **Noted.** SESSION.md now names the one exception: D1's rule that a next step names only listed operations (`1341aed3`) followed the code that already applied it (`081e4b07`) by about 36 minutes. The specification states it, and so do the decision record and the requirements audit. | `d93b9638`; [../../DECISION.md](../../DECISION.md); [../../REQUIREMENTS-AUDIT.md](../../REQUIREMENTS-AUDIT.md) |
| F5 | advisory | **Not changed in this scope; carried as a follow-up.** Both passages are in `ontokin/authoring/registry.py`: the help topic `design` does not name the `path` of a derived value, and the topic `construction` writes the form in ASCII angle brackets. A change there would make the second after-measurement a development measurement (DEC-013). | [../../DECISION.md](../../DECISION.md), "What stays open" |
| F6 | advisory | **Corrected.** The section "How to recompute" says that the paths hold from the main clone and how to write them from a worktree. It also names the two fields that differ unless given: `measurement` (from `--measurement`) and the first round's `ledger_counts` (written at 44 attempts; `LEDGER-FIRST.json` is the byte copy). | [../../BEFORE-AND-AFTER.md](../../BEFORE-AND-AFTER.md) (`d93b9638`) |
| F7 | advisory | **Recorded, not repaired.** `test_authoring_refusals.RefusalTests.test_a_timeout_is_unknown_until_reconciled` sometimes errs in the cleanup of its temporary directory (`OSError: [Errno 66] Directory not empty`). The review counted 4 errors in 92 runs at the inspected revision and 1 in 81 at main (Fisher's exact test, one-sided p = 0.23). The test, `tests/authoring_support.py` and the service are main's. This is recorded as main's intermittent known failure. The checks record lists it, with these counts, under `intermittent_failures_of_main`. A fix, the test waiting for the service's threads before the cleanup, is separate work. | [../CHECKS.json](../CHECKS.json); [../../DECISION.md](../../DECISION.md) |

**How F1 was corrected.** `tests/test_authoring_mcp_cases_components.py` starts the adapter with its default
listing as a child process and talks to it with a scripted client, without a model. It has two cases:

- **The workbench with no parts.** `tools/list` offers nine operations, `components` among them. `components`
  answers in one page within the result bound. The page lists every placeable component with its parameters and
  its placement, and the request form of `instantiate` with the open project's examples.
- **The static assembly.** Three requests are each refused with their own code:
  - a cursor issued to `design`, sent to `components`: `invalid_cursor`, "another request";
  - an unknown cursor: `invalid_cursor`;
  - an argument that the schema does not have: `invalid_arguments`.

  The same call without them then gives the same answer as before.

`components` changes no design, so the failures that REQ-014's second line lists for changes do not apply to it:
a stale revision, an invalid candidate, an outcome that is not known, a repeated request identity and a
cancellation. The protocol-case record ran again at the final candidate and now counts `components`.

## The further reading

Under REQ-015, the reviewer is asked to read again only what the two mandatory findings changed: the diff of
`d93b9638` against `74476fb6` for F1 and F2, and this response. Its record will be
[REREAD.md](REREAD.md).
