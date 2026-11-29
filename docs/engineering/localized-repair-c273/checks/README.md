# C273 independent checks of the Blender route

The checking worker's part of C273 (PHASE-004, TASK-015 to TASK-018; REQ-014 to REQ-017), under
the [common data contract](../CONTRACT.md) **version 3**.

The checks are written without the design's code. They import nothing of the Blender design and
no OntoKin product module; the [import test](test_imports.py) shows this. They use only the
standard library and C255's unchanged checker, which [`c255.py`](c255.py) loads from its pinned
bytes (SHA-256 `b7275bd40bd429397ce6db5608bc025493a5e92cfc378f70e05cc799f50ff593`). The checker is
registered in `sys.modules` before it executes, as C272's `observe.pinned` does. No component
takes a tolerance from a caller. The only limits are C255's constants: 1e-12 m, 0.001 m,
0.001 rad and 1e-6 s.

## Modules and interfaces

| Module | Role |
| --- | --- |
| [`glb_reader.py`](glb_reader.py) | `read_glb(raw, artifact_name="assembly.glb") -> dict`, raising `ReaderFault(code, detail)`. The reader of contract 3.4 |
| [`score_route.py`](score_route.py) | `score_delivery(raw, case_id, phase, source_revision, artifact_name="assembly.glb") -> dict`. The mapping of 4.2, C255's predicates, the cross-checks of 4.3 and the table of 4.4. An aid for tests and controls, **never a case result** |
| [`route_extension.py`](route_extension.py) | `load_authority(path) -> dict` (strict JSON, C255's hex transport decoded) and `check_case(authority, manifest, manifest_raw, case_id, dependency) -> dict`. The extension; its contract is [EXTENSION-CONTRACT.md](EXTENSION-CONTRACT.md) |
| [`judge.py`](judge.py) | `judge_case(authority, manifest, manifest_raw, case_id, dependency) -> dict`. **The case judgment of contract 4.1** |
| [`corruption_controls.py`](corruption_controls.py) | `run_controls(raw, case_id, phase, source_revision) -> dict`. Controls on altered actual GLB bytes |
| [`extension_controls.py`](extension_controls.py) | `run_extension_controls() -> dict`. The extension's controls and clean twins |
| [`fixtures.py`](fixtures.py), [`glb_edit.py`](glb_edit.py) | Labelled test fixtures (a synthetic correct GLB and records) and byte edits |
| [`probe_scene.py`](probe_scene.py), [`make_probe.py`](make_probe.py) | The worker's Blender probe scene (not the assembly) and its export through `harness/blender_env.py` |
| [`run_checks.py`](run_checks.py) | Writes the retained results under [`results/`](results/) |

`case_id` is `V1`, `V2` or `N1`. `phase` is `start` or `final`, as in C255's `expected_state`;
N1's final state is 0.65 m. `dependency` is the parsed `evidence/BLENDER-DEPENDENCY.json`, and the
judgment refuses any other. `manifest_raw` is the manifest's bytes, and `manifest` is those bytes
parsed.

### `read_glb`

The reader returns a dict, or raises `ReaderFault` with one of these codes:
- container: `GLB_INPUT`, `GLB_HEADER`, `GLB_TRUNCATED`, `GLB_CHUNK`;
- JSON: `JSON_MALFORMED`, `JSON_DUPLICATE`, `JSON_ROOT`, `NONFINITE`;
- bounds: `LIMIT`;
- buffers and accessors: `EXTERNAL_URI`, `EXTENSION_REQUIRED`, `BUFFER`, `BUFFER_VIEW`,
  `BUFFER_VIEW_RANGE`, `SPARSE_ACCESSOR`, `ACCESSOR_VIEW`, `ACCESSOR_TYPE`, `ACCESSOR_COUNT`,
  `ACCESSOR_RANGE`, `ACCESSOR_ALIGNMENT`, `ACCESSOR_STRIDE`;
- nodes and scene: `NODE_MATRIX`, `NODE_PARENTS`, `NODE_CYCLE`, `SCENE_INDEX`, `PRIMITIVE_MODE`;
- animation: `CHANNEL_TARGET`, `INTERPOLATION`, `ANIMATION_COUNT`;
- other: `INDEX`, `SHAPE`, `ARTIFACT_NAME`, `MALFORMED`.

Its bounds are its own: 4 MiB per file, 2 MiB of JSON, nesting depth 64, 64 nodes, 64 meshes,
64 materials, 1024 accessors and buffer views, 8 animations, 65536 elements per accessor and
2,000,000 decoded components.

The returned dict has these keys:

```text
schema "ontokin.c273.glb-reading/1", contractVersion 3
artifact {name, bytes, sha256}
asset {version, generator, minVersion, pointer}
sceneIndex, sceneCount, roots [node indices of scene 0]
sceneExtras, sceneHasExtras, extensionsUsed, extensionPointers, extensionObjects [{pointer, names}]
counts {nodes, meshes, materials, animations, cameras, skins, images, textures, samplers, accessors, bufferViews, buffers, scenes}
nodes [{index, pointer, name, key (list of str or null), keyObserved, parent, children, mesh,
        translation, rotation_xyzw, scale, extras, hasExtras, camera, skin, weights, extensions,
        inScene0, animated [paths]}]
meshes [{index, pointer, name, primitives [{pointer, attributes, material, indices, targets, extras}], weights, extras, hasExtras}]
materials [{index, pointer, name, baseColorFactor, baseColorDefaulted, baseColorPointer, textures, extras, hasExtras}]
geometry [{node, observed: true, mesh, vertices_m, triangles, normals, normalCount, material, location,
           positionAccessor, indexAccessor} | {node, observed: false, reason}]
animation {count, channels [{animation, channel, pointer, node, path, sampler, times, values, input, output}], notes}
poses [{node, chain, requested_time_s, time_s, matrix (16, row-major), position_m, rotation_wxyz, scale, unitScales, location}]
missingPoses [{node, time_s, reason}]
extras [{pointer, value}], limits
```

Each accessor origin is `{accessor, bufferView, componentType, type, count, bufferByteOffset,
glbByteOffset}`. A pose's `location` names the node, its chain and every stored keyframe or static
property used, with its channel and accessors. The pose rules follow contract 3.4 and 4.2:
- Composition happens in glTF's frame with no conversion.
- `rotation_wxyz` is the product of the stored quaternions along the chain; no quaternion is
  normalized.
- `time_s` is the stored time of the node's own keyframe, else that of its nearest animated
  ancestor, else the requested time. When one node has several animated properties, the stored
  time farthest from the requested one is reported.
- `scale` is `[1, 1, 1]` only when every stored scale along the chain is absent or exactly 1;
  otherwise it is the column norms of the composed matrix.
- A missing stored time, or a property targeted by two channels, leaves the pose missing, with
  its reason.

### `score_delivery`

```text
schema "ontokin.c273.delivery-score/1", contractVersion 3, caseId, phase
artifact {name, bytes, sha256}, originRevision
pass                     the delivery-level verdict
faults [{part, code, detail}]   part: reader | c255.semantic | c255.geometry | c255.poses | cross-check | profile | derived | table
c255 {semantic, geometry, poses: {outcome, fault?}}
profile [{check, property, outcome passed|failed|observed, detail?}]       contract 3.4 statements the reader reports
crossChecks [{check, property, outcome, maxError?, tolerance?, detail?, origin?}]   contract 4.3
derived [{property, outcome, observation, origin|declarations, note?}]     contract 4.4
table [{property, outcome passed|failed|incomplete, observation?, origin?, expected?, derivation?, fault?|reason?}]
largestErrors {pose_position_m {value, id, time_s}, pose_angle_rad {...}, crossChecks {row: maxError}}
notEvaluated [the parts that only judge_case evaluates]
observation {semantic, poses, geometry (counts and origins), origins, notes, declarations}
reading {nodes, poses, missingPoses, generator} | null when the reader refused
statement
```

A failing profile, cross-check or derived row raises one fault whose `detail` is the row's
`property: check`. Its `code` is one of these:
- `NODE_COUNT`, `NODE_UNKEYED`, `SCENE_ROOTS`, `INPUT_TIMES` or `ROTATION_NORM` for the rows
  added in round 3;
- `CHECK_FAILED` for every other row.

For example, an extra node with a mesh and no `extras`, as a child of a rack, raises exactly two
faults:
- `{"part": "profile", "code": "NODE_COUNT", "detail": "profile (contract 3.4): exactly 18 nodes, one for each object, and no other node"}`
- `{"part": "profile", "code": "NODE_UNKEYED", "detail": "profile (contract 3.4): every node carries its object record with a key in extras.assembly"}`

As a further root of scene 0, it also raises
`{"part": "profile", "code": "SCENE_ROOTS", "detail": "profile (contract 3.4): scene 0's root nodes are exactly the two racks"}`.
The reason, such as "19 nodes" or "node 18 ('extra-object')", is in the profile row's own
`detail`.

When the reader refuses the file, `faults` holds the reader fault and the table lists every
property as incomplete. The `pass` of this aid excludes the closure's source scan, the provenance
join, the extension and the locality gate, which `notEvaluated` names. Its origins carry the
caller's `source_revision`, so C255's origin check here is only one of consistency.

### `judge_case`

```text
schema "ontokin.c273.case-judgment/1", contractVersion 3, caseId, attemptId
pass                     true only when every part of contract 4.1 passes
faults [...]             every fault of the extension, the three scorings, the provenance joins and the locality gate
rows [{part extension|scoring|provenance|locality, check, outcome, ...}]
table                    the final delivery's per-property table
tables {start, final, rebuild}, largestErrors {start, final, rebuild}
locality {passed, rule, closure {...}, semantic {passed, changedOutsideTheEdit}, nodes {passed, unrelatedObjects,
          unrelatedUnchanged, selectedFingerUnchanged, mismatched}}       (N1: {passed, rule, basis})
extension                the result of route_extension.check_case
scores {start, final, rebuild}   each score_delivery-shaped
manifestSha256, statement
```

The judgment scores three GLBs, all found in the record:

| Delivery | Expectations | C255's origins checked against | Origins carry |
| --- | --- | --- | --- |
| `start.artifacts` | the start phase | `start`'s artifacts and recorded `sourceRevision` | the revision recomputed from `start`'s closure bytes |
| `retained.artifacts` | the final phase | `retained`'s artifacts and recorded `sourceRevision` | the revision recomputed from `retained`'s closure bytes |
| `rebuild.artifacts` | the final phase | `rebuild`'s artifacts and `retained`'s recorded `sourceRevision` | the revision recomputed from `rebuild`'s closure bytes |

Because the origins carry the recomputed revision and C255 compares them with the recorded one,
the recomputed and recorded revisions really are compared. The matter rows include the scan of
the closure that produced each delivery.

The locality gate of 4.5 compares the start and the retained deliveries:
- The two semantic records must be equal except for the selected finger's and blade's `length`,
  the blade's size along X and its base site's X.
- For the 16 unrelated objects, the stored node properties, keyframes and mesh data must be equal
  (rotations up to sign). Mesh data are positions, normals, triangles and the material color.
- For the selected finger, the same holds without its extras.
- Both deliveries must hold the same nodes: the same count and the same keys, with any unkeyed node
  counted by its name.
- The extension's token rule must hold for the closures.

### `check_case` (the extension)

```text
schema "ontokin.c273.route-extension-result/1", contractVersion 3, caseId, pass, faults, rows [{check, outcome, detail?|fault?}]
sourceRevisions {start {recorded, recomputed, fromManifest}, retained {...}, candidate {recomputed}, rebuild {recomputed}}
sourceScan {start|candidate|retained: {declarations, unscannedNonPython, notes}}
routeRefusal {credited, mechanism?, protected?}   (N1)
sourceLocality {changedTokens, unitToken, patch, tokens}
manifestSha256, limits
```

### `run_controls`

```text
schema "ontokin.c273.corruption-controls/1", caseId, phase, artifact, baseline {pass, readerFault, failingRows, faultCodes}
controls [{id C01..C18, kind "fault", description, expected, intendedCodes, intendedCodeRaised, expectedShown, faulty,
           twin, detected, detectedBy, readerPartsChanged, twinJudgedAsUnaltered, newFailures, controlPassed}
          | {id "P01", kind "positive", altered, intendedCodes, intendedCodeRaised, readerPartsChanged, judgedAsUnaltered,
             controlPassed}]
allControlsPassed, statement
```

Each control alters the actual bytes and is judged through the reader and the scoring step.

| Control | Fault | Intended fault code (and the rows that must show it) |
| --- | --- | --- |
| C01 | A moved pose sample (+0.01 m) | `TOLERANCE` (C255 `pose_check`), in a `poses[...]` row |
| C02 | A changed vertex (+0.01 m) | `MESH_CLOSURE` or `BOX_CORNER` (C255 `geometry_check`), in a `geometry[...]` row |
| C03 | A node's display `name` changed, its key unchanged | `SEMANTIC` (C255 `semantic_check`, objects/path), in a `semantic.objects[...]` row |
| C04 | A node duplicated with the same key and parent | `DUPLICATE_IDENTITY` (C255) and `NODE_COUNT` |
| C05 | A removed time (the keyframe at 0.5 s, with new accessors appended) | `POSE_COVERAGE` (C255), in a `poses[...]` row |
| C06 | A NaN vertex coordinate | Reader `NONFINITE` |
| C07 | A stored scale of `[1.01, 1, 1]` | `SEMANTIC` (C255, pose/scale), in `poses[...]` rows |
| C08 | A reflecting scale of `[-1, 1, 1]` on the second rack | `RAW_REFLECTION` or `TOLERANCE` (C255). On the deliveries, the mirrored blades' positions fail first, with `TOLERANCE` |
| C18 | A reflecting scale of `[1, 1, -1]` on the second rack, which moves no observed position | `RAW_REFLECTION` (C255) |
| C09 | A truncated file | Reader `GLB_TRUNCATED` |
| C10 | Every stored rotation keyframe of a single node turned by 0.002 rad | `POSE_ROTATION` (C255), in a `poses[...]` row |
| C11 | An extra object with a mesh and no extras, as a child of a rack | `NODE_COUNT` and `NODE_UNKEYED` |
| C12 | The same object as a further root of scene 0 | `NODE_COUNT`, `NODE_UNKEYED` and `SCENE_ROOTS` |
| C13 | An unrelated leaf (the second rack's top blade) deleted, every node index re-mapped | `IDENTITY_SET` (C255) and `NODE_COUNT` |
| C14 | That leaf's identity key changed to one outside the 18 | `IDENTITY_SET` (C255) |
| C15 | A 19th object with a new key, a copy of that leaf beside it | `IDENTITY_SET` (C255) and `NODE_COUNT` |
| C16 | Two stored input times between the observation times swapped | `INPUT_TIMES` |
| C17 | One stored rotation keyframe between the observation times given norm 1.01 | `ROTATION_NORM` |
| P01 | Every stored rotation keyframe of a **single** node negated | No code beyond the unaltered file's; its reported poses change |

Each fault has a clean twin that goes through the same edit path without the fault.
- On a correct delivery, each fault must fail, raise every intended code (`intendedCodeRaised`)
  and show its expected rows (`expectedShown`), and its twin must pass.
- On a probe that is not the assembly, a fault may land in a row that is already incomplete. The
  control then passes only if the alteration appears in the reader's output (`detectedBy`:
  "reader only") and the twin is judged as the unaltered file. This is reader-level evidence,
  labelled as such, not an end-to-end rejection.

## What the scoring step adds to C255

**Mapping (4.2).** Names and frames are translated and nothing is computed from an expectation:
- Blender-frame vectors become `(x, z, −y)`, sizes `(x, z, y)` and rotations `(w, x, z, −y)`.
- Degrees become radians with `math.radians`; `radians(±45) == ±π/4` exactly.
- Definitions are mapped by 4.2's table, and owners and `parent_frame` come from the hierarchy.
- Placement is the rack's claim; without a claim it is `undeclared`.
- Origin sites and `kind` `hinge` are added by the fixed rule.
- An unknown field is copied through, so that C255 fails it; a field the delivery lacks stays
  missing.
- Matter and initial velocities are `no_body` and zero only when nothing declares them:
  - in the delivery, no extension whose name contains `physic`, `rigid`, `implicit_shapes` or
    `collider`, and no object-record key containing `mass`, `body`, `velocit`, `inertia`,
    `density`, `physic`, `rigid` or `matter`;
  - in the closure, nothing that the extension's scan finds.

**Cross-checks (4.3).** All use C255's delivery limits, inclusive, and every quaternion comparison
is sign-invariant:
- the follow's offset, `mount_offset` and offset rotation against the decoded relative transform;
- the pivot at the finger's decoded mesh centre, and the base at the centre of the blade's
  decoded −X face;
- the hinge sites coinciding; the relative rotation about the axis (sign fixed before the angle
  is read); the angles within the limits ± 0.001 rad; the initial angle;
- the tween target from 1 s on; the move displacement;
- the placement claim against the decoded pose at 0 s, on root nodes only, with every root
  claimed;
- the finger and blade lengths against the blade's decoded X extent, and each primitive against
  its mesh;
- the duration against the last stored time;
- the appearance as float32 bytes against the material's base color;
- `asset.generator` against the exporter version in BLENDER-DEPENDENCY.json;
- no extras on nodes, meshes, materials or the scene beyond the two `assembly` records.

**Profile rows (3.4).** These statements are reported by the reader and judged here as failing
rows:
- `asset.version` is 2.0;
- there is no `extensionsUsed` or `extensions` object;
- there is no camera, light, skin or morph target;
- scene 0 is the only scene and the default one, and every node belongs to its tree;
- each node has one mesh with one primitive of POSITION, indices and optionally NORMAL (with
  equal counts);
- there is exactly one animation;
- there are exactly 18 nodes, one for each object, and no other node (review M1);
- every node carries its object record with a key in `extras.assembly` (M1);
- scene 0's root nodes are exactly the two racks, by key (M1);
- every channel's sampler input times strictly increase (review O2, parity with C256);
- every stored rotation, each keyframe and each static rotation, has a unit norm within 1e-6. That
  is C255 `pose_check`'s structural bound for the delivery layer, applied here to every stored
  value, not only the seven sampled poses (O2).

Each failing row gives its reason, for example "19 nodes" or the unkeyed node's index and name.
Contract 3.4's list of reader refusals stays as it is: the O2 statements are judged rows, not
refusals. Stored scales and stored times are listed as observations only, for C255 to judge.

**Table (4.4).** The table has these rows:
- one row per semantic field or entry, judged by C255's `semantic_check` with only that entry
  replaced (C272's localization);
- one row per object for geometry (C255's `geometry_check`) and for poses (C255's per-row
  predicates, with C255's own helpers);
- every cross-check and profile row;
- the derived rows of 4.4:
  - the frame, established by the 126 poses and every hinge axis;
  - each origin site, established by its node and centred mesh;
  - matter and velocities, established by the delivery and the source scan.

A `TABLE_INCONSISTENT` fault is raised if the table disagrees with C255's verdicts.

## Commands and retained results

```text
.venv/bin/python -I -B -m unittest discover -s docs/engineering/localized-repair-c273/checks   # 83 focused tests
.venv/bin/python -IB docs/engineering/localized-repair-c255/test_oracle.py                      # C255's own tests, unchanged
.venv/bin/python -I -B docs/engineering/localized-repair-c273/checks/run_checks.py 5218c840 \
  --delivery V1:final:PATH/assembly-98aa6d82e04b.glb --delivery V1:start:PATH/assembly-2570fd5d755a.glb   # writes results/
.venv/bin/python -I -B docs/engineering/localized-repair-c273/checks/make_probe.py              # re-exports the probe (Blender)
```

The two delivered GLB artifacts are those of the package run `2533f581`
(`evidence/package-run/2533f581/blender/deliveries/` on the integration branch at `1de41836`).
Only their bytes were read, into the working output beside the clone.

Except for `controls-delivery-*.json`, the results under [`results/`](results/) were produced on
labelled fixtures; none is route evidence:
- [`reader-probe.json`](results/reader-probe.json): the reader on the Blender probe GLB against
  the probe's authored values. World matrices agree within 1.1e-7, and the vertex sets, float32
  colors, records and stored times are exact.
- [`scoring-probe.json`](results/scoring-probe.json): the scoring step on the probe delivery. It
  fails as it must, with every failed and incomplete row and its reason; the probe's own
  primitive, color, placement, motion, duration and generator cross-checks pass on Blender's
  output.
- [`controls-probe.json`](results/controls-probe.json) and `controls-synthetic-V1-*.json`: the
  corruption controls C01 to C18 and P01.
- [`controls-delivery-98aa6d82e04b.json`](results/controls-delivery-98aa6d82e04b.json) (V1 final,
  0.75 m) and [`controls-delivery-2570fd5d755a.json`](results/controls-delivery-2570fd5d755a.json)
  (V1 start, 0.65 m): the same controls on the delivered GLBs' bytes. Both baselines pass; every
  fault fails with its intended codes and expected rows; every twin passes. They are evaluator
  controls, never case outcomes.
- [`extension-controls.json`](results/extension-controls.json): X01 to X18.
- [`judge-synthetic.json`](results/judge-synthetic.json): the case judgment of the synthetic V1,
  V2 and N1 (all pass), and two locality controls. In each, an unrelated change within C255's
  tolerance passes C255 and fails the gate.
- [`RUN.json`](results/RUN.json): the interpreter, C255's pin, and the digests of all of C255's
  files compared with the base revision.

## Fixtures and their limits

- [`fixtures/probe.glb`](fixtures/probe.glb) is exported twice, byte-identically, by the recorded
  Blender 4.3.2 from [`probe_scene.py`](probe_scene.py). The scene has five probe objects in a
  three-level hierarchy, with sampled translation and rotation, a static rotation, explicit-list
  UV spheres and custom properties. It is not the assembly and not a design of it.
  [`fixtures/probe-authored.json`](fixtures/probe-authored.json) records what the scene authored.
- `fixtures.synthetic_glb(case, phase)` builds the 18-node assembly from C255's expected state in
  the exporter's observed conventions. It is circular by construction: it shows that the checks
  accept a correct delivery of this shape, and that each control fails a corrupted one.
  `fixtures.synthetic_case(case)` adds stand-in closures, a manifest and an A.3 record, written
  independently of the harness. A focused test also accepts a record built with the harness's own
  `records`, `staging` and `rebuild` functions.
- The reader, the mapping and the cross-checks have met Blender's output only on the probe.
  PHASE-006 runs them on the design's actual deliveries, and a fix found then is a recorded change
  by this worker.
