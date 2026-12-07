# C286 review: the further reading of F1 and F2

This is the further reading under REQ-015, line 2. It reads again only what the two mandatory findings of
[REVIEW.md](REVIEW.md) changed: F1, the protocol case of `components`, and F2, the statement beside the figures.
It also reads the response, [RESPONSE.md](RESPONSE.md), for what it says about F1, F2 and the final candidate. The
reviewer is the same separate Claude Code session (`claude-opus-5-5`) that wrote REVIEW.md.

**Acceptance: accepted. F1 and F2 are closed.** Two new findings, F8 and F9, are advisory. F8 must hold before the
integration: the workflow check and the documentation verifier must pass again once the records that are still to
come are committed. Those records are CHECKS.json, DECISION.md and REQUIREMENTS-AUDIT.md. The integration's checks
of the resulting main show whether F8 holds.

## What was read

- **Revisions.**
  - The corrections: `74476fb6` to `d93b9638cbafe18f15215032c884a9df1b2d0a0a`, the final candidate.
  - The response and the record moves: `d93b9638` to `45ee85aa942eeafca1a96688603f6b545c281086`.
  - The review branch `work/c286-review` was moved to `45ee85aa` by a fast-forward. `74476fb6` is an ancestor of
    both revisions.
- **Environment.** The same review worktree under `OntoKin-worktrees` (`c286-review`) and its `.venv`, unchanged
  (CPython 3.12.13, `python-verification`, `pip freeze` SHA-256 `fd77f35d…34d5`). `TMPDIR` was resolved before
  every command. Run outputs went to `OntoKin-local/c286/review/reread`.
- **Not read, by the brief.** `evidence/CHECKS.json`, `DECISION.md` and `REQUIREMENTS-AUDIT.md` are not yet written.
  The routine driver on `d93b9638` was still running at this reading.

## What was run

Times are from the clock (`date -u`) on 2026-12-07.

| UTC | Command | Exit |
| --- | --- | --- |
| 17:42:50 to 17:42:51 | `git fetch origin work/c286-authoring-repair`, then `git merge --ff-only 45ee85aa942eeafca1a96688603f6b545c281086` in the review worktree. The fetch updates only the shared Git directory's remote-tracking reference | 0, 0 |
| 17:43:02 to 17:43:07 | `PYTHONPATH=tests .venv/bin/python -B -m unittest -v test_authoring_mcp_cases_components` | 0: 2 tests, no skip |
| 17:43:48 | `git diff --name-only 39f57ea6 d93b9638` and `39f57ea6 45ee85aa` for `ontokin`, `tools`, `examples` and `pyproject.toml`; `git rev-parse` of the trees of `ontokin/authoring`, `ontokin` and the C284 and C285 record directories at the three revisions | 0 |
| 17:43:58 to 17:44:01 | At `45ee85aa`: `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py`; `tools/chat_workflow.py check` | 1 and 1 (F8) |
| 17:44:24 | `PYTHONPATH=tests .venv/bin/python -B -m unittest -v test_authoring_declared_bounds` (F3, optional) | 0: 4 tests, no skip |
| 17:45:42 to 17:45:45 | The same two checks with this record present | 1 and 1 (F8). This record adds no failure: it resolves RESPONSE.md's link to `REREAD.md` |

The reviewer also read the following, without timing each read:

- the new test file;
- the protocol-case record and its log;
- the diffs of the three files of F2, between `74476fb6` and `d93b9638` and between `d93b9638` and `45ee85aa`;
- RESPONSE.md;
- for the optional part, the diffs of `BEFORE-AND-AFTER.md`, `AFTER-ATTEMPTS.md` and `checks/checks_record.py`.

## F1: closed

**The new protocol case.** `tests/test_authoring_mcp_cases_components.py` starts `python -B -m ontokin.authoring
serve` as a child process through `StdioClient.start(..., tools=None)`. With no `--tools` argument the adapter uses
its default listing. A scripted client talks to it, and no model is involved. The file has two cases:

