# C274 independent review 3

This record serves TASK-049 (REQ-033). It is a confirmation limited to what changed since
[review 2](../review-2/REVIEW.md) of `5dd94bb1`, after the Director's
[response](../review-2/RESPONSE.md). It judges M7, the notes N12 to N14, whether any mandatory
finding remains, and gives the final verdict on E1 to E8 for this candidate.

## Reviewer, candidate and context

| Item | Value |
| --- | --- |
| Reviewer | The same subagent of the Director's Claude Code session (Claude Opus 5.5) that made reviews 1 and 2; it built none of the candidate |
| Inspected revision | `5133e27cdd7d2a972da518e0b1f1e4f2d5a8f972`. Its code-final revision `baca68bb` changes 8 files since `5dd94bb1`: `runner/qualify_trial.py`, `runner/blender.sb`, `runner/access_boundary.py`, `runner/admission.py`, `runner/common.py` (contract version 6), `runner/test_launch.py` and records. Since `baca68bb` only `.md` and `.json` files changed |
| Executor | The same review worktree and `.venv`; CPython 3.12.13 on macOS 26.6.2 arm64 (the owner's Mac); `TMPDIR` resolved; `.venv/bin/python -I -B` from the worktree's top; output under `../OntoKin-local/c274/review/` |
| Date | 2026-11-30, 00:00Z to 00:40Z |
| Context | Reviews 1 and 2's context and work, in the same conversation, and the coordinator's message for this review: the candidate, the changed files, and what was run at `baca68bb`. Not a clean test |

## What was run

| Command | Result |
| --- | --- |
| `-m unittest discover -s docs/engineering/localized-repair-c274/runner -p 'test_*.py'` | 40 tests, OK, none skipped (263 s), the new setup-interruption test among them |
| Reviewer's probe `…/review/probe2/probe_confined_r3.py`: a fake-provider Blender attempt through the trial's tools whose prepended Python runs in `build` and in `submit` | Refused (PermissionError): starting `/usr/bin/true`, `/bin/sh -c true`, `/bin/launchctl list`, `/bin/cat`, and `os.posix_spawn` of `/bin/echo`; the answer file, evaluator, run directory, homes and temporary directory by their `/System/Volumes/Data` aliases; `../../..` from the closure. `/etc/hosts` stayed readable. `open` was not run |
| `qualify_trial.py draft-admission --out …/review/draft-3.json` | its `interpreter` binding names the framework library `Python`; the digest I recomputed from `sys.base_prefix/Python` (5,984,672 bytes) is `81e88e84…`, equal to TRIAL-ADMISSION.json's |
| The review 2 reproduction `…/interrupt/interrupt_in_setup.py` with the real preflight: a four-slot fake run interrupted while the third attempt's tools set up its start | slots `finished, finished, started, -`; the third attempt's `attempt.jsonl` has 0 bytes |
| then `qualify_trial.py reconcile --out ../../OntoKin-local/c274/review/interrupt/r3-setup` | exit 0; results written. Attempts 1 and 2 `passed`; slots 3 and 4 `not_run`; `abandonedBeforeStart` names slot 3 with its kept directory and 0 record lines; no quarantine; `complete` false |
| on a copy, `qualify_trial.py continue --admission … --provider fake --out …/interrupt/r3-setup-copy` | exit 0. The preflight passed again; slot 3 ran under a new opaque identifier and slot 4 ran; all four `passed`; the abandoned directory was kept and named; analysis `valid`; `complete` true |

Not run here: the full controls, the schedule test and C273's package. The Director ran them at
`baca68bb` (CONTROLS.md, evidence/CHECKS.json), and they are outside this confirmation's change
set except through the profile, which my probes exercised. Nothing used `--provider cli` or a model.

## Findings

| Item | Verdict | Basis |
| --- | --- | --- |
| M7 `reconcile` and `continue` crash after an interruption in setup | **Resolved** | `_reconcile_slots` treats a record without `attempt-start` as never started: no request sent, the clock not started. It keeps the directory, records the slot under `abandonedBeforeStart` and frees the slot. Both commands succeeded on my reproduction. A setup failure that is not an interruption also stops the run with a `started` slot and an empty record, and is now handled the same way |
| N12 process execution and system services unrestricted | **Resolved** | `(deny process-exec*)` with `process-exec*` allowed only inside the Blender bundle; mach lookups of LaunchServices (`launchservicesd`, `lsd.*`, the quarantine resolver) denied. Every start of another program in my probe was refused. A remaining path through other system services by in-process native calls is untested; I judge it out of proportion for this trial |
| N13 stale `max_tokens` lines in the admission's limits | **Resolved** | Both lines now state the cap (`max_tokens` 8,000) |
| N14 interpreter digest of the launcher only | **Resolved** | `librarySha256` of the framework library, recomputed above |

No mandatory finding remains.

## Final verdict on E1 to E8 for `5133e27c`

| Point | Verdict |
| --- | --- |
| E1 exact versions | **Established** |
| E2 inputs recorded, disallowed information inaccessible | **Established**, within the tested boundary and the admission's named limits (the client's own request bytes; the account's email address in every thread) |
| E3 edits originate from the model | **Established** |
| E4 budgets enforced | **Established** |
| E5 valid edits and refusal mechanisms scored correctly | **Established**, for the frozen literal form (D09) |
| E6 failures and interruptions preserve state and accounting | **Established** |
| E7 boundary and parity controls pass | **Established**, with the disclosed B-O3 exception for the owner |
| E8 one documented command launches the admitted qualification | **Established** |

N5 (the refusal rule's terms), N6 (B-O3) and N11 (the reading of REQ-009) remain for the owner at
closing. The candidate may be integrated as far as this review is concerned.
