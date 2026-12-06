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

Totals in minutes, by category (computed from the entries):

| requalification | driver-and-scripts | run | analysis | review | records-and-administration | All |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 7.3 | 7.3 |
<!-- effort-table:end -->
