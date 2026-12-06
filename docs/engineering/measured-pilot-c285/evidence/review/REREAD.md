# C285 review: the further reading

The further reading under REQ-020 line 6, by the same reviewer as [REVIEW.md](REVIEW.md), of what was corrected
after it. It reads only the corrections, the Director's own changes after the candidate, and the three requirement
verdicts that the Director named.

**Acceptance: accepted.** F1 and F2 are closed, and so are F3, F4, F6, F7 and F8. F5 was answered without a change,
which is acceptable for an advisory finding. The two new findings, N1 and N2, are advisory.

## What was read

- **Revision**: `55b1cff1b9beb35ef8d04067ecf39a32bddba8fc` of `origin/work/c285-measured-pilot`. It was fetched into
  the reviewer's repository and read in a second detached worktree of the reviewer's own, using the reviewer's
  environment of the first reading (CPython 3.12.13, `pip freeze` SHA-256 `fd77f35d…34d5`). The Director's worktree
  was not touched.
- **Reading**:
  - `evidence/review/RESPONSE.md`. Its last section still reads `FURTHER_READING`, a placeholder for this record.
  - `git diff 262123a2 55b1cff1 -- docs/engineering/measured-pilot-c285`, which also holds `a4bc8694` and `6f2a232b`.
  - For the Director's own changes: `REPORT.md` section 4's totals, section 9 with its table by route and kind and its
    appendix, and section 11's limits; `MEASURED-ATTEMPTS.md`; `REQUIREMENTS-AUDIT.md` for REQ-011 line 6, REQ-017
    line 4 and REQ-024 line 4, with the requirements document's text of each; `records/audit.py` and
    `checks/test_scope_tools.py` as far as the tests' run.
  - `DECISION.md` was not reviewed; the Director called it a draft.
- **Run**: times are from the clock on 2026-12-06.

  | UTC | Command | Exit |
  | --- | --- | --- |
  | 23:14:39 | `git fetch origin work/c285-measured-pilot` | 0 |
  | 23:16:13 | `git worktree add --detach <second review worktree> 55b1cff1` | 0 |
  | 23:16:13 to 23:16:17 | `records/claim_search.py` (record to `$TMPDIR`) | 0: 18 files, 96 hits, none unjudged |
  | 23:16:13 to 23:16:17 | `checks/test_scope_tools.py -v` | 1: 12 tests, 1 failure, none skipped (N2) |
  | 23:16:32 to 23:16:35 | `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` | 1: the same single failure as at the candidate, the TRD's link `PILOT-PLAN.json` at line 446 |
  | 23:16:32 to 23:16:35 | `tools/chat_workflow.py check` | 0 |

  The reviewer also ran read-only scripts:
  - a check of `REPORT.md`'s 60 appendix rows and 10 rows by route and kind against `BREAKDOWN-MEASURED.json`, which
    found no difference;
  - a check of `OUTPUTS.json`'s four kept outputs against the committed files: size and SHA-256 equal;
  - a listing of the directing session's tool calls during the run (22:19:43Z to 22:48:49Z) and just before the
    review's start.

  Between `262123a2` and `55b1cff1` nothing changed in `CONTAMINATION.json`, `RESERVATION.json`,
  `ANALYSIS-MEASURED.json`, `LEDGER.json` or anything under `route-comparison-c284`.

## The corrected findings

| Finding | State | What the reading shows |
| --- | --- | --- |
| F1, mandatory | **closed** | See below |
| F2, mandatory | **closed** | See below |
| F3, advisory | closed | `MEASURED-ATTEMPTS.md` names the five tool calls between the reservation record and the first launch, with the session record's times (22:19:14, 22:19:24, 22:19:29, 22:19:38, 22:19:41Z). They match the session record |
| F4, advisory | closed | `OUTCOME.md` names both exempt categories with the record's counts: 28 occurrences in 23 attempts, and 10 in M08, M27, M38, M48 and M57. `ATTEMPTS.md` says "28 occurrences of 25 distinct hashes" |
| F5, advisory | answered without a change | `RESPONSE.md` records the reviewer's check of the order. Acceptable for an advisory finding |
| F6, advisory | closed | The search ignores a judgement without a phrase, and every judgement has one. The pattern adds "fewer", "lower cost" and "gain". Line 206 of `REPORT.md` is judged as the effort section. Run again: 96 hits, none unjudged. The reviewer read the judgements of every hit in `REPORT.md`, `REQUIREMENTS-AUDIT.md`, `MEASURED-ATTEMPTS.md`, `RESPONSE.md` and `REVIEW.md`, and every hit of the new words; each is right |
| F7, advisory | closed | The docstring of `checks/account.py` and `ATTEMPTS.md` no longer say that the account reads the ledger's `counts`, and cite the review's comparison |
| F8, advisory | closed | The docstring of `records/reservation.py` and `MEASURED-ATTEMPTS.md` state the three limits. The record's `how` field quotes paragraphs that did not change. `RESERVATION.json` is unchanged |

