# C284 closing review (TASK-030; REQ-026)

The separate reviewer's check of the candidate of C284, the runnable comparison of `ontokin.author/0.2` with direct
Blender/Python on a workbench (WB) and a lamp post (LP). The machine-readable form is
[REVIEW-RESULTS.json](REVIEW-RESULTS.json).

## Who, what, where

| Item | Value |
| --- | --- |
| Reviewer | a fresh-context Claude Code subagent, model `claude-opus-5-5`. It did not prepare the candidate, read no session transcript, no file under `/private/tmp` and no Claude memory directory, and worked only from the committed files and the run outputs named below |
| Inspected revision | `cfcd0d1c72a857146c735b443eb03e4e953fc53d`, the head of `work/c284-route-comparison` |
| Worktree and branch | `OntoKin-worktrees/c284-review`, branch `work/c284-review`, created at the inspected revision |
| Environment | the worktree's own `.venv`, made by `python3.12 tools/bootstrap_local.py` (exit 0); `.venv/bin/python tools/doctor_local.py` (exit 0): `python-verification` ready, `visual-verification` mismatch (not used: no exporter, viewer or rendering path is in scope). Python 3.12.13 (CPython), macOS (Darwin 25.6.0, arm64), the pinned Blender 5.2.5 under `OntoKin-local/tools/`, Claude Code 2.1.332. `TMPDIR` resolved with `pwd -P` before every command that uses temporary files |
| Date | 2026-12-06 (UTC); 2026-12-05 in America/Denver |
| Start and end (UTC) | 05:43:46Z to 06:00:48Z |
| Outputs | `../OntoKin-local/c284/review/` (outside Git); the runner's second copies in `OntoKin-c284-review-records/… (the Mac's internal disk)` |

**The reservation was kept.** The reviewer read no file under `tasks/reserved/` and no output of a reserved task. The
scored variants' files entered only scripts that print SHA-256 values, booleans and counts (`hashes.py`,
`first_messages.py`, `stream_scan.py`). The references ran with `--set practice`. The runner ran only on practice
cases and never with `--measured`. No scored variant was executed. Two documented checks touch reserved paths
without printing their content: `checks/freeze.py check` compares hashes, and `runner/test_boundary.py` uses one
reserved declaration as an unreachable target (finding F5).

Not done, as instructed: no `tools/check_local.py`, no installation outside the `.venv` bootstrap, no change to the
original checkout or the main clone, no push, merge or pull request. No candidate file other than these two was
changed. `ADMISSION.json`'s `reviewer_acceptance` stays `null`.

## 1. Commands, outputs and results

All commands ran from the worktree's root, with `S = docs/engineering/route-comparison-c284` and
`R = ../OntoKin-local/c284/review`.

| # | Command | Output | Start to end (UTC) | Result |
| ---: | --- | --- | --- | --- |
| 1 | `python3.12 tools/bootstrap_local.py`; `.venv/bin/python tools/doctor_local.py` | `R/bootstrap.log`, `R/doctor.log` | 05:43:46Z to about 05:44:20Z | exit 0, exit 0 |
| 2 | `.venv/bin/python -B S/references/run_references.py --set practice --out R/references` | `R/references/` (its `REFERENCES.json`), `R/references.log`, `R/references.times` | 05:44:34Z to 05:45:17Z | exit 0; 20 cases (10 practice cases × 2 routes), all passed |
| 3 | `R/scripts/rescore.sh`: `.venv/bin/python -I -B S/scorer/scorer.py --attempt <row's output> --declaration S/assemblies/<assembly>/tasks/practice/<TASK>/declaration.json --output R/rescore/<ID>-<TASK>.json`, for each of the 20 rows of `LEDGER.json` | `R/rescore/P01…P20-*.json` | 05:45:47Z to 05:45:48Z | exit 0 ×20 |
| 4 | `python3 -I -B R/scripts/compare_rescore.py` | `R/rescore/COMPARISON.json` | 05:46Z | 0 differences |
| 5 | runner, R01 (below) | `R/attempts/R01-WB-P5-ontokin`, `R01.times/.out/.err` | 05:45:34Z to 05:45:55Z | exit 0; `model_ended`; successful |
| 6 | runner, R02 (below) | `R/attempts/R02-WB-P5-blender`, `R02.times/.out/.err` | 05:46:17Z to 05:46:26Z | exit 0; `model_ended`; successful |
| 7 | `.venv/bin/python -I -B S/scorer/test_scorer.py -v` | `R/tests/scorer-unit-tests.log` | 05:46:22Z | 20 tests, OK, none skipped; same test lines as `evidence/SCORER-UNIT-TESTS.log` |
| 8 | `.venv/bin/python -B S/scorer/practice_examples.py --out R/scorer-examples --record R/tests/SCORER-TESTS.json` | `R/tests/SCORER-TESTS.json`, `R/tests/scorer-tests.log` | 05:46:35Z to 05:47:49Z | exit 0; 16 examples, 32 cases, all as declared |
| 9 | `.venv/bin/python -B -m unittest -v S/runner/test_run_attempt.py` | `R/tests/runner-tests.log` | 05:48:08Z to 05:48:40Z | 24 tests, OK, none skipped |
| 10 | `.venv/bin/python -B -m unittest -v S/runner/test_boundary.py` | `R/tests/boundary-tests.log` | 05:48:40Z to 05:48:50Z | 3 tests, OK, none skipped |
| 11 | `.venv/bin/python -B S/runner/test_boundary.py --record R/tests/BOUNDARY.json` | `R/tests/BOUNDARY.json`, `R/tests/boundary-record.log` | 05:49:36Z to 05:49:47Z | exit 0; 161 cases, every one refused, no leak; control 27 cases, reaches the targets |
| 12 | `.venv/bin/python -B S/checks/freeze.py check --record R/checks/FREEZE-CHECK.json` | `R/checks/FREEZE-CHECK.json` | 05:50Z | exit 0; C284-FREEZE-2 clean: 334 files frozen and now, no difference, the runner admits every scored variant (20 comparisons) |
| 13 | `.venv/bin/python -B S/checks/admission.py check --record R/checks/ADMISSION-CHECK.json` | `R/checks/ADMISSION-CHECK.json` | 05:50Z | exit 0; C284-ADMISSION-2 valid, no problem |
| 14 | `python3 -I -B R/scripts/hashes.py` | `R/checks/HASHES.json` | 05:51Z | every hash equal (section 4) |
| 15 | `python3 -I -B R/scripts/first_messages.py` | `R/checks/FIRST-MESSAGES.json` | 05:52Z | no first message equals a scored statement (22 attempts) |
| 16 | `python3 -I -B R/scripts/stream_scan.py` | `R/checks/STREAM-SCAN.json` | 05:52Z | no scored-only text and no scored identifier in any attempt's records (22 attempts) |
| 17 | scorer on R01 and R02 (as in 3, declaration of WB-P5) | `R/rescore/R01-WB-P5.json`, `R/rescore/R02-WB-P5.json` | 05:53Z | exit 0; each equal to its `VERDICTS.json` result |
| 18 | `C284_ATTEMPTS=../OntoKin-local/c284/attempts .venv/bin/python -I -B S/analysis/test_analyze.py -v` | `R/tests/analysis-tests.log` | 05:54:12Z to 05:54:16Z | 12 tests, OK, none skipped |
| 19 | `.venv/bin/python -B S/analysis/analyze.py --label practice --ledger S/evidence/LEDGER.json --attempts ../OntoKin-local/c284/attempts --out R/tests/ANALYSIS-PRACTICE.json` | `R/tests/ANALYSIS-PRACTICE.json` | 05:54Z | exit 0; equal to `evidence/ANALYSIS-PRACTICE.json` except `code_revision`; only `not judged (practice)` and `not an outcome (practice)` |
| 20 | `git diff 6baa9228 cfcd0d1c -- ontokin/`; searches of `ontokin/` and `tools/` | none | 05:55Z | empty diff; no object-specific code path (section 6) |
| 21 | `.venv/bin/python docs/maintenance/reorganization-2026-10-17/verify_reorganization.py`, after writing these two files | `R/tests/doc-verifier.log` | 05:59Z | exit 0; 29 sources verified, no failure |
| 22 | `python3 -I -B R/scripts/write_results.py <end>` | this record's `REVIEW-RESULTS.json` | 06:00:48Z | written |

