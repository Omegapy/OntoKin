# C284 effort record

REQ-017 and DEC-020. This record counts the scope's work as it is done, separately for the OntoKin
route, for the Blender/Python route and for the parts that both share.

## Rule

- An entry is written when its work ends, and not later from memory. It names one piece of work, its
  route (`ontokin`, `blender` or `shared`), its category, its start and its end in UTC, and who did it:
  the Director, a named worker or the reviewer.
- The categories are the four of REQ-017: `reusable-tooling` (work that serves any object),
  `preparation-of-one-object` (work that serves one assembly only), `maintenance-of-one-object` (work
  that a later change makes necessary on an assembly already prepared) and `effort-of-an-attempt`
  (launching, running and scoring an attempt). Review, records and administration of the scope go
  under the heading `review-records-administration`, so that they inflate neither route.
- An entry that mixes categories or routes is split, or it names what it mixes in its note.
- Work that failed or was discarded is entered like work that was kept, with its cause in the note.
- An entry whose time was not recorded as it went says so in its note and gives no figure.
- Times are wall-clock times of the session. Where a worker ran in parallel with the Director, both
  entries stand, and the totals add them; the report says where that happened.
- `evidence/EFFORT.json` is the canonical list; `checks/effort.py render` writes the table below
  and the totals from it.

## Entries

<!-- effort-table:begin -->
| ID | Route | Category | Start (UTC) | End (UTC) | Minutes | Who | Work | Note |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- |
| E001 | shared | review-records-administration | 2026-12-06T02:00:00Z | 2026-12-06T02:12:00Z | 12.0 | Director | Opening: startup report, the owner's message of TASK-002, task record, opening commit on main under the lease, scope issue 318, worktree and environment (TASK-001 to TASK-003) | The selection's own minute is approximate (the instruction arrived at about 02:00Z) |
| E002 | shared | review-records-administration | 2026-12-06T02:12:00Z | 2026-12-06T02:20:00Z | 8.0 | Director | Preservation baseline: checks/preservation.py, BASELINE.json run twice, C283's regenerate.py at the base revision (TASK-004) |  |
| E003 | shared | review-records-administration | 2026-12-06T02:16:00Z | 2026-12-06T02:28:00Z | 12.0 | Director | Requirements map with its check, effort record with its renderer, repairs record, opening and reuse records (TASK-004, TASK-005) | Overlaps E002 by four minutes: the map was written while the baseline ran |
| E004 | shared | review-records-administration | 2026-12-06T02:28:00Z | 2026-12-06T02:40:00Z | 12.0 | Director | Recall of the plan's ten lessons; reading of the concise interface, C283's enclosure project and launcher, C274's runner confinement and C273's route | Reading for the design of both routes and the runner; serves the whole comparison |
| E005 | shared | review-records-administration | 2026-12-06T02:40:00Z | 2026-12-06T03:12:00Z | 32.0 | Director | Selection probe on both routes in scratch (OntoKin leg and lantern through the interface, rejected values; Blender 5.2.5 explicit-list export twice), familiarity search, SELECTION.md and FAMILIARITY.md (TASK-006) | The probe's scratch code is discarded work of the selection; it prepares no part |
| E006 | shared | review-records-administration | 2026-12-06T03:12:00Z | 2026-12-06T03:40:00Z | 28.0 | Director | PROTOCOL.md and APPLICABILITY.md (TASK-007); DECISION-RULE.md part 1 and the draft order of ANALYSIS-SPEC.md (TASK-008) | The comparison's design; it serves both routes alike |

Totals in minutes, by route and category (computed from the entries):

| Route | reusable-tooling | preparation-of-one-object | maintenance-of-one-object | effort-of-an-attempt | review-records-administration | All |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ontokin | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| blender | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| shared | 0.0 | 0.0 | 0.0 | 0.0 | 104.0 | 104.0 |
<!-- effort-table:end -->
