# C274: the Director's response to review 2

This record answers [review 2](REVIEW.md) of `5dd94bb1`, which found M1 to M5 resolved, M6 partly
resolved and one new mandatory finding, M7, with three new notes. The fixes are in `baca68bb`; the
controls, the schedule test and C273's package ran again there (CONTROLS.md, `evidence/`).

| Finding | What changed | Evidence to check |
| --- | --- | --- |
| M7 An interruption during setup leaves an empty record; `reconcile` and `continue` stop with `StopIteration` | An attempt whose record has no `attempt-start` entry never started: no request was sent and its clock had not begun. `reconcile` and `continue` record it in `results.json` as `abandonedBeforeStart` with its directory kept as found, and free its slot, which `continue` runs again under a new identifier (trial contract version 6, section 11) | `runner/test_launch.py` `test_an_interruption_during_setup_frees_the_slot` (the third slot interrupted in its route's setup; `continue` completes all four attempts) |
| M6 (partly) | Resolved with M7: both an interruption while a call is in flight and one during setup are reconciled and continued by command | as above, and `Interrupted`'s two earlier tests |
| N12 The profile allows every program and system service by default | The profile now denies starting any program outside the Blender bundle and the lookup of the services that open applications or URLs (`launchservicesd`, `lsd`, the quarantine resolver); a probe of the access boundary starts `/usr/bin/true` and must be refused (trial contract version 6, section 12). `open` itself was not run, for the reviewer's reason | `runner/test_confinement.py`; `evidence/controls/ACCESS-BOUNDARY.json` (the probe "another program" through `build` and `submit`) |
| N13 Two admission lines describe the old `max_tokens` | Both lines now describe the cap | `TRIAL-ADMISSION.json` `limits` |
| N14 The interpreter's hash covers only the launcher | The framework's shared library `Python` is bound too (`librarySha256`) | `TRIAL-ADMISSION.json` `bindings.interpreter` |
