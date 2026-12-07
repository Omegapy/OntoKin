# C286 review: the authoring-interface repair, `ontokin.author/0.3`

The separate review of C286 under REQ-015 of TRD-20261206-1B10A61C (DEC-014 of PLAN-20261207-F8DC3C7B), in one
reading. The reviewer is a separate Claude Code session (`claude-opus-5-5`). It took no part in the implementation,
the development round or the after-measurements. The machine-readable form is
[REVIEW-RESULTS.json](REVIEW-RESULTS.json).

**Acceptance: accepted on condition that F1 and F2 are corrected, or closed by the owner's recorded decision.**
F1 is a gap in the executed protocol cases: no case calls `components` through the running adapter. F2 is a
correction of records: a few sentences give figures of the measurement without calling them an engineering
measurement. Neither changes a figure, a verdict or the exit measure. Every figure of the before-and-after table and
of the exit measure was computed again, by the scope's scripts and by the reviewer's own code, and agrees with the
committed records. Every attempt was rescored by C284's frozen scorer with the same result. F3 to F7 are advisory.

## What was inspected and where

- **Inspected revision**: `1e2e711e9f13371f24258415d529f7e6ff5750fb`, the head of `work/c286-authoring-repair`. The
  measured candidate is `39f57ea66137b7466dd151e97e56796bb5938266`. The base is main at
  `d7f6810470370af5f8af9af238cc251eea85b999`.
- **Checkout**: a worktree of the reviewer's own under `OntoKin-worktrees` (`c286-review`), on the branch
  `work/c286-review` created at the inspected revision. Git added the worktree and its branch through the clone's
  Git directory. No file was written in the candidate's worktrees or in the main clone's working tree. No model
  attempt was started, the scope's runner and sequence script were not run to launch an attempt, and no client or
  model was started.
- **Environment**: the default profile (`python-verification`), built in that worktree with the setup guide's
  commands: `tools/bootstrap_local.py --preview`, `tools/bootstrap_local.py` and `tools/doctor_local.py`, each with
  exit 0. The doctor reports `core` and `python-verification` ready. `visual-verification` is not prepared (its npm
  packages are absent), and this review needs no visual check. CPython 3.12.13 on Darwin 27.2.0 arm64. The SHA-256
  of `pip freeze`'s output is `fd77f35db5af90248adc94e8fcf85eda91fa65cb230f8fc2a705befe22c334d5` (attrs 26.1.0,
  jsonschema 4.26.0, jsonschema-specifications 2025.9.1, pillow 13.0.0, referencing 0.37.0, rpds-py 2026.5.1,
  typing_extensions 4.16.0). `TMPDIR` was resolved before every command. Run outputs went to
  `OntoKin-local/c286/review`, outside every checkout.
- **Raw records**, read only:
  - `OntoKin-local/c286/attempts`: 76 attempt directories and 152 sequence logs;
  - `OntoKin-local/c286/run/LEDGER.json`, the live ledger;
  - `OntoKin-local/c286/archive` and the internal disk's `OntoKin-c286-attempt-archive`;
  - the internal disk's `OntoKin-c286-attempt-records`, the second copies;
  - `OntoKin-local/c285/attempts` and `OntoKin-local/c285/run/LEDGER.json`, C285's raw records, for the before
    side and the Blender/Python medians.
- **Frozen scorer**: `docs/engineering/route-comparison-c284/scorer/scorer.py`, SHA-256 `bfd009b7…5f01`, the
  value C285's review gives.

## What was run

Times are from the clock (`date -u`) on 2026-12-07. Every command ran with `.venv/bin/python -B` of the review
worktree unless it says otherwise.

