# C278 requirements audit

TASK-028. This audit checks every acceptance line of the requirements against the scope's
committed records.

- **Scope:** C278, stage 1U, the Unreal Engine 5.8.4 feasibility trial.
- **Plan:** PLAN-20261201-74587994, revision 3.
- **Requirements:** [TRDs/trd_stage-1u-unreal-engine-5-8-4-feasibility-trial_2026-11-30.md][trd]
  (TRD-20261130-E9091DAD, revision 3).
- **Audited:** 2026-12-01, first at commit `fe91e1e3` of `work/c278-unreal-trial` (about 17:50Z).
- **Updated:** 2026-12-01 between 18:17Z and 18:20Z, after the fixes that the first draft asked for, for the
  review candidate: the commit after `dfd387cd` that adds this revision.
- **Closed:** 2026-12-01 at about 19:03Z, in the closing commit on main after PR304 (`8c5397ca`); the
  rows pending integration are now shown.
- **Revised after review 1:** 2026-12-01 after 18:40Z, for its findings M1 to M4 and the optional
  ones taken ([RESPONSE.md][review1-response]); the rows it changed say so.

Each requirement below has one row per acceptance line, 126 rows in all. Every cited file was
opened in the candidate's tree, and each row says only what the file says. `HEAD` in a row's
command means the candidate. [CHECKS.json][checks] and [PRESERVATION.json][preservation] name the
commit whose tree they checked.

| Verdict | Meaning | Rows |
| --- | --- | --- |
| `met` | The record shows the line as written | 117 |
| `met with a recorded departure` | Met, with a departure from the plan or the procedure that a record names | 9 |
| `not met` | The records do not show the line as written | 0 |
| `pending: integration` | Can only be shown after the merge into main (TASK-030 to TASK-032) | 0 |
| `pending: review` | Rests on review 1 (TASK-029) or on the check record, which review 1 inspects | 0 |

## REQ-001 — Work starts in local mode, after the owner has selected the scope

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| No task record, branch or worktree before the owner's selection; approving the TRD is not the selection | met | [REQUIREMENTS.md][reqs] "Authority and selection" (selection at 02:35Z; nothing existed before it); [review 0, round 1][review0-1] (branch made at 02:46:55Z, declaration commit at 02:51:19Z) |
| Startup report before the first change names the heads, changes, worktrees, work branches and lease | met | [SESSION.md][session] "Source" and "Coordination" hold these observations; the first checkpoint (`cbc29979`) states that the report was given before the first change. The reply itself is not in the repository, and [review 0, round 3][review0-3] could not verify it |
| Task ID chosen after the reconciliation, unused everywhere, distinct from stage 2's | met | [SESSION.md][session] "Label": proposed by the C277 Director in `8614922e`, confirmed unused at about 02:45Z; [review 0, round 2][review0-2] (O6 closed) |
| Task record names mode `local`, RH2's revision `95892ba5` and the later decisions relied on | met | [task.json][task] `execution_mode`, `sources.reviewed_base`, `sources.decisions_after_base` (six entries) |
| The owner is never asked again to approve the download or the installation | met | [REQUIREMENTS.md][reqs]; [OWNER-STEPS.md][owner-steps], opening paragraph; [UNREAL-DEPENDENCY.json][dependency] `approval.note` |
| GOAL's wording treated as approved; nothing reopened | met | [task.json][task] `sources.relied_on_at_base`; [REQUIREMENTS.md][reqs] "Base" |

## REQ-002 — One dated record holds the owner's Unreal approval and the reaffirmed four answers

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| One new dated file; `DECISION.md` changes only by the link | met | [REQ-002-VERIFICATION.md][req002]; `git diff 95892ba5 HEAD` on [DECISION.md][decision] adds two lines, the link and a blank line |
| Quotes the approval exactly, names its source and date, says it stands and nothing more is asked | met | [The record][approval] "The installation approval" and "Provenance"; 28 of 28 quotations found ([REQ-002-VERIFICATION.md][req002]) |
| Carries the four answers with RH2's decisions and boundaries, who decided what, car targets as proposals | met | [The record][approval] "Who decided what", "The four answers, reaffirmed", "The compact car's design targets" |
| No sentence of the record, STATUS or CURRENT presents the approval or an answer as awaiting the owner | met | [The record][approval] ("None of the four is an open question"); [STATUS.md][status] C278 paragraph ("stays settled and is not asked again"); [CURRENT.json][current] names B1's in-person steps, not the approval |
| One shared record, written and integrated by the first scope, taken from main by the other, on main before the download | met | Written by C277, merged by PR300 at `d9b167fa` (03:05:35Z); the launcher was downloaded at 03:16:17Z ([UNREAL-DEPENDENCY.json][dependency] `launcher.downloaded_at_utc`); no second record. The plan's dependency on TASK-006 was not awaited (Departures, 1) |

## REQ-003 — The trial and stage 2 run beside each other without blocking or racing

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Own worktree, branch and environment; the record names owned paths, integrator-only files and the other task | met | [task.json][task] `ownership`, `sources.sibling`, `branches`; [REQUIREMENTS.md][reqs] "Scope and coordination" |
| No commit touches the other scope's paths; shared records reach main one after the other under the lease | met | `git diff --name-only 8b489fc2...3cee190c` lists 78 paths, none owned by C277 ([PRESERVATION.json][preservation]). The opening records (PR301) and the result (PR304, merged at `8c5397ca` under the lease `ec7c67f4`) reached main one after the other, after C277's closing ([INTEGRATION.json][integration]) |
| A blocker here holds back no stage 2 step; serialization for machine load is recorded | met | [BLOCKERS.md][blockers], opening paragraph and "Meanwhile" under B1 and B2; [task.json][task] `ownership.machine_load_events` is empty: no interference was recorded |
| Once selected, the trial waits for no stage 2 result | met | [task.json][task] `ownership.trial_independence`; the download waited only for the REQ-002 record, as REQ-002 requires |
| A shared contract belongs to one scope in both records; sidecar and export are stage 2's; no product contract changes here | met | [task.json][task] and [C277's task.json][c277task] `ownership.shared_contracts`; no path under `ontokin/` in the scope's diff against main |

