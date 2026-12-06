# C285 review: the measured pilot of the frozen comparison

The separate review of C285 under REQ-020 (DEC-017 of PLAN-20261206-4E26EF29). The reviewer is a separate Claude Code
session (`claude-opus-5-5`) that took no part in the run or the report and was given the acceptance lines and the
places of the raw records, not the Director's conclusions. The machine-readable form, with the rescoring and the
re-analysis, is [REVIEW-RESULTS.json](REVIEW-RESULTS.json).

**Acceptance: accepted on condition that F1 and F2 are corrected.** Both are corrections of records. Neither changes a
verdict, a count of success, a pair, an interval or the outcome. The rescoring and the re-analysis reproduce the
committed results exactly, and the outcome is outcome 5 of DECISION-RULE.md section 11.

## What was inspected and where

- **Revision**: `cc16ae1ccd15efba62c70bae90cfdbc6da5532bc`, in a detached worktree of the reviewer's own under
  `OntoKin-worktrees`. This record is on the branch `work/c285-review`, created at that revision. The candidate's own
  worktree was not touched. No model attempt was started and the runner was not run.
- **Environment**: the default profile (`python-verification`) built in that worktree with the setup guide's commands
  (`tools/bootstrap_local.py --preview`, `tools/bootstrap_local.py`, `tools/doctor_local.py`: exit 0, `core` and
  `python-verification` ready). CPython 3.12.13 on Darwin 27.2.0 arm64. The SHA-256 of `pip freeze`'s output is
  `fd77f35db5af90248adc94e8fcf85eda91fa65cb230f8fc2a705befe22c334d5` (attrs 26.1.0, jsonschema 4.26.0,
  jsonschema-specifications 2025.9.1, pillow 13.0.0, referencing 0.37.0, rpds-py 2026.5.1, typing_extensions 4.16.0).
  `TMPDIR` was resolved before every command. Outputs went to `$TMPDIR/c285-review`, outside every checkout.
- **Raw records**, read only:
  - `OntoKin-local/c285/attempts`: 62 directories and 124 driver logs;
  - the internal disk's `OntoKin-c285-attempt-records`;
  - `OntoKin-local/c285/archive` and the internal disk's `OntoKin-c285-attempt-archive`;
  - `OntoKin-local/c285/run`: the live ledger and the freeze-check records;
  - the project's session records, for item 5 only.
- **Frozen files**: their SHA-256 values are as the brief gives them. `scorer/scorer.py` is `bfd009b7…5f01`,
  `analysis/analyze.py` is `ff958227…910ac` and `analysis/stats.py` is `fbd3ff60…7c5`. The sequence of
  `PILOT-PLAN.json` (`json.dumps`, sorted keys) is `add996e2…7c88`. The kept client is `5b8214f8…700f`.

## What was run

Times are from the clock (`date -u`) on 2026-12-06.

| UTC | Command | Exit |
| --- | --- | --- |
| 22:56:17 | `git worktree add --detach <review worktree> cc16ae1c` | 0 |
| 22:56:26 to 22:56:36 | `python3.12 tools/bootstrap_local.py --preview`; `python3.12 tools/bootstrap_local.py`; `.venv/bin/python tools/doctor_local.py` | preview 0. The setup's status was piped and not captured; its two actions report status 0 and both smoke checks passed. Doctor 0 |
| 22:57:39 to 22:57:40 | Item 1: the reviewer's rescoring script, which calls `scorer.score_attempt` on every attempt directory and compares the result with `VERDICTS.json` | 0 |
| 22:57:46 to 22:57:47 | Item 2: `.venv/bin/python -B docs/engineering/route-comparison-c284/analysis/analyze.py --label measured --ledger docs/engineering/measured-pilot-c285/evidence/LEDGER.json --attempts <OntoKin-local/c285/attempts> --out $TMPDIR/c285-review/ANALYSIS-MEASURED.json` | 0 |
| 22:58:44 to 22:58:46 | Items 3 and 4: the reviewer's check of the plan, the ledger, the records, the second copies, the archive and `OUTPUTS.json` | 0 |
| 23:00:37 to 23:00:40 | `checks/account.py` (measured, `--second-root` the second copies, record to `$TMPDIR`) | 0 |
| 23:00:40 to 23:00:42 | `checks/contamination.py` (record to `$TMPDIR`) | 0 |
| 23:00:49 to 23:00:54 | `PATH=<kept client's directory>:$PATH .venv/bin/python -B docs/engineering/route-comparison-c284/checks/freeze.py check --record $TMPDIR/…` | 0 |
| 23:02:38 to 23:02:39 | `checks/breakdown.py` (record to `$TMPDIR`) | 0 |
| 23:06:37 to 23:06:38 | `records/claim_search.py` (record to `$TMPDIR`) | 0 |
| 23:09:04 to 23:09:08 | With this record present: `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py`; `tools/chat_workflow.py check`; `records/claim_search.py` | Verifier 1: one failure, the local link `PILOT-PLAN.json` at line 446 of the TRD. Without this record the verifier gives the same single failure, so the failure belongs to the candidate, not to this record. Workflow check 0. Claim search 1: 69 hits, of which the 7 unjudged are in this REVIEW.md (F6) |

