# C285 effort record

REQ-019 and DEC-019. This record counts the effort of running this scope, apart from what an attempt
consumes. The effort of preparing each route is C284's and is cited from
[C284's effort record](../route-comparison-c284/EFFORT.md) in the report; it is not entered here.

## Rule

- An entry is written when its work ends, and not later from memory. Its start and its end in UTC are
  taken from the clock, the session record or a commit (memory-c284-write-effort-times-from-the-clock).
  It names one piece of work, its category and who did it: the Director, a named worker or the reviewer.
- The categories are REQ-019's: `requalification`, `driver-and-scripts`, `run` (the launch check and
  the measured sequence, as wall-clock time of the session), `analysis` (the account, the frozen
  analysis, the breakdown and the report), `review`, and `records-and-administration` (opening, owner
  decisions, task records, integration and closing).
- What an attempt consumes (tokens, tool calls, seconds) is no entry here. It is reported per attempt
  in the account and the breakdown.
- An entry that mixes categories is split, or it names what it mixes in its note.
- Work that failed or was discarded is entered like work that was kept, with its cause in the note.
- An entry whose time was not recorded as it went says so in its note and gives no figure.
- No figure in money is given, and no cost is divided over assumed future tasks.
- `evidence/EFFORT.json` is the canonical list; `records/effort.py render` writes the table below and
  the totals from it.

## Entries

