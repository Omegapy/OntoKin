# The measured attempts of C285

TASK-012 to TASK-016; REQ-006, REQ-007, REQ-010 to REQ-014. This record is written before the first measured attempt.
It states what is authorized and how the run is made, lists the commits that must precede the run, and records the
reservation. The sections on the launch check, the usage window and the notice, and the run itself, are completed
as each happens.

## What is authorized

By the owner's decision D2 of 2026-12-06, answered at 18:54:09Z ([OWNER-DECISIONS.md](OWNER-DECISIONS.md)):

| Item | Value |
| --- | --- |
| Measured attempts | The 60 of C284's `PILOT-PLAN.json`, in its sequence (SHA-256 `add996e2dad777c3ddafcea6eed89ad1d5c675107a8a8e21dcd2d7765dcc7c88`) |
| Model and effort | `claude-opus-5-5`, effort `medium`, as the runner sets them |
| Client | The kept client 2.1.332 (Claude Code), SHA-256 `5b8214f8f082f3187420b27b4063b9b4f4d9412cd66ea436d6d1966ad582700f` ([evidence/CLIENT.json](evidence/CLIENT.json)) |
| Limits of an attempt | The frozen limits of a measured attempt, which the runner applies by the task's kind: a construction 50 tool calls, 900 s, 25,000 output tokens and 1,600,000 cache-read tokens; every other kind 30 tool calls, 600 s, 15,000 and 1,000,000 |
| Ceiling of launches | 66: the 60 slots and 6 further launches for slots whose launch started no attempt |
| Launch check | At most 4 practice attempts, on LP-P2 (OntoKin) and WB-P2 (Blender/Python) |
| Rule for a stop | REQ-013: the sequence stops at `client_error`, at `runner_error`, at a refused launch and at an interruption of the host; it resumes only by the owner's recorded decision, at the first slot that has not started; no started attempt is run again |
| Exposure | Upper bound 74,104,740 counted tokens and about 11 hours (39,708 s), the largest authorized; estimate 7,949,313 counted tokens and about 29 minutes (1,743 s). Both are estimates; input is not capped; neither is a prediction, a price or a guarantee that the subscription's allowance covers the run. No figure in money |

The order is the plan's: three rounds over the scored variants in the manifest's order; within a round the route that
goes first alternates from case to case, OntoKin first on WB-S1 in rounds 1 and 3 and Blender/Python first on it in
round 2. The driver reads the order from `PILOT-PLAN.json` and refuses to launch unless its sequence has the SHA-256
above.

## How the run is made

The driver ([driver/run_sequence.py](driver/run_sequence.py), tested in
[evidence/DRIVER-TESTS.json](evidence/DRIVER-TESTS.json)) starts the frozen runner once for each slot, with
`--task`, `--route`, `--measured`, `--client`, `--output-dir` and `--second-copy` and nothing else, and waits for it.
Before the first launch it checks the sequence's SHA-256, a checkout with no tracked change and the client's SHA-256,
and runs the freeze check with the kept client first on the search path. It requires that every difference is
permitted and that the platform is the only one. It writes each launch to the ledger before it starts it.

| Place | Where |
| --- | --- |
| Ledger | `OntoKin-local/c285/run/LEDGER.json`, outside the checkout; created at 2026-12-06T19:03:51Z with the authorization above (a copy at the start: [evidence/LEDGER.json](evidence/LEDGER.json)) |
| Attempt directories | `OntoKin-local/c285/attempts/`, beside the clone, on the external disk |
| Second copies | A new directory of its own on the Mac's internal disk, `OntoKin-c285-attempt-records` |
| Records of the freeze checks | `OntoKin-local/c285/run/records/` |

The run's command, with the kept client given explicitly (`KEPT` is its path, `END` the last minute of the working
day in America/Denver in UTC):

