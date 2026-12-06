# C285 requalification of the upgraded Mac

TASK-004 to TASK-006 of PLAN-20261206-4E26EF29; REQ-005 and REQ-023. Canonical record:
[evidence/REQUALIFICATION.json](evidence/REQUALIFICATION.json), which names each command, revision,
record and log SHA-256. Logs and outputs lie beside the clone under `OntoKin-local/c285/requalification/`.

The Mac now runs macOS 27.2.1 (`Darwin 27.2.0 arm64`); C284 prepared, practised and froze the
comparison on `Darwin 25.6.0 arm64`. Every check below used the kept Claude Code 2.1.332
([evidence/CLIENT.json](evidence/CLIENT.json)) where a client enters, the worktree's own environment
(CPython 3.12.13, the same Homebrew interpreter as the clone's), the pinned Blender 5.2.5 and practice
material only, from 18:23Z to 18:30Z on 2026-12-06.

## Statement

**Every result that C284 recorded is reproduced on the upgraded Mac.** The freeze check names the
platform and nothing else; the scorer's, the runner's and the analysis's tests pass in the numbers
recorded, none skipped; the 32 named tests of the scorer and the 20 practice references give the same
verdicts and byte-identical delivered GLBs; and the boundary with a planted mark holds on both routes
while its unconfined control reaches the mark.

**One frozen test does not pass at the frozen revision, on any host.** The analysis's practice test
(Q4, Q5) reads every non-measured entry of C284's frozen `evidence/LEDGER.json` and asserts 20 rows.
Since `439dc0d5`, C284's answer to its closing review, that ledger also holds the reviewer's practice
attempts R01 and R02, so the test now finds 22 entries (and, with the recorded command, no directory for
R01). C284's recorded run of this test (`47eb65db`) came before that change, and no run at the frozen
revision was recorded. The same test, with byte-identical analysis code and the ledger as it was at
`47eb65db`, passes 12 of 12 on this Mac (Q6). The failure is a property of the frozen records, not of
the host. It does not touch the frozen analysis itself, which this scope runs on a ledger of its own
(DEC-013). It is reported here as it is. Whether it stands in the way of the permission is the owner's
decision (TASK-011); this record decides nothing.

## Results

| ID | Check | Revision | Result | Recorded by C284 | Equal |
| --- | --- | --- | --- | --- | --- |
| Q1 | `checks/freeze.py check`, the kept client first on the path | `7ddba316` | 334 files frozen, 334 now; one difference, `platform`, frozen `Darwin 25.6.0 arm64`, now `Darwin 27.2.0 arm64`, not permitted; the runner admits every scored variant on both routes (20 comparisons) | — (the expected result of REQ-005) | yes |
| Q2 | `scorer/test_scorer.py -v` | `7ddba316` | 20 tests OK, none skipped | 20, none skipped | yes |
| Q3 | `runner/test_run_attempt.py`, unittest -v | `7ddba316` | 24 tests OK, none skipped | 24, none skipped | yes |
| Q4 | `analysis/test_analyze.py -v`, `C284_ATTEMPTS` the practice directory, as recorded | `7ddba316` | 12 tests: 11 OK, 1 error (no ATTEMPT-RECORD.json for R01) | 12, none skipped, at `47eb65db` | **no** |
| Q5 | the same, `C284_ATTEMPTS` a directory with all 22 practice attempts | `7ddba316` | 12 tests: 11 OK, 1 failure (22 rows where 20 are asserted) | 12, none skipped, at `47eb65db` | **no** |
| Q6 | the same at `47eb65db`, in a scratch detached worktree, on this Mac | `47eb65db` | 12 tests OK, none skipped | 12, none skipped, at `47eb65db` | yes |
| Q7 | `scorer/practice_examples.py` (named tests, both routes) | `7ddba316` | 32 cases, all as declared; no difference from C284's record over 13 fields, the states' SHA-256 among them | 32 cases, all as declared | yes |
| Q8 | `references/run_references.py --set practice`, compared by `checks/compare_references.py` | `7ddba316` | 20 cases; every GLB SHA-256, verdict, success, mechanism and request sequence equal | the practice rows of `evidence/REFERENCES.json` | yes |
| Q9 | `checks/test_boundary_planted.py` (both routes, with the unconfined control) | `496aee5e` | 3 tests OK; 161 requests refused, nothing leaked; the control reaches every target, the planted mark among them | `evidence/BOUNDARY.json` held (173 and 29 with one more target, the reference results, which this scope leaves out) | yes |

Notes:

- Q8: of the eight files whose SHA-256 the reference record lists, `runner/run_attempt.py` differs from
  C284's reference run at `ba6c52de`; C284 changed the runner afterwards (`0b18aabc`, TASK-020) and froze
  the changed file. The results are equal all the same.
- The frozen boundary test `runner/test_boundary.py` keeps its bytes and was not run (DEC-007).
- Reservation: no run executed or read a scored variant, its scripted reference or its expected result.
  The references ran with `--set practice`; the comparison script keeps C284's practice rows only and
  prints none; a search of the scope's records and of this phase's logs and outputs for WB-S1 to WB-S5 and
  LP-S1 to LP-S5 finds none.
- Nothing was written under a frozen path: `git status` after each run showed only the scope's own files.
