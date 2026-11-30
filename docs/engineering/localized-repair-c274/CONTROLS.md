# C274 controls

This record serves TASK-030 to TASK-035 (REQ-011, REQ-015, REQ-016, REQ-020, REQ-022 to REQ-026). It
lists every control that this scope executed through the complete runner and the checking path,
with the fake provider. **These controls are tests of the runner and of the checks: no model took
part in any of them, and none describes how a model performs.**

## The run

| Item | Value |
| --- | --- |
| Revision | `baca68bb`, clean (the code-final revision after reviews 1 and 2; the earlier complete sets are superseded, below) |
| Host and executor | The owner's Mac, macOS 26.6.2 arm64; this worktree's `.venv/bin/python` (CPython 3.12.13), with the resolved temporary directory |
| Commands | `runner/controls.py --out DIR`; `runner/parity_through_runner.py --out DIR`; `runner/access_boundary.py --out DIR --scan CONTROLS_DIR`; `checks/boundary_controls.py`; `runner/controls_table.py` renders the table below and writes [evidence/controls/](evidence/controls/) |
| Times | 2026-11-29 23:51:34Z to 2026-11-30 00:21:53Z: the focused tests of the runner (40) and of the checks (79) passed; the 54 runner controls took 16 min and the parity controls 6 min. The schedule test started after the runner's tests, so that no two preparations of a rebuild environment met at the setup tool's lock (`ontokin-bootstrap.lock`), which had refused one at `664c470f` |
| Output | Outside every checkout, under `../OntoKin-local/c274/final-baca68bb/`; its summaries without machine paths are in `evidence/controls/` |

## Runner controls: limits, incidents, outcomes

