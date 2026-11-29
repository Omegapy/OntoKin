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
| TASK-039, TASK-040 | setup (provider) | Eight neutral counting calls on the owner's subscription; workload record; priced proposal | 18:59:36 | 19:00:05 (calls); record to 19:10 | under 1 min of calls; about 10 min in all | about 66,500 input and 32 output tokens over the eight calls, as the provider reported (COUNTS.json); no money |
| TASK-041 | records | The owner's decision to amend the token limit; the amendment and the decision record | 19:10 | 19:15 | about 5 min, waiting for the owner included | unavailable |
