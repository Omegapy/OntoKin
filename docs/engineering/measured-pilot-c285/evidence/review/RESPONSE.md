# C285: the answers to the review

TASK-021, REQ-020 line 6. The review ([REVIEW.md](REVIEW.md), commit `262123a2` on `work/c285-review`, merged into
the work branch in `f8faf5f5`) read the candidate `cc16ae1c` once. It accepted on condition that F1 and F2 are
corrected. It found no difference in any verdict, success count, pair, interval or the outcome. Each finding is
answered below. The corrections are in the commit that adds this record, and the reviewer read them again
(below, "The further reading").

## Mandatory findings

**F1. M01's output tokens are undercounted, and so is every total that includes them.** Accepted, and checked
before correcting: in M22's stream the messages' output usage sums to 574, and its result event gives 14,431. The
input, cache-creation and cache-read sums equal the result's. M01 has no result event, so its 592 output tokens and
its 1,618,382 counted tokens are lower bounds. Corrected without changing a frozen output:

- [ATTEMPTS.md](../../ATTEMPTS.md): the note above the table says why the two figures are lower bounds, and the
  table marks them with ≥.
- [REPORT.md](../../REPORT.md) section 4: the OntoKin total is "at least 9,059,018". M01 is the largest of the six
  OntoKin constructions in counted tokens, so the median in the table does not change. In the frozen analysis's
  output it is the least in output tokens, so the median output of the OntoKin constructions there (8,691) is a
  lower bound, between 8,691 and 9,508.5. M01 is in no pair, so no ratio of T6 changes.
- REPORT.md section 9 and its appendix mark M01's counted tokens as a lower bound. Section 11 has a new limit, "M01's
  usage is a lower bound".
- [MEASURED-ATTEMPTS.md](../../MEASURED-ATTEMPTS.md): the run's totals are "at least".

The finding also changes a verdict of the requirements audit. REQ-017 line 4 says that a usage figure the client
did not report enters no sum, median or ratio as a number. The client did not report M01's final output count, and
the runner's lower bound entered the totals and the frozen analysis's output. The audit now records the line as not
met, and the decision record names it.

**F2. `evidence/OUTPUTS.json` named the wrong record for `CONTAMINATION.json`.** Accepted. The entry now names the
committed record (51,141 bytes, SHA-256 `2b4ca223…6275`). A `corrected` field states what it listed before: the
first run's record (45,809 bytes, `070b4bfa…80a6`), which the archive script had read before the second run
overwrote it. That record was never committed and is kept nowhere. It is not rebuilt: [ATTEMPTS.md](../../ATTEMPTS.md)
already says what the first run counted (23 attempts as signs) and why.

## Advisory findings

**F3.** Accepted. MEASURED-ATTEMPTS.md now names the five tool calls between the reservation record and the first
launch, with their times from the session record. None held a reserved term.

**F4.** Accepted. [OUTCOME.md](../../OUTCOME.md) now names both exempt categories: the hashes of the attempt's own
states (28 occurrences in 23 attempts), and the new part's name that the model wrote and the route echoed (10
occurrences in M08, M27, M38, M48 and M57). ATTEMPTS.md says "28 occurrences of 25 distinct hashes".

**F5.** Noted, without a change. The exemption for the attempt's own states was added after the first run, as
ATTEMPTS.md says. The reviewer checked the order of events for all 25 hashes. Each state was accepted before its
hash reached the model.

**F6.** Accepted. Every judgement in [records/claim-judgements.json](../../records/claim-judgements.json) now has a
phrase from the one line it clears. [records/claim_search.py](../../records/claim_search.py) ignores a judgement
without a phrase, and its pattern adds "fewer", "lower cost" and "gain". The judgement of REPORT.md's "No figure
in money is given" now names the effort section. The hits that the new words and REVIEW.md add were judged one by
one. So was each hit on a line changed since `cc16ae1c`. The search finds no unjudged hit (17 files, 92 hits
before this record and the decision record were added).

**F7.** Accepted. The docstring of [checks/account.py](../../checks/account.py) and ATTEMPTS.md no longer say that
the account compares the ledger's own counts. They say that the reviewer compared them and that they agree.

**F8.** Accepted. MEASURED-ATTEMPTS.md's section on the reservation and the docstring of
[records/reservation.py](../../records/reservation.py) now state the three limits. The record
[RESERVATION.json](../RESERVATION.json) is unchanged, as made before the first measured attempt.

## After the candidate

Between `cc16ae1c` and the review's merge, the Director changed REPORT.md's limits and its breakdown section,
added the run-time shortfall paragraph to MEASURED-ATTEMPTS.md, and added the requirements audit, the decision
record's draft and the focused tests of the scope's later tools (`a4bc8694`, `6f2a232b`). These were the Director's
own corrections, not the reviewer's findings, and they too were given to the reviewer in the further reading.

## The further reading

The reviewer read `55b1cff1` again in a worktree of its own ([REREAD.md](REREAD.md), commit `6fe382a8` on
`work/c285-review`, merged into the work branch in `f875cf0f`). It read this record, the diff from its first
reading's commit to `55b1cff1` (which holds `a4bc8694` and `6f2a232b`) and the audit's three verdicts of not met
against the requirements document's own text. **It accepts.** F1 and F2 are closed, and so are F3, F4 and F6 to
F8. F5 was answered without a change, which it finds acceptable for an advisory finding. It finds the three verdicts
of not met right: REQ-011 line 6, REQ-017 line 4 and REQ-024 line 4. It raised two new advisory findings:

- **N1.** The passages on the work during the run left out the shell script for the computations after the run,
  written at 22:37:05Z outside the checkout. Accepted: MEASURED-ATTEMPTS.md, REPORT.md section 11, the decision
  record and the audit's notes on REQ-011 line 6 and REQ-003 line 5 now name it.
- **N2.** The audit cited `evidence/CHECKS.json` before it existed, so the audit's check and one focused test failed
  at `55b1cff1`. Accepted: the checks record is written at TASK-022, and the audit's check and the focused tests are
  run again on the final candidate (evidence/CHECKS.json).

These two were advisory, and the reviewer read no further.