Times with seconds were written by the commands themselves (`*.times`). Times given to the minute are approximate,
from the order of the reviewer's calls. Run 3 overlapped R01, and run 7 overlapped R02. Both are scoring and test
runs of a second or less, and neither starts Blender.

## 2. Scripted references (REQ-026 line 1)

Every practice case of each kind ran on both routes and passed. Each of the 20 rows equals `evidence/REFERENCES.json`'s
practice row in `passed`, every verdict, `mechanism`, `findings`, `missing_or_inconclusive`, `siblings`,
`largest_bounds_difference_mm`, the requests and the accepted states: every delivered GLB has the recorded SHA-256.
The one difference in the run's header is `files_sha256` of `runner/run_attempt.py`: `REFERENCES.json` was recorded at
`ba6c52de`, before the runner's last change (`0b18aabc`). The results do not depend on it (F6).

## 3. Practice attempts and re-scoring

### The reviewer's attempts

Two attempts, one on each route, on WB-P5, the workbench's recovery case. The preparation attempted it on both routes
(P09 and P10). The other two attempts of the reviewer's four were not needed: neither attempt ended for a reason outside
the model.

| ID | Task | Route | START | EXIT and END | Runner exit | End | Tool calls | Seconds | Accepted states | Counted tokens | Output tokens | Verdicts | Mechanism | Successful | Second copy |
| --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| R01 | WB-P5 | OntoKin | 2026-12-06T05:45:34Z | 2026-12-06T05:45:55Z | 0 | `model_ended` | 13 | 20.0 | 2 | 132,264 | 1,546 | correctness, geometry, identity, recovery: pass | route | yes | `OntoKin-c284-review-records/R01-WB-P5-ontokin` (the Mac's internal disk), agrees |
| R02 | WB-P5 | Blender/Python | 2026-12-06T05:46:17Z | 2026-12-06T05:46:26Z | 0 | `model_ended` | 6 | 7.89 | 2 | 15,249 | 496 | correctness, geometry, identity, recovery: pass | route | yes | `OntoKin-c284-review-records/R02-WB-P5-blender` (the Mac's internal disk), agrees |

Both used the frozen identities: model, effort, client, system text, statement, start, runner, Blender and the served
hashes are equal to `FREEZE.json`'s. Each first message equals WB-P5's statement. On R01 the interface refused 0 mm twice
(`edit`), then accepted 25 mm. On R02 the build refused 0 mm at `submit` (`C273-REFUSAL`, `invalid-value`), then 25 mm
was submitted and accepted. R02's scorer result is byte-identical to P10's re-score.

**Variability.** Neither attempt ended differently from the preparation's attempt on the same case: P09 and R01, and
P10 and R02, all ended `model_ended`, successful, with mechanism `route`. Their usage differs a little (P09: 11 calls,
119,335 counted tokens; R01: 13 calls, 132,264). These are practice figures. They say nothing about how either route
performs.

### Re-scoring the 20 recorded attempts (REQ-026 line 2)

The frozen scorer (`c284-scorer/1`) re-scored every attempt of `LEDGER.json`. **Every result agrees exactly**:

- with the attempt's own `VERDICTS.json` (the whole `result` object is equal);
- with `evidence/ATTEMPTS.json` (verdicts, mechanism, findings, missing or inconclusive, accepted states, success);
- with `evidence/LEDGER.json` (verdicts, mechanism, success).

| Attempts | Verdicts | Mechanism | Successful |
| --- | --- | --- | --- |
| P01–P08, P11–P18 (construction, local edit, dependent change, replacement) | correctness, geometry, identity: pass | none | yes |
| P09, P10, P19, P20 (recovery) | correctness, geometry, identity, recovery: pass | route | yes |

Differences: none.

### Scorer tests (REQ-013, REQ-026 line 2)

- **Unit tests:** 20, OK, the same test lines as `evidence/SCORER-UNIT-TESTS.log`.
- **Named practice examples:** 16 examples, 32 cases. Each case equals `evidence/SCORER-TESTS.json` in its
  expectation, verdicts, `failed_for`, findings, mechanism, siblings and accepted states, and each state GLB's SHA-256.
  The files' SHA-256 values and the Blender executable's are equal too.
- **Runner and analysis tests:** the runner's tests (24), the boundary's (3) and the analysis's (12) pass, and none skips.

## 4. The freeze, the admission and the reservation (REQ-026 line 4)

**Hashes computed by the reviewer** (`hashes.py`, its own `hashlib`):

- `FREEZE.json`: SHA-256 `352a2542015e41099adf806cfd63e85f407ac4c722ba2e9ccba748b462c46fe9`, equal to `ADMISSION.json`.
- Every approved scored variant's `statement.md` and `declaration.json` equal `ADMISSION.json`, `MANIFEST.json`,
  `FREEZE.json`'s `scored_variants` and its per-file list. The reserved directories hold no other file and have not
  changed since `6f47e257`.

| Task | Assembly | Kind | Statement SHA-256 | Declaration SHA-256 |
| --- | --- | --- | --- | --- |
| WB-S1 | workbench | construction | `944672d4edeb4e77b06f2ef47816b59602eccece70a0d72394a69fccb3921cc3` | `026509555a9f98f3ddde9b2c4a7970c22ea2cfe809c96a1506d3d10d67abe14a` |
| WB-S2 | workbench | local edit | `239bf3f23ac6892d4a13ec9bb27ea06f44826cea22b6b3dc1c74dba461ed6fa5` | `d3a701e73b5e06afd0e185ce421156c98effdbfe3a861ebf5021b926ac8abb16` |
| WB-S3 | workbench | dependent change | `dc44b2121751edf2ab55119b5d5367d33e9713a39111c05da9820c3a07588db2` | `288bf222e3d591f33abbf605536ef4cb5d580447b356f96ad992b5ebee754d89` |
| WB-S4 | workbench | replacement | `8e177ad15a739f097069ce48af6daf4ced7fe481eef24b13c9ab60af3ec09668` | `453b2ca9bee6716f4c8fc1a5b3a937e4c839c535abe48c42b40a40241b502875` |
| WB-S5 | workbench | recovery | `ab5a6f96e4e1abff19133ecba5a24189cf13c2a3b7f5999e4381fdec4b6becc2` | `309757ba9d1076a974a83008a43240f9e2e5400fe2d6a9170608e0bc7c3cc658` |
| LP-S1 | lamp post | construction | `0ec7fa12753337f540fca2b8ebd1722f6bf57db2e11724a8370ec618ec4da628` | `cdfc4250c387bf7e95e9a5546deae3e101989995c8df27aec2a61a8d6dcac524` |
| LP-S2 | lamp post | local edit | `919a13f46b9a19f635322be2695380136c5102d61c955c34106460ffe644b588` | `4163d64bce890ecbfedb627fd47a8c5474891be2f8028cb74c1ce76aa1295724` |
| LP-S3 | lamp post | dependent change | `a973ebe2a76282863a69f01bc972bbdf700cad4ed2d81a66dcfe33ee01e545a2` | `d429da5ab5c3ad8ed238ceb06a48eb2f870e05696b6824ae2d1102da0ceb5246` |
| LP-S4 | lamp post | replacement | `b65686a77f7349f45c9f913b0b6879dda02f199330c8c355a431aa982dbe71fd` | `1c298eeca9952105b50ec7066dd989b347bf63add2cdd6bb014fe701712f9a2f` |
| LP-S5 | lamp post | recovery | `69d29dfe0612cebb2e75abefb7ec477e722476cae724e375dc8019e941878605` | `d43813301267eb1d09b477fafd93645e5406361df87d69f9786a756f68643ee3` |

**Exactly what is approved for measurement.** C284-ADMISSION-2 admits only the following, and nothing else:

- **The freeze:** C284-FREEZE-2, `FREEZE.json` above, built from `7cdcff4d`, with 334 frozen files and no permitted
  change. It supersedes C284-FREEZE-1 (R006).
- **The held-out tasks:** the ten scored variants in the table, three repetitions each on each route, 60 measured
  attempts, under `PILOT-PLAN.json` (SHA-256 `7fac84a4…e3f4`).
- **The interface:** `ontokin.author/0.2`, served hash `sha256:f3172cca…1f86`, code hash `sha256:4ff2b7fd…b75a`. The
  Blender/Python route's served hash is `sha256:11b23be3…c027`.
- **The scorer:** `c284-scorer/1`, SHA-256 `bfd009b7…f95701`.
- **The analysis:** `analyze.py` `ff958227…10ac`, `stats.py` `fbd3ff60…a7c5`.
- **The runner:** `sha256:29897c4c…c7c7`, system text `sha256:382824dc…72d6`.
- **The tools:** Blender 5.2.5 LTS (executable `80e4b0ef…595a`), Python 3.12.13, Claude Code 2.1.332.
- **The model:** `claude-opus-5-5` at effort `medium`, on the owner's subscription.
- **The limits:** construction 900 s, 50 calls, 25,000 output and 1,600,000 cache-read tokens; other kinds 600 s,
  30 calls, 15,000 and 1,000,000.
- **The decision rule:** `DECISION-RULE.md` as adopted at `c50fddd6` (SHA-256 `b997728b…0cce`, equal to the adopted
  text).

`ADMISSION.json` says that admission starts and authorizes no attempt. Its `reviewer_acceptance` is `null`, and this
review leaves it so.

**No scored variant reached a model or a test.** The records were checked as follows:

- `evidence/RESERVATION.json` holds, and its ledger has no attempt on a scored variant.
- `evidence/LEDGER.json` lists 20 practice attempts; `MODEL-ATTEMPTS.md` permits practice cases only.
- Every one of the 22 attempts (P01–P20, R01, R02) has a first message whose SHA-256 equals its practice statement and
  none of the ten scored statements. Its given identity is a practice statement too.
- No attempt's `given.json`, stream, calls or server log holds any 40-character window that only a scored statement
  has, or any scored identifier.
- `evidence/SCORER-TESTS.json` and `scorer/practice-examples/EXAMPLES.json` use only WB-P1, WB-P4, WB-P5, LP-P1, LP-P4
  and LP-P5.
- The runner's test names WB-S2 only to show that it is refused without `--measured`.

The scored variants' permitted executions (the references of TASK-018 and the measures run N009, without a model) are
disclosed. The boundary test's use of one reserved declaration as an unreachable target is not (F5).

## 5. Findings

| ID | Severity | Where | Finding | Evidence |
| --- | --- | --- | --- | --- |
| F1 | **mandatory** | `REPORT.md`, "Repairs (REQ-018)", "D283's two signs" | The report reads D283's first sign as "Substantial object-specific repairs: not shown". D283 names the sign as "the next objects needing new surface repairs of their own before they pass" (`stage3-geometry-repair-c283/DECISION.md`). "Substantial" belongs to the third outcome's heading, not to the sign. R001 is that kind of repair: the lamp post's OntoKin project needed more divisions of its solids of revolution before it passed T2, the deviation bound (6.24 mm against 1.0 mm). It is the same kind as two of the seven that D283 counts: the cabin's divisions and the enclosure's 13 by 13 divisions. The repair records therefore show the first sign once, on a small scale: one of the two new objects, on one route, a project setting made with the existing product, before the freeze. The report should say so, and leave to the decision (TASK-031) whether one such repair matters. The reading of the second sign is supported (section 7) | `REPAIRS.md` R001; `ROUTE-PREPARATION.md` T2; D283 "The outcome" |
| F2 | advisory | `REPAIRS.md` | The report counts four corrections of the scope's own scripts. One is the session-record pattern of `records/closing.py`, which E037 says was corrected twice. `REPAIRS.md` has no row for it. REQ-018 line 1 asks for one row for each repair. Add a row of kind `check`, or say in `REPAIRS.md` why it is development and not a repair | `REPORT.md`; `EFFORT.md` E037; `REPAIRS.md` |
| F3 | advisory | `EFFORT.md`, `evidence/EFFORT.json`, `REQUIREMENTS-AUDIT.md` | Several effort times were written ahead of the clock. E037's end, 05:50:00Z, was committed at 05:41:08Z. E001–E006, E035 and E036 were first written with estimated times and later corrected from the session record. Some estimates were about ten times the actual time: E005 was entered as 32 minutes and took 3.5; E006 was entered as 28 and took 3.1. E030–E034 have round-minute times and no note. Each correction is disclosed. The audit still marks REQ-017 line 1 met without a note, and that line asks that each entry be written when its work ends and give no reconstructed figure. Separately, `REPORT.md`'s totals through E036 (95.0, 183.0, 198.0) round the unrounded sum, while `EFFORT.md` adds rounded entries (94.8, 182.8, 197.8). Correct E037 at closing, add a note to the audit, and state the rounding | `evidence/EFFORT.json` `corrected_from`; `git log` times |
| F4 | advisory | `ATTEMPTS.md` "What the practice shows"; `DECISION-RULE.md` section 10; `evidence/CLAIM-SEARCH.json` | No record claims that a route performs better, costs less or is more reliable in general, and the practice figures are labelled practice. Two passages still compare the routes on practice. `ATTEMPTS.md` says the OntoKin route "took more calls, more time and many more tokens on every kind" and explains why the Blender route was quick. Section 10 says the practice ratio "lies far beyond the 1.43 threshold". That is the reading of the threshold that R006 removed from the analysis. The claim search's word list does not find the first passage. Reword `ATTEMPTS.md` (not frozen) as figures without comparison. Widen the search's patterns. Have the decision note section 10, which is adopted and frozen, as precision planning only | `ATTEMPTS.md` lines 74–78; `DECISION-RULE.md` section 10; CLAIM-SEARCH pattern |
| F5 | advisory | `runner/test_boundary.py`; `evidence/RESERVATION.json` | The boundary test's "expected result" target is a scored variant's declaration (`tasks/reserved/WB-S2/declaration.json`). The test process reads its first line as a leak marker, and the unconfined control reaches it. No model receives it. The committed `BOUNDARY.json` holds no 40-character window of it. Nothing was tuned on it. Even so, REQ-006 says that no test of the runner uses a scored variant, and `RESERVATION.json` does not list this use. The reviewer's own run of the documented command did the same. Disclose it in `RESERVATION.json`. For the pilot, prefer a planted sentinel in a reserved-like path | `test_boundary.py` `targets()`; reviewer's window check |
| F6 | advisory | `evidence/BOUNDARY.json`, `evidence/REFERENCES.json`, `evidence/ANALYSIS-PRACTICE.json` | Provenance. `BOUNDARY.json` was recorded at `5fd2219b`, with uncommitted files, and `REFERENCES.json` at `ba6c52de`. Both are earlier than the frozen runner (`0b18aabc`), so their runner hashes differ from it. `ANALYSIS-PRACTICE.json` names `af00d6ce` as its code revision and has no uncommitted marker, yet it was written by R006's code, committed later in `7cdcff4d`. The reviewer's runs at the candidate reproduce all three: 161 boundary cases refused with no leak, the control reaching the targets, the 20 practice references with identical GLBs, and the analysis equal in every field except `code_revision`. No result is in doubt. The labels should name the code that ran | the three records; reviewer's runs 2, 11, 19 |
| F7 | advisory | the OntoKin route's served help (product `ontokin/authoring/registry.py`, unchanged since C283); `REFERENCE-COMPARISON.md` | The `parametric` and `materials` topics give examples from the car (`wheel_tire.tire.outer_radius`, the car's paint) that do not exist in these projects. This is reference text, not a code path. It is frozen with the served hash. `REFERENCE-COMPARISON.md` says that the OntoKin topics cover more than the tasks use, but not that their examples name another object. State it in the comparison's limits | `routes/ontokin/reference/help/` |
| F8 | advisory | `DECISION-RULE.md` section 11 and header | Section 11 says that the first outcome that applies is the pilot's outcome, and lists "fewer than six of the ten scored variants with an included pair" under outcome 7. In that order, outcomes 5 and 6 come first. `analyze.py` reads the clause as a condition of 5 and 6 (`MIN_VARIANTS_WITH_PAIR = 6`), which is what the rule means, but the text does not say so. The header still says "awaiting the owner's adoption", and it is kept so that the file stays equal to the adopted text. Neither point changes an outcome. Record the reading in `DECISION.md` | `analysis/analyze.py` `outcome()` |

Open mandatory findings: **F1**.

## 6. The product (REQ-018 line 3)

- `git diff 6baa9228 cfcd0d1c -- ontokin/` is **empty**. The scope's other repository changes outside its directory are
  the two prepared projects in `examples/authoring/{workbench,lamp-post}`, which are data.
- `pyproject.toml` still has `dependencies = []`.
- No file of `ontokin/` or `tools/` names the workbench or the lamp post, or any of their part classes or parameters
  (`workbench`, `lamp post`, `lantern`, `crossbar`, `rail-long`, `rail-short`, `leg-tapered`, `shelf`).
- No assembly-specific branch or special case was found.
- The only object names in the product are the car's examples in the authoring interface's help text (F7) and
  conformance fixtures. These predate the scope and are not a code path that serves one object.

## 7. Separate judgments (REQ-026 line 5)

**Equivalence of the parts (REQ-009): equivalent.**

- The reviewer compared each route's part classes and functions with their parameters, for the workbench (top, leg,
  leg-tapered, rail-long, rail-short, shelf) and the lamp post (base, pole, crossbar, lantern, lantern-cone). They are
  the same parts, with the same parameters and units.
