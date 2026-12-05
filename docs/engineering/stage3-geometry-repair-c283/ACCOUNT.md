# C283: the account of the sessions

The account of TASK-025 to TASK-030 (REQ-020, REQ-021, REQ-022). Its data is in
[evidence/SESSIONS.json](evidence/SESSIONS.json), written by [sessions/write_sessions.py](sessions/write_sessions.py)
from the raw records. For each session the entry was built by [sessions/session_entry.py](sessions/session_entry.py)
after [sessions/verify_session.py](sessions/verify_session.py) had read the store read-only, and the counts were derived
by [sessions/session_counts.py](sessions/session_counts.py) from each session's event stream and checked against the
adapter's log. The sessions are engineering evidence of how one model builds, edits and recovers through the public
authoring tools; they are not a comparative benchmark.

**Model and client.** One model, `claude-opus-5-5` at effort `medium`, through Claude Code `2.1.332 (Claude Code)`,
run headless on the owner's subscription under the owner's authorization of 2026-12-04
([OWNER-DECISIONS.md](OWNER-DECISIONS.md), TASK-002), as [MODEL-SESSIONS.md](MODEL-SESSIONS.md) records. No API key
was read or used.

**Repository revision.** All five sessions ran at `97741598`, the freeze ([evidence/FREEZE.json](evidence/FREEZE.json)),
with a clean tree, after the readiness record passed and its independent review accepted it. The interface served was
the frozen one (`sha256:f3172cca…1f86`), which the launcher checked at each start. Every action of the model on a
project was a tool call of the production adapter; the client had no tool of its own, and nothing was changed by hand
between calls (`every_action_is_an_adapter_tool_call`; no interventions).

## The ledger and the ceilings

Six sessions were authorized: five planned and one contingency, only on a failure. All five planned sessions ended
with `success`; none failed, was interrupted, stopped at a limit or was repeated. The contingency session was not used.

| Session | Started (UTC) | Seconds | Tool calls | Output tokens | Cache-read tokens | Ceilings: seconds, calls, output, cache-read |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 1 body | 2026-12-05T16:50:19Z | 161.46 | 36 | 10,238 | 566,927 | 1,800; 80; 40,000; 3,000,000 |
| 2 detail | 2026-12-05T16:53:21Z | 374.64 | 47 | 14,576 | 1,535,095 | 1,800; 80; 40,000; 3,000,000 |
| 3 edits | 2026-12-05T16:59:58Z | 309.73 | 28 | 6,592 | 499,850 | 1,200; 60; 25,000; 1,600,000 |
| 4 recoveries | 2026-12-05T17:05:21Z | 129.44 | 13 | 3,577 | 159,045 | 900; 40; 25,000; 1,600,000 |
| 5 enclosure | 2026-12-05T17:07:44Z | 189.64 | 33 | 9,060 | 647,918 | 900; 50; 25,000; 1,600,000 |

Every measure is within its ceiling. `ceilings_derived_from` in SESSIONS.json gives C282's measured session beside
each ceiling.

| C283 sessions | Count |
| --- | ---: |
| Authorized | 6 |
| Planned, run | 5 |
| Contingency, run | 0 |
| Remaining | 1, not to be used for anything but a failure of these five |

**What the sessions did.** Session 1 placed the five body panels, each bound to `car`. Session 2 placed the
windshield, the side glazing (which the model named `glazing`), the rear window, the head and tail lamps and four
`WheelSet`s, all bound to `car`. Session 3 set the wheelbase to 2,700 mm, replaced the four wheel sets by
`WheelSetDished` and painted the car dark red. Session 4 sent the height without a unit (refused, `OKL-E-UNIT`) and then
1,500 mm (accepted), and the stale clearance edit (refused, `stale_revision`) and then 150 mm against the current
revision (accepted). Session 5 built the enclosure, widened it to 300 mm and replaced the upper knob.

**Errors.** 157 tool calls in all, every one answered. Four ended in an error answer of the interface to a malformed or
over-large request of the model, each answered with its correction and none a fault of the product: three
`service_error` answers to `inspect` with field groups that it does not support (sessions 1, 4 and 5) and one
`result_too_large` (session 2). The two refusals are exercise 4's and exercise 5's; one rejected candidate (exercise
4's) is kept in the store, never accepted.

**The exercise judge.** The frozen judge failed all five exercises because session 2 named the `SideGlazing` part
`glazing` where the declarations say `side_glazing`; the instructions name no part. Under the owner's decision of
2026-12-05 (OWNER-DECISIONS.md, "The exercise judge's part names") the judge matches each declared part to the model's
only part of the same component. Judged so, all five exercises pass, with structural successes 1, 2 and 4
([evidence/EXERCISES.json](evidence/EXERCISES.json)); the frozen judge's record is kept as
[evidence/EXERCISES-FROZEN-JUDGE.json](evidence/EXERCISES-FROZEN-JUDGE.json).

## The raw records

The raw records stay outside Git as the archive `c283-sessions.tar.gz`:

- **Contents.** 153 files, 1,253,466,458 bytes before compression: the five sessions' directories (event stream,
  adapter log, the store, session record, second-copy comparison, verification), each launcher's output and the two
  dry runs. The archive is 394,096,418 bytes, SHA-256 `150653ee…5093`.
- **Verification.** Every file in the archive was read back and compared with its inventory (SHA-256 `2db60517…8e24`):
  none missing or changed.
- **Two places.** `OntoKin-local/c283/archive` on the external disk, and "Mac internal disk", a new directory of its
  own apart from C275 to C282's copies; the second copy has the same SHA-256. Each session's directory also has its own
  second copy there, compared file by file at the end of the session (`SECOND-COPY.json`, all agreeing).

## What a session could see besides the interface

As MODEL-SESSIONS.md declares: the system text, the session's instructions, the adapter's tool list and its results
(preview images included), and the lines that the client itself adds to every thread, among them the account's email
address, so isolation from the account identity is not established. The committed records hold no email address or
machine path.
