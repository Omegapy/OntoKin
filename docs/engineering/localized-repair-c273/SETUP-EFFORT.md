# C273 setup effort

This record serves REQ-024. It lists what was built to prepare the direct Blender/Python
route, the shared evaluator and the environment, with the working time and the model usage
of each, while the work is done. It is extended at each task boundary (DEC-012). It holds
no cost of any trial attempt, because this scope runs none.

## How each quantity is taken

- **Working time** is measured: the elapsed wall-clock interval between two timestamps that
  the session's own commands printed (`date -u`), at the start and at the end of the work
  that an entry names. Time between two entries is not attributed to either of them. It
  is the elapsed time of one agent session on this host, waiting
  for tools included; it is not the effort of a person and not a count of active minutes.
  For a worker it is the interval between its assignment and its return as the Director
  observed them.
- **Model usage**: the Claude desktop application reports, on request, the current size of
  a session's context window and the account's plan-limit percentages. It reports no
  cumulative token count for a session, a task or a worker. Cumulative model usage is
  therefore entered as **unavailable**; a context-window reading is recorded only where
  one was taken, and it is a size at one moment, not usage. Whatever the application
  reports about a worker's usage when the worker returns is recorded as reported.
- **Measured** values come from observed timestamps or tool output. **Estimates** are
  labelled as such. No cost is divided over an assumed number of future tasks, and no
  dollar cost is given, because no price was observed.
- **Category** is one of: Blender route (design and its states), shared evaluator (reader,
  extension, scoring, harness, rebuild, controls, package), environment (Blender, worktree
  environments, visual tools), records (task record, contract, applicability, reports).

## The OntoKin route's figures, for comparison

C272 recorded no measured working time. Its [gap record](../localized-repair-c272/GAPS.md)
estimates agent working time for its missing components at about 13 to 18 hours (G1 to G8,
with option A for G3), with the later checks, validation, playback, review and integration on
top. These are **estimates**, labelled so by C272. The OntoKin route itself was built by
earlier milestones whose effort is not recorded in this form; none of it is estimated here.

## Entries

| Task | Category | What was built or done | Start (UTC) | End (UTC) | Working time (measured) | Model usage |
| --- | --- | --- | --- | --- | --- | --- |
| TASK-001 to TASK-003 | records, environment | Startup report; the worktree `../OntoKin-worktrees/c273` and its `.venv`; the task record, START-STATE.json, this record, scope issue 290 | 2026-11-29T03:27:24Z | 2026-11-29T03:36:56Z | 9 min 32 s; the reading of the plan and the required documents before the first timestamp is not included | Unavailable as cumulative usage. Director context window: 304,978 tokens at about 03:36Z (one reading of size) |
| TASK-004, TASK-005 | records | Declaration pushed and read back, draft PR291; recall and the review of `localized-repair-qualification` through `memory-apply` | 2026-11-29T03:36:56Z | 2026-11-29T03:42:35Z | 5 min 39 s, to the last observed timestamp of TASK-005 (the review's preparation); its commit and push are not timed | Unavailable |
| TASK-006 | environment | Blender 4.3.2 for macOS arm64: checksum file read twice, disk image downloaded (5 s) and verified, `Blender.app` copied outside every checkout; the invocation wrapper `harness/blender_env.py`, the identity recorder and its in-Blender probe; two recordings of two runs each; `evidence/BLENDER-DEPENDENCY.json` | 2026-11-29T03:44:30Z | 2026-11-29T03:48:39Z | 4 min 9 s, from the first observed timestamp of the step (the start of the download); the recall and the first checksum read before it are not timed | Unavailable |
