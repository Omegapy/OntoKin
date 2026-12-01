# Unreal Engine editor boundary

REQ-023, TASK-024, scope C278, written 2026-12-01. This document concerns the **Unreal Engine
5.8.x editor** only. It does not cover UEFN, Verse, Scene Graph or any other engine family. It
reports a bounded feasibility trial, not destination support. Each statement below cites the
evidence of an executed case, or says that it was not tested. The earlier conceptual boundary for
UEFN stays as historical context in
[UNREAL-INTEROP.md](../semantic-export-c210/UNREAL-INTEROP.md).

Evidence files are in [unreal-trial-c278/evidence](../unreal-trial-c278/evidence/). The result and
its go or no-go are in [RESULTS.md](../unreal-trial-c278/RESULTS.md).

## The build and its pin

| Item | Value | Evidence |
| --- | --- | --- |
| Engine | Unreal Engine 5.8.4, changelist 58902052, branch ++UE5+Release-5.8, Core Components only, installed by the Epic Games Launcher | UNREAL-DEPENDENCY.json |
| Pin | SHA-256 of `Engine/Binaries/Mac/UnrealEditor.app/Contents/MacOS/UnrealEditor`: `029ddb22b14b6d935716cb2efb5afa6befa5907b4ddf0a1d54654eddea70608b`, recorded in every run | UNREAL-DEPENDENCY.json, OUTPUTS.json |
| Embedded Python | 3.11.8 | UNREAL-DEPENDENCY.json |
| Host | macOS 26.6.2 on Apple M3 Ultra; Metal renderer at SM6 | UNREAL-DEPENDENCY.json |
| Xcode | Required by the editor for its Metal shaders. The trial used 27.2 (27B52) with Metal Toolchain 27B47. Epic's page gives a minimum of 26.0, recommends 26.1.1 and calls 26.4 not compatible; 27.2 lies outside the range derived from that, so the pairing ran here without a statement of support from Epic | BLOCKERS.md (B2), UNREAL-DEPENDENCY.json |
| Other platforms, other 5.8.x patches, other Xcode versions | not tested | |

## Running the editor from scripts

- The editor runs unattended, with a window, through `scripts/host/run_editor.py`. Fully headless
  operation was not tested.
- A script that waits for the editor's ticks is started with `-ExecCmds="py SCRIPT"`. With
  `-ExecutePythonScript`, the editor quits by itself once the script returns (IMPORT.json, engine
  findings).
- Started with `-ExecutePythonScript`, the editor crashes in its teardown after "LogExit: Exiting."
  when the script quits it, and exits with 1. Started with `-ExecCmds`, the same script exits it
  cleanly. A run's success is judged by its expected files as well as its exit code (RERUN.md).
- An editor crash, or a Chaos ensure such as the kinematic route test trips, starts Unreal's crash
  reporter. On this Mac the reporter crashes on its own exit and shows a system dialog.
  `-nocrashreports` and `bSendUnattendedBugReports=False` did not stop it (ENGINE-SIDE-EFFECTS.json).
- A project whose Interchange plugin references lack the plugins' `SupportedTargetPlatforms` is
  reported as out of date, and the editor offers to rewrite it. With them the file stays unchanged
  (ENGINE-SIDE-EFFECTS.json).
- The derived-data cache is redirected with `UE-LocalDataCachePath` and `-LocalDataCachePath`.
  The engine still writes logs, settings, crash reports and its Zen executables in the user's
  Library (UNREAL-DEPENDENCY.json).

## Import route