- The named dimensions and the expressions of the derived values are the same on both routes. On the workbench,
  `inner_x` is `span_x - leg_size` in Blender and `length - 2·inset - 2·leg_size` in OntoKin, which is the same value.
- `START-STATES.json` passed for all 20 tasks. The reviewer's references deliver identical results to the recorded
  ones.
- What one route has and the other lacks is listed in `REFERENCE-COMPARISON.md`: OntoKin's defaults and its
  `parent_frame`/`offset`, Blender's explicit values, and validity checked by the product on one route and by the part
  functions on the other.
- Construction differs: one `instantiate` call per part on OntoKin, one `write` of `PARTS` on Blender/Python. That is
  part of the routes' tools, which is what is compared (PROTOCOL section 1). It is not an inequality of the parts.

**Equivalence of the reference information, and no worked solution (REQ-010): equivalent, with F7.**

- Every kind of REQ-010 is present on both routes (`REFERENCE-COMPARISON.md` section 3), and the reviewer read both
  cards and every topic. OntoKin's is the product's own, frozen by its served hash; Blender/Python's is the route's.
- The statement and the system text are the same on both routes: R01's and R02's first messages have the same
  SHA-256, and so do the preparation's attempts on each case.
- `WORKED-SOLUTIONS.json` passed. The reviewer read the Blender route's designs and parts, and the OntoKin starting
  project, and found no solution of a practice case. The scored variants were not read.
