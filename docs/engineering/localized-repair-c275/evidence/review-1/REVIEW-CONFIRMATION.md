# C275 independent review: confirmation of N1 to N3

This record serves REQ-023. It confirms the changes made for the optional findings N1 to N3 of
[review 2](REVIEW-2.md).

## Reviewer, candidate and context

| Item | Value |
| --- | --- |
| Reviewer | The same subagent that made reviews 1 and 2 (Claude Opus 5.5). It made none of the changes |
| Context | Reviews 1 and 2 in the same conversation, plus the coordinator's message naming the commit and the changed files. Not fresh |
| Inspected revision | `57c4efa83c405667467f393c32d5b82217a9c20d`, child of `3c05a5a0`, which is the cherry-pick of review 2 onto `fa97b5c9` |
| Executor | `.venv/bin/python -I -B` in the review worktree, CPython 3.12.13 on the owner's Mac |
| Date | 2026-11-30, about 14:45Z to 14:48Z |

## What was run

| Command | Outcome |
| --- | --- |
| `git log --format='%h %p %s' fa97b5c9..57c4efa8` | `3c05a5a0` adds `REVIEW-2.md` only; `57c4efa8` holds the fixes |
| `git diff 845aaa83 3c05a5a0 -- …/REVIEW-2.md`; `git diff 845aaa83 57c4efa8 -- …/REVIEW.md …/REVIEW-2.md` | empty: both review records are unchanged |
| `git diff --name-only fa97b5c9 57c4efa8` | `REPORT.md`, `analysis/test_token_parts.py`, `evidence/PUBLICATION-SCAN.json`, `evidence/review-1/RESPONSE.md`, and the cherry-picked `REVIEW-2.md`. Nothing else |
| `git diff --quiet fa97b5c9 57c4efa8 -- …/evidence/run …/analysis/token_parts.py` | no change: the run's published tables and the script that review 2 checked stay as they were |
| `git diff 3c05a5a0 57c4efa8` of the four files | read in full |
| `git checkout 57c4efa8 -- docs/engineering/localized-repair-c275/analysis`, then `.venv/bin/python -I -B -m unittest discover -s docs/engineering/localized-repair-c275/analysis -p 'test_*.py'`, then `git checkout HEAD -- docs/engineering/localized-repair-c275/analysis` | 27 tests, OK; afterwards the worktree is clean again |
| A pattern search of the changed text files for host paths and email addresses | no match |

## The findings

| Finding | Verdict | Basis |
| --- | --- | --- |
| N1 "Both add recorded facts" after three departures | **Resolved** | Section 13 now reads "All three add recorded facts or name their source, and none changes an official figure" |
| N2 "The median per-pair differences of the parts are estimates" | **Resolved** | Section 7 now names "the tool-response parts" as "estimates by bytes". The first request's median difference stays labelled measured |
| N3 no focused test of the new fields | **Resolved** | `PairedDifferenceTests` builds two made-up pairs and one unpaired N1 row. It checks the pair count, the median total difference (95), the ratio of medians (65/95), the summed share (130/190), the per-pair range (40/70 to 0.75), the estimate label and the after-results flag. I checked the arithmetic by hand. The test passes |

The PUBLICATION-SCAN.json change adds `REVIEW-2.md` to the scanned files and a new scan time.
The "After review 2" section of RESPONSE.md matches the changes.

No new finding. The wrapped lines of the two REPORT.md passages are longer than their
neighbours, which affects only the source layout.

## Verdict

**Accept.** N1 to N3 are resolved, and nothing else changed. No finding of reviews 1 and 2
remains open.
