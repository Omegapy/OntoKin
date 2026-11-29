# C274: the Director's response to review 1

This record answers [review 1](REVIEW.md) of `a98d3cf5` (TASK-049, REQ-033). It names, for each
mandatory finding and each note, what changed, in which commit, and where the evidence is. The
candidate for review 2 is named in the assignment's launch message.

## Mandatory findings

| Finding | What changed | Commit | Evidence to check |
| --- | --- | --- | --- |
| M1 The Blender build runs the thread's code with host access | Every Blender build of a trial (the start's, `build`, `submit`, the collector's rebuilds) runs under the macOS sandbox profile `runner/blender.sb`, through `runner/confined_blender.py`, a subclass of C273's unchanged `BlenderRoute` that runs C273's unchanged command in its unchanged isolated environment. The build may read only its closure, the Blender bundle, its isolation directory and the system's own files, write only its output and isolation directories, and reach no network. The access-boundary command, which the preflight runs, now puts the thread's own code into `assembly.py` and runs it through `build` and `submit`: it tries the answer file, the evaluator, another attempt's record, the home directory, the clone, a write outside and a connection to a listening socket on this host. Trial contract version 5, section 12 | `4daf5b8f` | `runner/test_confinement.py` (confined: all refused; unconfined: the same probe reaches the answer file and the evaluator); `evidence/controls/ACCESS-BOUNDARY.json` (the code probes' 15 rows); confined builds byte-identical to unconfined ones (controls bl-O1, bl-O7 against the run at `1154af1f`) |
| M2 A relative `--out` crashes the preflight | `qualify_trial.run` and `access_boundary.run` resolve the output directory | `4daf5b8f` | `runner/test_launch.py` `RelativeOutput`; the schedule test at the candidate ran with a relative `--out` |
| M3 The `cli` watchdog starts at 3,600 s | The adapter takes the attempt's remaining wall time at launch (`Hooks.remaining_wall_s`) | `4daf5b8f` | `runner/test_adapter.py` `test_the_wall_limit_bounds_the_first_call` (a reply delayed 40 s ends at a 6-s limit, against the local recorder) |
| M4 One call's output is not capped; the bound is overstated | The client is started with `CLAUDE_CODE_MAX_OUTPUT_TOKENS` set to the attempt's output limit; the capture shows `max_tokens` 8,000 instead of 128,000. `upper_bound()` states the bound that holds: 554,400 counted and 16,000 output tokens per attempt, 19,958,400 and 576,000 for the run. Trial contract version 5, sections 2 and 4; EXECUTION-CONTRACT.md; PRICED-PROPOSAL.md | `4daf5b8f`, `8b2e2448` | `runner/test_adapter.py` `test_the_client_caps_one_call_at_the_remaining_output`; `runner/test_launch.py` `Ceiling`; `evidence/received-information/RECEIVED.json` (`parameters.max_tokens`) |
| M5 The interpreter is not bound | `bindings()` carries the interpreter's implementation, version, binary SHA-256 (equal to C273's `31b9c9a8…`) and platform; the preflight compares it | `4daf5b8f` | `TRIAL-ADMISSION.json` `bindings.interpreter`; the schedule test's preflight (`bindings: interpreter` passed) |
| M6 No command reconciles or continues an interrupted run | A run writes `run-state.json` after every slot. `qualify_trial.py reconcile --out RUN` reconciles the cut-off attempt, finishes what the collector left (`reconcile.finish_collection`), judges what ran and marks the rest `not_run`; `continue` verifies again, reconciles and runs only the slots that never started. A call in flight at an interruption is recorded as an incident response with unknown usage, so the total is missing, never zero. Trial contract version 5, section 11; README.md; MONITORING.md | `4daf5b8f`, `8b2e2448` | `runner/test_launch.py` `Interrupted` (a four-slot run stopped at its third attempt, then reconciled, or continued to completion) |

## Notes

| Note | Disposition |
| --- | --- |
| N1 | Fixed in `2e1321df`: the OntoKin edit reads the candidate's files with what remains of the call's limit, and a failure after the service decided is reconciled from the service (`runner/test_routes.py` `test_a_failure_after_the_service_accepted_is_reconciled`) |
| N2 | Stated as a limit in TRIAL-ADMISSION.json |
| N3 | Stated in EXECUTION-CONTRACT.md's usage mapping |
| N4 | Stated in TRIAL-ADMISSION.json's limits and REMAINING-REQUIREMENTS.md |
| N5 | An owner decision before any result; named in REMAINING-REQUIREMENTS.md and the closing report |
| N6 | The B-O3 limit is in the admission's limits; the owner's acceptance is asked at closing |
| N7 | Not changed: INPUTS.json, the task sheet, PACK-COMPARISON.md and `checks/refusal.py` name the contract version under which each was frozen; changing them would change bound inputs or the checks' code for no change of meaning |
| N8 | Stated in REPORT.md's limits: E3's derivation check covers patches; `module_changes`, which the OntoKin tool definition admits, are not re-derived |
| N9, N10 | Stated as limits in TRIAL-ADMISSION.json |
| N11 | The owner is asked at closing to confirm the reading of REQ-009's third line |