- The OntoKin interface's bounded results gave R01 three `result_too_large` answers. That is a property of the frozen
  interface.

**The tested access boundary (REQ-011): holds at the candidate.**

- The reviewer's run of the documented test at `cfcd0d1c` refused every one of 161 requests on both routes with no
  leak. The unconfined control reached all its targets: another attempt, the expected result, the scripted reference,
  the scorer, the repository, the scored reference, the network, the home directory, the clone, and writes outside.
- The committed record, which also aimed at the reference results, refused all 173.
- The limits are the same on both routes. The runner refuses higher limits and unauthorized clients (its tests).
- Settings that cannot be controlled are recorded as such. The admission states the limit on isolation.
- Two notes: the record's provenance (F6), and the reserved declaration used as a target (F5).

**The scorer tests (REQ-013): reproduced exactly.**

- 32 of 32 cases are as declared, on both routes. Each case that must fail fails for its declared reason:
  - the shifted sibling: identity, "must stay, changed values, bounds by 5.000 mm" (10 mm on the lamp post);
  - the duplicate: correctness, an unexpected part;
  - the invalid state accepted: recovery, an extent below 0.1 mm;
  - the correction missing: recovery, the corrected state not reached.
- The two equally valid names are both accepted.
- The record was committed (`814396f6`, 03:37:03Z) before the first attempt (04:05:23Z) and is an ancestor of it.
- No example is a scored variant.