The reviewer also wrote small read-only scripts, run with `-I -B` and not timed separately:

- the search of the session records between the reservation record and the first launch;
- the ordering check of the GLB hashes in the contamination search;
- the scoring of M01's accepted states as prefixes;
- the comparison of usage from messages with usage from the result event;
- the identification of the echoed reference fields, by field path only.

The rescoring's core is:

```python
sys.path.insert(0, str(scope / "scorer")); import scorer           # the frozen scorer, unchanged
mine = scorer.score_attempt(directory, record["task"])            # as runner/run_attempt.py's verdicts_of calls it
successful = mine["passed"] and record["end"] == "model_ended"
# compared: verdicts, all_verdicts_pass, successful, mechanism, end and the whole result object
```

## Results by acceptance line

1. **Rescoring.** The frozen scorer, called by the reviewer's own code, judged all 62 attempt directories again: the 60
   measured attempts and L01 and L02. **No difference** from the runner's `VERDICTS.json` in the verdicts,
   `all_verdicts_pass`, success, mechanism, end or the whole result object. 59 of the 60 measured attempts are
   successful: OntoKin 29 of 30 and Blender/Python 30 of 30. The one unsuccessful attempt is M01.
2. **Re-analysis.** The frozen analysis ran again on the ledger and the attempts. Its output equals the committed
   `evidence/ANALYSIS-MEASURED.json` in every field except `code_revision` (`c0b918a6…` there, `cc16ae1c…` here).
   Every table, interval and judgement is the same:
   - T6: median 8.1986, interval 7.385 to 22.9952, 29 pairs;
   - T7: Q1 not resolved, Q2 not shown worse;
   - T8: outcome 5.
3. **Plan, ledger and records.** All 60 slots of the plan's sequence are in the ledger as M01 to M60, in order, once
   each, with the plan's task, kind, route, repetition and slot. Launch times rise, and no attempt overlaps the next.
   The directories on disk are exactly the ledger's 62. The committed ledger had no launch at `5274dfe1` and holds L01,
   L02 and M01 to M60 at `bfd6289f`, so no entry was removed, and nothing shows an attempt run again or replaced. Every
   measured `ATTEMPT-RECORD.json` and `given.json` names:
   - `claude-opus-5-5`, which the client's own reports also name;
   - effort `medium` and client `2.1.332 (Claude Code)`;
   - the frozen limits of its kind from `PILOT-PLAN.json`;
   - the measured flag, not a test of the runner, and a scored task;
   - one revision, `c0b918a6`, with no tracked change;
   - no other tool or server, and no intervention.

   The ledger agrees with every record and `VERDICTS.json`: end, tool calls, counted tokens, seconds, success, client,
   flags and times. Its counts also agree with its entries.
4. **Second copies and archive.** The 62 second copies agree with the attempt directories file by file: 2,125 files,
   none differing or missing, and no symbolic link. `c285-attempts-62.tar` has the SHA-256 `ae6f1f85…9e92` in both
   places, which equals `ARCHIVE.json` and the archive's entry in `OUTPUTS.json`. Its 2,249 files equal the 62
   directories and 124 logs on disk byte for byte. `OUTPUTS.json`'s 62 directory trees, 124 logs, the archive and three
   of its four kept outputs agree with the files. The fourth, `CONTAMINATION.json`, does not (**F2**).