- **The workbench.** `tools/list` offers nine operations, `components` among them. `components` answers in one page
  within `MAX_RESULT_BYTES`, with no `next_cursor`. Its `total` equals the components listed. Each component
  has an `offset` parameter and a placement. The request form of `instantiate` is given with the open project's
  example (`"assembly": "workbench"`), and no placeholder is left in it.
- **The static assembly.** Three requests are each refused with their own code:
  - a cursor issued to `design`, sent to `components`: `invalid_cursor`, "another request";
  - an unknown cursor `cffffffff`: `invalid_cursor`, "not issued";
  - an argument that the schema does not have: `invalid_arguments`.

  The same call without them then gives the same components at the same revision. That is the retry after each
  failure.

Both cases passed here.

**The record at the final candidate.** The record is `OntoKin-local/c286/checks/protocol-cases-d93b9638.json`
(SHA-256 `25d50e45…29db`), with its log `protocol-cases-d93b9638.log` (`89ca8974…6202`). It reports:

- `code_revision` `d93b9638`, with nothing uncommitted;
- code identity `sha256:310720c0…3da7`;
- started 17:36:51 UTC, 300.7 s, exit 0;
- 56 methods, beside the 39 of the capture, all 56 passed and none skipped;
- `cases_by_operation` gives `components: 2`, and every one of the 15 operations has at least one case;
- the log shows both new cases passing.

**Judgement.** REQ-014's second line now holds for `components`. The operation is covered through the running
adapter of 0.3 with a scripted client and no model, together with its own failures and the retry after each.
RESPONSE.md says that the listed failures of that line are failures of a change, which `components` does not make:
a stale revision, an invalid candidate, an unknown outcome, a repeated identity and a cancellation. The reviewer
agrees.

The committed `evidence/PROTOCOL-CASES.json` still gives the run at `add88b89`, with 54 methods and `components: 0`.
The record at `d93b9638` is outside the checkout (F9).

## F2: closed

Each passage that F2 named now carries the statement:

- **`docs/workflow/tasks/C286/SESSION.md`.** A new item comes before the figures: "Every figure of a measurement
  below is an engineering measurement on development cases that the interface was tuned on". It adds that the
  figures state no advantage of either route and no outcome of C284's frozen rule. It covers the items that give
  46,402 against 40,659, the five ratios, 30 of 30 and 1,840,974.
- **`docs/workflow/tasks/C286/task.json`.** Each of the three evidence entries now ends with the statement: the
  first round's entry (747,076 tokens), the entry with 46,402 against 40,659 and ratio 2.2825, and the second
  round's entry (649,218 tokens).
- **`docs/engineering/authoring-interface/SPECIFICATION.md`.** D12's preamble now says, beside the 46,402 counted
  tokens, that its figures are an engineering measurement on development cases that the interface was tuned on, with
  no advantage and no outcome of the frozen rule.

No figure changed in these passages. The later change of `task.json` (`d93b9638` to `45ee85aa`) renames record
references only: `CANDIDATE-FIRST.json`, `CHECKS-FIRST.json` and `CHECKS-MEASURED.json`. It keeps the statements,
and the statement occurs in three entries of `task.json` at `45ee85aa`. The scan of every line added from
`74476fb6` to `45ee85aa` finds "advantage" only in these denials. It also finds no credential, account name, email
address, home-directory path or figure in money.

## What RESPONSE.md says about the final candidate

- **Guarded paths.** Nothing under `ontokin/`, `tools/`, `examples/` or `pyproject.toml` changed from `39f57ea6` to
  `d93b9638`, nor to `45ee85aa`. **Confirmed.**
- **Trees.** The tree of `ontokin/authoring` is `8063d6fc` at all three revisions, and `ontokin` is `12c5d449`, so
  the code identity stays `310720c0…`. **Confirmed.** The C284 and C285 record directories keep their trees
  (`221ce353`, `67d92a32`), and with them `FREEZE-CHANGES.json`.
