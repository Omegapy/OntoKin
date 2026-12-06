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
| E001 | shared | review-records-administration | 2026-12-06T02:03:11Z | 2026-12-06T02:11:16Z | 8.1 | Director | Opening: startup report, the owner's message of TASK-002, task record, opening commit on main under the lease, scope issue 318, worktree and environment (TASK-001 to TASK-003) | The owner's instruction arrived at 02:03:11Z (session record) Corrected from 2026-12-06T02:00:00Z to 2026-12-06T02:12:00Z: The entry's times were estimated when it was written and ran ahead of the clock; these are the times of the session record's tool calls |
| E002 | shared | review-records-administration | 2026-12-06T02:11:16Z | 2026-12-06T02:15:09Z | 3.9 | Director | Preservation baseline: checks/preservation.py, BASELINE.json run twice, C283's regenerate.py at the base revision (TASK-004) | Corrected from 2026-12-06T02:12:00Z to 2026-12-06T02:20:00Z: The entry's times were estimated when it was written and ran ahead of the clock; these are the times of the session record's tool calls |
| E003 | shared | review-records-administration | 2026-12-06T02:15:09Z | 2026-12-06T02:17:28Z | 2.3 | Director | Requirements map with its check, effort record with its renderer, repairs record, opening and reuse records (TASK-004, TASK-005) | Overlaps E002 by four minutes: the map was written while the baseline ran Corrected from 2026-12-06T02:16:00Z to 2026-12-06T02:28:00Z: The entry's times were estimated when it was written and ran ahead of the clock; these are the times of the session record's tool calls |
| E004 | shared | review-records-administration | 2026-12-06T02:17:28Z | 2026-12-06T02:19:10Z | 1.7 | Director | Recall of the plan's ten lessons; reading of the concise interface, C283's enclosure project and launcher, C274's runner confinement and C273's route | Reading for the design of both routes and the runner; serves the whole comparison Corrected from 2026-12-06T02:28:00Z to 2026-12-06T02:40:00Z: The entry's times were estimated when it was written and ran ahead of the clock; these are the times of the session record's tool calls |
| E005 | shared | review-records-administration | 2026-12-06T02:19:10Z | 2026-12-06T02:22:40Z | 3.5 | Director | Selection probe on both routes in scratch (OntoKin leg and lantern through the interface, rejected values; Blender 5.2.5 explicit-list export twice), familiarity search, SELECTION.md and FAMILIARITY.md (TASK-006) | The probe's scratch code is discarded work of the selection; it prepares no part Corrected from 2026-12-06T02:40:00Z to 2026-12-06T03:12:00Z: The entry's times were estimated when it was written and ran ahead of the clock; these are the times of the session record's tool calls |
| E006 | shared | review-records-administration | 2026-12-06T02:22:40Z | 2026-12-06T02:25:44Z | 3.1 | Director | PROTOCOL.md and APPLICABILITY.md (TASK-007); DECISION-RULE.md part 1 and the draft order of ANALYSIS-SPEC.md (TASK-008) | The comparison's design; it serves both routes alike Corrected from 2026-12-06T03:12:00Z to 2026-12-06T03:40:00Z: The entry's times were estimated when it was written and ran ahead of the clock; these are the times of the session record's tool calls |
| E007 | shared | preparation-of-one-object | 2026-12-06T02:25:44Z | 2026-12-06T02:31:16Z | 5.5 | Director | The two assemblies' specifications and geometry.py, the expected geometry from the specifications alone (TASK-009) | Serves the two selected assemblies on both routes alike |
| E008 | shared | preparation-of-one-object | 2026-12-06T02:31:16Z | 2026-12-06T02:32:58Z | 1.7 | Director | The 20 tasks: write_tasks.py, SYSTEM.md, statements, declarations, MANIFEST.json; checks/manifest.py with the statement search and the specification check (TASK-010) | checks/manifest.py is reusable for any task set of this comparison; its share is not separated |
| E009 | shared | review-records-administration | 2026-12-06T02:32:58Z | 2026-12-06T02:34:28Z | 1.5 | Director | Correction of estimated times in the effort record and five records from the session record; task record statuses and evidence |  |
| E010 | shared | review-records-administration | 2026-12-06T02:34:28Z | 2026-12-06T02:35:12Z | 0.7 | Director | Workflow check of TASK-010's artifacts; commit and push of TASK-009/010 |  |
| E011 | ontokin | preparation-of-one-object | 2026-12-06T02:35:12Z | 2026-12-06T02:41:19Z | 6.1 | Director | Reading of C279/C283's judged checks and the interface's program record; BINDINGS in geometry.py; projects.py (both prepared projects, starting states, scripted assembly) and reference.py; runs N001 and N002; division measurement (TASK-011) | The reading of C279/C283's judged checks also serves the Blender route; its share is not separated. geometry.py's BINDINGS serve both routes |
| E012 | blender | preparation-of-one-object | 2026-12-06T02:41:19Z | 2026-12-06T02:44:19Z | 3.0 | Director | The Blender route's part functions of both assemblies (parts/workbench.py, parts/lamp_post.py) and their shared primitives (parts/common.py), with the volume, bounds and refusal check (TASK-012) | parts/common.py is reusable for any assembly of this route; its share is not separated. The reading of C273/C274 (02:39:22 to 02:40:06) took place within E011's time, while N001 and N002 ran, and is counted there (0.7 minutes of the Blender route counted as the OntoKin route's) |
| E013 | blender | reusable-tooling | 2026-12-06T02:44:19Z | 2026-12-06T02:44:55Z | 0.6 | Director | routes/blender/build.py: the route's build entry with refusals and identity extras (TASK-012) |  |
| E014 | ontokin | preparation-of-one-object | 2026-12-06T02:44:55Z | 2026-12-06T02:45:49Z | 0.9 | Director | Revolve divisions set in the prepared lamp-post project after T2 failed (repair R001); project and starts regenerated (TASK-011) |  |
| E015 | blender | preparation-of-one-object | 2026-12-06T02:45:49Z | 2026-12-06T02:46:13Z | 0.4 | Director | designs.py: both assemblies' editable designs and starting closures, checked against the expected geometry (TASK-012) |  |
| E016 | shared | reusable-tooling | 2026-12-06T02:46:13Z | 2026-12-06T02:46:57Z | 0.7 | Director | checks/glb_reader.py: one reader of both routes' GLBs, compared with the OntoKin deliveries (TASK-012, TASK-016) |  |
| E017 | blender | reusable-tooling | 2026-12-06T02:46:57Z | 2026-12-06T02:48:01Z | 1.1 | Director | routes/blender/check_route.py: identity, starts built twice confined, validity tests, helper search; run N003 started (TASK-012) |  |
| E018 | shared | review-records-administration | 2026-12-06T02:48:01Z | 2026-12-06T02:48:14Z | 0.2 | Director | Notices N002 and N003 recorded |  |
| E019 | blender | reusable-tooling | 2026-12-06T02:48:14Z | 2026-12-06T02:51:09Z | 2.9 | Director | Reading of C283's launcher and OntoKin's previewer and MCP server; the Blender route's card, help topics and MCP server serve.py; path labelling of check_route.py (TASK-012, TASK-014) |  |
| E020 | shared | reusable-tooling | 2026-12-06T02:51:09Z | 2026-12-06T02:52:34Z | 1.4 | Director | checks/scorer.py: the scorer of both routes, run on the workbench practice references (TASK-016) | Written ahead of its task; its tests are TASK-017's |
| E021 | shared | review-records-administration | 2026-12-06T02:52:34Z | 2026-12-06T02:58:23Z | 5.8 | Director | Notices N003 and N004 with the rerun of the Blender route check; effort E010 to E020 from the session record; TASK-011/012 verifications (generator checks, product search); REUSE, REPAIRS, ROUTE-PREPARATION.md; task record; commit 1b04147e |  |
| E022 | shared | reusable-tooling | 2026-12-06T02:58:23Z | 2026-12-06T03:02:24Z | 4.0 | Director | checks/start_states.py with its fault tests and START-STATES.json; routes/ontokin/reference_pack.py; checks/worked_solutions.py with planted solutions and WORKED-SOLUTIONS.json (TASK-013) | The checks serve both routes alike |
| E023 | shared | preparation-of-one-object | 2026-12-06T03:02:24Z | 2026-12-06T03:03:37Z | 1.2 | Director | REFERENCE-COMPARISON.md: the parts tables of both assemblies, the reference information by kind, the starting states and the search (TASK-013) |  |
| E024 | shared | reusable-tooling | 2026-12-06T03:03:37Z | 2026-12-06T03:11:41Z | 8.1 | Director | TASK-014: the Blender preview's kept framing; reading of C283's launcher and freeze, C273's store and C274's builder; runner/run_attempt.py and its 18 stand-in tests (run N005); the scorer moved to scorer/ with score_attempt; README.md; REUSE rows | The runner serves both routes alike |
| E025 | shared | reusable-tooling | 2026-12-06T03:11:41Z | 2026-12-06T03:25:23Z | 13.7 | Director | TASK-015: runner/test_boundary.py (149 cases and a 25-case control; refusal or no reach recorded per row; read-through link probes); the Blender server's guard against a symbolic link (R004); runner/received.py and four captures through C274's recorder; RECEIVED.md; the runner's listing of other tools and servers; REUSE and README rows | Boundary and received information, both routes alike |
| E026 | shared | reusable-tooling | 2026-12-06T03:27:30Z | 2026-12-06T03:36:45Z | 9.2 | Director | TASK-016/017: the scorer reports missing and inconclusive evidence and reads the interface's structured refusal; scorer/test_scorer.py (20 tests, the reader's wrong artifacts and the scorer's controls, both routes' carriers); 16 named practice examples and their scripted MCP client; run N006 (32 cases as declared); SCORER-TESTS.json | The scorer judges both routes from the same declarations |
| E027 | shared | reusable-tooling | 2026-12-06T03:36:40Z | 2026-12-06T03:42:52Z | 6.2 | Director | TASK-018: references/run_references.py over the practice examples' scripted client; rehearsal on practice tasks; run N007 (all 20 tasks on both routes, 40 cases passed); the boundary test aimed at the reference code and results (173 cases, control 29) | The scored variants' one permitted execution |
| E028 | shared | reusable-tooling | 2026-12-06T03:43:00Z | 2026-12-06T04:01:30Z | 18.5 | Director | TASK-019: checks/measures.py (the OntoKin references replayed under C283's counting client, row RS, the Blender reference times beside the server's bounds, the car again, the limits and their diff); practice rehearsals; run N008 (the car alone); run N009 (all 20 tasks and the car); MEASURES.md | N009 is the scored variants' second execution, for measurement only; no model |
| E029 | shared | reusable-tooling | 2026-12-06T04:01:30Z | 2026-12-06T04:04:49Z | 3.3 | Director | TASK-020: the runner's per-call output cap, PROTOCOL section 9's ends and VERDICTS.json, with 5 new tests; RECEIVED captured again; the dry runs on both routes; MODEL-ATTEMPTS.md and LEDGER.json |  |
| E030 | shared | effort-of-an-attempt | 2026-12-06T04:04:00Z | 2026-12-06T04:17:00Z | 13.0 | Director | TASK-021: the 20 planned practice attempts P01-P20 (notices N010-N014), each recorded in the ledger as it ended | The attempts' own times are in ATTEMPTS.json |
| E031 | shared | reusable-tooling | 2026-12-06T04:17:00Z | 2026-12-06T04:18:56Z | 1.9 | Director | TASK-021/022: checks/account.py (the account from the raw records, the archive in two places, the scan) and checks/workload.py (the workload, the limits of a measured attempt, the pilot's plan); ATTEMPTS.md, WORKLOAD.md, PILOT-PLAN.json |  |
| E032 | shared | reusable-tooling | 2026-12-06T04:19:00Z | 2026-12-06T04:24:17Z | 5.3 | Director | TASK-023/024: the decision rule's part 2 with analysis/stats.py (precision computed); ANALYSIS-SPEC.md, analysis/analyze.py and its 11 tests; the practice analysis |  |
| E033 | shared | reusable-tooling | 2026-12-06T04:31:00Z | 2026-12-06T04:36:12Z | 5.2 | Director | TASK-023 to 026: the owner's adoption recorded; checks/freeze.py, FREEZE.json and its checks (clean and on a changed copy); R005; checks/admission.py, ADMISSION.json and its checks |  |

Totals in minutes, by route and category (computed from the entries):

| Route | reusable-tooling | preparation-of-one-object | maintenance-of-one-object | effort-of-an-attempt | review-records-administration | All |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ontokin | 0.0 | 7.0 | 0.0 | 0.0 | 0.0 | 7.0 |
| blender | 4.6 | 3.4 | 0.0 | 0.0 | 0.0 | 8.0 |
| shared | 77.5 | 8.4 | 0.0 | 13.0 | 30.8 | 129.7 |
<!-- effort-table:end -->