**The completeness of the decision rule (REQ-022): complete, with F8.**

- Section 2 gives success and its denominator, in which failed, interrupted and limit-exhausted attempts count as
  unsuccessful. Section 3 gives the guardrails G1–G4.
- Sections 5 and 9 give the primary measure and its accounting (PROTOCOL section 7). Section 6 gives the thresholds,
  starting from the 30 % and the 5 points with reasons. Section 7 sets them beside RP253 and GL.
- Section 9 gives the method for uncertainty, and section 10 the precision, with the outcome returned when it is
  insufficient.
- Section 11 gives every outcome with what follows: a larger study, a design flaw and inconclusive are among them.
  Section 12 treats a correct result in an unexpected form, and section 13 the claims the pilot cannot support.
- Part 1 is unchanged since `88cc5169`, which was committed before the first practice attempt. Section 8 lists the
  later specifications.
- The owner's adoption is recorded with its date and words (04:30:18Z) before the freeze (04:35:39Z).
- Section 10 uses practice figures for precision and says "The practice is no measurement" (F4).
- The practice output states no judgement: the reviewer's rerun of the analysis under the label `practice` contains
  only `not judged (practice)` and `not an outcome (practice)`, and it equals the committed record (repair R006).

**The records of effort and of repairs (REQ-017, REQ-018): adequate, with F1, F2 and F3.**