## REQ-004 — The host is inspected before the installation, against Epic's requirements for the version

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Before the download: OS and build, processor, memory, free space per volume, Xcode and command line tools, existing Unreal | met | [HOST-INSPECTION.json][host] (observed at 02:52:39Z, `made_before_download`); [HOST-INSPECTION.md][host-md] |
| Compared with Epic's 5.8 page (address, date) and the installer's component sizes; a verdict per requirement | met | [HOST-INSPECTION.json][host] `epic_sources_read`, `comparison`. The component sizes were added at TASK-008, in [UNREAL-DEPENDENCY.json][dependency] `engine.component_sizes_shown` and [OWNER-STEPS.md][owner-steps] step 6 (43.721 GB of storage required; about 2.54 TiB free at the inspection), not in the inspection record |
| Open compatibility (newer macOS, no Xcode) stated, with the first start as its test | met | [HOST-INSPECTION.md][host-md] "Two points stay open"; the first start found the need for Xcode (B2, [BLOCKERS.md][blockers]) and ran on macOS 26.6.2 ([UNREAL-DEPENDENCY.json][dependency] `first_start`, `first_start_with_renderer`) |
| The capture's own observations are not used in its place | met | [HOST-INSPECTION.json][host] `not_used_in_place_of_this_inspection` |

## REQ-005 — Unreal Engine 5.8.4 is installed under the recorded approval, and its build and location are recorded

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| No message asks the owner to approve the download or installation; the REQ-002 record is cited | met | [UNREAL-DEPENDENCY.json][dependency] `approval`; [OWNER-STEPS.md][owner-steps], opening paragraph |
| From Epic, launcher recorded; route, each selected component with size and reason, each left-out component | met | [UNREAL-DEPENDENCY.json][dependency] `route`, `launcher`, `engine.components_requested`, `engine.component_sizes_shown`; reasons in [HOST-INSPECTION.md][host-md] "The installation route, as Epic describes it" |
| Version and build as the editor reports, location, date, SHA-256 of the main executable | met | [UNREAL-DEPENDENCY.json][dependency] `reported_version`, `reported_build`, `installed_location`, `installed_at`, `editor_executable.sha256` |
| 5.8.4 installed; no preview, 5.9 or other engine | met | [UNREAL-DEPENDENCY.json][dependency] `build_version_file` (5.8.4, changelist 58902052), Core Components only |
| Later records name the pin; a run with another build does not count | met | [RUNS.json][runs] `build_equals_dependency_record` true for every judged run; `editor_sha256` in [IMPORT.json][import], [FALLING-BOX.json][falling-box] and [PENDULUM.json][pendulum] |

## REQ-006 — A sign-in, missing space or an incompatible toolchain is a specific technical blocker, and the owner's own steps stay the owner's

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| A blocker names the step, the requirement, the finding, the one action and who; the owner is told once | met | [BLOCKERS.md][blockers] B1 and B2; [task.json][task] `blockers` |
| In-person steps are a blocker; no credentials, account or acceptance of terms by the session in the owner's name | met with a recorded departure | B1 ([BLOCKERS.md][blockers]); the owner signed in. Epic's two agreements were clicked by the C277 Director on the owner's answer "Accept"; this session accepted nothing ([OWNER-STEPS.md][owner-steps] "What the owner reported"; Departures, 2) |
| The approval covers 5.8.x, its components and the launcher; Xcode is not installed under it; a need is a blocker with Epic's version | met with a recorded departure | B2 was reported with Epic's versions ([BLOCKERS.md][blockers]). The owner chose Xcode 26.1.1, then installed 27.2 ([OWNER-DECISIONS.md][owner-decisions]; Departures, 3); the session added only the Metal Toolchain that the decision names ([OWNER-STEPS.md][owner-steps]) |
| No payment; no paid service | met | [OWNER-STEPS.md][owner-steps], opening paragraph ("makes no payment"); [SESSION.md][session] "Verification" (no hosted CI) |
| Independent work continues while a blocker stands; no repeated probing | met | [BLOCKERS.md][blockers] "Meanwhile" under B1 and B2; [task.json][task] `time_tallies` (engine-free inputs during B1; one diagnostic start during B2) |

## REQ-007 — The engine, the project and their outputs lie outside every checkout, and the installation is reused

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Engine, project, caches, captures and renders in named directories under OntoKin-local, each with its size | met | [UNREAL-DEPENDENCY.json][dependency] `installed_location`, `installed_size` (43,569,256 KiB), `derived_data_cache`; [OUTPUTS.json][outputs] lists every capture, log and render with its bytes. The cache's size is recorded only at the first starts (94,788 KiB after the first start with the renderer), the project only as its four-file listing ([RERUN.md][rerun]) |
| What the installer places elsewhere is listed; a forced location has its reason | met | [UNREAL-DEPENDENCY.json][dependency] `launcher.installed.location_reason`, `launcher.elsewhere_on_the_machine`, `written_by_the_engine_elsewhere`; Xcode's place and reason in [OWNER-DECISIONS.md][owner-decisions] |
| No engine file, project binary, cache, capture or render tracked by Git | met | [task.json][task] TASK-014 `verification_result` (count 0); `git ls-files` at the candidate finds none under the scope's paths |
| The project is recreated from committed scripts and inputs by documented steps; no hand-made asset | met with a recorded departure | [RERUN.md][rerun] "The project"; the current writer's project was recreated from a fresh checkout and gave the judged tracks ([FRESH-RERUN.json][fresh-rerun]); no hand-made engine asset. The judged runs' project is not the writer's output as first written: its descriptor was rewritten at 17:05:31Z by an unknown cause, to the same content ([ENGINE-SIDE-EFFECTS.json][side-effects] `project_states`; Departures, 12). The records said otherwise until review 1 (M3) |
| Installation left in place at closing; closing records say where and how the pin is checked | met | [UNREAL-DEPENDENCY.json][dependency] `closing` (location, SHA-256 of the editor executable rechecked at closing, final sizes of the projects and the cache); [INTEGRATION.json][integration] `installation` |