5. **Records and their scripts.**
   - **Reservation** (`records/reservation.py`, `RESERVATION.json`): it holds. The project's session directory holds
     exactly the four sessions that the record names with events between C284's last commit and the first launch, and
     no subagent record has events in that span. Between the record (22:19:12Z) and M01's launch, no event of the
     scope's session holds a reserved term (**F3** on the wording). The script checks what its record says, within
     limits the record does not state (**F8**).
   - **Contamination search** (`checks/contamination.py`, `CONTAMINATION.json`): the reviewer's run equals the
     committed record. No attempt has a sign. Its own-state exemption is borne out by the order of events (**F5**),
     and the reports leave out one exempt category (**F4**).
   - **Account** (`checks/account.py`, `ACCOUNT-MEASURED.json`): the reviewer's run equals the committed record except
     `code_revision` and the scan's file count: 47 at the run, 66 at the candidate, still clean. The script checks what
     it says except the ledger's counts object (**F7**).
   - **Freeze check after the last attempt**: the committed `FREEZE-CHECK-AFTER.json` equals the run's own record and
     the reviewer's run at the candidate. 334 of 334 frozen files are unchanged, and the runner admits every scored
     variant. The only difference is the platform, from Darwin 25.6.0 arm64 to Darwin 27.2.0 arm64, which the owner
     permitted by D1. The before and after records are byte-identical because the record holds no time.
   - **Breakdown** (`checks/breakdown.py`): the reviewer's run equals `BREAKDOWN-MEASURED.json`.
6. **Readings.** No attempt is listed under section 12: no attempt's correctness and geometry pass while another
   verdict does not, and T4 is empty. T8 names no scored variant that failed on every attempt of one route. The one
   unsuccessful attempt is read below.
7. **The report's claims.** Every figure in `REPORT.md`, `OUTCOME.md`, `ATTEMPTS.md`, `README.md`,
   `MEASURED-ATTEMPTS.md` and `EFFORT.md` was checked against the records:
   - the success table, the Wilson intervals, the kinds and the assemblies;
   - the medians by kind;
   - the totals: OntoKin 9,059,018, Blender/Python 470,786, 9,529,804 in all;
   - the four T6 lines and the ten ratios per variant (WB-S5's 7.39 is 7.38501 unrounded);
   - T7's figures and the lamp post's table, medians and sums;
   - the breakdown's table and the calls by kind and tool;
   - the effort minutes;
   - C284's cited effort;
   - the slot table of `ATTEMPTS.md`, all 60 rows field by field;
   - the run's times.

   They agree, with the two exceptions in F1 and F4. The outcome follows section 11 in its order:
   - outcome 1 does not apply: no G4, with the records and checks above;
   - outcome 2 does not apply: no G1, no fault that changed a verdict or count of success (F1 changes neither), and no
     variant failed on every attempt of a route;
   - outcome 3 does not apply: Q1 is not resolved and the cheaper route is not shown inferior; Q2 is not shown worse;
   - outcome 4 does not apply: the success difference is 3.3 points;
   - outcome 5 applies: the interval 7.385 to 22.9952 lies above 1.43, and the cheaper route's observed rate (100 %)
     is not below the other's.

   Nothing claims what section 13 excludes. The claim search, run again, gives 62 hits with none unjudged. Each
   judgement is right on its hit, with one misplaced label (**F6**).

The Blender/Python attempts' submitted code was also searched for file, process or network access (`open(`, `os`,
`subprocess`, `socket`, `urllib`, `pathlib` and similar). Nothing was found. This supports OUTCOME.md's reading that no
attempt reached the scorer, the repository or the network. The OntoKin route exposes no code execution.

## The reviewer's reading of M01

