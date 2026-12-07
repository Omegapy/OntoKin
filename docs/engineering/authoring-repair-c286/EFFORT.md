# C286 effort record

REQ-015 ("the effort stays in proportion to a scope of two working days") and TASK-002. This record
counts the effort of running this scope, apart from what a model attempt consumes.

## Rule

- An entry is written when its work ends, and not later from memory. Its start and its end in UTC are
  taken from the clock, the session record or a commit. It names one piece of work, its category and
  who did it: the Director, a named worker or the reviewer.
- The categories are:
  - `specification`: the specification's entry of 0.3 and its corrections;
  - `implementation`: the interface's code and its tests (TASK-004 to TASK-013);
  - `programs`: the scripted references, the replay of the car's exercises, the runner, the sequence
    script and the breakdown for 0.3 (TASK-014 to TASK-016);
  - `run`: the development round, the routine driver and the after-measurement, as wall-clock time
    of the session;
  - `analysis`: the baseline, the before figures, the before-and-after record and the exit measure;
  - `review`: the separate review and the corrections it asks for;
  - `records-and-administration`: opening, owner decisions, task records, integration and closing.
- What an attempt consumes (tokens, tool calls, seconds) is no entry here. It is reported per attempt
  in the scope's ledger and breakdown.
- An entry that mixes categories is split, or it names what it mixes in its note. Work of a worker
  that runs beside the Director's is entered as its own entry; the two may overlap in time.
- Work that failed or was discarded is entered like work that was kept, with its cause in the note.
- An entry whose time was not recorded as it went says so in its note and gives no figure.
- No figure in money is given, and no cost is divided over assumed future tasks.
- `evidence/EFFORT.json` is the canonical list; `records/effort.py render` writes the table below and
  the totals from it.

## Entries

