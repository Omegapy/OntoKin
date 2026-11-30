# C275 independent review 2

This record serves REQ-023. It is a second look, limited to what changed since
[review 1](REVIEW.md) of `2732c263`, after the Director's response (`RESPONSE.md` beside this record at `fa97b5c9`). It judges
whether M1 to M4 and O1 to O10 are resolved and whether a changed passage is now wrong or
unsupported. It also checks whether anything else changed.

## Reviewer, candidate and context

| Item | Value |
| --- | --- |
| Reviewer | The same subagent that made review 1 (Claude Opus 5.5). It made none of the changes |
| Context | Review 1's context and work, in the same conversation, plus the coordinator's message for this review. That message named the commit, the changed files and the three questions. This review is not fresh |
| Inspected revision | `fa97b5c9b79b7586557bf8057d4a522eeb4ae268` on `work/c275-measured-agent-trial`, compared with `2732c263`, read through the shared object store. The review worktree stayed on `work/c275-review` |
| Executor | As in review 1: `.venv/bin/python -I -B` from the review worktree's top, CPython 3.12.13 on the owner's Mac. Scratch output under `<OntoKin-local>/c275/review-1/r2/` |
| Date | 2026-11-30, about 14:42Z to 14:47Z |

Nothing called a model, used an API key or the network. Nothing was written outside the scratch
directory and this record.

## What was run

| Command | Outcome |
| --- | --- |
| `git log 2732c263..fa97b5c9`; `git log --format='%h %p'` | two commits: `986a7eb7` (parent `2732c263`) adds review 1's `REVIEW.md` only; `fa97b5c9` holds the response |
| `git diff --stat 2732c263 fa97b5c9` | 9 files: `REPORT.md`, `REMAINING-REQUIREMENTS.md`, `analysis/token_parts.py`, `evidence/PUBLICATION-SCAN.json`, `evidence/accounts/README.md`, `evidence/review-1/{ASSIGNMENT,RESPONSE,REVIEW}.md` and `evidence/run/TOKEN-PARTS.json`. Nothing under a bound path, no task record |
| `git diff fa97b5c9 b8d37abc -- …/review-1/REVIEW.md` | empty: the cherry-picked review equals review 1's commit |
| `git diff` of each changed file | read in full |
| `r6_run_new_token_parts.py`: `fa97b5c9`'s `token_parts.py`, copied to scratch, run on the run directory with the worktree's unchanged `runread.py` | exit 0, cross-checks passed; the output equals `fa97b5c9`'s `TOKEN-PARTS.json` in all 2,048 fields |
| A field-by-field comparison of `TOKEN-PARTS.json` at `2732c263` and `fa97b5c9` | exactly 5 fields differ: `pairedValidDifferences.kind` (now "H0 is an estimate …") and the new `toolResponsesShareOfMedianDifferenceNote`, `toolResponsesShareOfSummedDifference` 0.7742, and `toolResponsesSharePerPair` min 0.7003 and max 0.7864 |
| My review 1 script `r5_parts.py` (from the raw records, unrounded) | summed share 0.7742; per pair from 0.7003 to 0.7864; part medians 1,222.5 (F0) and 2,445 (H0): the new figures follow |
| The new section 5 table against `results.json` | 36 rows; the new column equals `seconds` of every slot (rounded to 0.1 s; sum 837.2 s); with that column removed, every row is identical to `2732c263`'s |
| A pattern search of the five changed text files for host paths, email addresses and credentials | no match |
| A check of the links in `ASSIGNMENT.md` | `ROLE.md` and `docs/workflow/templates/WORKER.md` exist at `fa97b5c9` |
| `find` for files of the run directory newer than `results.json` | none |
| `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` in the review worktree, with this record added | exit 0, no failures |

## The findings of review 1

| Finding | Verdict | Basis |
| --- | --- | --- |
| M1 H0 labelled "derived" | **Resolved** | The part definitions, the parts table and the three bullets call H0 an estimate. "188,106 of the estimated 193,254" and "an estimated 72%" carry the label, and so does row X3's "about 72% (estimate)". `TOKEN-PARTS.json` agrees with ANALYSIS-SPEC 3.1. The cache-read corroboration it cites is the one I measured |
| M2 pack shares called measured | **Resolved** | Row T3 says "estimated by bytes" |
| M3 the cause denied to the language | **Resolved** | Section 14 now says the run does not separate the language's own contribution |
| M4 row X1's sequences | **Resolved** | The counts in row X1 match the records: 11 of 12 and 12 of 12 on V1 and V2; on N1, Blender 3 and 3, OntoKin 4 and 2 |
| O1 | **Resolved** | Row X1 carries section 2's qualification |
| O2 | **Resolved** | Section 7 calls the 78% a ratio of medians and gives 77.4% summed and 70.0% to 78.6% pair by pair. Row X3 and REMAINING-REQUIREMENTS.md use the summed share with its label. See N2 for one sentence |
| O3 | **Resolved** | Section 13 lists the T6 source among the departures, with the reason. See N1 for the sentence after the list |
| O4 | **Resolved** | "a measured overhead, which a revised interface may reduce", in both records |
| O5 | **Resolved** | Section 15 says that the division is partly an estimate |
| O6 | **Resolved** | Section 4 credits the official mechanism and names the three refused builds |
| O7 | **Resolved** | Section 1 points to ANNOTATIONS.json |
| O8 | **Resolved** | "the roadmap's gate A1" |
| O9 | **Resolved** | The accounts README reading gives the V1 and V2 counts and the two N1 patterns |
| O10 | **Resolved** | The new column, checked above |

No changed figure is wrong. The new 77.4%, 70.0% and 78.6%, the medians 1,222.5 and 2,445, the
55 calls within 2 tokens and the slot wall times all follow from the raw records.

## New findings

All three are optional.

**N1 (optional).** REPORT.md section 13 still says "Both add recorded facts and change no
official figure" after the list of departures, which now has three items. Read "All three".

**N2 (optional).** Section 7 says "The median per-pair differences of the parts are estimates."
The next sentence correctly calls the first request's median difference, 1,222.5, measured. The
first sentence should name the tool-response parts, to which it is meant to apply.

**N3 (optional).** `analysis/token_parts.py` gained three published fields, and its test file
`test_token_parts.py` did not change. I did not run the scope's tests. My independent
recomputation agrees with the three values, so this concerns the project's rule that a tool
edit has focused tests (REQ-027). It does not concern the figures.

## Nothing else changed

Between `2732c263` and `fa97b5c9`, only the nine files above changed. The cherry-picked
`REVIEW.md` equals review 1. No bound path, task record, STATUS or CURRENT changed. The slot
table's existing columns are unchanged, and `TOKEN-PARTS.json` changed in exactly five fields.
`ASSIGNMENT.md` and `RESPONSE.md` are new records of the Director. They hold no host path and
no address.

## What I still could not check

Review 1's list stands. RESPONSE.md says where the Director records the copy's verification,
the account-address scan and the REQ-027 checks. Those records are the Director's. I did not
verify the copy or repeat the address scan. I did not run the scope's tests or the
documentation verifier at `fa97b5c9`, because they need that revision checked out, and the
review worktree stays on its own branch. The verifier ran only in the review worktree, for this record.

## Verdict

**Accept.** Every mandatory and optional finding of review 1 is resolved, and no changed passage
is wrong or unsupported by the raw records. The three new findings are optional. As far as
REQ-023 is concerned, the report at `fa97b5c9` may be integrated.