| UTC | Command | Exit |
| --- | --- | --- |
| 16:59:28 to 16:59:29 | `git worktree add -b work/c286-review <review worktree> 1e2e711e` | 0 |
| 16:59:40 to 16:59:53 | `python3.12 tools/bootstrap_local.py --preview`; `python3.12 tools/bootstrap_local.py`; `.venv/bin/python tools/doctor_local.py` | 0, 0, 0 |
| 17:00:15 to 17:11:44 | Each of the 30 modules `tests/test_authoring_*.py`: `PYTHONPATH=tests .venv/bin/python -B -m unittest -v <module>` | 29 modules exit 0. `test_authoring_refusals` exit 1: one error in a test's cleanup (F7). 217 tests, no skip, no failure, one error |
| 17:03:27 to 17:03:28 | Second round, as "How to recompute" says: `checks/breakdown.py --use second` and `records/before_after.py --use second --candidate evidence/CANDIDATE.json`, with absolute paths to the raw records | 0, 0. `problems: []` |
| 17:03:54 to 17:04:35 | First round, in a tree made by `git archive edc05a91 ontokin` with the inspected revision's scope directory: `breakdown.py --use after` and `before_after.py --use after --candidate evidence/CANDIDATE-FIRST.json` | 0, 0. `problems: []` |
| 17:04:35 to 17:05:33 | The reviewer's own recomputation (`independent.py`, below), `python -I -B` | 0 |
| 17:05:55 to 17:05:56 | The reviewer's integrity check of the second copies, the archives and ARCHIVE*.json (`integrity.py`), `python -I -B` | 0. `problems: []` |
| 17:06:29 to 17:06:31 | The reviewer's rescoring with C284's frozen scorer (`rescore.py`), `python -I -B` | 0. `problems: []` |
| 17:11:44 | `python -m ontokin.authoring docs --check` with no directory | 2: the command needs its directory. This is a usage error of the reviewer's script, not a finding |
| 17:11:45 to 17:11:47 | `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` | 1: one failure, the local link `PILOT-PLAN.json` at line 446 of `TRDs/trd_measured-pilot-of-the-frozen-comparison-with-direct-blender_2026-12-06.md`. CHECKS.json records the same failure at the candidate and on main. Known baseline |
| 17:11:47 | `tools/chat_workflow.py check` | 0 |
| 17:11:47 to 17:12:06 | `cd docs/engineering/authoring-repair-c286/runner && python -B -m unittest -v test_runner.py` | 0: 35 tests, no skip |
| 17:12:06 | `python -B -m unittest discover -s docs/engineering/authoring-repair-c286/records -p 'test_*.py' -v` | 0: 9 tests, no skip |
| 17:12:11 | `python -m ontokin.authoring docs docs/engineering/authoring-interface --check`, the form that FOCUSED-CANDIDATE.json records | 0, no output |
| 17:12:34 to 17:13:42 | `test_authoring_refusals` again at the inspected revision | 0: 10 tests |
| 17:13:42 to 17:14:15 | 10 single runs of `test_a_timeout_is_unknown_until_reconciled` at the inspected revision, alternating with runs at main | Inspected revision: 10 of 10 passed. Main's runs failed at once and are not counted: the extracted tree lacked a document that `tests/authoring_support.py` reads |
| 17:14:45 to 17:15:49 | `test_authoring_refusals` at main. The tree was made by `git archive d7f68104` of `ontokin`, `tests`, `examples` and the documents that `tests/authoring_support.py` reads, and run with the review's environment | 0: 10 tests |
| 17:15:49 to 17:17:58 | 20 single runs of the test at each revision, alternating | Inspected revision: 1 error, in run 18. Main: no error |
| 17:18:33 to 17:24:58 | 60 single runs of the test at each revision, alternating | Inspected revision: 2 errors, in runs 19 and 52. Main: 1 error, in run 17. Every error is the same `OSError` |
| 17:26:21 to 17:26:24 | With this record present: the documentation verifier, then `tools/chat_workflow.py check` | Verifier 1, with the same single failure, the TRD link. The record adds no failure. Workflow check 0 |

The reviewer also ran read-only Git commands and small scripts without timing each one. They all exited 0:

- 16:59 to 17:03: the diffs of `ontokin/authoring`, the specification and the tests between the base and the
  inspected revision, and the order of their commits;
- 17:05:05 to 17:05:25: the ledger's times, preflights, counts and order, and each attempt's identities;
- 17:05:33: the SHA-256 of both archives in both places;
- 17:06:02 to 17:06:09: C284's and C285's raw records, and the tool definitions at `d7f68104`, `edc05a91` and
  `39f57ea6`;
- 17:06:40 to 17:07:07: DEC-013 and the constraints on changed paths, `pyproject.toml`, binary files, and a scan of
  the added lines and commit messages for private details, money and claims.

## 1. The specification against the code and the tests

The specification's section "Version 0.3 (C286): the repair" (D1 to D12) was read against `ontokin/authoring/` and
the tests. What each entry says, the code does:

- **D1**: two listings. The default listing holds the nine operations that the registry marks. `serve --tools all`
  lists all fifteen. An unlisted call gets the error -32602. The model listing has lean schemas.
- **D2, D3**: the `design` and `components` views, with source text cut at 160 characters with `…`.
- **D4**: `instantiate` with `parts`, from 1 to 16 parts. An offset is a source expression of at most 160
  characters. One invalid part refuses the whole request.
- **D5**: fitted pages and cursors of `c` plus 8 hex digits, 256 held, and `invalid_cursor`.
- **D6**: short change results; `detail: true` gives the rest.
- **D7**: the literal form shown, and the `literal_form` diagnostic that names it.
- **D8**: bounds read from the GLB in mm, Y up, rounded to 0.1 mm.
- **D9**: placeholder examples replaced from the open project.
- **D10**: the added bounds.
- **D11, D12**: the repairs after the development round and after the missed exit measure, including each derived
  value's `path`, the bindings of added parts with `bindings: "left_out"` past a bound, and the next-step texts.

The bounds of 0.2 keep their values in the code at both revisions:

- `MAX_RESULT_BYTES` 16384;
- `CALL_TIMEOUT_S` 30.0;
- the adapter's `MAX_MESSAGE_BYTES` 262144;
- `TOOL_TIMEOUT_S` 30.0;
- `RENDER_TIMEOUT_S` 180.0.

Every bound that D10 adds is declared in the specification. Three of them have no test that checks them (F3).

**Order of commits.** The 0.3 entry (`c0899160`) precedes the first code (`d974cbd5`), and each later section
precedes its code:

- `bd0ed557` and `748b554f` before `d974cbd5`;
- `02ad9c60` before `faf0298e`;
- `9c635a0f` before `230fd6e2`;
- `05f87b80` before `5f1cc404`;
- `a115132e` before `7ecd03ab`;
- `e0a8da8d` before `de223570`.

There is one exception, which the specification's own Changes entry discloses. The interface's next steps were made
to follow the listing in `081e4b07` (TASK-009) before `1341aed3` stated the rule (F4).

**Changed expectations of existing tests.** Every changed expectation is named by an item of the entry: D5, D6, D9,
D11 item 5 or D12 item 4. This covers the changes in these test modules:

- `handles`, `interface`, `mcp_cases` and `large_assembly`;
- `parameters`, `registry` and `scoping`;
- `construction`, `round_repairs` and `refusals`;
- `parametric_budget` and `parametric_materials`.

The changes in `mcp_cases_parametric` and `parametric` change only the identifier.
`parametric_identity_comparison` changes only an internal call.

**Protocol cases.** The executed protocol cases number 54 methods, beside the 39 of the capture, and all passed
here. PROTOCOL-CASES.json counts them by operation, and `components` has 0 (F1).

## 2. The checks against BASELINE.json and CHECKS.json

The focused tests (30 modules, 217 tests) ran with no skip and no failure. There was one error:

- **The error.** `test_authoring_refusals.RefusalTests.test_a_timeout_is_unknown_until_reconciled` raised `OSError:
  [Errno 66] Directory not empty` for the project's `store`, while `tempfile` was cleaning up the test's temporary
  directory. All of the test's assertions had passed.