| Item | Tested behaviour | Evidence |
| --- | --- | --- |
| Route | Interchange `InterchangeManager.import_scene` with `ImportAssetParameters(is_automated=True)`, on an unsaved blank map (`EditorLoadingAndSavingUtils.new_blank_map`). `LevelEditorSubsystem.new_level` crashed while saving | IMPORT.json |
| Placed objects | One root Actor named after the GLB scene, at identity. One StaticMeshActor per GLB node, attached to it, whose root component is the static mesh at the node's world pose | IMPORT.json |
| Labels | The GLB node name, with '.' replaced by '_' (the only character other than a letter, a digit or '_' that occurred; the trial's lookup assumes the same for every such character) | IMPORT.json, IDENTITY-LOOKUP.json |

## Conversion

| Quantity | Source (OntoKin sidecar) | Engine | Evidence |
| --- | --- | --- | --- |
| Length | meters | centimeters, factor 100 (`GltfUnitConversionMultiplier = 100.f`) | IMPORT.json |
| Position | right-handed, +Y up (x, y, z) | left-handed, +Z up (100 x, 100 z, 100 y) | IMPORT.json (measured; shipped `ConvertVec3`) |
| Rotation | quaternion (x, y, z, w) | (-x, -z, -y, w) | IMPORT.json (measured; shipped `ConvertQuat`) |
| Box size | (a, b, c) | (100 a, 100 c, 100 b) | IMPORT.json, COLLISION.json |
| Mirror control | negating the engine's Y | the check fails, 0.70 to 0.81 m off | IMPORT.json |

## Mapping of parts, pivots and materials

- **Parts.** Each source part's mesh imports at its delivered world pose. The mesh's origin is the
  part's origin. Positions, rotations, sizes, vertices and normals agree within 1.9e-8 m and
  1.5e-8 rad (IMPORT.json).
- **Pivots.** Sites are not imported as engine objects. Their world positions follow exactly from
  the part pose and the conversion (IMPORT.json, pivot-site check).
- **Identity.** The trial tags each actor `ontokin:<element-id>` after matching its Interchange label
  and its location. Tags carry into the simulation world (IDENTITY.json).
- **Materials.** One MaterialInstanceConstant per GLB material, parented to Interchange's
  `MI_Default_Opaque`. Its BaseColorFactor, MetallicFactor and RoughnessFactor equal the source's
  `pbrMetallicRoughness` values with no difference (IMPORT.json). Stage 2 may rely on this for
  base color, metallic and roughness factors. Textures, emissive, transmission and other glTF
  material features were not tested.

## Declared physical values and constraints

The source and sidecar do not yet carry these values. A committed trial declaration supplied them
([declarations](../unreal-trial-c278/declarations/)).

| Value | Engine mapping tested | Evidence |
| --- | --- | --- |
| Collision proxy (box) | `StaticMeshEditorSubsystem.add_simple_collisions(BOX)` after `remove_collisions`: one KBoxElem fitted to the mesh, equal to the declared box | COLLISION.json |
| Mass | `BodyInstance` mass override; the engine reports the declared kilograms | FALLING-BOX.json, PENDULUM.json |
| Inertia | computed by the engine from the box and the mass, with inertia conditioning off; equal to the declared principal inertia, with axes permuted | FALLING-BOX.json, PENDULUM.json |
| Damping | set to 0. The engine's own default linear damping is 0.01 | MAPPING.json, COLLISION.json |
| Gravity | World Settings `global_gravity_set` and `global_gravity_z = -100 g`. The engine's default is -980 cm/s² | MAPPING.json, FALLING-BOX.json |
| Static and kinematic parts | Movable, not simulated; immovable in contact. A Static part records no key in a take | CAPTURE-ROUTE.md |
| Hinge | PhysicsConstraintActor at the declared pivot, its X axis on the mapped hinge axis; twist limited to the declared limit; swing and linear locked; collision between the two bodies off. It must be connected again in the simulation world. Its frames equal the declared sites and axis | PENDULUM.json |
| Physics step | fixed 60 Hz frame, no substeps, no async physics. A hinge at this step loses amplitude: 0.524 to 0.299 rad in two periods. Eight substeps per frame kept it within 0.05 rad in one diagnostic run | PENDULUM.json, RESULT.json |

## Capture and replay route

- **Capture.** Take Recorder in Simulate In Editor, at 60 fps with the frame rate not taken from
  timecode, on the tick clock. Key reduction, redundant-track removal and stop-on-rollover are off.
  A key at take time τ holds the simulation state at t = W_s + τ - W_0. The route test judges this
  within 0.001 m and 0.001 rad for engine-driven and for simulated motion (CAPTURE-ROUTE.md,
  CAPTURE-ROUTE.json).
- **Known failures of the route:**
  - Under load, the tick-clock timeline can jump ahead of the simulation. `check_timeline.py`
    detects it, and the run is then invalid.
  - The play-every-frame clock does not advance in Simulate In Editor.
  - A resting part keeps no key and is read from the section's default transform (CAPTURE-ROUTE.md).
- **Replay.** A level sequence built from a capture drives the same bodies, with physics off (and
  collision off in the editor world; the simulation world's copies keep collision on, with nothing
  moving under physics), and is recorded by the same route. It equals the capture within 2.1e-7 m and
  3.4e-7 rad (REPLAY.json).

## Limits

- **Tested:** plain rigid bodies, one box contact, one hinge, one host and one build.
- **Collision proxies:** each box was fitted to its visual mesh, and the two are equal here; a
  declared proxy that differs from the visual mesh, as a wheel's would, was not tested.
- **Not tested:** Chaos Vehicles, wheels and axles, cars, other joint types, skeletal meshes,
  animation import, textures, headless or packaged runs, and cooking. Also untested: Play In Editor
  as opposed to Simulate In Editor, other engines, UEFN and Verse.
- **Not established:** that the results transfer to other hosts or builds.