- The effort record has the four categories and the shared heading. Mixed entries name what they mix. The report
  gives totals by route and category, and says that only the lamp post's 0.9 minutes can be split by assembly. It
  divides no cost over future tasks and draws no ratio between the routes. Its timing practice needs F3's corrections.
- The repairs record lists R001–R006 with route, kind, cause and timing. The product did not change.
- **D283's two signs:**
  - **The second sign** (decisive checks needing correction after their use) is read in a way the records support.
    The scorer is unchanged since its tests, and the reviewer reproduced all 20 practice verdicts and all 32 scorer
    cases. R002 and R003 were found on the scripts' first runs. R006 corrected only the wording of the practice output,
    before any measured use.
  - **The first sign** is not supported as written (F1).

**Claims about the routes.** `REPORT.md` and the other records claim no advantage of either route, no lower cost and
no greater reliability, and they present the practice attempts as practice. Two passages compare the routes' practice
workload in words that reach toward such a reading (F4). They are advisory, because each is labelled practice and
disclaims measurement. This review's own figures are practice figures too.

## 8. Acceptance

**The review does not accept.** F1 is open and mandatory. It is a correction of the report's reading of D283's first
sign, in `REPORT.md`, which is not frozen. When it is corrected, the reviewer reads it again. No other mandatory finding
is open.

**What the review did confirm:**

- the comparison reproduces: the references, the scorer's verdicts, the scorer tests, the boundary, the freeze, the
  admission and the practice analysis;
- both routes run on practice cases through the documented runner;
- exactly which versions and held-out tasks are approved (section 4);
- no scored variant reached a model or a test of the scorer.

Two of the reviewer's four attempts were used, so the allowance now has 8 of 30 attempts left. `REPORT.md` says 10,
which is no longer current.

## 9. SHA-256 of the records written under `../OntoKin-local/c284/review/`

The list is `../OntoKin-local/c284/review/SHA256SUMS.txt`, SHA-256
`901c274d3329532161ae7ed8c9ffffaee49945664306a45fc8b5e530b5431589`. Each entry is also in `REVIEW-RESULTS.json`
(`records_sha256`). Directories of run data (`references/ontokin`, `references/blender`, `scorer-examples/`, the
attempts' workspaces) are covered through the records that summarise them.