**F1 is closed.** Each correction says no more than the records show:

- `ATTEMPTS.md`'s note and its ≥ marks agree with the reviewer's comparison: on the 59 attempts with a result event,
  input-side sums are equal and the summed output is 1.46 to 37.2 times below the result's; M22 gives 574 against
  14,431. The frozen outputs are unchanged.
- `REPORT.md` section 4 says "at least 9,059,018". M01 is the largest of the six OntoKin constructions in counted
  tokens, so the median of 896,548.5 holds. The output median's range, 8,691 to 9,508.5, is right: with the other
  five constructions at 7,622, 8,289, 9,093, 9,924 and 14,431, the median runs from 8,691 to (9,093 + 9,924) / 2.
- Section 9, its appendix and the new limit in section 11 mark M01's counted tokens as a lower bound.
- `MEASURED-ATTEMPTS.md` says "at least 9,529,804".

**F2 is closed.** The entry in `OUTPUTS.json` now gives the committed record: 51,141 bytes, `2b4ca223…6275`, which
equals the file. Its `corrected` field keeps the earlier value, and says that the first run's record was overwritten
before any commit and is kept nowhere. That matches the order of the after-run script (the contamination search, then
later the archive) and the session record (the script changed at 22:50:07Z and run again). Stating the loss was one
of the two corrections that F2 allowed.

## The audit's three verdicts of "not met"

Each verdict is right:

- **REQ-011 line 6**: "While the sequence runs, the directing session only follows the run and keeps records … The
  owner is told beforehand that other heavy sessions on the same subscription compete with the run."
  - The session record shows the directing session writing new programs while the attempts ran:
    `checks/contamination.py` at 22:21:26Z, edited at 22:21:37 and 22:21:39Z; `records/attempts_table.py` at
    22:22:09Z; `records/archive.py` at 22:36:48Z.
  - It also wrote the reviewer's brief at 22:22:58Z and an after-run script at 22:37:05Z (N1).
  - That is more than following and keeping records. No check, build, test, worker or model attempt was started,
    and no tracked file changed.
  - `evidence/NOTICES.json` does not say that other heavy sessions compete with the run.
- **REQ-017 line 4**: "A usage figure that the client did not report is shown as missing and enters no sum, median or
  ratio as a number." The client reported no final output count for M01. The runner's lower bound (592) entered the
  route's totals and T5's least and median of the frozen analysis's output as a number, and the ≥ mark does not make
  it missing. No pair or ratio of T6 includes it.
- **REQ-024 line 4**: "Before a long or visible run the owner is told in a message of its own what runs and for how
  long."
  - The review was started as a worker at 22:56:14Z, the session record's time of the call that started it. The
    reviewer's first command ran at 22:56:17Z and its commit at 23:09:34Z.
  - No message to the owner preceded the call. The session's next text (22:56:18Z) follows the start and gives no
    duration.
  - The review built an environment and ran the frozen analysis, the freeze check and the scope's checks for about
    13 minutes. Reading this as a long run is the stricter reading, and the verdict does not overstate the records.
  - The line's note cites `evidence/CHECKS.json`, which does not exist at this revision (N2).

## New findings

### N1, advisory: the passages on work during the run omit one file

- **Where**:
  - `REPORT.md` section 11, "During the run": "wrote three new scripts (`checks/contamination.py`,
    `records/attempts_table.py`, `records/archive.py`) … and the reviewer's brief";
  - the last paragraph of `MEASURED-ATTEMPTS.md`: "wrote three new scripts and the reviewer's brief";
  - the audit's notes on REQ-011 line 6 and REQ-003 line 5.
- **What**: the session record also shows a fourth file written during the run, at 22:37:05Z: the after-run script in
  the session's scratch directory. After the run it ran the account, the contamination search, the analysis and the
  archive. It changes no verdict, but the list should name it.

### N2, advisory: the audit cites a record that does not exist yet, and the scope's focused test fails on it

- **Where**: `REQUIREMENTS-AUDIT.md`, REQ-024 line 4, record `evidence/CHECKS.json` ("the checks' notice is in
  CHECKS.json").
- **What**: the file does not exist at `55b1cff1`. As a result, `checks/test_scope_tools.py` fails one of its 12 tests,
  `test_audit_check_finds_no_line_without_a_verdict`, with "REQ-024 line 4: record missing: [...CHECKS.json]". The
  verdict does not depend on the file: the review's missing notice is shown by the session record. The file must be
  written, or the citation changed, before the scope's checks record and integration, where a failing focused test of
  the scope's own tool would block.

## Acceptance

**Accepted.** The two mandatory findings are corrected, and the corrections say nothing the records do not show. The
Director's changes after the candidate agree with the records:

- the breakdown tables: 70 rows checked;
- the help topics' examples from the car, which the served help text holds;
- the limits;
- the account of the run's side work, apart from N1.

The three verdicts of "not met" are right. N1 and N2 are advisory. N2 must be resolved before the scope's own checks
pass, but it does not bear on the review's acceptance.