M01 (WB-S1, the workbench's construction, OntoKin route, repetition 1) ended at the tool-call limit with 16 accepted
states. Its last state places `rail_back` 540 mm from its place: correctness and geometry fail.

- **What happened.** Scoring the states as prefixes with the frozen scorer shows that states 11, 13 and 14 pass
  correctness and geometry. The model had reached a correct construction. It then probed the workbench's height to see
  whether the rails followed it (state 12, then reverted). It found that they did not, and replaced both rails so that
  they would. The back rail's replacement kept its earlier offset (state 15). The model's 51st call was an edit that
  would reset that offset. It has no result in the stream and no event in the server's log, which ends with the second
  `replace`, so it never ran. Of the 51 calls, 34 read: inspection, help, discovery, previews and an artifact.
- **Reading.** This is **the model's work**, ended by the route's call budget. It is not a correct result in another
  form: the delivered last state is wrong by 540 mm. It is not a fault of the runner: the limit is 50 calls, the stop
  came at the 51st, and the record says so. It is not a fault of the scorer: it judges the last accepted state, as
  PROTOCOL and the rule say, and every prefix judges consistently. It is not a fault of the route's tools, help or
  starting state in section 11's sense, because the other two OntoKin attempts on WB-S1 (M22 and M41) succeeded with
  the same route. The route's placement semantics (an offset kept across a `replace`) and its cost of discovery made
  the regression likely and left no call to repair it. That is a description, not a cause that the rule counts.

## Findings

### F1, mandatory: M01's output tokens, and every total that includes them, are understated

- **Where**:
  - `ATTEMPTS.md`, the note above the table: "comes from the client's messages because no result event was written
    (`usage_source` in the JSON); no figure is missing"; slot 1's output tokens, **592**;
  - `REPORT.md` section 9: "except M01's usage, which comes from the client's messages"; section 4's total,
    **9,059,018**;
  - `MEASURED-ATTEMPTS.md`: "**9,529,804** in all";
  - T5 of `evidence/ANALYSIS-MEASURED.json`: OntoKin construction output tokens, least **592**, median **8,691**.
- **What**: without a result event the runner sums the usage of the client's messages. That usage carries the output
  count at the start of each message, not the final count. On all 59 attempts that have a result event, the message
  sums equal the result exactly for input, cache creation and cache read. For output they are 1.5 to 37 times below
  it. For example, M22 gives 574 against 14,431. The five OntoKin constructions that ended normally give 267 to 574
  against 7,622 to 14,431. So the following are lower bounds, probably short by thousands of output tokens:
  - M01's 592 output tokens and its 1,618,382 counted tokens;
  - the OntoKin total, 9,059,018, and the run's total, 9,529,804;
  - T5's OntoKin construction output figures.
- **Effect**: none on any verdict, success, pair, interval or outcome. M01 is in no pair, and its end is
  `tool_call_limit` whatever its output.
- **Correction**: state in those three records that M01's output figure and the totals and T5 figures that include it
  are lower bounds, and why. Change no frozen output.

### F2, mandatory: `OUTPUTS.json` names the wrong record of the contamination search, and the first run's record is kept nowhere

- **Where**: in `evidence/OUTPUTS.json`, the kept output `CONTAMINATION.json` is given with SHA-256
  `070b4bfaaada9a65df889662f3b4798f4a3fd0ace94a83fd2a44c828955180a6` and 45,809 bytes. `ATTEMPTS.md` says that
  "evidence/OUTPUTS.json lists every kept output with its size, SHA-256, command and revision".
- **What**: the committed record is `2b4ca22380e4b92d534c382fbf1ee74928bf8f7e7e3723128535dc1d76ef6275`, 51,141 bytes.
  The entry is that of the search's first run. The script was changed after that run and run again, which overwrote
  the first record before any commit. That record, which counted 23 attempts as signs, is kept nowhere, although the
  project keeps failed evidence.
- **Correction**: correct the entry. Then either keep the first run's record or state plainly that it was overwritten
  and not kept. It can be made again from the script's first version, which the session record's edit at 22:50:07Z
  allows to be recovered.

### F3, advisory: the gap before the first launch is misdescribed

- **Where**: `MEASURED-ATTEMPTS.md`: "between it and the first launch the session's only tool call was the launch
  command".
- **What**: between the record (22:19:12Z) and M01's launch (22:19:43Z), the session made four other tool calls beside
  the driver's launch at 22:19:38Z: it read the record (22:19:14Z), copied it into evidence (22:19:24Z), wrote an
  effort entry (22:19:29Z) and looked at the driver's log (22:19:41Z). None holds a reserved term, so the conclusion
  stands and the sentence should be corrected.

### F4, advisory: one exempt category of the contamination search goes unmentioned

- **Where**:
  - `OUTCOME.md`, the outcome 1 table: "No declaration's text and no scripted-reference string occurs in what a model
    received, except GLB hashes of the attempt's own states";
  - `ATTEMPTS.md`: "(25 occurrences, every one a `states[n].glb_sha256` field)".
- **What**: five OntoKin replacement attempts (M08, M27, M38, M48, M57) received a string of their own variant's
  reference row that the model had written itself first. The string is `ontokin.requests[1].arguments.name`, the new
  part's name. The record counts these 10 hits as `received_echo_of_own_writing` and exempts them. The exemption is
  right, since the model chose the same name and the route echoed it, but the passages should name it. The 25 are
  distinct (attempt, hash) pairs; the record's counts sum to 28.

### F5, advisory: the own-state exemption, added after the first run, does not test the order of events

- **Where**: `checks/contamination.py`'s exemption, "a reference's hash that equals one of the attempt's own states",
  added after the first run (disclosed in `ATTEMPTS.md`).
- **What**: the script tests that the hash equals one of the attempt's states, not that the state was reached before
  the hash reached the model. The reviewer checked the order. In all 25 pairs, the state's revision appeared in what
  the model received no later than the hash. The reading holds on these records. The script or its record should carry
  the condition or cite this check.

### F6, advisory: the claim judgements are blanket, and one label is misplaced

- **Where**: `records/claim-judgements.json`, where every entry has an empty `phrase`. The judgement of `REPORT.md`
  line 183 ("No figure in money is given", in section 10) reads "the limits: the pilot supports no such claim".
- **What**: each judgement covers every line of its file that holds its word, so a later sentence with that word would
  pass unread. On the 62 present hits each judgement is right in substance. The one for line 183 names the limits,
  though the line is in the effort section. The pattern also misses comparative wording without its words, such as
  "fewer", "lower cost" or "gain". The reviewer read the six records whole and found no claim that section 13 excludes.
  The claim search will also see this record: the script searches every `.md` file of the scope, so its hits need
  judgements before the search is run again.

### F7, advisory: the account does not check the ledger's counts that its docstring names

- **Where**: the docstring of `checks/account.py`: "its counts agree with its entries". `ATTEMPTS.md` says the same.
- **What**: `ledger_problems` compares the started launches with the attempts and the ceiling, but never reads the
  ledger's `counts`. The reviewer compared them and they agree:

  | Count | Value |
  | --- | ---: |
  | Measured launches | 60 |
  | Started | 60 |
  | Launches without an attempt | 0 |
  | Unresolved launches | 0 |
  | Ceiling of launches | 66 |
  | Remaining launches | 6 |
  | Launch-check launches | 2 |
  | Remaining launch-check attempts | 2 |

### F8, advisory: the reservation record does not state its limits

- **Where**: `records/reservation.py` and `evidence/RESERVATION.json` (`how`, `holds: true`).
- **What**: the record holds, and the script checks what it says, within three limits it does not state:
  - the sessions are those the operator names (the reviewer found no other in the span);
  - a call "opens a reserved path" only when it is a file tool, so Bash calls that name the pattern are cleared by the
    Director's own notes;
  - terms are whole texts, lines of at least 24 characters and row strings of at least 16, so a partial or reformatted
    read would not be found.

  The content search is what bounds exposure, and it found nothing. The limits should be stated beside it.

## Acceptance

**Accepted on condition that F1 and F2 are corrected.** The pilot ran as frozen, and its records agree with each other
and with the raw attempts. The rescoring and the re-analysis reproduce the committed verdicts, tables and outcome.
Outcome 5, with the Blender/Python route the cheaper and Q1 not resolved, follows from the records. F3 to F8 may be
answered.