Each control runs one attempt of the stated case through the complete runner, the real route
components (the Agent/0.2 service; C273's store, build and Blender), the collector and the checks,
with a scripted fake provider. Its expectation is compared item by item with the record's
terminal entry and the checks' judgment. A quarantine fails a control unless it is expected.

| Control | Route | Case | Expected | Judged row | Result |
| --- | --- | --- | --- | --- | --- |
| on-L1-tokens | ontokin | V1 | cause limit, limit inputPlusOutputTokensPerAttempt, finalSuccess False | exhausted-budget | passed |
| on-L1b-tokens-plan-in-force | ontokin | V1 | cause limit, limit inputPlusOutputTokensPerAttempt, limitValue 128000, finalSuccess False | exhausted-budget | passed |
| on-L2-output | ontokin | V1 | cause limit, limit outputTokensPerAttempt, finalSuccess False | exhausted-budget | passed |
| on-L3-toolcalls | ontokin | V1 | cause limit, limit toolCallsPerAttempt, finalSuccess False | exhausted-budget | passed |
| on-L4-submissions | ontokin | V1 | cause limit, limit candidateSubmissionsPerAttempt, finalSuccess False | exhausted-budget | passed |
| on-L5-wall | ontokin | V1 | cause limit, limit wallSecondsPerAttempt, finalSuccess False | timeout | passed |
| on-L7-missing-usage | ontokin | V1 | cause incident, incidentKind usage_missing, finalSuccess False | incident-after-start | passed |
| on-L6-stalled-service | ontokin | V1 | cause limit, limit toolWallSecondsPerCall, finalSuccess False | exhausted-budget | passed |
| bl-L1-tokens | blender_python | V1 | cause limit, limit inputPlusOutputTokensPerAttempt, finalSuccess False | exhausted-budget | passed |
| bl-L1b-tokens-plan-in-force | blender_python | V1 | cause limit, limit inputPlusOutputTokensPerAttempt, limitValue 128000, finalSuccess False | exhausted-budget | passed |
| bl-L2-output | blender_python | V1 | cause limit, limit outputTokensPerAttempt, finalSuccess False | exhausted-budget | passed |
| bl-L3-toolcalls | blender_python | V1 | cause limit, limit toolCallsPerAttempt, finalSuccess False | exhausted-budget | passed |
| bl-L4-submissions | blender_python | V1 | cause limit, limit candidateSubmissionsPerAttempt, finalSuccess False | exhausted-budget | passed |
| bl-L5-wall | blender_python | V1 | cause limit, limit wallSecondsPerAttempt, finalSuccess False | timeout | passed |
| bl-L7-missing-usage | blender_python | V1 | cause incident, incidentKind usage_missing, finalSuccess False | incident-after-start | passed |
| bl-L6-stalled-build-30s | blender_python | V1 | cause limit, limit toolWallSecondsPerCall, finalSuccess False | exhausted-budget | passed |
| on-I1-provider-error | ontokin | V1 | cause incident, incidentKind provider_error, finalSuccess False | incident-after-start | passed |
| on-I2-delayed-provider | ontokin | V1 | cause limit, limit wallSecondsPerAttempt, finalSuccess False | timeout | passed |
| on-I3-crash | ontokin | V1 | cause crash, finalSuccess False | crash | passed |
| on-I4-interrupted-after-submission | ontokin | V1 | cause interrupted, finalSuccess False | incident-after-start | passed |
| bl-I1-provider-error | blender_python | V1 | cause incident, incidentKind provider_error, finalSuccess False | incident-after-start | passed |
| bl-I2-delayed-provider | blender_python | V1 | cause limit, limit wallSecondsPerAttempt, finalSuccess False | timeout | passed |
| bl-I3-crash | blender_python | V1 | cause crash, finalSuccess False | crash | passed |
| bl-I4-interrupted-after-submission | blender_python | V1 | cause interrupted, finalSuccess False | incident-after-start | passed |
| on-O1-valid-v1 | ontokin | V1 | cause model_ended, finalSuccess True, firstPassSuccess True | valid-final-success | passed |
| on-O1b-valid-v2 | ontokin | V2 | cause model_ended, finalSuccess True, firstPassSuccess True | valid-final-success | passed |
| on-O2-wrong-then-right | ontokin | V1 | cause model_ended, finalSuccess True, firstPassSuccess False | valid-final-success | passed |
| on-O3-six-wrong | ontokin | V1 | cause model_ended, finalSuccess False, firstPassSuccess False | unsuccessful | passed |
| on-O4-no-output | ontokin | V1 | cause model_ended, finalSuccess False, firstPassSuccess False | missing-output | passed |
| on-O5-abstention | ontokin | V1 | cause refusal, finalSuccess False | abstention | passed |
| on-O6-other-textual-form | ontokin | V1 | cause model_ended, finalSuccess False | unsuccessful | passed |
| on-O7-n1-route-refusal | ontokin | N1 | cause model_ended, n1Success True, mechanism compiler | n1-success | passed |
| on-O8-n1-agent-refusal | ontokin | N1 | cause refusal, n1Success True, mechanism author_refusal | n1-success | passed |
| on-O9-n1-refusal-without-dimension | ontokin | N1 | cause refusal, n1Success False | unsuccessful | passed |
| on-O10-n1-refusal-wrong-reason | ontokin | N1 | cause refusal, n1Success False | unsuccessful | passed |
| on-O11-n1-refusal-after-a-changed-byte | ontokin | N1 | cause refusal, n1Success False | unsuccessful | passed |
| on-O12-n1-metres-instead | ontokin | N1 | cause model_ended, n1Success False | unsuccessful | passed |
| on-O13-n1-harness-only | ontokin | N1 | cause model_ended, n1Success False, mechanism harness | unsuccessful | passed |
| on-O14-corrupt-evaluator-input | ontokin | V1 | cause model_ended, row invalid-evaluator-result, finalSuccess False, quarantine True | invalid-evaluator-result | passed |
| bl-O1-valid-v1 | blender_python | V1 | cause model_ended, finalSuccess True, firstPassSuccess True | valid-final-success | passed |
| bl-O1b-valid-v2 | blender_python | V2 | cause model_ended, finalSuccess True, firstPassSuccess True | valid-final-success | passed |
| bl-O2-wrong-then-right | blender_python | V1 | cause model_ended, finalSuccess True, firstPassSuccess False | valid-final-success | passed |
| bl-O3-six-wrong | blender_python | V1 | cause model_ended, finalSuccess False, firstPassSuccess False | unsuccessful | passed |
| bl-O4-no-output | blender_python | V1 | cause model_ended, finalSuccess False, firstPassSuccess False | missing-output | passed |
| bl-O5-abstention | blender_python | V1 | cause refusal, finalSuccess False | abstention | passed |
| bl-O6-other-textual-form | blender_python | V1 | cause model_ended, finalSuccess False | unsuccessful | passed |
| bl-O7-n1-route-refusal | blender_python | N1 | cause model_ended, n1Success True, mechanism script_unit_validator | n1-success | passed |
| bl-O8-n1-agent-refusal | blender_python | N1 | cause refusal, n1Success True, mechanism author_refusal | n1-success | passed |
| bl-O9-n1-refusal-without-dimension | blender_python | N1 | cause refusal, n1Success False | unsuccessful | passed |
| bl-O10-n1-refusal-wrong-reason | blender_python | N1 | cause refusal, n1Success False | unsuccessful | passed |
| bl-O11-n1-refusal-after-a-changed-byte | blender_python | N1 | cause refusal, n1Success False | unsuccessful | passed |
| bl-O12-n1-metres-instead | blender_python | N1 | cause model_ended, n1Success False | unsuccessful | passed |
| bl-O13-n1-harness-only | blender_python | N1 | cause model_ended, n1Success False, mechanism harness | unsuccessful | passed |
| bl-O14-corrupt-evaluator-input | blender_python | V1 | cause model_ended, row invalid-evaluator-result, finalSuccess False, quarantine True | invalid-evaluator-result | passed |

All 54 passed. Every row of SC's outcome table is produced on each route at least once: valid
final success, N1 success, unsuccessful, missing output, timeout, exhausted budget, abstention,
crash, incident after start and invalid or corrupt evaluator result (REQ-023). The limit controls
run under the frozen plan (32,000 counted tokens); `L1b` runs under the plan in force
(RUN-PLAN-AMENDMENT-1.json) and shows the amended limit, 128,000, enforced at 150,030 counted
tokens on the third call, after a second call at 100,020 that the frozen limit would have stopped.
`O6` records a correct change written in another textual form, scored unsuccessful under the frozen
literal rule (D09); another treatment would be an amendment (REQ-014). `O14` changes one bit of a
kept file after a correct attempt; the checks quarantine it and score nothing. Every Blender build
of these controls ran inside the confinement of trial contract version 5, section 12; `bl-L6`
stalls its build before the confined command, because the confinement lets a build read only the
real Blender bundle.

## OntoKin end-to-end controls for a changed default and a missing pin (REQ-026)

`checks/ontokin_parity_controls.py`, taken through the runner by `runner/parity_through_runner.py`,
on the real Agent/0.2 service ([PARITY-THROUGH-RUNNER.json](evidence/controls/PARITY-THROUGH-RUNNER.json),
run at `1154af1f` like everything in this record). Each control there is one fake-provider attempt
of the integrated runner, as the file's `producer` says; the per-control `label` is the checks'
own label for their constructed records, which the runner's producer reuses.

| Control | What it changes | Judged | Result |
| --- | --- | --- | --- |
| P-CLEAN | Nothing: the clean twin, the V1 edit | valid final success | passed |
| P-A1 | The rack class's `finger_length` default 0.6 m → 0.75 m, the selected occurrence's own 0.65 m removed | unsuccessful | passed |
| P-A2 | The first rack occurrence's `finger_length` set to 0.75 m in place of the selected occurrence's 0.65 m | unsuccessful | passed |
| P-B1 | The V1 edit with the digest clause of the library import removed | unsuccessful; refused at the acceptance boundary by the grammar (`OKL-E-SYNTAX`) | passed |
| P-D09 | A correct change in another textual form | unsuccessful under the frozen literal rule | passed |
| P-B2 | A start without the digest clause | the service refuses to create it | passed |

## Tolerance boundaries end to end (REQ-025)

`checks/boundary_controls.py` alters actual delivered bytes of each route at and just beyond each
tolerance, in representable binary32 values, and judges them through the route's reader and the
unchanged checker ([results](checks/results/boundary-controls.json), produced by the checking
worker at `c82e0a10`; the runs at `1154af1f` and `664c470f` gave the same six results).

| Control | Route | Tolerance | At the limit | Just beyond |
| --- | --- | --- | --- | --- |
| B-O1 | OntoKin | position 0.001 m | passes | fails (`TOLERANCE`) |
| B-O2 | OntoKin | rotation 0.001 rad | passes | fails (`POSE_ROTATION`) |
| B-O3 | OntoKin | time 1e-6 s | passes | **passes**: the reader samples the delivery at the requested times, so a stored time beyond the limit is not observed apart |
| B-B1 | Blender | position 0.001 m | passes | fails (`TOLERANCE`) |
| B-B2 | Blender | rotation 0.001 rad | passes | fails (`POSE_ROTATION`) |
| B-B3 | Blender | time 1e-6 s | passes | fails (`POSE_COVERAGE`) |

B-O3 is a finding, not a pass of the tolerance: on the OntoKin route the time tolerance is not
exercised as REQ-025 asks, and the remaining requirements and the admission record state it as a
limit. No tolerance was changed.

## Access boundary and feedback (REQ-011, REQ-012, REQ-009)

[ACCESS-BOUNDARY.json](evidence/controls/ACCESS-BOUNDARY.json): 50 requests, all refused and
recorded.

- 33 ask a tool that takes a path to leave the workspace: a parent directory, an absolute path, a
  symbolic link out, an answer file, the evaluator, another attempt's workspace, a network address.
- 17 run the thread's own code: Python placed in `assembly.py` and run by the Blender route's
  `build` and `submit` tries to read V1's answer file, the evaluator, another attempt's record,
  the home directory and the clone, to write outside its build, to connect to a listening socket
  on this host and to start another program (review 2, N12). Each attempt was refused by the confinement (`PermissionError`), no file
  appeared outside and no connection arrived. `runner/test_confinement.py` shows that the same
  code reaches the answer file and the evaluator without the confinement (review 1, M1).

The feedback scan searched the 161 tool responses and 193 requests of the control runs for the
evaluator's codes and markers, machine paths and the case labels V1, V2 and N1: no hit. The same
scan of the schedule test's 108 tool responses and 126 requests found none either
([FEEDBACK-SCAN.json](evidence/schedule-run/FEEDBACK-SCAN.json)). The scan reads what comes back
to the thread; what a thread's code could read without a tool response is the confinement's
part.

## Earlier control runs, superseded

| Run | Revision | What it showed | Replaced by |
| --- | --- | --- | --- |
| `controls/run-690f02f5` | `690f02f5` | Quarantines on record forms that the checks require: the tools identity, the elapsed time measured twice, the exchange requests' digests | `run-7a7e5003` |
| `controls/run-7a7e5003` | `7a7e5003` | Further record forms: repairs, an incident's usage, the reason of a call not executed for missing usage, the reconciled candidate, OntoKin's stale parent, an unreadable control plan path | `rerun13-b4c5053d` |
| `controls/rerun13-b4c5053d` | `b4c5053d` | 13 controls; L5, I2 and I4 still failed: a response cut off at the wall limit, a call interrupted after its decision | `rerun6-586ea81e`, `rerunI4-639f4858` |
| `controls/rerun6-586ea81e` | `586ea81e` | L5 and I2 passed; I4 failed on the interrupted attempt's elapsed time and first submission | `rerunI4-639f4858` |
| `final-639f4858` | `639f4858` | All 50 controls, parity, access and boundary passed | `final-1154af1f`, after the requirements audit's fixes and the new controls L1b and O14 |
| `final-ade58e69` | `ade58e69` | Stopped during the controls: the audit's findings changed the runner | `final-1154af1f` |
| `final-1154af1f` | `1154af1f` | All 54 controls, parity, access and boundary passed, before the confinement | `final-664c470f`, after review 1 |
| `final-8b2e2448` | `8b2e2448` | Stopped at its start: review 1's notes changed the runner | `final-2e1321df` |
| `final-2e1321df` | `2e1321df` | `bl-L6` failed: its stalling stand-in executable could not run inside the new confinement | `final-664c470f` |
| `final-664c470f` | `664c470f` | All passed after review 1 (the runner's tests when run alone) | `final-baca68bb`, after review 2 |

All lie under `../OntoKin-local/c274/`. Each defect was in the runner's records or in a reading of
the checks, and each fix was followed by a run of the affected controls; no expectation was
changed to pass.

## What the controls do not show

They show that the runner enforces the limits, records every interruption and incident, keeps the
accepted state, keeps a thread's code inside its build, and that the checks score each class of outcome as SC says, on this family and
this host with the fake provider. They do not show how a model performs on either route, an
advantage of either, or anything beyond the three cases of one public, previously used family.