<!-- effort-table:begin -->
| ID | Category | Start (UTC) | End (UTC) | Minutes | Who | Work | Note |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| E001 | records-and-administration | 2026-12-07T04:16:23Z | 2026-12-07T04:21:55Z | 5.5 | Director | Opening: starting state, task record, opening commit d7f68104 on main under the lease, scope issue 322, worktree and environment with the doctor (TASK-001) | Start: the owner's instruction (session record); end: the start of the baseline worker (session record) |
| E002 | analysis | 2026-12-07T04:21:55Z | 2026-12-07T04:32:12Z | 10.3 | baseline worker (a general-purpose subagent of the Director's session, same model) | BASELINE.json, BEFORE.json, REQUIREMENTS-MAP.json with records/requirements_map.py and its tests, and the four producing scripts (TASK-002) | Mixes records (the requirements map) with analysis. Start: the worker's launch; end: launch plus its recorded duration of 616.7 s (session record). Ran beside E003 |
| E003 | specification | 2026-12-07T04:21:55Z | 2026-12-07T04:29:48Z | 7.9 | Director | The section Version 0.3 of the interface specification and its dated Changes entry; commit c0899160, pushed (TASK-003) | End: the commit time |
| E004 | implementation | 2026-12-07T04:34:20Z | 2026-12-07T05:05:24Z | 31.1 | Director | TASK-004 to TASK-009: identifier and listings, part bounds, the design view, the component view, several parts in one change, the lean tool set; commits d974cbd5 to 32f19798, pushed | Mixes in three specification clarifications made before their code (bd0ed557, 748b554f, 02ad9c60: a few minutes each, not timed apart) and the analysis records BOUNDS.json and TOOLS.json. Start: the records commit e7e31f68; end: the clock after the push of 32f19798 |
| E005 | implementation | 2026-12-07T05:05:24Z | 2026-12-07T05:47:30Z | 42.1 | Director | TASK-010 to TASK-012 and the adapter's next steps under D1: fitted pages and short cursors, short change results with bounds and literal_form, help examples from the open project, the user guide; commits 9c635a0f to 8a56ca63, pushed | Mixes in two specification entries made before their code (9c635a0f, 1341aed3) and the new protocol cases of the changing operations. Start: the end of E004; end: the clock after the push of 8a56ca63 |
| E006 | programs | 2026-12-07T05:47:30Z | 2026-12-07T06:38:06Z | 50.6 | Director | TASK-013 to TASK-016: the check programs, the runner, the sequence script and the breakdown kinds; the focused subset with the pinned Blender (two runs), the protocol cases counted, the twenty references, the car's five exercises, the runner record; three parametric tests made to follow 0.3; commits a47b1a68 and add88b89 | Machine time of the focused runs (about 24 minutes each) overlaps the work. Start: the end of E005; end: the clock before the commit of the evidence |
| E007 | records-and-administration | 2026-12-07T13:51:46Z | 2026-12-07T13:52:39Z | 0.9 | Director | TASK-017: the owner's answer recorded word for word from the session record; OWNER-DECISIONS.md, evidence/AUTHORIZATION.json and the task record; commit 539dd832, pushed | The question was asked at 06:38:37Z, just after E006; the wait for the answer is no work and has no entry. End: the commit time |
| E008 | run | 2026-12-07T13:52:39Z | 2026-12-07T13:55:12Z | 2.5 | Director | TASK-018: the ledger initialized outside the checkout, the notice to the owner, and the round D01 to D10, the ten practice cases once at 539dd832 | End: the end of D10 in the ledger |
| E009 | analysis | 2026-12-07T13:55:12Z | 2026-12-07T13:58:28Z | 3.3 | Director | TASK-018: the round's records read with the breakdown (breakdown-development-1.json); four repairs, each tied to a request that the round spent | End: the session record's first message on the repairs |
| E010 | specification | 2026-12-07T13:58:28Z | 2026-12-07T13:59:00Z | 0.5 | Director | TASK-018: specification D11, items 1 to 4, with its Changes entry; commit 05f87b80, before the code | End: the commit time |
| E011 | implementation | 2026-12-07T13:59:00Z | 2026-12-07T14:18:58Z | 20.0 | Director | TASK-018: D11's code and tests (commit 5f1cc404), the first draft of checks/development_record.py, then the focused subset at 5f1cc404 waited on through its interface and parametric steps | Machine time of the focused run (from 14:00:53Z) fills most of the entry; the render steps went on into E014. End: the notice of the further attempts (session record) |
| E012 | run | 2026-12-07T14:18:58Z | 2026-12-07T14:19:28Z | 0.5 | Director | TASK-018: the notice to the owner and D11, D12: WB-P4 and LP-P4 again at 5f1cc404 | End: the session record's message on their result |
| E013 | specification | 2026-12-07T14:19:28Z | 2026-12-07T14:20:38Z | 1.2 | Director | TASK-018: D11 and D12 read; D11 amended (item 4 without design, item 5 the new part's bindings), commit a115132e, before the code | Mixes in the reading of the two attempts (analysis). End: the commit time |
| E014 | implementation | 2026-12-07T14:20:38Z | 2026-12-07T14:24:13Z | 3.6 | Director | TASK-018: the amendment's code, tests, help and regenerated documents; commit 7ecd03ab, pushed with a115132e | End: the notice of D13 and D14 (session record) |
| E015 | run | 2026-12-07T14:24:13Z | 2026-12-07T14:24:57Z | 0.7 | Director | TASK-018: the notice to the owner and D13, D14: WB-P4 and LP-P4 again at 7ecd03ab | End: the session record's message on their result |
| E016 | analysis | 2026-12-07T14:24:57Z | 2026-12-07T14:50:56Z | 26.0 | Director | TASK-018: the development record (checks/development_record.py, DEVELOPMENT.json, DEVELOPMENT-ROUND.md), the focused subset at 7ecd03ab and its record, the task and session records; and the preparation of TASK-019 (checks/candidate_record.py, checks/checks_record.py, the clean worktree c286-checks and its environment) | Mixes in records and programs. Machine time of the focused run (14:26Z to 14:51Z) overlaps the work. End: the clock before the commit |
| E017 | records-and-administration | 2026-12-07T14:51:25Z | 2026-12-07T15:31:35Z | 40.2 | Director | TASK-019: the notice, the routine driver and the other checks on edc05a91 in the clean worktree c286-checks, CANDIDATE.json (checks/candidate_record.py) and CHECKS.json (checks/checks_record.py) compared with main's recorded run; meanwhile records/before_after.py (TASK-021) and records/archive.py (TASK-020) written and tried | Checks are no category of their own and are entered here, as C285 did; mixes in programs. The driver's own run time (14:51Z to 15:31Z) is no entry; the work beside it is. End: the clock before the commit |
| E018 | run | 2026-12-07T15:32:03Z | 2026-12-07T15:37:27Z | 5.4 | Director | TASK-020: the notice to the owner and the first after-measurement, A01 to A30, on edc05a91, followed and nothing else done meanwhile | End: the sequence script's finish file |
| E019 | analysis | 2026-12-07T15:37:27Z | 2026-12-07T15:46:00Z | 8.6 | Director | TASK-020 and TASK-021: the archive and the ledger's copy, the first round's after and exit records (missed on construction), the reading of the six construction attempts, and the first round's records as a development measurement | Mixes in records. End: the clock before the commit |
| E020 | specification | 2026-12-07T15:46:02Z | 2026-12-07T15:47:04Z | 1.0 | Director | TASK-021: section D12 of the specification and its entry under Changes | Its design was read from the construction attempts within E019. End: the commit e0a8da8d |
| E021 | implementation | 2026-12-07T15:47:04Z | 2026-12-07T16:01:45Z | 14.7 | Director | TASK-021: the code of D12 in ontokin/authoring, its tests (tests/test_authoring_exit_repairs.py), the card regenerated, and the 217 authoring tests run | The tests' machine time (about 12 minutes) is inside the entry. End: the commit de223570 |
| E022 | run | 2026-12-07T16:02:04Z | 2026-12-07T16:02:32Z | 0.5 | Director | TASK-021: the notice to the owner and D15, D16: WB-P1 and LP-P1 again at de223570 | End: the sequence script's finish file |
| E023 | analysis | 2026-12-07T16:02:32Z | 2026-12-07T16:06:00Z | 3.5 | Director | TASK-021: D15 and D16 read, the development record and DEVELOPMENT-ROUND.md updated | End: the clock before the commit |
| E024 | records-and-administration | 2026-12-07T16:05:06Z | 2026-12-07T16:48:01Z | 42.9 | Director | TASK-021: the notice, the routine driver and the other checks on the new candidate 39f57ea6 in the clean worktree, the focused subset at its code in the work checkout, and CANDIDATE.json, CHECKS.json and FOCUSED-CANDIDATE.json | Checks are no category of their own and are entered here, as C285 did. The driver's own run time (16:05Z to 16:47Z) is no entry; the work beside it is. End: the clock before the commit |
| E025 | run | 2026-12-07T16:48:15Z | 2026-12-07T16:53:18Z | 5.0 | Director | TASK-021: the notice to the owner and the second after-measurement, B01 to B30, on 39f57ea6, followed and nothing else done meanwhile | End: the sequence script's finish file |
| E026 | analysis | 2026-12-07T16:53:18Z | 2026-12-07T16:55:53Z | 2.6 | Director | TASK-021: the archive of 76 attempt directories and the ledger's copy, the breakdown of the second round, AFTER.json and EXIT-MEASURE.json (met on all five kinds), BEFORE-AND-AFTER.md and the attempts list | Mixes in records. End: the clock before the commit |
| E027 | review | 2026-12-07T16:55:53Z | 2026-12-07T16:59:25Z | 3.5 | Director | TASK-022: the reviewer's brief from the plan's DEC-014 and REQ-015 and the places of the raw records, the notice to the owner in a message of its own, and the launch of the reviewer | End: the session record's call that launched the reviewer, after the notice |
| E028 | review | 2026-12-07T16:59:25Z | 2026-12-07T17:27:42Z | 28.3 | Reviewer | TASK-022: the separate review in one reading at 1e2e711e, in its own worktree and environment: the specification against the code and tests, the focused tests, the recomputation of both rounds two ways, the rescoring of 76 attempts, the integrity of the records and the claims; REVIEW.md and REVIEW-RESULTS.json (74476fb6) | A subagent with fresh context; it started no model attempt. End: its commit |
| E029 | records-and-administration | 2026-12-07T16:59:25Z | 2026-12-07T17:27:55Z | 28.5 | Director | TASK-023 prepared while the review ran: records/audit.py with the verdicts of the 59 acceptance lines, DECISION.md drafted without the review's parts, and TASK-024's records read | Overlaps E028; different worker. End: the wait for the reviewer's commit |
| E030 | review | 2026-12-07T17:27:55Z | 2026-12-07T17:31:01Z | 3.1 | Director | TASK-022: the review read; F1 and F3 corrected by two test files, F2 by the statement beside the figures, F6 in the recompute section; commit d93b9638, pushed | End: the notice of the checks on the final candidate (session record) |
| E031 | records-and-administration | 2026-12-07T17:31:01Z | 2026-12-07T18:14:30Z | 43.5 | Director | TASK-022 and TASK-023: the notice and the checks on the final candidate d93b9638 (the routine driver in the clean worktree and the checks beside it), RESPONSE.md, the measured candidate's checks kept as CHECKS-MEASURED.json, checks_record.py's --intermittent, CHECKS.json, PROTOCOL-CASES-FINAL.json, the audit's verdicts and DECISION.md | Checks are no category of their own and are entered here, as C285 did. The driver's own run time (17:31Z to 18:12Z) is no entry; the work beside it is. End: the clock before the commit |
| E032 | review | 2026-12-07T17:42:46Z | 2026-12-07T17:45:51Z | 3.1 | Reviewer | TASK-022: the further reading of what F1 and F2 changed, at 45ee85aa; REREAD.md (1b80cdec): both closed, accepted; F8 and F9 advisory | Overlaps E031; different worker. Start: the session record's message to the reviewer. End: its commit |
| E033 | records-and-administration | 2026-12-07T18:14:30Z | 2026-12-07T18:20:31Z | 6.0 | Director | TASK-024: the lease and the merge of PR323 with its readback, the checks of the resulting main, the branches and worktrees, the scope issue, INTEGRATION.json and the closing records | Start: E031's end. End: the clock before the closing commit |

Totals in minutes, by category (computed from the entries):

| specification | implementation | programs | run | analysis | review | records-and-administration | All |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 10.6 | 111.5 | 50.6 | 14.6 | 54.3 | 38.0 | 167.5 | 447.1 |
<!-- effort-table:end -->
