# C273 coverage against C272, and the reuse table

This record serves TASK-007 (REQ-003, REQ-032). It takes
[C272's qualification](../localized-repair-c272/REPORT.md) of the OntoKin route as the
reference for the behavior that the direct Blender/Python route must show, names the
components that are reused with the interface used and the limit that their contracts
record, traces each new component to the requirement that needs it, and names the practices
taken over from the earlier Blender/Python comparisons. Requirement IDs are those of
[TRD-20261128-8B357632](../../../TRDs/trd_c253-blender-python-route-and-comparison-package_2026-11-28.md)
(revision 2); task IDs are those of the [task record](../../workflow/tasks/C273/PLAN.md).

## What C272 showed for the OntoKin route, and what asks it of the Blender route

The rows follow the requirement table of C272's report. "OntoKin route" means
construction-0.1 source, Agent/0.2 accepted edits, GLB/0.2 and the semantic sidecar.

| Behavior C272 showed (C272 requirement) | Asked of the Blender route by | Where C273 does it |
| --- | --- | --- |
| Exact start: a fresh store per case with the exact corpus source closure and a retrieved baseline artifact (REQ-012) | REQ-009 (frozen, hashed starting states, verified independently before any edit), REQ-011 (a fresh accepted baseline delivery before each edit) | TASK-014, TASK-021, TASK-022 |
| Occurrence edit: only the selected occurrence's length literal changes; the accepted source equals the frozen endpoint; the library is unchanged (REQ-013) | REQ-011 | TASK-022 |
| Refusal: N1 refused by the route itself before acceptance, every accepted byte preserved, the baseline retrieved again (REQ-014) | REQ-012 (by the route's own script-level unit check, recorded as `script_unit_validator`) | TASK-013, TASK-023 |
| Accepted-state record derived from the bytes the harness received; stale and self-asserted acceptance rejected (REQ-015) | REQ-013 (the same staging, revision and promotion rule), REQ-015 (the extension's checks of the record) | TASK-017, TASK-019, TASK-022, TASK-023 |
| Property checks: a per-property table for every C253 property, under option A (REQ-016) | REQ-006 (applicability, property by property), REQ-010 (the delivered meaning), REQ-016 (the same expectations) | TASK-009, TASK-012, TASK-018 |
| The 126 poses decoded from the actual GLB and checked against the equations (REQ-017) | REQ-014 (an independently qualified reader), REQ-016 | TASK-015, TASK-018, TASK-021, TASK-022 |
| Clean rebuild in an empty workspace with byte identity (REQ-018) | REQ-018 (with the Blender route's own rule, declared beforehand) | TASK-020, TASK-024 |
| Deliberate-fault and positive controls on actual bytes (REQ-019) | REQ-014 (reader corruption controls), REQ-017 (end-to-end controls through the Blender route) | TASK-016, TASK-025 |
| External record of every exchange, with failure and retry exercised (REQ-020) | REQ-013 | TASK-019 |
| A fresh replay with identical results (REQ-021) | Not asked as such. REQ-020 runs both routes at one revision; TASK-026 runs the package twice and compares case outcomes and per-property tables. The OntoKin route's own replay stays C272's recorded result. | TASK-026 |
| Format validation of the GLBs and one inspected playback (REQ-022, REQ-023) | REQ-019 (the same validator and viewer; the visual tools prepared in this scope's worktree, DEC-010) | TASK-027 |
| One documented command (REQ-011) | REQ-020 (one documented entry runs both routes) | TASK-026 |
| Reuse within recorded limits (REQ-007), only missing components (REQ-008) | REQ-003, REQ-032 | This record |
| Checks for the changed scope, compared with main on the same host (REQ-024, REQ-025) | REQ-026 | TASK-031 |
| Independent review of the exact candidate (REQ-026) | REQ-027 | TASK-034 |
| Integration, local closing state (REQ-027, REQ-030) | REQ-028 | TASK-035 to TASK-037 |
| Limits, no model, no expansion, failures visible, proportion (REQ-031 to REQ-034) | REQ-029, REQ-030, REQ-031, REQ-032 | TASK-032, TASK-033 |

Three of C272's requirements do not apply to the Blender route: C271's excluded phases
(C272 REQ-003) and the status correction (C272 REQ-004) concerned the repository's history,
and the C269 reconciliation with its residual controls R01 to R07 (C272 REQ-009) concerned the
H20 and H24 control groups of the OntoKin hinge observers of C260 to C267. The Blender
route's reader has its own bounds and corruption controls under REQ-014 (TASK-016).

## Reused components

| Component | Interface used here | Limit its contract records | Use in C273 |
| --- | --- | --- | --- |
| C255 checker, [oracle.py](../localized-repair-c255/oracle.py) | Loaded from its file with its SHA-256 pin `b7275bd4…f593`, as C272's `observe.pinned` does; `semantic_state`, `pose_for`, `TIMES`, the tolerance constants, `semantic_check`, `geometry_check`, `pose_check`, `quaternion_angle` | Inert record consistency only; caller records are not authenticated; `authority_check` and `evaluate` bind the frozen `main.ok`/`hinges.ok` closure and OntoKin program identities; direct-route source decoders and native seeds are unqualified ([contract](../localized-repair-c255/CONTRACT.md)) | The source of the shared expectations and predicates for the Blender route. `authority_check` and `evaluate` are not called for it; the extension (REQ-015) replaces only those checks. The OntoKin route keeps C255's full `evaluate`, inside C272's command. |
| C272's command, [qualify.py](../localized-repair-c272/qualify.py), with its runner, rebuild, scoring and controls | Run unchanged as one subprocess with `--output-dir`; its `RESULTS.json` is read | One public, previously used family; option A for the semantic values; its rebuild needs a clean commit, `python3.12` and the package index ([README](../localized-repair-c272/README.md)) | The OntoKin route's run in the package (REQ-020), at the package's revision on this host |
| C272's [inspect_playback.mjs](../localized-repair-c272/inspect_playback.mjs) | `node inspect_playback.mjs GLB OUTPUT_DIR`: loads a local GLB in the offline viewer and captures frames at 0, 0.5, 1, 1.5 and 2 s | Frames for a person to look at; no numerical result | Run unchanged on the edited V1 delivery of the Blender route (REQ-019, DEC-010) |
| The Khronos validator 2.0.0-dev.3.10 of `tools/package-lock.json` | Called from a small script of this scope | `tools/verify_gltf.mjs` reads OntoKin's own metadata and a reference file, so it cannot judge a Blender file unchanged; C272's `validate_glbs.py` is bound to a C272 run directory and to `extras.ontokin` | Format validation of each distinct Blender delivery and refusal of a truncated copy (REQ-019) |
| The offline viewer [viewer.html](../../../examples/visual/viewer.html) | Loaded with a local file through C272's capture script | Plays only the first animation clip; lists objects only for nodes with OntoKin's node metadata, otherwise shows an imported scene | The inspected playback (REQ-019); the contract requires one clip for this reason |
| The finite mesh contract of [OK-ENG-002](../OK-ENG-002-3d-scene-animation-export-and-visual-validation.md) | Through C255's `geometry_check`: a sphere of 32 longitude segments and 16 latitude bands (482 distinct positions, 960 triangles), a box of 12 triangles | A finite envelope, not exact curved surfaces or normals | The same mesh rule for both routes |

Not reused, with the reason: C256's reader (a finite GLB profile for the two frozen OntoKin
source closures; DEC-008 keeps its bytes and asks for a new reader); C257, C258, C265 to C268
(they compare OntoKin source declarations with the OntoKin GLB); C272's `semantic_observe.py`
and `score.py` (they read `extras.ontokin` and the OntoKin sidecar).

## New components and the requirement that needs each

| Component | Place | Owner | Needed by | Boundary |
| --- | --- | --- | --- | --- |
| Blender design: reusable definitions, entry variants, build command, unit check, route manifest | `blender_route/` | design worker | REQ-008 to REQ-012, REQ-023 | This assembly and its checks only; no integration layer, exporter or converter |
| Reader of the Blender route's GLB | `checks/glb_reader.py` | checking worker | REQ-014 | The finite GLB profile that the contract names; anything outside it is refused with a typed fault |
| Reader corruption controls | `checks/corruption_controls.py` | checking worker | REQ-014, REQ-017 | Alterations of actual GLB bytes before the reader runs |
| Extension for the Python route's source and revision checks, with its contract | `checks/route_extension.py`, `checks/EXTENSION-CONTRACT.md` | checking worker | REQ-015 | Replaces only C255's authority checks for this route; takes no tolerance |
| Scoring step and per-property table | `checks/score_route.py` | checking worker | REQ-016 | C255's expectations and predicates only; never fills a property from an expected value |
| Blender invocation and identity record | `harness/blender_env.py`, `harness/record_blender_identity.py` | Director | REQ-007 | The recipe of DEC-005; computes no expected value |
| Staging, revision and promotion harness with its records, and the scripted client | `harness/staging.py`, `harness/client.py` | Director | REQ-013, REQ-011, REQ-012 | The common rule only; it never recognizes the invalid unit itself |
| Clean-rebuild procedure | `harness/rebuild.py` | Director | REQ-018 | Declared inputs only; the declared rule only |
| End-to-end controls | `harness/controls.py`, `CONTROLS.md` | Director | REQ-017 | Evaluator controls, never case outcomes |
| Format validation script | `harness/validate_glb.mjs` | Director | REQ-019 | The committed validator; no OntoKin metadata |
| The package's entry and its instructions | `harness/package.py`, `README.md` | Director | REQ-020 | Both routes at one revision on one host |
| Records: contract, applicability, admission, remaining trial requirements, exposure manifest, report, setup effort, requirements audit | this directory | Director | REQ-004, REQ-006, REQ-021 to REQ-024, REQ-029, REQ-031 | Records only |

No substantial component beyond those that the plan names is needed at this point. Should
one become necessary, its missing property, boundary and estimated effort are recorded here
and put to the owner before it is started (REQ-032).

## Practices taken over from the earlier comparisons

Each is cited as its own report states it; none of their results is carried over to this scope.

- **One checker and one viewer for both routes, both delivering GLB.** C180's design has both
  routes "deliver to the same GLB checker and viewer" ([C180](../semantic-physical-scope-c180/README.md)).
  C185 and C186 judged the Blender/Python and OntoKin GLBs with one independent reader and
  opened all files in one viewer ([C185](../public-rotary-c185/README.md), [C186](../rotary-reuse-c186/README.md)).
- **An independent decoder of the actual GLB.** C185's reader "verified the actual GLB
  triangles, five stable identities and materials"; C186's decoder verified identities,
  colors, geometry and the timed motion; C188's checker measured the exported trajectories
  ([C188](../linear-gauge-repair-c188/README.md)).
- **Rebuilds in fresh directories, compared byte for byte.** C185: all eight rebuilds matched
  their submissions byte for byte; C186: all twelve; C188: two fresh rebuilds on each route
  reproduced the submitted GLB byte for byte. C188 records Linux x86-64 and CPython 3.12.14;
  this host and this Blender build are observed here for the first time (DEC-009).
- **Separate authors and a separate checker.** C185 and C186 used separate fresh subagents for
  the two routes; here the design and the checks are written by separate workers (REQ-005).
- **Unavailable quantities stated as unavailable.** C188: "Exact elapsed model time, token
  totals and cost were unavailable." The setup-effort record follows that rule (REQ-024).