- **Other changes.** The only files added under `tests/` are the two new test files. The other changes are records
  under `docs/` and the scope's own `checks/checks_record.py`. The rename of `CHECKS.json` to `CHECKS-MEASURED.json`
  keeps its bytes (R100).
- **Not verified here.** The response also says that the routine driver and the other required checks ran again on
  `d93b9638`. It says that F7's counts are listed under `intermittent_failures_of_main`, and that DECISION.md and
  REQUIREMENTS-AUDIT.md state F4's exception. These rest on records not yet written. The brief puts them outside this
  reading, so they are not verified here.

## Optional: F3's test and F6's edit

- **F3.** `tests/test_authoring_declared_bounds.py` checks three bounds, and all four of its tests passed here:
  - an offset of 160 characters is accepted, and one of 161 is refused as `invalid_arguments` with the accepted
    revision unchanged;
  - the cut at 160 characters with `…`;
  - nine operations in the default listing.

  The cut is checked on the helpers `_shown` and `_binding_text`, not on a `design` or `components` answer. The
  views use those helpers, as read in REVIEW.md, so this is enough. Nothing wrong was seen.
- **F6.** "How to recompute" now says from which checkout the paths hold, and that a worktree under
  `OntoKin-worktrees` needs `../../OntoKin-local`. It also names the two fields that differ unless given:
  `measurement`, and the first round's `ledger_counts` at 44 attempts with `LEDGER-FIRST.json`. This agrees with what
  the review found. Nothing wrong was seen.

## New findings

### F8 (advisory, to hold before integration): two required checks fail at `45ee85aa`

- **Files.** `docs/engineering/authoring-repair-c286/evidence/review/RESPONSE.md`, lines 17, 24, 27, 28 and 30;
  `docs/workflow/tasks/C286/task.json`, the artifacts of TASK-019.
- **The workflow check.** `tools/chat_workflow.py check` exits 1. It reports "C286/TASK-019.artifacts: missing
  file docs/engineering/authoring-repair-c286/evidence/CHECKS.json", because the rename to CHECKS-MEASURED.json left
  the name empty until the new record is written.
- **The documentation verifier.** Besides main's known TRD link, it names eight local links of RESPONSE.md whose
  targets do not exist:
  - `../CHECKS.json`, three times;
  - `../../DECISION.md`, three times;
  - `../../REQUIREMENTS-AUDIT.md`, once;
  - `REREAD.md`, once, which this record resolves.
- **Why advisory.** The brief says that these files are still to be written.
- **Correction asked for.** Commit CHECKS.json, DECISION.md and REQUIREMENTS-AUDIT.md before the integration. Then
  run both checks again at the head that is integrated. They should show only main's known failure. Until then,
  RESPONSE.md's statements about the checks of `d93b9638` are claims ahead of their record.

### F9 (advisory): the committed protocol-case record still gives `components: 0`

- **Files.** `docs/engineering/authoring-repair-c286/evidence/PROTOCOL-CASES.json`, which still records the run at
  `add88b89` (54 methods, `components: 0`); `docs/engineering/authoring-repair-c286/REQUIREMENTS-MAP.json`, lines
  165 and 769, which name that file as a record of REQ-014.
- **What is there.** The run at the final candidate (56 methods, `components: 2`) is only in
  `OntoKin-local/c286/checks/protocol-cases-d93b9638.json`, outside the checkout. RESPONSE.md says that CHECKS.json
  will cite it.
- **Correction asked for.** Have the requirements audit for REQ-014 cite the record at `d93b9638`, with its
  SHA-256, through CHECKS.json. Otherwise, refresh the committed `PROTOCOL-CASES.json` from that run. Either way, the
  committed records should not leave `components: 0` as the last count.

## Acceptance

**Accepted.** F1 and F2 are closed by `d93b9638`, and the final candidate keeps the measured code: `ontokin/authoring`
tree `8063d6fc`. F8 and F9 are advisory. F8 must be confirmed when the pending records land and the integration's
checks run.
