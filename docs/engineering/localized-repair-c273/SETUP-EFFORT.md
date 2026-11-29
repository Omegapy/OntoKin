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
| TASK-007 | records | [COVERAGE.md](COVERAGE.md): the coverage of C272's behaviors and the reuse table | 2026-11-29T03:49:08Z | 2026-11-29T03:51:02Z | 1 min 54 s, between the two commits | Unavailable |
| TASK-008 | records, environment | The exporter probe and its report script (two probe recordings, the investigation of the varying sphere face order), [CONTRACT.md](CONTRACT.md) version 1 | 2026-11-29T03:51:02Z | 2026-11-29T04:05:42Z | 14 min 40 s, between the two commits | Unavailable |
| TASK-009 | records | [APPLICABILITY.md](APPLICABILITY.md) and its check against C255's 59 fields | 2026-11-29T04:05:42Z | 2026-11-29T04:07:32Z | 1 min 50 s, between the two commits | Unavailable |
| TASK-010 (Director's part) | environment, records | The two worker worktrees with their own environments, contract version 2, the two assignments | 2026-11-29T04:07:32Z | 2026-11-29T04:11:22Z | 3 min 50 s, between the two commits | Unavailable |
| TASK-019, TASK-020 | shared evaluator | The staging, revision and promotion harness, the route adapter, the accepted-state record, the scripted client, the protocol exercise, the clean-rebuild procedure, 12 focused tests on a stand-in route | 2026-11-29T04:12:09Z | 2026-11-29T04:18:11Z | 6 min 2 s, from the workers' launch to the commit | Unavailable |
| TASK-010, round 1 of the design worker | Blender route | Read the contract and returned agreement, one objection and three questions; no code | 2026-11-29T04:11:22Z | before 2026-11-29T04:29:53Z | 1,003 s as the application reported it (1,003,468 ms) | 239,196 tokens, 33 tool uses, as reported by the application for the worker |
| TASK-010, round 1 of the checking worker | shared evaluator | Read the contract, C255 and C272 and returned agreement with nine points to settle; no code | 2026-11-29T04:11:22Z | after the design worker | 1,063 s as the application reported it (1,063,203 ms) | 289,737 tokens, 35 tool uses, as reported by the application for the worker |
| TASK-010 (Director's second part) | records | The answers, contract version 3, the harness's records brought to version 3, the round-2 messages | 2026-11-29T04:29:53Z | 2026-11-29T04:37:30Z | 7 min 37 s, between two timestamps the session printed | Unavailable |
| TASK-025, TASK-026 and TASK-030 (drafts) | shared evaluator | Drafts of the package entry `harness/package.py`, the end-to-end controls `harness/controls.py`, the GLB editor, the exposure tool `harness/exposure.py` and the package's README, written while the workers' round 2 ran; commit `60d2623e` | not observed | 2026-11-29T04:40:18Z | not separately timed; the commit came 1 min 59 s after the previous one | Unavailable |
| TASK-011 to TASK-014, round 2 of the design worker | Blender route | The design: `route/definitions.py`, `route/build.py`, `route/unit_check.py`, `route/quantities.py`, the five entry variants, `MANIFEST.json`, three test files, `README.md` (1,363 lines), commit `25b68154` | about 2026-11-29T04:36Z (the round-2 message) | before 2026-11-29T04:55Z (its return) | 1,108 s as the application reported it (1,108,096 ms) | 404,279 tokens, 45 tool uses, as the application reported them at the end of round 2; whether the count includes round 1 is not stated |
| TASK-021 (first part) | shared evaluator | The design merged into the scope branch; a trial of V1, V2, N1 and the protocol exercise through the harness on the real route (10.2 s); the build-level controls | 2026-11-29T04:55Z | 2026-11-29T04:57:01Z | about 2 min | Unavailable |
| TASK-015 to TASK-018, round 2 of the checking worker | shared evaluator | The reader, the scoring step, the case judgment, the extension with its contract, the reader's corruption controls and the extension's controls, fixtures (a Blender probe scene of its own and a synthetic GLB), 68 tests, `README.md` (30 files, 16,704 lines), commit `cdba46f2` | about 2026-11-29T04:36Z (the round-2 message) | after the design worker | 2,541 s as the application reported it (2,541,272 ms) | 635,398 tokens, 77 tool uses, as the application reported them at the end of round 2 |
| TASK-021 (second part) | shared evaluator | The checks merged; all focused tests, C255's tests and the preservation diff run on the merged tree; the case judgment, the reader's corruption controls and the 17 end-to-end controls of that time run on the trial's actual records and GLBs (the commit message of `c75c71e4` says 18, a miscount) | after the checks' return | 2026-11-29T05:23:10Z (the commit `c75c71e4`) | the span after the checking worker's return, not separately timed | Unavailable |
| TASK-021 (third part) | shared evaluator | The first run of the package entry, at `c75c71e4`, stopped at the reader's corruption controls: the harness's GLB editor had shadowed the checks' module of the same name ([FAILED-RUN.json](evidence/package-run/failed-c75c71e4/FAILED-RUN.json)). The harness's editor renamed `glb_bytes.py`, with a test against the collision; commit `028e6e4e` | 2026-11-29T05:23:10Z | 2026-11-29T05:27:51Z | 4 min 41 s, between the two commits | Unavailable |
| TASK-022 to TASK-026 | shared evaluator | Two runs of the package entry at `028e6e4e` (227.0 s and 237.0 s by their own records), found equal by the new `harness/compare_runs.py`; the first run's path-free evidence published by the new `harness/publish_evidence.py`; commit `a81f0d5b` | 2026-11-29T05:27:51Z | 2026-11-29T05:37:09Z | 9 min 18 s, between the two commits | Unavailable |
| TASK-025 (second part) | shared evaluator | Five more end-to-end controls, E10 to E14: ownership, hinge, follow, unit and retained bytes; commit `2533f581` | 2026-11-29T05:37:09Z | 2026-11-29T05:38:58Z | 1 min 49 s, between the two commits | Unavailable |
| TASK-026, TASK-028 to TASK-030 | shared evaluator, records | Two runs at `2533f581` (231.7 s and 231.5 s), equal; their evidence published and the run at `028e6e4e` marked superseded; [CONTROLS.md](CONTROLS.md), [ADMISSION.json](ADMISSION.json) with `harness/admission.py`, [REMAINING-TRIAL-REQUIREMENTS.md](REMAINING-TRIAL-REQUIREMENTS.md), [EXPOSURE-MANIFEST.json](EXPOSURE-MANIFEST.json); commit `156df75e` | 2026-11-29T05:38:58Z | 2026-11-29T05:48:15Z | 9 min 17 s, between the two commits | Unavailable |
| TASK-027 | environment, shared evaluator | The visual tools installed in the worktree by `tools/bootstrap_local.py` (6 s; nothing downloaded for the browser); the two delivered GLB files and a truncated copy validated; the edited V1 playback captured with C272's script and its six frames looked at; the doctor run; [evidence/visual/](evidence/visual/PLAYBACK.md) | 2026-11-29T05:48:34Z | 2026-11-29T05:58:43Z | 10 min 9 s, to the last timestamp the session printed before the commit; it includes the recovery after the context summary | Unavailable |
| TASK-031 to TASK-033 | shared evaluator, environment, records | The checks worktree `c273-driver` with its own `.venv` (8 s); the routine driver at `0152fc8f` (1249 s) and the focused checks (2 min 10 s); the comparison with main's recorded run and [CHECKS.json](evidence/CHECKS.json). While the driver ran: the workers' round-2 returns added to their records, the OntoKin route's deliveries published by `harness/publish_evidence.py --complete`, the run index, [REPORT.md](REPORT.md), [REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md), the README's evidence section, and the reviewer's worktree with its `.venv` | 2026-11-29T05:58:57Z | 2026-11-29T06:22:11Z | 23 min 14 s, to the last timestamp the session printed before the commit | Unavailable |
| TASK-034, review 1 by the independent reviewer | shared evaluator | Read the candidate `0a0dbf49` and its evidence; ran the package, the focused tests, C272's observer regression and an independent decoder of its own; wrote [review 1](evidence/review-1/REVIEW.md): four mandatory findings, eight optional observations | between 2026-11-29T06:23:46Z and 06:24:29Z (its launch) | 2026-11-29T06:49Z (REVIEW.md written) | 1,525 s as the application reported it (1,525,205 ms) | 588,271 tokens, 136 tool uses, as the application reported them for the reviewer |

Commit times are the committer timestamps that Git recorded, converted to UTC; they are observed values. The rows follow the order in which the work ended.
