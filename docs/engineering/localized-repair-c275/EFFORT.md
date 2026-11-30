# C275 effort

This record serves REQ-020 and REQ-029. It lists the working time and the model usage of this
scope's own steps while the work is done, and it is extended at each task boundary. It keeps
the effort of the scope apart from what an attempt of the measured run consumes. Per-attempt
consumption is in the run's official results and the report's tables, and the setup effort of
the routes is in C273's and C274's records, which the report cites.

## How each quantity is taken

As in [C274's effort record](../localized-repair-c274/SETUP-EFFORT.md):

- **Working time** is measured. It is the elapsed wall-clock interval between two timestamps
  that the session's own commands printed (`date -u`) or that a tool reported, at the start
  and at the end of the work that an entry names. Time between two entries is not attributed
  to either of them. It is the elapsed time of one agent session on this host, waiting for
  tools included. It is not the effort of a person and not a count of active minutes. For a
  worker it is the interval between its assignment and its return as the Director observed
  them.
- **Model usage of development:** the Claude desktop application reports no cumulative token
  count for a session, a task or a worker. It is therefore entered as **unavailable**. Whatever
  the application reports about a worker's usage when the worker returns is recorded as
  reported.
- **Model usage of the measured run** is the run's own, taken from the provider's usage
  figures in the attempt records. It is reported in the report's tables and is not entered
  here.
- **Measured** values come from observed timestamps or tool output. **Estimates** are labelled
  as such. No cost is divided over an assumed number of future tasks, and no figure in money
  is given.
- **Category** is one of:
  - **records:** task records, decision and launch records, the report;
  - **launch:** the launch helpers, the measurements, the launch and the following of the run;
  - **preservation:** the inventory, the archive and its copy;
  - **analysis:** the scripts, tables, token parts, accounts and annotations;
  - **checks;**
  - **review;**
  - **environment;**
  - **integration.**

## Entries

| Task | Category | What was done | Start (UTC) | End (UTC) | Working time (measured) | Model usage |
| --- | --- | --- | --- | --- | --- | --- |
| TASK-001 | records | Startup reads (entry document, AGENTS, GOAL, STATUS, ROLE, registry, CURRENT, PROTOCOL, the plan and its phases, the TRD), state reconciliation, doctor and workflow check, plan helper `show` and `validate`, client identity, startup report | about 03:25 (the instruction; first printed timestamp 03:28:35) | 03:29 | about 4 min | unavailable |
| TASK-002 | environment | Fetch, branch and worktree from `origin/main` at `e4236225`, setup preview and setup of the worktree's `.venv`, doctor, interpreter digests | 03:29 | 03:30 | about 1 min | unavailable |
| TASK-003 | records | Task record (requirements, plan, ledger generated from the plan tracker, session checkpoint), the scope's README and this record, the TRD copied and compared byte for byte | 03:30 | 03:35 | about 5 min | unavailable |
| TASK-004, TASK-005 | records | Push, scope issue 294, draft pull request 295, recall with four queries and the capability audit | 03:35 | 03:37 | about 2 min | unavailable |
| TASK-008 | launch | Reading of the launch command, the adapter, the admission record and a test run's records; the measuring script and the wrapper with 20 focused tests; one trial measurement; a documentation lookup on the client's auto-update setting by one subagent | 03:37 | 03:41 | about 4 min | unavailable for the session; the subagent's own usage as the application reported it: 65,792 tokens, 3 tool uses, 25 s |
| TASK-006, TASK-007 | records | The efficiency decision record and the analysis specification | 03:41 | 03:43 | about 2 min | unavailable |
| TASK-009 | records | The one pre-launch message to the owner (four questions) | 03:43 | 13:51 (the owner's answers) | the waiting for the owner, about 10 h 8 min, is not working time and is not attributed | unavailable |
| TASK-009, TASK-010 | records, launch | The authorization in the admission record, the client's settings changed with a backup, the launch record, the commit and push | 13:51 | 13:53 | about 2 min | unavailable |
| TASK-011 | launch | The measurement before the launch | 13:53 | 13:53 | under 1 min | unavailable |
| TASK-012, TASK-013 | launch | The measured run, unattended: the launch command from start to exit, the session waiting | 13:53:32 | 14:08:08 | 14 min 36 s (the run's wall time) | the run's own: 836,358 counted tokens over 36 attempts, in the run's results; the session's own waiting turns: unavailable |
| TASK-015 | launch | The measurement after the last attempt; the client's settings restored and verified | 14:08:08 | 14:08:22 | under 1 min | unavailable |
| TASK-016, TASK-017 | preservation | The preservation script with 8 tests, a non-intrusion check on C274's test run, the chains, the inventory, the archive, its copy on the internal disk and the verifications, the published records | 14:08 | 14:12 | about 4 min | unavailable |
| TASK-018 to TASK-025 | analysis, records | The table, token-part, account and scan scripts with their tests on C274's test run; the tables, token parts and 36 accounts of the measured run; the reading of the 12 N1 explanations and the annotation record; the report with the assessment of X1 to X5 and the recommendation; the list of what a later study requires; the scan and the candidate commit | 14:12 | 14:25 | about 13 min; the session printed no timestamp between these steps, so they are not divided | unavailable |
| TASK-026 | checks | The driver's clean detached worktree with its `.venv`; the routine driver at `2732c263` (machine time 1,338.6 s, in parallel with the work below); the classification against main's run `3b723bd4`; the focused tests, the documentation, workflow and knowledge-summary checks at the candidate; CHECKS.json | 14:24 | 14:50 | about 26 min, mostly the driver's machine time | unavailable |
| TASK-027 | records | The requirements audit (self-review) | 14:26 | 14:50 | interleaved with TASK-026 and TASK-028 | unavailable |
| TASK-028, review 1 by the independent reviewer | review | The reviewer's worktree with its `.venv`; the assignment; review 1 of `2732c263`: four mandatory and ten optional findings | about 14:27 (its launch) | about 14:42 (REVIEW.md written) | 845.5 s as the application reported it | 309,065 tokens and 77 tool uses, as the application reported them for the reviewer |
| TASK-028, the Director's fixes for review 1 | records, analysis | M1 to M4 and O1 to O10; token_parts.py's new fields; RESPONSE.md; commit `fa97b5c9` | about 14:42 | about 14:44 | about 2 min | unavailable |
| TASK-028, review 2 and the confirmation | review | Review 2 of `fa97b5c9`: accept, three optional findings; the Director's fixes (`57c4efa8`); the confirmation of `57c4efa8`: accept | about 14:44 | about 14:49 | 146.1 s and 51.8 s as the application reported them | 346,637 and 357,870 tokens, 16 and 7 tool uses, as the application reported them; whether a count includes the earlier rounds is not stated |
| TASK-029 to TASK-031 | integration, records | The lease commit, PR 295 merged against its expected head, the readback, the resulting-main checks in a clean worktree, the branches and worktrees resolved with the review branch bundled, the raw records verified again, the memory closeout, the integration record, the ledger, CURRENT, STATUS and this record's last row | 14:50 | 14:57 | about 7 min | unavailable |
