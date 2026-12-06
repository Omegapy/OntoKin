# C284 closing review, second reading (TASK-030; REQ-026)

| Item | Value |
| --- | --- |
| Reviewer | the same fresh-context Claude Code subagent as [REVIEW.md](REVIEW.md), model `claude-opus-5-5`. It wrote no file of the candidate and read no session transcript, no file under `/private/tmp` and no Claude memory directory. It read no reserved file |
| Inspected revision | `439dc0d56d6936fcb75edc8f008ec8cfe3ef2f4f`, the Director's answer on `work/c284-route-comparison`. It descends from the review's `1d3c342e` through the merge `a4855217`, and was fast-forwarded into `work/c284-review` |
| Worktree and environment | `OntoKin-worktrees/c284-review` with its own `.venv` (Python 3.12.13), as in the first reading, and `TMPDIR` resolved with `pwd -P` |
| Date and times | 2026-12-06 (UTC), 06:05:54Z to the end time in [REVIEW-2-RESULTS.json](REVIEW-2-RESULTS.json) |
| Outputs | `../OntoKin-local/c284/review/second/` (outside Git) |

## What was read

- **The answer:** [RESPONSE.md](RESPONSE.md).
- **The diff:** `git diff 1d3c342e 439dc0d5 -- docs/engineering/route-comparison-c284`, without the review's own
  files. It changes 14 files, all records or record scripts:
  - `REPORT.md`, `REPAIRS.md`, `ATTEMPTS.md`, `ACCOUNT.md`, `EFFORT.md` and `REQUIREMENTS-AUDIT.md`;
  - `records/closing.py` and `records/audit.py`;
  - `evidence/EFFORT.json`, `LEDGER.json`, `NOTICES.json`, `RESERVATION.json` and `CLAIM-SEARCH.json`;
  - the new `evidence/review/RESPONSE.md`.
- **Checked against the evidence:**
  - each correction, against the first reading's records and C283's `DECISION.md`;
  - the new ledger rows, against the reviewer's own attempt records;
  - the new effort total, recomputed: 86.5 − 19.9 + 11.1 + 17.0 + 23.6 = 118.3 minutes of shared review, records and
    administration, as `EFFORT.md` gives.

## What was rerun