- **The reruns.** The module passed when it was run again. The test was then run alone 90 times at the inspected
  revision and failed 3 times. At main, the module passed once, and the test was run alone 80 times and failed once.
  Every error is the same `OSError` in the same cleanup. Counting every run of the test, the error appears in 4 of
  92 runs at the inspected revision and 1 of 81 runs at main. These counts do not separate the two revisions
  (Fisher's exact test, one-sided p = 0.23).
- **Baseline.** Main shows the same test ID with the same reason, so under the rule of AGENTS.md this is main's
  known failure. It is intermittent: neither the candidate's driver run nor main's recorded run in CHECKS.json
  happened to show it. It is recorded as F7.

Two of the scope's other checks passed: `docs --check`, with its directory, and `tools/chat_workflow.py check`.
The documentation verifier gave its one failure, the TRD link, which is main's known failure. With this record
present it gave the same single failure.

The scope's two test modules passed. The runner's tests ran 35 tests, and the requirements map's tests ran 9. The
driver run is not repeated here: DEC-015 asks for it again only if `ontokin/`, `tests/`, `tools/`, `examples/` or
`pyproject.toml` changed after the candidate, and nothing there changed (section 6).

## 3. The before-and-after table and the exit measure, computed again

**(a) With the scope's scripts.** For the second round, the recomputed `AFTER.json` and `EXIT-MEASURE.json` equal
the committed files except in one field, `measurement`. That field is a sentence that the committed files carry and
the recomputed files leave null, because "How to recompute" gives no `--measurement` (F6). The breakdowns' SHA-256
equal the `breakdown_sha256` that `AFTER.json` and `AFTER-FIRST.json` record.

For the first round, run on `edc05a91`'s `ontokin`, two things differ:

- `measurement`, for the same reason;
- `ledger_counts`, because the committed `AFTER-FIRST.json` was written when the ledger held 44 attempts. Those 44
  attempts counted 1,150,153 tokens, which is the count that `evidence/LEDGER-FIRST.json` gives. The live ledger
  now holds 76.

The tool definitions counted in the checkout match. Neither script reported a problem.

**(b) With the reviewer's own code.** `independent.py` was written without reuse of `breakdown.py` or
`before_after.py`. It reads each attempt's ledger entry, `ATTEMPT-RECORD.json`, `stream.jsonl`, `calls.json` and
`VERDICTS.json`, and C285's records for the before side. From these it computes, by kind of task:

- success;
- the median of requests (distinct message ids);
- the median context at the first and the last request;
- the calls that read and that change;
- refusals and errors by code;
- the median of counted tokens.

Every figure of the table in [BEFORE-AND-AFTER.md](../../BEFORE-AND-AFTER.md) agrees, for the five kinds and "all",
on the before side, the first after-measurement and the after-measurement. No difference was found. These are
engineering measurements on development cases that the interface was tuned on, and they are restated here only to
show the agreement:

| Measurement | Median counted tokens, construction / local edit / dependent change / replacement / recovery | Success |
| --- | --- | --- |
| Before (C285's OntoKin attempts, 0.2) | 896,548.5 / 83,807.5 / 99,525 / 145,689.5 / 117,674 | 29/30 |
| First after (A01 to A30, `edc05a91`) | 46,402 / 15,823.5 / 16,171 / 24,781.5 / 23,566.5 | 30/30 |
| After (B01 to B30, `39f57ea6`) | 25,822.5 / 15,999 / 16,317 / 25,187 / 23,766 | 30/30 |
| Blender/Python medians of C285 (reference, not run) | 20,329.5 / 10,263.5 / 13,061 / 19,003 / 14,825.5 | 6/6 in each kind |

The ratios of the exit measure are:

- after: 1.2702, 1.5588, 1.2493, 1.3254 and 1.6030, each at most 2;
- first after: construction 2.2825, above its limit of 40,659, then 1.5417, 1.2381, 1.3041 and 1.5896.

These agree with `EXIT-MEASURE.json` and `EXIT-MEASURE-FIRST.json`.

The other figures also agree:

- **Sums of counted tokens.** At least 9,059,018 before (M01 is a lower bound), 747,076 for the first after and
  649,218 after.
- **Literal spelling.** Refusals and errors that name `found 'mm'`: 8 in 8 attempts before (M04, M20, M23, M27,
  M34, M39, M56, M60), and 0 in each after-measurement.
- **Previews.** 15 preview calls in 9 attempts before, and 0 after.
- **Tool definitions.** 13 tools and 6,578 characters at `d7f68104`; 9 tools and 3,788 at `edc05a91`; 9 tools and
  3,860 at `39f57ea6`.
- **Development table.** It agrees with DEVELOPMENT-ROUND.md: D01 to D14 sum to 403,077, and D01 to D16 to 444,680.
- **Ledger total.** 1,840,974.
- **Claims about B attempts.** B19 counted 33,424 with one `invalid_arguments`, and the other replacement attempts
  21,342 to 26,307. The construction attempts made four requests and five calls each. The local-edit and
  dependent-change medians moved by 1.1% and 0.9%. The design view grew by 90 and 136 bytes.

For every attempt, the counted tokens are equal in the attempt record, in the ledger and in the sum of the record's
usage fields.

## 4. The attempts rescored by C284's frozen scorer

`rescore.py` calls `scorer.score_attempt` (`c284-scorer/1`) on every attempt directory as the scope's runner does.
An attempt is successful when every verdict passes and the attempt ended `model_ended`.

All 76 attempts are successful: development 16/16, first after 30/30, after 30/30. Every full result equals the
`result` of the kept `VERDICTS.json`, and every success equals the ledger's. The scorer wrote nothing in the attempt
directories, and the review worktree stayed clean.

## 5. The integrity of the measurement

- **Identities.** Each attempt record agrees with AUTHORIZATION.json and with the ledger. The records of the
  after-measurements also agree with the candidate record of their round:
  - A attempts: CANDIDATE-FIRST.json, code identity `bb285a6f…`. They ran from `dc866518`, whose `ontokin/authoring`
    tree (`1edf6dd1`) is `edc05a91`'s.
  - B attempts: CANDIDATE.json, code identity `310720c0…`. They ran from `de3a2c94`, whose tree (`8063d6fc`) is
    `39f57ea6`'s.
- **Route, model and limits.** Every attempt has route `ontokin`, model `claude-opus-5-5`, effort `medium` and
  client 2.1.332. Each has the limits of its kind as authorized and stayed within its ceilings. Development attempts
  used practice cases only, and the after-measurements used scored variants only.
- **Preflights.** The six preflights found the authorized client (`5b8214f8…700f`) and no tracked change.
- **Second copies.** All 76 attempt directories equal their copies in the internal disk's
  `OntoKin-c286-attempt-records`, and no copy lacks a ledger entry.
- **Archives.** The SHA-256 of each archive is the same in both places and equals ARCHIVE.json and
  ARCHIVE-FIRST.json: `c286-attempts-44.tar` `87b26fac…d1f8` and `c286-attempts-76.tar` `30b84d14…fdd6`. Every
  directory's digest equals ARCHIVE.json for all 76 and ARCHIVE-FIRST.json for the 44. Each archive's members equal
  the directories and sequence logs as they are now: 924 members with 88 logs, and 1,596 members with 152 logs.
- **Ledger.** `evidence/LEDGER.json` is byte for byte the live ledger (SHA-256 `e50bd647…de04`). The ledger holds
  76 launches and 76 attempts: development 16 of 20, first after 30 and after 30. It records no stop, no resume and
  no launch without an attempt. Six further launches remain.
- **Ceiling.** 1,840,974 counted tokens of the ceiling of 12,000,000.
- **No rerun, no other route.** No baseline attempt was run again: no C284 or C285 attempt directory or ledger
  changed, C285's ledger equals its committed copy, and C285's archive SHA-256 `ae6f1f85…` matches. No Blender/Python
  attempt was started: every C286 attempt is on the OntoKin route. The order of DEC-011 holds.

## 6. DEC-013 and DEC-015: what changed after the candidate

No file under `ontokin/`, `tests/`, `tools/`, `examples/` or `pyproject.toml` changed between `39f57ea6` and
`1e2e711e`. The tree of `ontokin/authoring` is `8063d6fc` at both, so the after-measurement stays the measurement of
the candidate under review, and the driver need not run again.

## 7. The claims against REQ-001 to REQ-015, as far as the work is done

- **Paths.** Nothing outside `ontokin/authoring/` changed under `ontokin/`, and nothing changed under `tools/`.
  `pyproject.toml` keeps its SHA-256 (`fc84233c…`), and no dependency was added.
- **Earlier scopes.** No file under the record directories of C283, C284 or C285 changed, and FREEZE-CHANGES.json
  is unchanged.
- **Binary output.** None is committed. The changed files are 62 `.py`, 28 `.json` and 23 `.md`.
- **Privacy.** The scan of the added lines and the commit messages found no credential, account name, email
  address, home-directory path or figure in money:
  - the macOS prefix of home directories occurs only as a pattern inside guard code that refuses such paths;
  - `$HOME` occurs in one docstring;
  - `secrets` is the Python module;
  - the commit messages hold only the project's attribution line.
- **Claims.** No record states an advantage of either route or an outcome of C284's frozen rule.
  BEFORE-AND-AFTER.md and AFTER-ATTEMPTS.md call every figure an engineering measurement on development cases that
  the interface was tuned on. DEVELOPMENT-ROUND.md calls its figures development figures on fixtures the interface
  was tuned on. Some sentences elsewhere give the figures without that statement (F2).
- **Breakdown kinds.** BREAKDOWN-KINDS.md declared the kinds of `design` and `components` in `a47b1a68` (06:13 UTC)
  before the first attempt (D01, 13:53 UTC). The breakdown script has no later change.
- **REQ-014.** Executed protocol cases must cover every operation, and `components` is not covered (F1). The plan's
  TASK-013 acceptance asks only for the operations that change a design, which is narrower than REQ-014's line.
- **Base revision.** CANDIDATE.json names `7bba2214`, the TRD's capture revision, as `base_revision`. The scope's
  base is `d7f68104`. Their `ontokin` trees are identical (`e8dee745`), so no figure or check depends on the
  difference.
- **The box (REQ-001).** The scope works on 2026-12-06 and 2026-12-07 in America/Denver. The requirements audit,
  the decision record and the integration remain. If they cannot end on the second working day, REQ-001 asks for a
  smaller result or the owner's decision. This is an observation, not a finding.
- **Later steps.** The decision record (REQ-013), the requirements audit and the integration (REQ-015) come later
  and are not judged here.

## Findings

### F1 (mandatory): no executed protocol case calls `components` through the running adapter

- **Files.**
  - `docs/engineering/authoring-repair-c286/evidence/PROTOCOL-CASES.json` (`cases_by_operation`: `"components": 0`);
  - `tests/test_authoring_mcp_cases*.py`;
  - `docs/engineering/authoring-repair-c286/REQUIREMENTS-MAP.json` (REQ-014.2);
  - the TRD's REQ-014, acceptance line 2.
- **The requirement.** REQ-014.2 says that the executed protocol cases "cover every operation of 0.3 and its
  failures and retries".
- **What is there.** No method of `tests/test_authoring_mcp_cases*.py` calls `components`. The operation is tested
  in process (`tests/test_authoring_components.py` and `tests/test_authoring_exit_repairs.py`), including its
  `invalid_cursor` failure. Through the adapter it is reached only by the scripted references and the car replay,
  which are not protocol cases and do not test its failure.
- **Correction asked for.** Add an executed protocol case that calls `components` through the adapter's default
  listing, including a wrong cursor answered by `invalid_cursor`. Then run the protocol-case record again so that
  `components` is counted. Otherwise the requirements audit records the gap, and the owner closes it by a recorded
  decision.

### F2 (mandatory): figures given without being called an engineering measurement

- **Files and passages.**
  - `docs/workflow/tasks/C286/SESSION.md` lines 25 to 30: the first after-measurement's 46,402 against 40,659, the
    ratios 1.27, 1.56, 1.25, 1.33 and 1.60, "30 of 30 attempts successful" and 1,840,974 counted tokens;
  - `docs/workflow/tasks/C286/task.json`, the evidence entries at lines 937, 988 and 989: the first round's
    success, the 46,402 against 40,659 with the ratio 2.2825, and the second round's 30 successes and 649,218
    tokens;
  - `docs/engineering/authoring-interface/SPECIFICATION.md` lines 870 to 873, D12's preamble: the median of 46,402
    counted tokens, called "a development measurement" only in the DEC-013 sense.
- **The requirement.** REQ-012.5: "Every table and sentence that gives one of its figures calls it an engineering
  measurement on development cases that the interface was tuned on." The brief's constraint says the same.
- **What is there.** The entry at line 990 of task.json does this, and so do the scope's measurement records. The
  passages above do not.
- **Correction asked for.** Add the statement to each passage, or one statement that covers each record's figures.
  No figure changes.

### F3 (advisory): three bounds of D10 have no test that checks them

- **Files.** `docs/engineering/authoring-interface/SPECIFICATION.md`, D10 (lines 808 to 822);
  `ontokin/authoring/registry.py` (`OFFSET`, `maxLength` 160); `ontokin/authoring/interface.py`
  (`SHOWN_SOURCE_CHARS`); `tests/test_authoring_registry.py` and `tests/test_authoring_mcp.py`.
- **What is there.** The code holds each bound, as read, but no test checks these three:
  - **an offset given as a source expression, at most 160 characters.** The schema enforces it, but no test sends
    161 characters;
  - **source text in `design` and `components`, cut at 160 characters with `…`.** The test of a cut
    (`test_authoring_parameters`) checks `inspect`'s `PARAMETER_SOURCE_CHARS` of 0.2, not `SHOWN_SOURCE_CHARS`;
  - **nine listed operations.** The tests compare the listing with the registry's marks, not with nine.
- **The requirement.** REQ-003.4 says that "A bound that 0.3 adds is declared in the specification before the test
  that checks it". The bounds that the plan names have tests: the cursor's length, the one-part result and 16 parts.
- **Correction asked for.** Add a test for each of the three, or record in the requirements audit that they are
  checked by reading only.

### F4 (advisory): one rule of D1 came after the code that applied it

- **Files.** `docs/engineering/authoring-interface/SPECIFICATION.md`, Changes, the C286 entry for TASK-009;
  `docs/workflow/tasks/C286/SESSION.md` line 22.
- **What is there.** `081e4b07` (TASK-009) made the interface's next steps name only listed operations. The rule
  that a next step names only operations of its listing was stated in `1341aed3`, about 36 minutes later. The
  specification's Changes entry says that the next steps "already followed the listing". SESSION.md says that "D1 to
  D12 were each committed before their code".
- **Correction asked for.** In the decision record or the requirements audit, note this one exception to the order
  of SESSION.md's statement.

### F5 (advisory): two help texts are behind D12 and D9

- **Files.** `ontokin/authoring/registry.py`, the help topics `design` (line 218) and `construction` (line 278), and
  the generated `docs/engineering/authoring-interface/help/design.md` and `help/construction.md`.
- **What is there.**
  - The topic `design` still describes derived values as `{name, source, value}`. D12 item 2 added `path`, which
    the view gives.
  - The topic `construction` writes the form `"<object>.<parameter>"` with ASCII angle brackets. It is not one of
    the placeholders `‹object›.‹parameter›` that D9 replaces with the open project's example. `components` gives
    the replaced form.
- **Correction asked for.** In a later change, add `path` to the topic `design` and use the placeholder in the topic
  `construction`. The next scope that changes the interface may do it.

### F6 (advisory): "How to recompute" does not reproduce the committed files exactly

- **Files.** `docs/engineering/authoring-repair-c286/BEFORE-AND-AFTER.md`, "How to recompute".
- **What is there.**
  - The commands give no `--measurement`, so the recomputed `AFTER.json` and `EXIT-MEASURE.json` leave the field
    `measurement` null where the committed files carry a sentence.
  - The relative paths `../OntoKin-local/...` hold from the main clone, not from a worktree under
    `OntoKin-worktrees`.
  - For the first round, `ledger_counts` differ unless the ledger at 44 attempts is used: `evidence/LEDGER-FIRST.json`.
- **Correction asked for.** Add the `--measurement` text, or say that the field is expected to differ. Say from
  which checkout the paths hold, and which ledger reproduces the first round's `ledger_counts`.

### F7 (advisory): an intermittent error in the cleanup of a test of time limits

- **Files.** `tests/test_authoring_refusals.py`, `test_a_timeout_is_unknown_until_reconciled` (lines 91 to 109);
  `tests/authoring_support.py`, `Project.__exit__`.
- **What is there.** In the first run of the module (17:09:31 to 17:10:38 UTC), every assertion passed. Then the
  cleanup of the temporary directory raised `OSError: [Errno 66] Directory not empty` for the project's `store`.
- **Likely cause.** A service request was still writing in the store when the test removed it. Two requests could
  be doing so: the timed-out edit, or the GLB export that an edit's result waits 0.5 s for. Each runs in a daemon
  thread that a time limit leaves running. The test method, `tests/authoring_support.py` and the service are
  unchanged from main. The module's one change is in another method.
- **Reruns.** The same error appears at main with the same test ID and reason: 1 in 81 runs at main, and 4 in 92 at
  the inspected revision. The counts do not separate the two revisions (one-sided p = 0.23). So this is main's
  intermittent known failure, not a new one, and it does not block. CHECKS.json does not record it, because neither
  recorded driver run happened to show it.
- **Correction asked for.** Record the error in the requirements audit, or in the checks of the integration, as
  main's intermittent failure, with these counts. A fix, such as letting the test wait for the service's threads
  before cleanup, is separate work under AGENTS.md.

## Acceptance

**Accepted on condition that F1 and F2 are corrected, or closed by the owner's recorded decision** (REQ-015.2). A
further reading covers only what those corrections change. F3 to F7 are advisory. They may be corrected, recorded
in the requirements audit, or left to later work, and none of them blocks the integration.
