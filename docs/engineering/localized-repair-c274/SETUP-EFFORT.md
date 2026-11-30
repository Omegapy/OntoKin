# C274 setup effort

This record serves REQ-037. It lists what was built to prepare the agent trial — the runner,
the task sheet, the reference packs, the tool definitions, the checking additions and the
controls — with the working time and the model usage of each, while the work is done. It is
extended at each task boundary (DEC-012). It holds no cost of any trial attempt, because this
scope runs none.

## How each quantity is taken

- **Working time** is measured: the elapsed wall-clock interval between two timestamps that
  the session's own commands printed (`date -u`) or that the session transcript records, at
  the start and at the end of the work an entry names. Time between two entries is not
  attributed to either of them. It is the elapsed time of one agent session on this host,
  waiting for tools included; it is not the effort of a person and not a count of active
  minutes. For a worker it is the interval between its assignment and its return as the
  Director observed them.
- **Model usage**: the Claude desktop application reports no cumulative token count for a
  session, a task or a worker. Cumulative model usage of development is therefore entered as
  **unavailable**. Whatever the application reports about a worker's usage when it returns is
  recorded as reported.
- **Model usage of the trial's provider** (token counting, a toy task) is setup, recorded here
  with the provider's own figures, apart from any per-attempt cost (REQ-037).
- **Measured** values come from observed timestamps or tool output. **Estimates** are
  labelled as such. No cost is divided over an assumed number of future tasks, and no figure
  in money is given unless a provider's rates were observed and recorded.
- **Category** is one of: OntoKin route (its pack, its tools, its adapter), Blender route
  (its pack, its tools, its adapter), shared (runner, fake provider, task sheet, checking
  additions, controls, launch command), environment, records.

## Entries