## REQ-008 — Preparation time is recorded apart from trial time, and the trial is boxed at two prepared-environment days

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Two tallies, preparation and trial work; no installation time derived from the box | met | [task.json][task] `time_tallies` (`preparation`, `owner_wait`, `engine_free_inputs`, `trial`). The first draft found one `owner_wait` interval that ended before it started; it now runs from 15:18:28Z to 15:24:03Z |
| The plan states the box and the inspectable result, as scope-control proposals | met | [PLAN.md][plan] "Phases and estimates"; [REQUIREMENTS.md][reqs] "Time tallies and the box"; [task.json][task] `time_tallies.trial` |
| A passed box leads to a named smaller result or revised decision, told to the owner | met | Not triggered: one prepared-environment day was used ([task.json][task] `time_tallies.trial.prepared_environment_days_used`); [OWNER-DECISIONS.md][owner-decisions] "Still open" |
| No record calls the trial complete because the engine is installed | met | [REQUIREMENTS.md][reqs] ("An installed engine is not a completed trial"); [RESULTS.md][results] judges the trial by its runs |

## REQ-009 — Unreal's interpreter and OntoKin's environment stay separate

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| `.venv` unchanged, shown by the doctor after the installation; nothing of Unreal in it | met | [UNREAL-DEPENDENCY.json][dependency] `first_start.doctor`, `first_start_with_renderer.doctor` (exit 0, same readiness as before) |
| No OntoKin package in the editor's interpreter; editor scripts use what the engine ships, committed | met | [task.json][task] TASK-014 `verification_result` (pip list identical before and after); the two package lists in [OUTPUTS.json][outputs]; [scripts/README.md][scripts] |
| The two sides exchange files only, each with a recorded hash | met | [scripts/README.md][scripts]; [INPUTS.json][inputs]; the capture format's `inputs` ([CAPTURE-ROUTE.md][capture-route]); every capture's SHA-256 in [OUTPUTS.json][outputs] |
| The embedded interpreter's version as the editor reports it | met | [UNREAL-DEPENDENCY.json][dependency] `engine.embedded_python` (3.11.8, reported by `probe.py` inside the editor) |