```text
caffeinate -i .venv/bin/python -B docs/engineering/measured-pilot-c285/driver/run_sequence.py run \
  --ledger ../../OntoKin-local/c285/run/LEDGER.json --client KEPT \
  --attempts-dir ../../OntoKin-local/c285/attempts --second-root <internal disk>/OntoKin-c285-attempt-records \
  --records-dir ../../OntoKin-local/c285/run/records --no-slot-after END \
  --stop-file ../../OntoKin-local/c285/run/STOP
```

## The commits that precede the run

Each is an ancestor of the commit that holds this record; the check is in
[evidence/PRECEDING-COMMITS.json](evidence/PRECEDING-COMMITS.json).

| What | Commit |
| --- | --- |
| The requalification record ([REQUALIFICATION.md](REQUALIFICATION.md)) | `b92bc5e3` |
| The tested driver ([evidence/DRIVER-TESTS.json](evidence/DRIVER-TESTS.json)) | `bd65a017` |
| The breakdown's specification ([BREAKDOWN-SPEC.md](BREAKDOWN-SPEC.md)) | `c58b3970` |
| The follow-up record ([FOLLOW-UPS.md](FOLLOW-UPS.md)) | `035b2c3e` |
| The owner's three decisions, the platform's entry in `FREEZE-CHANGES.json` and the record's adoption | `2976d544` |

## The reservation

[evidence/RESERVATION.json](evidence/RESERVATION.json), made with
[records/reservation.py](records/reservation.py) at 2026-12-06T19:03:25Z, covers every session from C284's last
commit (`b6304a40`, 06:16:42Z) to that time: the end of C284's own session, the session that wrote LR, the session
that captured the requirements and made the plan, and this scope's session. It also covers this scope's logs and
outputs, the client's memory of the project, and the committed files of the scope, its task record, the requirements
document and the plan.

