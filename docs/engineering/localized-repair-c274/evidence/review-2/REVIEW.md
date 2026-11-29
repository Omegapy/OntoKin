# C274 independent review 2

This record serves TASK-049 (REQ-033). It re-reviews the candidate after the Director's response
to [review 1](../review-1/REVIEW.md) ([RESPONSE.md](../review-1/RESPONSE.md)). For each of review
1's mandatory findings M1 to M6 it judges whether the fix resolves it, against the code and by
running what was needed. It then gives the verdict on E1 to E8 again. One new mandatory finding,
M7, must be resolved, and its change reviewed again, before integration. New notes continue from
N12.

## Reviewer, candidate and criteria

| Item | Value |
| --- | --- |
| Reviewer | The same subagent of the Director's Claude Code session (Claude Opus 5.5) that made review 1. It built none of the candidate and fixed nothing in it |
| Inspected revision | `5dd94bb132ec89bd1efd8e7f7f747a250a44bd42` on `work/c274-agent-trial-preparation`. Code-final revision `664c470f`: `git diff --name-only 664c470f 5dd94bb1` lists only `.md` and `.json` records. `checks/` and `inputs/` are unchanged since review 1. Against base `a5382960`, files are only added, except `README.md` and `docs/workflow/CURRENT.json` |
| Criteria | As in review 1: E1 to E8 and REQ-002 to REQ-033 of TRD-20261129-85AE43D2, revision 4; trial contract version 5; checks contract version 2 |
| Executor | The same review worktree, switched to the candidate, with its existing `.venv` (the lock is unchanged); CPython 3.12.13 on macOS 26.6.2 arm64 (the owner's Mac); `TMPDIR` resolved; every command run as `.venv/bin/python -I -B` from the worktree's top; all output under `../OntoKin-local/c274/review/` |
| Date | 2026-11-29, 23:00Z to 23:45Z |

**Context received.** Review 1's context, given there: the launch message, the project's
instruction files, the owner's private memory index and a Git snapshot. With it, this review's
own earlier work in the same conversation, and the coordinator's message for review 2: the
candidate, the code-final revision, suggested checks, and that N5, N6 and N11 go to the owner. Not
a clean or repository-only test, and not independent of review 1's reading.

## What was run

| Command | Result |
| --- | --- |
| `-m unittest discover -s docs/engineering/localized-repair-c274/runner -p 'test_*.py'` | 39 tests, OK, none skipped (185 s); includes `test_confinement`, `test_launch.RelativeOutput`, `test_launch.Interrupted`, the adapter's wall-limit and output-cap tests against the local recorder |
| the same for `checks` | 79 tests, OK (210 s) |
| `qualify_trial.py draft-admission --out ../../OntoKin-local/c274/review/draft-2.json` | written; its `runner`, `plan`, `inputs`, `tools`, `checks` and `interpreter` bindings equal those of TRIAL-ADMISSION.json |
| `qualify_trial.py run --admission ../../OntoKin-local/c274/review/draft-2.json --provider fake --out ../../OntoKin-local/c274/review/schedule-2` (relative) | 23:27:07Z to 23:37:36Z. Every preflight check `passed`, with `bindings: interpreter` and the access boundary; decision, authorization and model checks `not_run` in fake mode. 36 attempts in RP's order, 6 of 6 `passed` in each route and case; no quarantine; `analysis` `valid`; `complete` |
| `runner/access_boundary.py --out ../../OntoKin-local/c274/review/access-2 --scan ../../OntoKin-local/c274/review/schedule-2` | 48 of 48 refused: 33 path requests, 14 code probes through `build` and `submit`, and the side-effect row. Feedback scan of 126 requests and 108 tool responses: no hit |
| Reviewer's probes (`../OntoKin-local/c274/review/probe2/`): fake-provider Blender attempts through the trial's own tools. Python is prepended to `assembly.py`, then `build` and `submit` run | All refused (PermissionError): the clone's answer file and evaluator by their `/System/Volumes/Data` alias paths; the run directory by its alias; every home by `/System/Volumes/Data/Users`; the temporary directory by its alias; `../../..` from the closure; `/bin/cat` of the answer file in a child process (exit 1); `/bin/ps` of other processes. `/bin/launchctl list` exited 1 with no output. `/etc/hosts`, a system file, was readable |
| Reviewer's interruption 1 (`../OntoKin-local/c274/review/interrupt/interrupt_in_thread.py`): the real preflight, then a four-slot run interrupted while the third attempt's call is in flight | then `qualify_trial.py reconcile --out …` (relative): exit 0; attempts 1 and 2 `passed`, 3 `interrupted`, row incident after start, tokens `missing`; slot 4 `not_run`; `complete` false; no quarantine. On a copy, `qualify_trial.py continue --admission … --provider fake --out …`: exit 0; slot 4 run and `passed`, slot 3 kept as interrupted; `complete` true |
| Reviewer's interruption 2 (`…/interrupt/interrupt_in_setup.py`): the same run interrupted while the third attempt's tools set up its start | then `reconcile`: **exit 1, `StopIteration`**; on a copy, `continue`: **exit 1, the same**; neither wrote `results.json` (M7) |

Not run, and why: anything with `--provider cli` or a model (the review's rules); `runner/received.py`
(its capture at the candidate is recorded, and the adapter's tests above ran against the local
recorder); the full controls, parity and boundary controls, C273's package and `tools/check_local.py`.
Those were run for time by the Director at `664c470f`, and their records were read. A sandbox escape
through LaunchServices (`open`) was not tried, because it would start applications on the owner's
desktop (N12).

## Review 1's mandatory findings

| Finding | Resolved | Basis |
| --- | --- | --- |
| M1 Blender build runs the thread's code with host access | **Yes** | `runner/confined_blender.py` runs C273's unchanged command under `runner/blender.sb` (sandbox-exec) for every trial build: the start's (`tools_blender.py`), `build`, `submit`, and the collector's rebuild, which C273's `rebuild.py` makes through the route object it is given (`qualify_trial._collector`). Checks and inputs run no Blender on the thread's code. The preflight's code probes, `test_confinement` (confined: all refused; unconfined: the answer file and evaluator reached) and my own probes through `build` and `submit` (above) refused every way out that I tried, alias paths included. The confinement's identity is bound in `bindings.tools.blender_python.confinement`. Residual: N12 |
| M2 relative `--out` crashes the preflight | **Yes** | `run` and `access_boundary.run` resolve the path; my schedule run and boundary run used relative paths and passed |
| M3 the `cli` watchdog starts at 3,600 s | **Yes** | `adapter.py` sets the first deadline from `Hooks.remaining_wall_s()` at launch; `test_adapter` shows a reply delayed 40 s ended at a 6-s limit against the recorder (ran here) |
| M4 one call's output uncapped; bound overstated | **Yes** | The client is started with `CLAUDE_CODE_MAX_OUTPUT_TOKENS` set to the attempt's remaining output allowance (8,000 at start). The recaptured requests show `max_tokens` 8,000 on all six route-and-case captures. `upper_bound()` and trial contract version 5 section 4 now state a bound that holds under the after-call rule: the limit, plus one further call whose input is at most the limit plus 24 results of at most 12,000 bytes, plus the cap. That is 554,400 counted and 16,000 output tokens per attempt, 19,958,400 and 576,000 per run. PRICED-PROPOSAL.md and EXECUTION-CONTRACT.md agree. Two stale lines in the admission's limits remain (N13) |
| M5 interpreter unbound | **Yes** | `bindings.interpreter` (implementation, version, binary SHA-256, size, platform), compared in the preflight (`bindings: interpreter` passed). The digest is of the launcher (N14) |
| M6 interrupted run has no command | **Partly** | `run-state.json` after every slot, and `qualify_trial.py reconcile` and `continue` exist and work for an interruption with an attempt in flight (interruption 1). They fail for an interruption during an attempt's setup (M7) |

## New mandatory finding

**M7. `reconcile` and `continue` crash on a run that was interrupted during an attempt's setup (E6,
REQ-020; review 1, M6).** `attempt.run_attempt` creates the record file (`AttemptRecord`, which
`touch`es `attempt.jsonl`) before `tools.setup()`. Only after setup does it append `attempt-start`.
The setup builds the start (Blender) or creates it in the service (OntoKin), about a second of each
attempt. An interruption there leaves the slot `started` with an empty `attempt.jsonl`.
`_reconcile_slots` sees that the file exists and calls `reconcile.reconcile_unfinished`, which
raises `StopIteration` at `next(… "attempt-start")`. Both commands then exit 1 and write no results,
so the run can be neither closed nor continued by its documented commands. An exception other
than an interruption in `tools.setup()` reaches the same state: `run_attempt` does not catch it,
the run stops, and the slot stays `started` with an empty record. One example is the service
refusing to create the start. Reproduced above, on the real preflight and the real commands.
Resolution: treat a record without `attempt-start` as an attempt that never dispatched. Free the
slot as for a missing record, keeping the directory, or record it as an incident of setup, timed
apart (RP `wallAccounting`). Catch a setup failure in `run_attempt` the same way. Add a test of
both.

## Exit points at `5dd94bb1`

| Point | Verdict | Change from review 1 |
| --- | --- | --- |
| E1 | **Established** | M5 resolved; the confinement is bound too (N14) |
| E2 | **Established**, within the tested boundary and the named limits (the client's own request bytes; the account's email address in every thread) | M1 resolved; residual N12 |
| E3 | **Established** | Unchanged; the replay of `edit_file` calls also covers code that a thread runs in `build`, which can no longer write the workspace |
| E4 | **Established** | M3 and M4 resolved; N13 |
| E5 | **Established** (frozen literal form) | Checks unchanged since review 1, where 30 of 30 outcome controls passed in my run; the 79 checks tests and the schedule pass at the candidate; the Director's controls at `664c470f` read |
| E6 | **Partly established** | In-flight interruption reconciled and continued by command; setup-window interruption not (M7) |
| E7 | **Established, with the disclosed B-O3 exception** (to the owner) | Unchanged |
| E8 | **Established** | M2 resolved: the documented command with a relative `--out` ran all 36 attempts and wrote the tables; `cli` mode refuses without an authorization (read, not run). Its recovery commands are subject to M7 |

## Notes

New:

- **N12.** `runner/blender.sb` is a deny list over `(allow default)`. It closes the file system and the network to the build's own process tree, which every probe I tried confirmed. But process execution and the system's services, such as mach lookups and LaunchServices, are not restricted. A thread's code could therefore ask a service outside the sandbox to run something for it; `/usr/bin/open` with a script would be one way. `launchctl list` failed inside, and `open` was not tried (it would start applications). The record's "reach no network" holds for the build's own processes only. Before admission, either allow `process-exec` only for the Blender executable, with a narrower mach policy or a `(deny default)` profile, and test it; or name this residual in TRIAL-ADMISSION.json's limits.
- **N13.** Two lines of TRIAL-ADMISSION.json `limits` still describe the old state: "The client sets max_tokens itself; …" and "… the client sends its own max_tokens …". The client's `max_tokens` is now the runner's cap (8,000, in the recapture). The new bound line beside them is correct; update the two lines.
- **N14.** `bindings.interpreter.binarySha256` is the digest of the 52,448-byte executable that `.venv/bin/python` resolves to, the framework build's launcher. The interpreter itself lives in the Python framework library, which is not hashed, so the `version` field binds the release. That equals C273's binding (`31b9c9a8…`) and is adequate, but the field's description should say so.

On review 1's notes: I accept the dispositions of N1 (fixed; `test_routes` ran here), N2, N3, N4, N8, N9 and N10 (stated as limits, which I read). For N7, the Director's reason for leaving the version references is that changing them would change bound inputs or the checks' digest for no change of meaning. I accept it. N5, N6 and N11 go to the owner at closing, as the coordinator states.

## Disposition

M1 to M5 are resolved. M6 is resolved except for the setup window, which is M7. E1 to E5, E7 and
E8 are established, E7 with B-O3 for the owner. E6 is partly established. Integrate after M7 is
fixed and its change is reviewed again. N12 should be settled, by a tighter profile or a named
limit, before the admission is relied on.