## REQ-010 — The trial's objects reach the engine as GLB files with their revision-bound sidecars

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Three committed `.ok` sources; GLB and sidecar from the product's export at a named revision, never hand-edited; hashes listed | met | [INPUTS.json][inputs] (`source`, `accepted_revision`, `glb`, `sidecar`, `source_commit` `9aba16f4`; byte-identical reproductions, again after merging main); [examples README][examples] |
| The binding names the revision and the GLB hash; a check recomputes both before the import | met | [INPUTS.json][inputs] `binding_checks`, `later_reproduction_checks`; [IMPORT.json][import] `inputs.checked_in_editor` (the GLB's hash against the binding, in the editor, before the import) |
| The imported geometry is the delivered GLB; only conversion and material realization change it; both recorded and checked | met | [IMPORT.json][import] `conversion_confirmed`, per-part `vertex_error_m` (at most 3.7e-9 m) and `material` |

## REQ-011 — Every physical value that the engine uses is declared and bound to the source revision

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| A declaration per object lists every physical value with unit and frame; sidecar-carried values named | met | [declarations][decl] (`units`; `values` with `origin` sidecar, trial or engine default) |
| What source cannot state is in a committed declaration naming the same revision and GLB hash | met | `binding` in each [declaration][decl] (`accepted_revision`, `glb_sha256`, `source_commit`) |
| No language feature and no product-contract change; `ontokin.semantic-export/0.1` unchanged | met | No path under `ontokin/` in `git diff 8b489fc2...HEAD`; the delivery reproduces byte for byte after merging main ([INPUTS.json][inputs] `later_reproduction_checks`) |
| The result lists the trial-supplied values as what OntoKin would have to carry; a finding, not started | met | [RESULTS.md][results] "Values that the trial declared and OntoKin would have to carry" |
| A mapping table gives each value's engine setting and conversion; the script reads the declaration; nothing typed by hand | met | [MAPPING.json][mapping] `declared`, `engine_settings.rows`; [run_case.py][run-case] reads `declarations/CASE.json` and records its SHA-256 |
| Each value is marked as sidecar or trial; no trial value is presented as source meaning | met | `origin` in each [declaration][decl]; [RESULTS.md][results]; [BOUNDARY.md][boundary] "Declared physical values and constraints" |
| An undeclared value at an engine default is overridden or recorded among the run's settings | met | Damping, inertia conditioning and gravity are overridden, and the project's physics settings are recorded ([MAPPING.json][mapping] `engine_settings`). The engine defaults that the judged runs left in place are read in the same build and project and recorded in [SOLVER-SETTINGS.json][solver]: the constraint's projection, softness and drives; body solver iterations 8, 2 and 1; friction 0.7 and restitution 0.3. That record was added after this audit's first draft found the gap |

## REQ-012 — Reference conditions and tolerances are declared before the runs

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| A committed record before the first measured run: conditions and tolerances for the import, the cases and the replay | met | [REFERENCE-AND-TOLERANCES.md][tolerances], committed in `4972db7d` at 03:08:50Z; the first editor run began at 15:16:43Z ([UNREAL-DEPENDENCY.json][dependency] `first_start`) |
| Falling box: the reference is the motion before contact; contact and after are reported as observed | met | [REFERENCE-AND-TOLERANCES.md][tolerances] "Falling box"; [FALLING-BOX.json][falling-box] `check.observed` |
| Pendulum: the reference uses the declared mass distribution and inertia; no point mass | met | [REFERENCE-AND-TOLERANCES.md][tolerances] "Pendulum"; [reference/README.md][reference]; the point-mass control in [test_compare.py][test-compare] |
| No tolerance changed after a run; a change is a dated entry | met | The only dated entry, a second route test, was added in `9ecfa971` at 16:45:51Z, before the first route-test run, and changes no tolerance ([REFERENCE-AND-TOLERANCES.md][tolerances] "Dated entries"). The failing pendulum tolerance is unchanged ([RESULTS.md][results]) |

## REQ-013 — An asymmetric, dimensioned object is imported and checked

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Known dimensions, asymmetric on three axes, several parts, non-trivial pose, off-center pivots, a material sample | met | [calibration/main.ok][calibration-ok]; [examples README][examples]; [INPUTS.json][inputs] `parts` |
| Measured sizes, positions, orientations and pivots agree under the declared conversion; a mirror fails | met with a recorded departure | [IMPORT.json][import] `check` (all three parts pass; errors at most 1.9e-8 m and 1.5e-8 rad), `mirror_control` (fails, 0.70 to 0.81 m). The shipped conversion was read after this comparison, not before (Departures, 4) |
| Each part maps to exactly one engine object and back; the source revision is recorded | met | [IMPORT.json][import] `check.identity`, `revision_equal`; [IDENTITY-LOOKUP.json][lookup] |
| Base color, metallic and roughness compared; differences recorded as mapping differences | met | [IMPORT.json][import] per-part `material` (`differences` empty) |
| Normals compared and the method recorded; no pass or fail | met | [IMPORT.json][import] `normal_max_angle_rad`, `normal_method`; [compare.py][compare-py] leaves normals out of the verdict |
| Imported by a committed script in an unattended session; fixed-view images kept | met with a recorded departure | [IMPORT.json][import] `command`, `renders` (four views, unlit and lit, viewed). The renders stay in the run's folder (Departures, 5) |

## REQ-014 — A falling box is built from its declarations, simulated and recorded

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| A committed script builds the box and the floor from their declarations | met | [run_case.py][run-case]; [COLLISION.json][collision] `body_in_editor` (mass override 2.0 kg, damping 0) |
| The engine's report of mass, collision shape and gravity agrees with the declarations | met | [FALLING-BOX.json][falling-box] `engine_report` (2.000 kg; box 30 x 25 x 20 cm; -981 cm/s²); [COLLISION.json][collision] |
| The drop is simulated and captured with simulation times against the stable ID for the whole run | met | [FALLING-BOX.json][falling-box] `runs` (63 crate samples keyed `unreal-falling-box/drop/crate`, 1/60 s step, regular timeline). The recorder keys only on change, so the samples end at the crate's last change, t = 1.03 s ([CAPTURE-ROUTE.md][capture-route]) |
| Motion before contact within tolerance; first contact, penetration and rest reported | met | [FALLING-BOX.json][falling-box] `check.worst` (0.0327 m, 0.970 of the bound) and `check.observed` (departure at 0.467 s, 1.2 mm penetration, final pose) |

## REQ-015 — A pendulum is reconstructed from its declared anchor and constraint frames and measured

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| A committed script builds the anchor, the bar and the hinge from the declared sites and joint, with declared mass and inertia | met | [run_case.py][run-case]; [PENDULUM.json][pendulum] `engine_report` (1.000 kg; 301.33, 301.33 and 2.667 kg cm²) and `hinge` |
| The engine's report of the constraint frames and axis agrees within tolerance; this is the physical-reconstruction result | met | [PENDULUM.json][pendulum] `engine_report.constraint_frames` (3.8e-8 m, 0 rad, passed); [RUNS.json][runs] `rows[].constraint_frames_passed` and `setup_check`. Since review 1 (finding M1) the table counts this as the pendulum's physical-reconstruction result, which passes, and the angle check under capture, as TRD D10 does. At `7cf09b9e` the angle check sat under reconstruction, and this row wrongly said that no record named the difference |
| The motion is captured against the stable ID; each declared check is reported with its value and tolerance | met | [PENDULUM.json][pendulum] `runs` (188 bar samples, regular timeline, `check`); [RESULTS.md][results] "Pendulum" (angle 0.228 rad against 0.05 rad: fail) |
| The motion reference is REQ-012's, for the actual body | met | [PENDULUM.json][pendulum] `period_ref_s` (1.2916 s) from the compound-pendulum reference ([reference/README.md][reference]) |

## REQ-016 — Collision proxies are simple or convex and are chosen apart from the visual mesh

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Each simulated body collides through a declared simple proxy, given beside its visual mesh | met | [COLLISION.json][collision] `declared_proxy_cm`, `visual_mesh_size_cm`, `one_box_only` for the crate and the bar. The static anchor has no declared proxy; the box fitted to its mesh is recorded there |
| No simulated body uses its complex collision as simple | met | [COLLISION.json][collision] `collision_trace_flag` (`CTF_USE_DEFAULT`, one box element); `use_complex_as_simple` false in the [declarations][decl] |
| Verified by an executed case, settings as the editor reports them; Epic's statement not recorded as verified | met | [COLLISION.json][collision] `source_runs` (`falling-box-final-1`, `pendulum-final-1`); no record claims the `UseComplexAsSimple` behaviour as verified |
| No conclusion about a tire or another detailed collider | met | [BOUNDARY.md][boundary] "Limits" (wheels not tested); [RESULTS.md][results] "Limits" |

## REQ-017 — The recorded motion is simulated by the engine, not replayed from the GLB

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| The GLBs carry no playable motion for the simulated bodies, or none was applied | met | [INPUTS.json][inputs] `glb_animation.any_varying` false for all three GLBs (constant channels only); [examples README][examples] |
| The bodies are simulated by the engine; a control gravity changes the motion as predicted | met | [COLLISION.json][collision] `body_at_W0.simulate_physics` true; [FALLING-BOX.json][falling-box] `control` (0.409 m captured against 0.392 m predicted plus a 0.016 m stepping term; exceeds the bound) |
| An evaluator result is named as a reference only, never entered as captured motion | met | [reference/README.md][reference]; captures come only from the Take Recorder route ([CAPTURE-ROUTE.md][capture-route]) |

## REQ-018 — Simulated transforms are recorded automatically by a tested engine-side route

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| One documented command from start to written capture, with no person acting; an unattended session suffices | met with a recorded departure | [RERUN.md][rerun] "Editor runs"; the run records in [FALLING-BOX.json][falling-box] and [PENDULUM.json][pendulum]; no action during a judged run is recorded. During the unjudged `pendulum-run-3` the project descriptor was rewritten by an unknown cause, possibly an answer to the update prompt on the screen (Departures, 12) |
| Setup and orchestration in committed Python; the engine-side route named with the routes tried and why it is the smallest | met | [scripts/README.md][scripts]; [CAPTURE-ROUTE.md][capture-route] "Route" (Take Recorder, first in DEC-012's order; the later options were not needed) |
| Each sample holds time and transform per tracked part by stable ID; the capture holds the run's settings | met | [CAPTURE-ROUTE.md][capture-route] "Capture format"; per-run `physics_step_s`, `samples`, `W_s` and `W_0` in [FALLING-BOX.json][falling-box] and [PENDULUM.json][pendulum]; collision settings as reported in [COLLISION.json][collision] |
| The route is tested apart from physics with a prescribed motion, within a declared tolerance | met with a recorded departure | [CAPTURE-ROUTE.md][capture-route] "Results of the route test"; [CAPTURE-ROUTE.json][route]: `route-kinematic-judged-1` and `route-physics-judged-1` (64 samples), and after the clock revision `route-kinematic-judged-3` and `route-physics-judged-3` (65 samples), worst 1.4e-8 m and 1.2e-5 rad. The first judged run failed and the mapping was revised; the `judged-2` repeats on the play-every-frame clock failed (Departures, 6) |
| A route needing a missing toolchain is reported under REQ-006, with the routes tried without it | met | Not triggered: the shipped Take Recorder needed no compiled component ([CAPTURE-ROUTE.md][capture-route] "Route") |

## REQ-019 — The captured motion is replayed and compared

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Each capture is played back by a named automated route that applies the recorded transforms | met | [REPLAY.json][replay] `route`, six replays, one per judged capture. The control capture `falling-box-control-final-1` was not replayed |
| The replay is recorded and compared at the recorded times; the largest difference against the tolerance | met | [REPLAY.json][replay] `check` (worst 2.1e-7 m and 3.4e-7 rad against 0.001 m and 0.001 rad) |
| The replay uses the capture and no new simulation; reported apart from capture | met | [REPLAY.json][replay] `physics_during_replay` (`simulate_physics` false on every part); the separate replay column in [RUNS.json][runs] |

## REQ-020 — Stable part identities survive import, simulation, capture and replay

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| At import, a lookup from each stable ID to its engine object is made and recorded | met | [IDENTITY-LOOKUP.json][lookup]; [IDENTITY.json][identity] `case_imports` |
| The same IDs key capture and replay; each run is checked for one track per part | met | [IDENTITY.json][identity] `captures` (seven) and `replays` (six), all passed |
| A lost, duplicated or exchanged identity fails the identity result, reported apart | met | [test_compare.py][test-compare] `Identity.test_cases`; the identity column in [RUNS.json][runs] |

## REQ-021 — The bounded case runs three times on the same host, with separate results and observed variability

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| The whole chain runs three times with the same build, inputs, declarations, settings and scripts, from the same state | met | Each case ran three times from commit `3018e96d`, each run importing its GLB again into a blank map, with equal script and editor SHA-256 ([RUNS.json][runs], [FALLING-BOX.json][falling-box], [PENDULUM.json][pendulum]); each capture was replayed once ([REPLAY.json][replay]). The calibration import was judged three times with the same script, `import-calibration-4`, `5` and `6`, and each judged run is paired with its own ([IMPORT.json][import] `repeat_runs`; [RUNS.json][runs] `calibration_import`). Imports 5 and 6 were added after this audit's first draft found the gap |
| A table gives the five results for each run; a failing run stays in it | met | [RESULTS.md][results] "The five results of the judged runs"; [RUNS.json][runs] `rows`, tabulated as TRD D10 defines the results since review 1 (M1): the pendulum's capture fails on the angle check in all three runs |
| Variability: the largest difference per quantity, and whether the captures are identical | met | [RUNS.json][runs] `repeatability` (0 for every compared quantity; identical tracks); [RESULTS.md][results] "Repeatability" |
| No statement on determinism beyond these three runs on this host | met | [RESULTS.md][results] "Repeatability" and "Limits"; [RERUN.md][rerun] states only what a rerun should reproduce |

## REQ-022 — The trial ends with a bounded pass or a precise reproducible blocker

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| A bounded pass (cases, build, host, limits) or a blocker (step, build, inputs, observation, reproduction) | met | [RESULTS.md][results] "Outcome" and "Limits"; [RESULT.json][result]; reproduction steps in [RERUN.md][rerun] |
| A go or no-go each for stage 3 and for stage 5 | met | [RESULT.json][result] `go_no_go` (stage 3 go; stage 5 no-go at 1/60 s without substeps) |
| A result passes only if it passed in all three runs; stage 3 needs import and identity, stage 5 also reconstruction, capture and replay | met | Applied to the recorded table ([RESULT.json][result] `passed_in_all_three`, [RUNS.json][runs]): import and identity passed in each of three runs, each with its own calibration import, so stage 3 is a go; the pendulum's capture failed in all three, so stage 5 is a no-go. Before review 1 the failure was counted under reconstruction, with the same outcome ([RUNS.json][runs] `classification_note`) |
| A partial result is reported as partial | met | [RESULTS.md][results] "Outcome" and the table; [REPORT.md][report] "Result" |
| A persisting blocker: what stages 3 and 5 cannot rely on, the risk in STATUS, no other engine | met | [RESULTS.md][results] "What follows" (stage 5 cannot rely on a hinge at 1/60 s without substeps); [STATUS.md][status] names the no-go and the step and substepping that stage 5 must declare; no other engine was used |

## REQ-023 — A new Unreal editor boundary document pins the build, the tested mapping, the capture route and the limits

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| One new document: build and pin, import route, conversion, mappings, capture and replay route, limits and failures | met | [BOUNDARY.md][boundary], all sections |
| Each statement cites an executed case or says not tested; material differences stated for stage 2 | met | [BOUNDARY.md][boundary] evidence columns and "Mapping of parts, pivots and materials" (no difference in the three factors; textures not tested) |
| It concerns the 5.8.x editor, not UEFN, Verse or another family; a feasibility trial, not destination support | met | [BOUNDARY.md][boundary], opening paragraph |
| `UNREAL-INTEROP.md` changes by one link only; the verifier passes with the document in the index | met | `git diff 8b489fc2 HEAD` on [UNREAL-INTEROP.md][interop] adds the link and a blank line; [docs/README.md][docsreadme] gains one row; the verifier passed ([task.json][task] TASK-024 `verification_result`) |

## REQ-024 — The evidence is actual engine execution, kept outside the checkout with committed manifests

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Each case's evidence from execution: capture, log, settings, fixed-view images of the imported object and of the simulated scenes | met with a recorded departure | Captures, logs and settings exist for every run ([OUTPUTS.json][outputs]); the calibration import has fixed-view images ([IMPORT.json][import] `renders`); the falling box and the pendulum have fixed-view images drawn by the engine from their judged captures at six times each ([RENDERS.json][renders]). The images and captures stay in their runs' folders instead of the planned `renders/<case>/` and `captures/<case>/` (Departures, 5). The scene images were added after this audit's first draft found the gap |
| Outputs outside the checkout; a manifest gives each one's size, SHA-256, source revision, build and command | met | [OUTPUTS.json][outputs]: 571 entries with `bytes`, `sha256`, `source_revision`, `build` and `produced_by`, including the fresh-checkout rerun's; the projects through their SHA-256 listings. Its `verification` field records 571 checked at 18:49:54Z, and [CHECKS.json][checks] records the same check on the candidate |
| Committed: sources, declarations, scripts, references, comparison code, result tables, manifests | met | `examples/unreal-trial/`, [declarations][decl], [scripts][scripts], [reference][reference], [compare][compare], [RESULTS.md][results], [RUNS.json][runs], [INPUTS.json][inputs], [OUTPUTS.json][outputs] |
| Documented steps recreate the project and rerun from a fresh checkout; the report says what reproduces exactly | met | [FRESH-RERUN.json][fresh-rerun]: RERUN.md followed from a clean detached worktree of `7cf09b9e` on a new project, after review 1 (M4) found the step unexecuted; both cases' tracks equal the judged runs' exactly. [RERUN.md][rerun] "What a rerun reproduces" says what reproduces exactly and what differs; the calibration import, route tests, replays and renders were not rerun |
| A second copy of the three runs' captures, with both places and one hash; the report gives the installation size and the times of the import and of each run | met | The second copy: "Mac internal disk", 129 files, checked by SHA-256 ([OUTPUTS.json][outputs] `second_copy`). [REPORT.md][report] "Installation and run times" gives the installation size and the start, end and duration of each judged import, case run, replay, route test and render |

## REQ-025 — The trial stays within the 5.8.x editor with ordinary rigid bodies and constraints

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Ordinary rigid bodies and constraints; no vehicle framework, wheel, axle or car | met | [declarations][decl]; [BOUNDARY.md][boundary] "Limits"; [RESULTS.md][results] "Limits" |
| No UEFN, Verse, 5.9 or other installation or project; nothing judged by headless execution | met | [UNREAL-DEPENDENCY.json][dependency] (5.8.4, Core Components only); the start without a renderer was a diagnostic, not a route (`diagnostic_start_without_renderer.purpose`) |
| The closing records name the wheel-and-axle qualification as a separate step before stage 5's car | met | [RESULTS.md][results] "What follows", [RESULT.json][result] `separate_gate`, and [STATUS.md][status] and [CURRENT.json][current] at closing |

## REQ-026 — The checks that the changed scope requires are run, and main's known failures are classified

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| The documentation verifier and the workflow check run; the full set only if the product package changes | met | [CHECKS.json][checks] (TASK-027): both passed on `39b8cd51`, and no product file changed; review 1 ran them again on `7cf09b9e` and `6ef82958` ([REVIEW.md][review1], [REVIEW-2.md][review1-2]). Twice earlier, commits were made with a failing workflow check (Departures, 10) |
| The comparison code has focused tests, including an altered capture that fails | met | [test_compare.py][test-compare] (for example `test_control_altered_beyond_tolerance_fails`, `Replay.test_identical_passes_and_altered_fails`); [compare/README.md][compare] |
| A required check that also fails on main is compared by test ID and reason | met | [CHECKS.json][checks] `main_known_failures`: not applicable, no required check fails |
| Each check names revision, interpreter, command, result and what was not run; no hosted CI; costly checks reported first | met | [CHECKS.json][checks] `candidate`, `executor`, `checks`, `not_run`, `earlier_runs` |

## REQ-027 — An independent reviewer accepts the exact candidate and its evidence

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| The review names reviewer, commit, evidence manifest and a verdict per requirement | met | [REVIEW.md][review1]: a general-purpose subagent, commit `7cf09b9e`, OUTPUTS.json checked by `verify_outputs.py`, a verdict for each of REQ-001 to REQ-030; [REVIEW-2.md][review1-2] for `6ef82958` |
| The reviewer recomputes the falling box and one replay, checks identities, views images, reads the boundary | met | [REVIEW.md][review1] "Recomputations from the recorded captures" (falling box, pendulum, three replays, identity in 13 files), "Images viewed" and "Boundary document" |
| Mandatory findings closed and re-reviewed; a self-review does not count | met | M1 to M4 fixed in `39b8cd51` ([RESPONSE.md][review1-response]) and closed by the same independent reviewer in round 2, which accepted `6ef82958` for integration ([REVIEW-2.md][review1-2]); its optional N1 and N2 were taken in the next commit |

## REQ-028 — The result is integrated, and the scope closes with what later stages can rely on

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| The integration record names base, candidate, merge, lease, resulting-main checks and the branch's disposition | met | [INTEGRATION.json][integration] `result`: base `8b489fc2`, candidates and the merged head `3cee190c`, PR304 merged at `8c5397ca`, the lease, the resulting-main checks (passed, 19:00:00Z to 19:00:07Z) and the branch and worktree disposition |
| STATUS and CURRENT name the result, its limits, stage 3's basis, stage 5's physics result and the next gate | met | [STATUS.md][status] "C278 is complete" and [CURRENT.json][current] `next_action`, written by the closing commit under the lease |
| The closing report gives every requirement's verdict with evidence and names the unmet ones | met | This audit gives every acceptance line's verdict with its evidence; the only unmet outcome is the stage 5 go ("Not met"). The closing report to the owner summarizes it ([task.json][task] TASK-032) |

## REQ-029 — Results are described within their limits

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| Limits in one place: one host, one build, three objects and three runs, unattended editor, rigid bodies and one hinge, the scope's tolerances | met | [REPORT.md][report] "Limits" and [RESULTS.md][results] "Limits": one host, one build, three objects and three judged runs of each case, the unattended editor, plain rigid bodies with one hinge, and the tolerances as the scope's own |
| No claim of destination support, general execution of semantics, a wheel, axle or car, or accuracy beyond the checks | met | A search of the scope's documents for support, accurate, wheel, axle and car finds limits and negations only: [RESULTS.md][results], [BOUNDARY.md][boundary], [REPORT.md][report] |
| A statement not observed in the installed build is marked as documentation or inference | met | [REFERENCE-AND-TOLERANCES.md][tolerances] "Basis of the declaration"; [BOUNDARY.md][boundary] marks what was not tested. Since review 1 (O3) [RESULTS.md][results] and [BOUNDARY.md][boundary] say that the range 26.0 to 26.3 is derived from Epic's minimum 26.0 and its note that 26.4 is not compatible ([HOST-INSPECTION.md][host-md]); the engine's stepping as the cause of the pendulum's loss is marked as an inference (O2) |

## REQ-030 — Failures stay visible

| Acceptance line | Verdict | Evidence |
| --- | --- | --- |
| The report lists every failed or interrupted download, install step, editor start, import, simulation, capture and replay, with cause and log | met | [REPORT.md][report] "Failures and blockers, all kept" lists them with causes, including the failed replay `replay-falling-box-final-1`, the play-every-frame route tests, the scene render's crash and the Xcode 26.1.1 download that never arrived; [CAPTURE-ROUTE.json][route], [IMPORT.json][import] `earlier_runs`, [REPLAY.json][replay] `failed_runs` (added after review 1, M2), [RUNS.json][runs] `earlier_case_runs`, [ENGINE-SIDE-EFFECTS.json][side-effects] and [BLOCKERS.md][blockers] hold the details; the logs are in [OUTPUTS.json][outputs] |
| A failed run is not silently replaced; a rerun is recorded with its reason | met with a recorded departure | `route-kinematic-6` stays failed ([CAPTURE-ROUTE.md][capture-route]); `pendulum-run-6` is kept as invalid; the six invalid invocations are kept apart ([SESSION.md][session]); `import-calibration-1` to `3` are kept ([IMPORT.json][import]); the rerun `replay-falling-box-final-1b` and its reason are in [REPLAY.json][replay] `failed_runs` (added after review 1, M2); the earlier case runs and their outcomes are in [RUNS.json][runs] `earlier_case_runs` (Departures, 6 to 8) |
| No historical record, expectation or tolerance changed, apart from the two permitted links | met | `git diff --name-only 8b489fc2...HEAD`: outside the owned paths only [UNREAL-INTEROP.md][interop] (one link) and [docs/README.md][docsreadme] (the index row that REQ-023 asks for); [PRESERVATION.json][preservation]; review 0's records unchanged |

## Departures

Each was recorded before this audit, where named.

1. TASK-008, the launcher's download, started before its listed dependency TASK-006; the REQ-002
   record was already on main. [task.json][task] TASK-008 `note`; [SESSION.md][session];
   [REVIEW-3.md][review0-3] (P2 closed).
2. Epic's two agreements were clicked by the C277 Director on the owner's answer "Accept", where
   the plan has the owner click; that session also drove the launcher's other steps at the owner's
   request. [OWNER-STEPS.md][owner-steps] "What the owner reported";
   [OWNER-DECISIONS.md][owner-decisions]; [task.json][task] `owner_decisions`.
3. The owner installed Xcode 27.2 from the App Store instead of the chosen 26.1.1: outside Epic's
   stated range for 5.8, and in the Applications folder, not beside the clone.
   [OWNER-DECISIONS.md][owner-decisions] "Xcode 27.2, installed by the owner (B2)";
   [task.json][task] `owner_decisions`; [UNREAL-DEPENDENCY.json][dependency] `xcode`.
4. The shipped Interchange glTF source was read after the calibration comparison, not before.
   [IMPORT.json][import] `conversion_from_shipped_source.departure`; [RESULTS.md][results] "Import".
5. The calibration renders, the scene renders and the captures stay in their runs' own folders instead of
   `renders/<case>/` and `captures/<case>/`.
   [IMPORT.json][import] `renders.location`; [task.json][task] TASK-015 `note`.
6. The capture mapping was revised twice before the judged runs: the timeline's start and the frame
   rate, after the failed judged route test `route-kinematic-6`, which stays failed; then the
   recording clock (play-every-frame tried and withdrawn), with a validity rule.
   [CAPTURE-ROUTE.md][capture-route], both sections "Revision of 2026-12-01";
   [CAPTURE-ROUTE.json][route] `runs`.
7. Run `pendulum-run-6` is invalid under that validity rule; it is kept and not judged.
   [CAPTURE-ROUTE.md][capture-route]; [RESULTS.md][results] "Engine findings".
8. Six editor invocations with an empty case are kept apart as `runs/invalid-invocations-1`, not as
   trial runs. [SESSION.md][session] "Corrected slips"; [OUTPUTS.json][outputs].
9. Crashed editors and crash reporters put system dialogs on the owner's screen (25 reports, 21 of
   them naming this session's application; the owner reported four); the launch form was changed.
   The falling box's scene render caused the last one, at 18:11:13Z, and was not repeated. [ENGINE-SIDE-EFFECTS.json][side-effects];
   [RESULTS.md][results] "Engine findings"; [SESSION.md][session].
10. Commits were made twice with a failing workflow check, each time after one line of its output
    was read: `4972db7d` to `b68af773` (fixed in `72b78c20`) and `fb1f1f38` (fixed in `811efe61`).
    [SESSION.md][session] "Verification" and "Corrected slips"; [REVIEW-2.md][review0-2] (N2).
11. A relative output path briefly created a folder beside the worktrees, moved within minutes;
    several times were first estimated and later replaced by observed ones.
    [SESSION.md][session] "Corrected slips".
12. The judged runs' project descriptor was rewritten at 17:05:31Z, during the unjudged
    `pendulum-run-3`, in the engine's format and to the same content as the current writer's; what
    made the write is unknown, and the records said until review 1 (M3) that no run accepted the
    update. No effect on the results was found, and the fresh-checkout rerun reproduced the judged
    tracks. [ENGINE-SIDE-EFFECTS.json][side-effects] `project_out_of_date`;
    [FRESH-RERUN.json][fresh-rerun].

## Not met

**The trial's stage 5 go is not met.** In all three judged runs at the declared settings (a fixed
1/60 s step, no substeps), the pendulum failed its angle check: 0.228 rad against 0.05 rad, its
amplitude falling from 0.524 rad to 0.299 rad in two periods with damping 0. The capture route, the
replay and the falling box passed. The owner closed the trial with this no-go at 17:44:56Z
([OWNER-DECISIONS.md][owner-decisions]). The 4- and 8-substep pendulum runs are diagnostics and are
not judged ([RESULT.json][result]). This is the recorded no-go, not a hidden failure
([RESULTS.md][results], [PENDULUM.json][pendulum]). Under TRD D10, which the records follow since
review 1 (M1), the failure is the pendulum's capture result; its physical reconstruction passes
([RUNS.json][runs] `classification_note`).

**Acceptance lines not met.** None remains. The first draft of this audit, at `fe91e1e3`, found
seven, and each was answered before the review:

| REQ | Line | Answer |
| --- | --- | --- |
| REQ-011 | the engine's defaults recorded among the run's settings | run `solver-settings-2`, [SOLVER-SETTINGS.json][solver] |
| REQ-021 | the calibration import in each of the three runs | runs `import-calibration-5` and `6`; [IMPORT.json][import] `repeat_runs` |
| REQ-022 | the stage 3 go on three imports | [RUNS.json][runs] `calibration_import` per run |
| REQ-024 | images of the simulated scenes | runs `render-falling-box-final-1` and `render-pendulum-final-1`, [RENDERS.json][renders] |
| REQ-024 | installation size and run times in the report | [REPORT.md][report] "Installation and run times" |
| REQ-029 | three objects, three runs and the scope's tolerances among the limits | [REPORT.md][report] and [RESULTS.md][results] "Limits" |
| REQ-030 | the failed replay and the Xcode download in the report | [REPORT.md][report] "Failures and blockers, all kept"; [REPLAY.json][replay] `failed_runs` (added after review 1, M2) |

The first draft's other observations were answered too:
- the judged-2 and judged-3 route tests are now in [CAPTURE-ROUTE.json][route];
- the B2 wait in [task.json][task] now runs from 15:18:28Z to 15:24:03Z;
- the outcomes of the earlier case runs are in [RUNS.json][runs] `earlier_case_runs`;
- the location of the captures is a recorded departure;
- the report states which line of a failing check each slip read.

[trd]: ../../../TRDs/trd_stage-1u-unreal-engine-5-8-4-feasibility-trial_2026-11-30.md
[task]: ../../workflow/tasks/C278/task.json
[session]: ../../workflow/tasks/C278/SESSION.md
[reqs]: ../../workflow/tasks/C278/REQUIREMENTS.md
[plan]: ../../workflow/tasks/C278/PLAN.md
[c277task]: ../../workflow/tasks/C277/task.json
[status]: ../../../STATUS.md
[current]: ../../workflow/CURRENT.json
[approval]: ../direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md
[decision]: ../direction-20261130/DECISION.md
[interop]: ../semantic-export-c210/UNREAL-INTEROP.md
[docsreadme]: ../../README.md
[boundary]: ../unreal-editor-boundary/BOUNDARY.md
[results]: RESULTS.md
[report]: REPORT.md
[capture-route]: CAPTURE-ROUTE.md
[tolerances]: REFERENCE-AND-TOLERANCES.md
[owner-decisions]: OWNER-DECISIONS.md
[owner-steps]: OWNER-STEPS.md
[blockers]: BLOCKERS.md
[rerun]: RERUN.md
[integration]: INTEGRATION.json
[host-md]: HOST-INSPECTION.md
[host]: evidence/HOST-INSPECTION.json
[dependency]: evidence/UNREAL-DEPENDENCY.json
[inputs]: evidence/INPUTS.json
[outputs]: evidence/OUTPUTS.json
[mapping]: evidence/MAPPING.json
[import]: evidence/IMPORT.json
[lookup]: evidence/IDENTITY-LOOKUP.json
[collision]: evidence/COLLISION.json
[route]: evidence/CAPTURE-ROUTE.json
[falling-box]: evidence/FALLING-BOX.json
[pendulum]: evidence/PENDULUM.json
[replay]: evidence/REPLAY.json
[identity]: evidence/IDENTITY.json
[runs]: evidence/RUNS.json
[result]: evidence/RESULT.json
[side-effects]: evidence/ENGINE-SIDE-EFFECTS.json
[req002]: evidence/REQ-002-VERIFICATION.md
[checks]: evidence/CHECKS.json
[preservation]: evidence/PRESERVATION.json
[solver]: evidence/SOLVER-SETTINGS.json
[fresh-rerun]: evidence/FRESH-RERUN.json
[review1-assignment]: evidence/review-1/ASSIGNMENT.md
[review1-response]: evidence/review-1/RESPONSE.md
[review1]: evidence/review-1/REVIEW.md
[review1-2]: evidence/review-1/REVIEW-2.md
[renders]: evidence/RENDERS.json
[review0-1]: evidence/review-0/REVIEW.md
[review0-2]: evidence/review-0/REVIEW-2.md
[review0-3]: evidence/review-0/REVIEW-3.md
[decl]: declarations/
[decl-fb]: declarations/falling-box.json
[decl-pen]: declarations/pendulum.json
[calibration-ok]: ../../../examples/unreal-trial/calibration/main.ok
[examples]: ../../../examples/unreal-trial/README.md
[run-case]: scripts/editor/run_case.py
[scripts]: scripts/README.md
[compare]: compare/README.md
[compare-py]: compare/compare.py
[test-compare]: compare/test_compare.py
[reference]: reference/README.md