| Task | Category | What was built or done | Start (UTC) | End (UTC) | Working time (measured) | Model usage |
| --- | --- | --- | --- | --- | --- | --- |
| TASK-001 | records | Startup reads, state reconciliation, doctor and workflow check, startup report | 16:45:12 | 16:47 | about 2 min | unavailable |
| TASK-002 | environment | Branch, worktree and its `.venv` created in place | 16:47 | 16:49 | about 2 min | unavailable |
| TASK-003 | records | Task record, start state, this record; TRD markup revision through to-trd with the owner (two questions) | 16:49 | 16:59 | about 10 min | unavailable |
| TASK-004 to TASK-007 | records | Publication, recall and review, OpenUSD inventory, tracker report | 16:56 | 16:59 | about 3 min | unavailable |
| TASK-008, TASK-009 | shared | Reuse record; trial contract version 1 and the tool definitions of both routes (reading of the frozen basis included) | 16:59 | 17:09 | about 10 min | unavailable |
| TASK-010 | records | Contract version 2 (appendix A), worker assignments, two worker worktrees and environments | 17:09 | 17:13 | about 4 min | unavailable |
| TASK-011 | shared | Execution facts: an Investigator worker read the providers' documentation and the clients' help (16:59 to 17:14 as the Director observed it; the application reported 376,291 tokens and 87 tool uses for it); the Director's cross-check and EXECUTION-FACTS.md to 17:20 | 16:59 | 17:20 | about 21 min (worker 15 min in parallel) | worker: 376,291 tokens as reported; Director: unavailable |
| TASK-012 | records | The owner's choice of method and model (two questions, the owner's message between them), the execution contract | 17:20 | 17:40 | about 20 min, waiting for the owner included | unavailable |
| TASK-013 to TASK-016 | OntoKin route, Blender route, shared | Inputs worker: task sheet, both packs, comparison, INPUTS.json. Its own split, as it reported: shared reading 17:13:34 to 17:15; task sheet about 17:22:41 to 17:22:55; OntoKin pack about 17:15 to 17:18, 17:19 to 17:22 and 17:22:55 to 17:24:14; Blender pack about 17:18 to 17:19 and 17:24:14 to 17:26:13; the rest 17:26:13 to 17:27:56 | 17:13 | 17:28 | about 15 min (worker) | 255,989 tokens and 79 tool uses for the whole worker, as the application reported; no split by pack is reported, so each pack's share is unavailable |
| TASK-017 to TASK-025 | shared | Runner with the fake provider: interface, record, limits, usage, composer, workspace, both routes' tools, attempt loop, collector, reconciliation, monitor, account, 25 focused tests (with TASK-036) | 17:40 | 18:02 | about 22 min, interleaved with TASK-036 and TASK-038 | unavailable |
| TASK-036 | shared | Claude Code adapter, MCP tool bridge, local recorder; the capture of what the client sends (no model) | 17:48 | 17:58 | about 10 min | unavailable; the capture used no model |
| TASK-038 | setup (provider) | The toy task: run 1 failed before any model call (no login in the minimal environment); run 2, two model calls through the owner's subscription | 17:53:13 | 17:53:44 | under 1 min | run 2: 2,071 input tokens (994 cached read, 1,073 cache write), 86 output tokens, 0 thinking tokens, as the client reported; the client's own list-price estimate US$0.0105 is no billed cost (subscription) |
| TASK-032, TASK-037 | shared | Access-boundary command (33 refused requests) and feedback scan; received-information check of all six compositions against the local recorder (no model) | 18:24 | 18:40 | about 16 min | unavailable; no model call |
| TASK-039, TASK-040 | setup (provider) | Eight neutral counting calls on the owner's subscription; workload record; priced proposal | 18:59:36 | 19:00:05 (calls); record to 19:02 | under 1 min of calls; about 3 min in all | about 66,500 input and 32 output tokens over the eight calls, as the provider reported (COUNTS.json); no money |
| TASK-041 | records | The owner's decision to amend the token limit; the amendment and the decision record | 19:02 | 19:04 | about 2 min, waiting for the owner included | unavailable |
| TASK-026 to TASK-029 | shared | Checking worker: attempt-record checks, refusal predicate, outcome judgment, usage check, boundary and parity controls, 72 focused tests (assignment committed 17:13; its commit `c82e0a10` at 18:13) | 17:13 | 18:13 | about 60 min (worker, in parallel) | 607,803 tokens and 133 tool uses, as the application reported |
| TASK-030 to TASK-035 | shared | Integration of the three streams; control drivers through the complete runner; complete control runs at `690f02f5`, `7a7e5003`, `b4c5053d` (13 controls), `586ea81e` (6), `639f4858` and `ade58e69`; each quarantine traced to a record form and fixed (runner) or to a reading of the checks (worker); parity controls through the runner | 18:14 | 19:56 | about 100 min, interleaved with TASK-037 and TASK-039 to TASK-042 | unavailable |
| TASK-028, resumed four times | shared | Checking worker: readings 12 (a response cut off at the wall limit), 13 (a call interrupted after its decision), 14 (the amended plan), 15 (every accepted state judged) and the checks' version 2 | 19:17 | 20:29 | about 33 min (worker) over four assignments: 5, 10, 5 and 13 min | 619,396; 640,158; 651,974 and 682,642 tokens, with 7, 19, 8 and 15 tool uses, as the application reported for the four resumptions |
| TASK-042 | shared | Launch command: schedule, bindings with a code digest, preflight with a state per check and the authorization ceiling, result tables with a state per attempt, route and case; the scope's README | 18:52 | 20:21 | about 25 min of work in the interval, interleaved | unavailable |
| TASK-043 | shared | Complete schedule runs with the fake provider (tests of the runner): `639f4858` stopped after the preflight on a defect of the launch command; `ff0d88ef` quarantined all 36 on a defect of the checks (the amended plan); `ade58e69` all 36 judged as expected before the audit's fixes; `1154af1f` the final run (20:29:59 to 20:39:59), then its feedback scan and C273's package (to 20:44:33) | 19:37 | 20:44 | about 10 min of machine time per schedule run, about 4.5 min per package run | no model |
| TASK-046 (first part) | environment | The routine driver in the clean worktree `c274-driver` at `ade58e69`: its environment (8 s) and the driver (1,309 s) | 19:57:56 | 20:20:00 | about 22 min of machine time | no model |
| TASK-048 (draft) | records | An auditing subagent read every requirement, acceptance line and changed file read-only and wrote a draft with 25 findings (outside the repository) | 19:40 | 20:08 | about 28 min (worker) | 479,204 tokens and 130 tool uses, as the application reported |
| After the audit | shared | Fixes of the audit's findings: no case label reaches a thread on the Blender route; the task sheet states the limit in force (inputs version 2); every accepted state rebuilt and judged; ceiling check; result states; the toy task's account; the admission written from the evidence; later requests in the received-information check; a control for a corrupt evaluator input; the trial contract's version 4; records corrected | 20:10 | 20:29 | about 20 min, the worker's reading 15 in parallel | unavailable |
| TASK-030 to TASK-035, TASK-037 (final) | shared | The final run at `1154af1f`: focused tests, 54 runner controls, parity, access boundary with the feedback scan, boundary controls, the received-information check; CONTROLS.md and the published evidence | 20:29:59 | 20:58 | about 28 min, mostly machine time | no model: the received-information check points the client at the local recorder |
| TASK-044, TASK-045 | records | The admission record, written by `runner/admission.py` from the committed evidence; the remaining requirements | 20:56 | 20:58 | about 2 min | unavailable |
| TASK-046 (second part) | records | Documentation verifier, workflow check, the three workflow test modules (278 tests), knowledge-summary check at the candidate; the record of checks | 20:57 | 21:00 | about 3 min | no model |
| TASK-047 | records | This record closed; the report | 21:01 | 21:02 | about 1 min | unavailable |
| TASK-049 (review 1) | records | The independent reviewer, a fresh-context subagent: its own worktree and environment, the focused tests, the schedule test, the outcome controls, the access boundary and a probe of code run by the Blender build | 21:18 | 21:45 | about 27 min (worker) | 362,177 tokens and 119 tool uses, as the application reported |
| After review 1 | shared | M1 to M6 and N1 fixed (the confined Blender build and its probes, the output cap and the true bound, the wall limit at the client's start, the interpreter's binding, reconcile and continue); the trial contract's version 5; the records; three complete runs of everything (`2e1321df` and `664c470f`, one stopped) | 21:46 | 23:15 | about 90 min, mostly machine time for the runs | unavailable |

| TASK-049 (review 2) | records | The reviewer, resumed: review 2 of `5dd94bb1`, with its own probes and two interrupted runs | 23:19 | 23:42 | about 23 min (worker) | 446,017 tokens and 45 tool uses, as the application reported |
| After review 2 | shared | M7, N12, N13 and N14 fixed; the trial contract's version 6; everything run again at `baca68bb` | 23:43 | 00:27 | about 44 min, mostly machine time for the runs | unavailable |
| TASK-050 to TASK-052 | records | Review 3 retained; the lease, the merge of PR293, the resulting main's checks, branches and worktrees, the memory closeout and the closing records | 00:37 | 00:51 | about 14 min | unavailable |

## Per route and shared

The packs, tools and adapters are listed by route; the runner, the task sheet, the checking path,
the controls and the launch command serve both routes and are shared. The inputs worker reported
no split of its usage by pack, so each pack's share of model usage is unavailable; its working
time per pack is in the TASK-013 to TASK-016 row. The setup calls to a real model were the toy task
(2,071 input and 86 output tokens) and the eight counting calls (about 66,500 input and 32 output
tokens), each as the provider reported. No cost is divided over assumed future tasks, and no
figure in money applies (PRICED-PROPOSAL.md).