<!-- effort-table:begin -->
| ID | Category | Start (UTC) | End (UTC) | Minutes | Who | Work | Note |
| --- | --- | --- | --- | ---: | --- | --- | --- |
| E001 | records-and-administration | 2026-12-06T18:13:32Z | 2026-12-06T18:20:50Z | 7.3 | Director | Opening: startup report, reading of the TRD, plan and C284's records, task record, the owner's decision on the TRD's broken link, opening commit b2953acb on main under the lease, scope issue 320, worktree and environment (TASK-001, TASK-002) | The owner's instruction arrived at 18:13:32Z (session record); the end is the time of the branch push Corrected from 2026-12-06T18:13:32Z to 2026-12-06T18:25:01Z: The end was written ahead of the clock; 18:20:50Z is the session record's time of the issue and branch push |
| E002 | records-and-administration | 2026-12-06T18:20:50Z | 2026-12-06T18:23:44Z | 2.9 | Director | Kept-client record, baseline of frozen identities, effort record, requirements map with its check, opening record; commit 7ddba316 (TASK-003) | The client's copy itself was made at 18:16:47Z, inside E001 |
| E003 | requalification | 2026-12-06T18:23:44Z | 2026-12-06T18:31:36Z | 7.9 | Director | Freeze check, three unit suites (and the analysis suite at 47eb65db in a scratch worktree), the scorer's named tests, the 20 practice references with the comparison script, the planted-mark boundary test, REQUALIFICATION.md (TASK-004 to TASK-006) | Start: the freeze check's start; end: the session record's time after the push of b92bc5e3 |
| E004 | driver-and-scripts | 2026-12-06T18:31:36Z | 2026-12-06T18:40:43Z | 9.1 | Director | The driver run_sequence.py (ledger, preflight, launch, stops, resume, launch check), its 29 tests with stand-in runner and freeze check, the real freeze check and the real runner with the scripted client, two mutation checks, DRIVER-TESTS.json (TASK-007) | Start: the end of E003; end: the clock at this entry |
| E005 | driver-and-scripts | 2026-12-06T18:40:43Z | 2026-12-06T18:43:27Z | 2.7 | Director | The cost breakdown: BREAKDOWN-SPEC.md, checks/breakdown.py, its run on the 20 practice attempts (one correction: the refusal field), BREAKDOWN-PRACTICE.json (TASK-008) | Start: the end of E004; end: the clock at this entry |
| E006 | driver-and-scripts | 2026-12-06T18:43:27Z | 2026-12-06T18:46:21Z | 2.9 | Director | The account (checks/account.py, copied from C284's and adapted) on the 20 practice attempts against C284's ATTEMPTS.json, two negative runs, the analysis rehearsal (checks/rehearse_analysis.py) on three ledgers (TASK-009) | Start: the commit of TASK-008 (session record); end: the clock at this entry Corrected from 2026-12-06T18:42:58Z to 2026-12-06T18:46:21Z: The start was written ahead of the record; 18:43:27Z is E005's end and the commit time of c58b3970 |
| E007 | records-and-administration | 2026-12-06T18:46:21Z | 2026-12-06T18:48:06Z | 1.8 | Director | FOLLOW-UPS.md: LR's six rows with the rule's section 11 in its own words, the two divergences in plain words (outcome 5 with Blender/Python cheaper; outcome 6), LR's sketch; the check of 18 quotations (TASK-010) | Start: the end of E006; end: the clock at this entry |
| E008 | records-and-administration | 2026-12-06T18:48:06Z | 2026-12-06T18:55:28Z | 7.4 | Director | The owner's three decisions in one message (asked 18:48:57Z, answered 18:54:09Z): OWNER-DECISIONS.md from the session record, the platform entered in FREEZE-CHANGES.json, the decision in FOLLOW-UPS.md, the freeze and admission checks after the entry (TASK-011) | Start: the end of E007; the wait for the owner's answer, 5 min 12 s, is inside this entry; end: the clock at this entry |
| E009 | records-and-administration | 2026-12-06T18:55:28Z | 2026-12-06T19:04:39Z | 9.2 | Director | The reservation record (records/reservation.py, its notes, RESERVATION.json; the one hit traced to a REPL's read in LR's session, which gave the model 0 characters), the ledger's creation, MEASURED-ATTEMPTS.md, the check of the preceding commits (TASK-012) | Start: the end of E008; end: the clock at this entry |
| E010 | run | 2026-12-06T19:04:39Z | 2026-12-06T19:06:22Z | 1.7 | Director | The launch check: two dry runs, two practice attempts through the driver, the usage window read from the app's card, LAUNCH-CHECK.json and USAGE-WINDOW.json (TASK-013, first part of TASK-014) | Start: the end of E009; end: the clock at this entry |
| E011 | records-and-administration | 2026-12-06T22:15:52Z | 2026-12-06T22:19:29Z | 3.6 | Director | TASK-014: usage credits off: the readings, the owner's answers, the reservation record made again | times from the session record and the clock |
| E012 | run | 2026-12-06T22:19:39Z | 2026-12-06T22:48:53Z | 29.2 | Director | TASK-015: the 60 measured attempts by the driver, from the freeze check before the first launch to the freeze check after the last | times from the ledger |
| E013 | analysis | 2026-12-06T22:48:57Z | 2026-12-06T22:52:28Z | 3.5 | Director | TASK-016 to TASK-018: after-run freeze records, account, contamination search and its correction, frozen analysis, breakdown, table, archive; ATTEMPTS.md and OUTCOME.md | times from the session record and the clock |
| E014 | records-and-administration | 2026-12-06T21:56:44Z | 2026-12-06T22:00:28Z | 3.7 | Director | TASK-014: the owner's answers to the notice recorded, the usage card read, blocker B001 (commits 12ac3402, ef35dea9, 92496bbd), two further readings | Written late (the entry was added at 22:53:33Z), from the session record and the commit times; the start is the owner's answer |
| E015 | analysis | 2026-12-06T22:53:33Z | 2026-12-06T22:55:30Z | 1.9 | Director | TASK-019 and TASK-020: the effort record's citation of C284, REPORT.md, the claim search with its judgements, README.md | times from the clock |
| E016 | review | 2026-12-06T22:55:33Z | 2026-12-06T22:56:14Z | 0.7 | Director | TASK-021: the reviewer's brief completed and the reviewer started | times from the commit cc16ae1c and the session record |
| E017 | review | 2026-12-06T22:56:14Z | 2026-12-06T23:09:34Z | 13.3 | reviewer | TASK-021: the separate review's first reading of cc16ae1c (commit 262123a2) | times from the session record and the commit; a subagent in its own worktree and environment |
| E018 | analysis | 2026-12-06T22:56:18Z | 2026-12-06T22:58:45Z | 2.5 | Director | TASK-020 and TASK-023: report corrections from the requirements audit, and the audit's script (a4bc8694) | mixes records-and-administration (the audit); times from the session record and the commit |
| E019 | records-and-administration | 2026-12-06T22:58:45Z | 2026-12-06T23:01:26Z | 2.7 | Director | TASK-023: the decision record's draft; the focused tests of the tools added after the driver (6f2a232b) | mixes driver-and-scripts (the tests); times from the commits and the clock |
| E020 | records-and-administration | 2026-12-06T23:01:41Z | 2026-12-06T23:04:41Z | 3.0 | Director | TASK-022: a clean detached worktree with its environment, the routine driver started, the freeze, admission, documentation, workflow and focused checks, main's documentation check | checks are no category of REQ-019 and are entered here; the driver's own run time is no entry; times from the session record |
| E021 | review | 2026-12-06T23:10:01Z | 2026-12-06T23:14:35Z | 4.6 | Director | TASK-021: the review merged, F1 checked, the answers to F1 to F8 (55b1cff1), the further reading requested | times from the session record and the commits |
| E022 | records-and-administration | 2026-12-06T23:14:45Z | 2026-12-06T23:15:38Z | 0.9 | Director | TASK-022: the checks record's script | times from the session record and the clock |
| E023 | review | 2026-12-06T23:14:35Z | 2026-12-06T23:17:40Z | 3.1 | reviewer | TASK-021: the further reading of 55b1cff1 (commit 6fe382a8) | times from the session record and the commit |
| E024 | review | 2026-12-06T23:17:40Z | 2026-12-06T23:18:20Z | 0.7 | Director | TASK-021: the further reading merged, N1 answered, the answers completed (0c89f18a) | times from the commits |
| E025 | records-and-administration | 2026-12-06T23:18:22Z | 2026-12-06T23:21:21Z | 3.0 | Director | TASK-021 to TASK-023: TASK-021 closed in the task record, the decision record's review section and unmet lines, the quick checks at ca5a3e04, the PR's description drafted | mixes review (the record of its close); times from the commits and the session record |
| E026 | records-and-administration | 2026-12-06T23:40:45Z | 2026-12-06T23:43:17Z | 2.5 | Director | TASK-022 and TASK-023: the driver's result read, the checks record with the comparison by test ID and main's head for the documents step, the audit's verdicts, the decision record completed, the quick checks at 88cc7019 (88cc7019, a7b8524c) | from 23:21:21Z to 23:40:45Z the scope waited for the driver, no entry; times from the session record and the commits |
| E027 | records-and-administration | 2026-12-06T23:43:17Z | 2026-12-06T23:44:22Z | 1.1 | Director | TASK-024: PR321 opened and bound, the lease c3247d5d, the merge a2666e4a against the head, readback and the resulting main's checks | times from the commits and the session record (the next task began at 23:44:22Z) |
| E028 | records-and-administration | 2026-12-06T23:44:22Z | 2026-12-06T23:46:25Z | 2.0 | Director | TASK-025: the branches and worktrees resolved, INTEGRATION.json, STATUS, CURRENT, README, the audit's last verdicts, SESSION.md, the task record closed | times from the session record and the clock; the closing commit and the issue's closing follow within minutes |

Totals in minutes, by category (computed from the entries):

| requalification | driver-and-scripts | run | analysis | review | records-and-administration | All |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 7.9 | 14.7 | 30.9 | 7.9 | 22.4 | 51.1 | 134.9 |
<!-- effort-table:end -->

## Beside C284's preparation of each route

This scope prepared neither route. The preparation is C284's, in [C284's effort record](../route-comparison-c284/EFFORT.md)
(its totals in minutes, from its entries): the OntoKin route 7.0 (preparation of one object), the Blender/Python route
8.0 (4.6 reusable tooling, 3.4 preparation of one object), and 245.4 shared by both (94.8 reusable tooling, 8.4
preparation of one object, 13.0 effort of attempts, 129.2 review, records and administration). C284's categories are
not this record's; the figures are cited, not added together, and no ratio between them is drawn.

## Time that is no entry

From 19:06:42Z (the notice) to 21:56:44Z the scope waited for the owner's answer, and from 22:00:28Z to 22:15:52Z for
usage credits to be switched off; the session did no work of the scope in those spans, and they are entered nowhere.
The work between them is E014, and what followed is E011.