| Check | Output under `../OntoKin-local/c284/review/second/` | Result |
| --- | --- | --- |
| `.venv/bin/python -B …/checks/freeze.py check --record …` | `FREEZE-CHECK.json` | exit 0. C284-FREEZE-2 is clean: 334 files and no difference, and the runner admits every scored variant. The record is byte-identical to the first reading's (`d15fecd0…9418`). Nothing frozen changed |
| `.venv/bin/python -B …/checks/admission.py check --record …` | `ADMISSION-CHECK.json` | exit 0. C284-ADMISSION-2 is valid, and the freeze SHA-256 is `352a2542…6fe9` (byte-identical to the first reading's record) |
| `.venv/bin/python -I -B …/records/closing.py claims`. It writes in place: its output was copied, then `evidence/CLAIM-SEARCH.json` was restored with `git checkout`, and `git status` was clean afterwards | `CLAIM-SEARCH.json`, `claims.log` | exit 0. The search covers revision `439dc0d5` and holds: 134 hits, none unjudged, the same count as the committed record. `ATTEMPTS.md` has no hit. The one new hit outside the review's own files is `WORKLOAD.md` line 50, "leave room for more calls", about the construction limit's headroom. It is judged correctly |
| `.venv/bin/python -I -B …/records/audit.py --check` | `audit-check.log` | exit 0; no finding |
| documentation verifier, after these two files were written | `doc-verifier.log` | exit 0; no failure |

No model attempt and no long run was made.

## The findings

| ID | Severity | Status | Reading |
| --- | --- | --- | --- |
| F1 | mandatory | **closed** | `REPORT.md`'s "D283's two signs" now quotes both signs in D283's words. It reads the first as "shown once, on a small scale": R001, the lamp post's divisions before T2 passed (6.24 mm against 1.0 mm), of the same kind as the cabin's and the enclosure's divisions among D283's seven. It concerned one of the two new objects, on one route, as a project setting, before the freeze. Its weight is left to the decision record. It states that the earlier text said "not shown". The reading of the second sign is unchanged in substance and correctly cites this review's section 7. This is what F1 asked for, and it matches `REPAIRS.md` R001 and D283 |
| F2 | advisory | **closed** | `REPAIRS.md` has row R007 (`shared`, `check`): `records/closing.py`'s reading of the session record, corrected twice before `RESERVATION.json` was first committed (`38ba9e95`). `REPORT.md` now says "Seven repairs", and its table and its account of the second sign name R007 |
| F3 | advisory | **closed** | E037's end is corrected to the commit time (05:41:08Z), and the estimate is kept in `corrected_from`. The audit's REQ-017 line 1 is now "met, with a note": it names the entries corrected from the session record and Git, and the minute-precision entries E030–E034. `REPORT.md` states its rounding. The reviewer's effort is entered as E038 (05:43:46Z to 06:00:48Z, the times of REVIEW-RESULTS.json), and the answer as E039 |
| F4 | advisory | **closed in the records; section 10's reading recorded for DECISION.md** | `ATTEMPTS.md` now gives each route's token total without comparative wording and refers to `WORKLOAD.md` for the figures. The claim search's pattern is widened to comparative words about counts and times, and to the reading of a threshold. It holds at `439dc0d5` (rerun above), and `found_and_repaired_before` names F4. `DECISION-RULE.md` is adopted and frozen, so it is left unchanged. Its section 10 is to be read in `DECISION.md` as precision planning only, and the claim search's judgement of that hit already says so. **This disposition is acceptable for an advisory finding**: the text is labelled practice and states no general result, and changing an adopted, frozen rule would need a new freeze and the owner's decision for no change in substance. The decision record should contain that reading |
| F5 | advisory | **closed for this scope; the planted mark is for the pilot** | `RESERVATION.json` `disclosed_uses` names the boundary test's use of the reserved WB-S2 declaration as a target, with REQ-006. The record now also covers R01, R02 and the reviewer's session, and it holds. `records/closing.py` writes the same entry. The suggestion of a planted mark in place of a reserved file is left to the pilot's scope |
| F6 | advisory | **closed** | The three records stay as recorded (evidence is not rewritten). `REPORT.md`'s "Limits" states the provenance of each, and that the reviewer's runs at the candidate reproduce them. The 173 recorded cases against this review's 161 are explained |
| F7 | advisory | **closed** | `REPORT.md`'s "Limits" states that the OntoKin route's `parametric` and `materials` help topics give the car's examples, that they are text and not a code path, and that `REFERENCE-COMPARISON.md` does not mention them. The frozen help text is not changed, which is right |
| F8 | advisory | **recorded for DECISION.md (TASK-031)** | The reading is that "fewer than six of the ten scored variants with an included pair" is a condition of outcomes 5 and 6, as `analyze.py` applies it. It is to be recorded in `DECISION.md`, and the adopted header stays. **Acceptable for an advisory finding**: the script that decides the outcome already applies the intended reading, so no outcome depends on the text, and the adopted rule is not reopened. The decision record should state it |

**New findings:** none.

These additions were checked:

- `LEDGER.json` has R01 and R02 with use `reviewer`, notice N019, and the figures and verdicts of the reviewer's own
  records. `started` is 22, `remaining` 8, and `by_use` is planned 20 and reviewer 2.
- `NOTICES.json` has N018 and N019, announced at 05:42:52Z, before the reviewer started at 05:43:46Z. Their run times
  equal this review's records.
- `ACCOUNT.md` and `REPORT.md` say that 8 of the 30 attempts remain.

Two observations, neither a finding:

- `RESERVATION.json` now reads the reviewer's session record as well. The reservation rule bound the reviewer, not the
  Director's reading of its session.
- The claim search judges every hit in `evidence/review/` as a quotation, which this review's files are.

## Acceptance

**The review accepts.** F1, the only mandatory finding, is closed, and no other mandatory finding is open. F2, F3, F6
and F7 are closed. F4 is closed in the records. Its reading of section 10, and F8's reading of section 11, are to be
recorded in `DECISION.md`, and that disposition is acceptable for advisory findings. F5 is closed for this scope, with
its suggestion left to the pilot.

**What the acceptance covers:** the comparison as frozen in C284-FREEZE-2 and admitted in C284-ADMISSION-2,
unchanged since the first reading (section 4 of [REVIEW.md](REVIEW.md)). The approved versions and held-out tasks are
exactly those listed there. **What it does not cover:**

- It is not the readiness statement, which is `DECISION.md`'s (TASK-031).
- It starts no measured attempt.

The acceptance is to be entered in `ADMISSION.json` by a commit that changes nothing else. This reading does not
make that entry.