- **No reserved content reached a model.** No message that a model received or wrote holds a statement, a
  declaration, or a string of the scored variants' rows of C284's `evidence/REFERENCES.json` (their scripted
  references' requests and results). No log, memory file or committed file holds one either.
- **No tool call opened a reserved file.** Five calls of this scope's session name the reserved path pattern. Each
  is explained in [records/reservation-notes.json](records/reservation-notes.json): the planted directory of C285's
  boundary test, and the reservation's own scripts, which exclude the reserved files by that pattern.
- **One read by a program, not by the model.** At 15:30:38Z the session that wrote LR read the whole of C284's
  `evidence/REFERENCES.json` inside a REPL tool. The REPL's code JSON-parsed the file and returned its top-level key
  names and the shape of each entry, "without printing arguments" as its comment says. The model received nothing of
  the file's content from that call (0 characters), and no message of that session holds a reserved term. The file
  stood in the transcript only in the client's display field. This is listed in the record as a transcript-only hit.
  It is the same class as `checks/freeze.py`, which reads the reserved files to hash them, and as
  `records/reservation.py`, which reads them to search for them.

The record was made again at 2026-12-06T22:19:12Z, just before the first measured attempt, to cover the launch check,
the notice and the wait for usage credits; it replaced the first in [evidence/RESERVATION.json](evidence/RESERVATION.json)
(the first is in the history at `0d911ad3`). It still holds: no content hit, the same one transcript-only hit, no
call that opens a reserved file and no call naming the path pattern without a note. The planning session's record
gained ten events up to 19:05:07Z, with no hit.

The record has three limits that it does not state itself (added after the review, F8). It searches the sessions
that its operator names, not every session on the Mac. "Opens a reserved path" covers the client's file tools: a
shell call that names the path pattern is cleared by the Director's notes in
[records/reservation-notes.json](records/reservation-notes.json), not by the script. And its terms are lines of at
least 24 characters and strings of at least 16, so a read of a shorter part of a reserved file would not be found.

## The launch check

[evidence/LAUNCH-CHECK.json](evidence/LAUNCH-CHECK.json). The documented command with `--dry-run` on LP-P2 (OntoKin)
and WB-P2 (Blender/Python) exited with status 0 at 19:05:05Z; each directory holds what the runner prepares and no
stream, call record or attempt record, and `given.json` names `2.1.332 (Claude Code)`, `claude-opus-5-5` and effort
`medium`. Then the driver ran one practice attempt on each route (19:05:29Z to 19:05:55Z): L01, LP-P2 on OntoKin,
ended as `model_ended`, successful, 93,660 counted tokens in 16.35 s; L02, WB-P2 on Blender/Python, ended as
`model_ended`, successful, 18,556 counted tokens in 6.76 s. Both second copies agree. Two of the four practice
attempts authorized were used. These are practice, not measurement.

## The usage window and the notice of the start

[evidence/USAGE-WINDOW.json](evidence/USAGE-WINDOW.json): read at 19:05Z, before the launch check, from the app's
usage card. The plan shows only weekly windows: all models at 7 % used, resetting at 2026-12-13T03:59:59Z. No
five-hour window is reported, and the card gives no figure in tokens, so no record says how many counted tokens the
allowance holds. Usage credits are enabled on the account with a monthly limit and nothing spent; they are put to
the owner with the notice. The notice ([evidence/NOTICES.json](evidence/NOTICES.json)) was given at 19:06:42Z in a message of its own, and the
owner answered at 21:56:44Z: "Start now"; "I turn credits off first"; "No slot after 23:59". No slot starts after
2026-12-07T06:59:59Z. The first launch waited until the usage card showed credits off: they were still enabled at
every reading from 21:57Z to 22:17:27Z, including one just after the owner answered "Credits are off now" (22:16:38Z).
The owner then asked how to turn them off, did so, and answered "Done, check again" at 22:18:30Z; the card read at
22:18:31Z shows usage credits disabled. Every reading is in [evidence/NOTICES.json](evidence/NOTICES.json).

## The run

The driver ran from the worktree at `c0b918a6` (pushed, no tracked change) under `caffeinate -i`. It ran the freeze
check at 22:19:39Z (all 334 files unchanged, the platform the only difference, permitted), launched M01 at 22:19:43Z
and M60's attempt ended at 22:48:49Z; it ran the freeze check again after the last attempt (22:48:49Z to 22:48:53Z,
the same result) and exited with status 0: 60 launches, 60 attempts started, no stop, no slot left, 6 further
launches unused. The reservation record had been made at 22:19:12Z; between it and the first launch the session made
five tool calls: reading the record's summary (22:19:14Z), copying it into `evidence/` and writing its paragraph
here (22:19:24Z), the effort entry E011 (22:19:29Z), the launch command (22:19:38Z) and reading the driver's log and
the ledger (22:19:41Z). None held a reserved term (corrected after the review, F3). The account of the attempts and the table of slots are in
[ATTEMPTS.md](ATTEMPTS.md), the outcome in [OUTCOME.md](OUTCOME.md).

The run's counted tokens were at least 9,529,804 in all (OntoKin at least 9,059,018, Blender/Python 470,786; M01's
output tokens are a lower bound, [ATTEMPTS.md](ATTEMPTS.md);
[evidence/BREAKDOWN-MEASURED.json](evidence/BREAKDOWN-MEASURED.json)) and it took 29 minutes 6 seconds from the first
launch to the last attempt's end, beside the estimate of 7,949,313 counted tokens and about 29 minutes and the upper
bound of 74,104,740 and about 11 hours. The usage card was not read during the run.

While the attempts ran, the directing session read records and wrote three new scripts and the reviewer's brief,
untracked until the run had ended, and a shell script for the computations after the run (22:37:05Z), outside
the checkout; it ran no check, build, test, worker or model work and changed no tracked file.
The notice of the start had not said that other heavy sessions on the same subscription compete with the run. Both
fall short of REQ-011 line 6, which the requirements audit records as not met.
