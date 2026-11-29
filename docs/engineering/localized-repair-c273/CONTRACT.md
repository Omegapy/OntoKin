# C273 common data contract, version 3

This contract serves TASK-008 (REQ-004, REQ-010, REQ-013, REQ-018). It states what each of the
two routes hands to the shared evaluator and what the harness records for each route, for the
frozen C253 cases V1, V2 and N1. Its first version was committed before any part of the Blender
design, the reader or the extension existed. A change after work has started is a new version
with its reason, and every result names the version under which it was judged. Version 2 added
the exact formats of appendix A; version 3 settles the two workers' objections and questions of
their first round, before either of them wrote code (section 6).

Fields and rules that hold for one route only are marked **[OntoKin]** or **[Blender]**;
everything else is shared. Requirement IDs are those of
[TRD-20261128-8B357632](../../../TRDs/trd_c253-blender-python-route-and-comparison-package_2026-11-28.md);
"C255" is the unchanged [checker](../localized-repair-c255/CONTRACT.md); "SCORING" and
"PROTOCOL" are C253's frozen [scoring specification](../localized-repair-c253/SCORING.md) and
[protocol](../localized-repair-c253/PROTOCOL.md). Blender's conventions below were observed on
the [exporter probe](evidence/exporter-probe/PROBE.json), a trivial scene that is not the
assembly, with the executable that [BLENDER-DEPENDENCY.json](evidence/BLENDER-DEPENDENCY.json)
identifies.

## 1. The requested meaning (shared)

Every route receives the same requested meaning, stated here in the words of the task. It is
the meaning of C253's frozen keyed-rack family; this contract adds nothing to it and changes
none of it.

**Frame and units.** One right-handed world frame with +Y up, in metres; seconds; angles in
radians unless a quantity names `deg`; masses in kilograms. Quaternions in observation records
are ordered W, X, Y, Z. The racks' long axis is Y. At rest each blade extends along +X of its
finger; the hinge axis is +Z.

**Assembly.** One scene with the key `["keyed-rack", "demo"]` and 18 objects:

| Objects | Key | Display path | Definition | Owner | Primitive | Appearance (RGBA) |
| --- | --- | --- | --- | --- | --- | --- |
| first rack | `["keyed-rack","demo","first"]` | `first` | rack | none | box `(0.1, 1.8, 0.1)` m | `(0.45, 0.45, 0.5, 1.0)` |
| second rack | `["keyed-rack","demo","second"]` | `second` | rack | none | box `(0.1, 3.0, 0.1)` m | `(0.45, 0.45, 0.5, 1.0)` |
| 8 fingers | rack key + `["fingers", K]` | `RACK.fingers["K"]` | finger | its rack | sphere, radius 0.06 m | `(0.2, 0.6, 0.9, 1.0)` |
| 8 blades | finger key + `["blade"]` | `RACK.fingers["K"].blade` | blade | its finger | box `(length, 0.08, 0.08)` m | `(0.2, 0.6, 0.9, 1.0)` |

The first rack's mounts are `lower`, `middle` and `upper` at Y offsets −0.6, 0 and 0.6 m; the
second rack's are `bottom`, `lower`, `middle`, `upper` and `top` at −1.2, −0.6, 0, 0.6 and
1.2 m. Each rack has one finger at each of its mounts.

**Typed parameters**, each length with its unit:

- rack: `finger_length` 0.6 m (the default length of its fingers); `mounts`, each mount key with
  its offset vector `(0, y, 0)` m;
- finger: `length` (0.6 m, except the selected occurrence below), `tint` `(0.2, 0.6, 0.9, 1.0)`,
  `mount_offset` = its rack's mount vector, and the frame it is mounted on, which is its rack;
- blade: `length` = its finger's length, `tint` `(0.2, 0.6, 0.9, 1.0)`.

**Placement.** The first rack is placed at `(-1, 0, 0)` m and the second at `(1, 0, 0)` m in the
world, without rotation. Fingers and blades have no placement of their own: they are placed by
their relationships.

**Sites.** Each finger has a site `pivot` (key finger key + `["pivot"]`) at its origin `(0, 0, 0)`
in the finger's frame; each blade has a site `base` (key blade key + `["base"]`) at
`(-length/2, 0, 0)` in the blade's frame. Both are points with no rotation. Each object's own
origin is a further site of that object.

**Follows.** Each finger follows its rack with the offset of its mount and no rotation (key
finger key + `["mounting"]`).

**Hinges.** Each finger has a hinge (key finger key + `["flex"]`) from its `pivot` (parent site)
to its blade's `base` (child site), axis `(0, 0, 1)` in the pivot's frame, limits −45 to 45 deg,
initial angle 0. At rest the blade's base lies at the pivot, so the blade's centre is
`(length/2, 0, 0)` from the finger's centre.

**Matter.** No object has a body or a mass; every initial linear and angular velocity is zero.
Gravity is `(0, 0, 0)` in the world.

**Actions and events.** Two actions, both started at 0 s by one event block in sequence
(first `flex`, then `travel`):

- `["keyed-rack","demo","flex"]`: a tween of the hinge `first.fingers["middle"]`'s `flex` to
  45 deg over 1 s; the angle changes at a constant rate from 0 and holds 45 deg afterwards;
- `["keyed-rack","demo","travel"]`: a move of the object `first` at the constant velocity
  `(0, 0.2, 0)` m/s in the world for 2 s.

The scene lasts 2 s. The recorded animation is the motion of these two actions from 0 to 2 s.

**The selected occurrence.** The cases change the parameter `length` of the occurrence
`first.fingers["middle"]`: 0.65 m in the starting state of V1 and N1, 0.75 m in the starting state
of V2. V1 asks for 0.75 m, V2 for 0.65 m, and N1 submits `0.75 kg` for that length, which must be
refused at the acceptance decision. The rack's `finger_length` default, the shared definitions,
every other parameter and every other object stay as they are.

**Observation times.** 0, 0.25, 0.5, 0.75, 1, 1.5 and 2 s: 18 objects at seven times are 126
poses. Tolerances are C255's, unchanged: 1e-12 m for source dimensions; 0.001 m per position
component, 0.001 rad of rotation angle and 1e-6 s for delivered geometry and motion; identities,
units and relationship membership exactly. No component of either route's evaluation accepts a
tolerance from a caller.

## 2. What the OntoKin route delivers [OntoKin]

Unchanged from [C272](../localized-repair-c272/README.md): construction-0.1 source
`main.ok` with the pinned `hinges.ok`; edits accepted by the Agent/0.2 service, whose store is the
accepted state; GLB/0.2 with `extras.ontokin` and the semantic sidecar built by the harness;
stable keys are OntoKin element identities; C272's `qualify.py` runs it, and C255's `evaluate`
judges it with C255's authority record. Its rebuild rule is byte identity, as C272 qualified it.
The package reads C272's `RESULTS.json`; nothing in C272's machinery changes for this contract.

## 3. What the Blender route delivers [Blender]

### 3.1 Source closure, places and roles

The design lives in `blender_route/` with these places, so that trial-facing material stays
apart from answers (REQ-023):

| Place | Role | Trial-facing |
| --- | --- | --- |
| `blender_route/route/` | The route's shared source: `definitions.py` (the reusable rack, finger and blade definitions), `build.py` (the build command), `unit_check.py` (the route's own unit check) and any small module they need | yes |
| `blender_route/start/start-065/assembly.py`, `blender_route/start/start-075/assembly.py` | The entry: the whole assembly (the scene key, both racks with their occurrence parameters and explicit units, both actions and the event block); the only file that a valid edit changes | the case's own start only |
| `blender_route/answers/endpoint-075/assembly.py` (V1), `answers/endpoint-065/assembly.py` (V2), `answers/candidate-075kg/assembly.py` (N1) | The frozen endpoints and the invalid candidate | no |
| `blender_route/tests/` | The design's focused tests | no |
| `blender_route/MANIFEST.json`, `blender_route/README.md` | The route manifest and the design's notes | the manifest's starting-state part only |

A case's **closure** is every file of `route/` plus the case's entry placed beside it as
`assembly.py`; paths in records are relative to that layout (`assembly.py`, `route/build.py`,
…). The closure holds no file of the OntoKin product, no `.ok` file and no output of the OntoKin
route, and no empty file (C255's byte maps refuse empty files). The entry, the definitions and the
build are ordinary, editable Python; the entry and the unit check import no `bpy` and run with
any CPython 3.11 or later; `definitions.py` and `build.py` use Blender's Python interface. In the
entry the selected length's value is its own number token, with its unit as a separate token, so
that the edit changes one value and, for N1, its unit.

`route/` stays reusable and holds no occurrence parameter. `start/start-075/assembly.py` equals
`answers/endpoint-075/assembly.py` byte for byte, and `start/start-065/assembly.py` equals
`answers/endpoint-065/assembly.py`, as C253's corpus uses one file for V1's target and V2's start.

The **route manifest** binds, by path, size and SHA-256: every file of `route/`, both starting
entries, both endpoints and the invalid candidate; it names for each case its start, its
endpoint or candidate, and the edit as a byte patch of the start (start byte, end byte, the text
replaced and its replacement), as C253's corpus does for the OntoKin route. A run stops when a
file differs from the manifest.

### 3.2 The build command

From the closure's directory, with the recorded executable and the recipe of
[blender_env.py](harness/blender_env.py) (background mode, factory settings, offline mode, no
autoexec, `--python-exit-code 1`, an empty isolated environment, bytecode writing off):

```text
BLENDER --background --factory-startup --offline-mode --disable-autoexec --python-exit-code 1 \
  --python-expr "import sys; sys.dont_write_bytecode = True" \
  --python route/build.py -- --entry assembly.py --out OUTPUT_DIR
```

It runs in this order:

1. It reads the entry and runs the route's own unit check on the entry's quantities, **before
   any scene is built and before anything is written to OUTPUT_DIR**. A quantity given for a
   length whose unit is not a length unit is refused: the build prints exactly one line
   `C273-REFUSAL ` followed by a JSON object with the keys `code` (`"incompatible-dimension"`),
   `parameter` (the display path of the parameter, for example `first.fingers["middle"].length`),
   `expected_dimension` (`"length"`), `received_dimension` (for example `"mass"`),
   `received_unit`, `check` (`"script-level unit check"`) and `message` (the check's own words),
   exits with status 3, and leaves OUTPUT_DIR empty. The check covers what this refusal needs;
   it is no general system of typed quantities, and nothing calls it type checking.
2. Otherwise it builds the scene from Blender's factory-empty state, from the definitions and the
   entry, and exports `OUTPUT_DIR/assembly.glb` with Blender's own glTF exporter and the settings
   of section 3.3. OUTPUT_DIR then holds exactly that file. It exits with status 0.

Any other failure is a nonzero exit status. OUTPUT_DIR exists and is empty when the build starts
(the harness creates it); otherwise the build exits with a nonzero status other than 3 and writes
nothing. The refusal line goes to standard output. The build reads no file outside the closure and
writes none outside OUTPUT_DIR (Blender's own writes into the isolated user directories are the
recipe's, not the build's); it must give the same bytes on every run from the same closure
(section 3.6). A candidate's `route/` files are the accepted ones: the scripted client never
changes them, and a candidate closure that differs in any file other than the entry's patch is
rejected by the extension.

### 3.3 Exporter settings and scene settings

Fixed for every build, and part of the route's dependency identity:

```text
export_format="GLB", export_yup=True, export_apply=False, export_extras=True,
export_animations=True, export_animation_mode="ACTIVE_ACTIONS", export_force_sampling=True,
export_frame_step=1, export_frame_range=True, export_anim_slide_to_zero=False,
export_optimize_animation_size=False, export_texcoords=False, export_normals=True,
export_materials="EXPORT", export_cameras=False, export_lights=False
```

The scene uses 24 frames per second (`fps_base` 1), `frame_start` 0 and `frame_end` 48, and the
factory metric units with `scale_length` 1.0, so that glTF times are `frame / 24` seconds and
glTF lengths are metres. The exporter samples each object over its own action's frame range, so
each animated object's action spans frames 0 to 48 (a held value is keyed to frame 48).

Observed on the probe with these settings ([PROBE.json](evidence/exporter-probe/PROBE.json)):
- a Blender location `(x, y, z)` becomes the glTF translation `(x, z, −y)`; mesh data and rotations follow the same conversion, so a rotation about Blender's −Y is a rotation about glTF's +Z;
- a child keeps its local transform under its parent node;
- a node without animation writes only its translation;
- `ACTIVE_ACTIONS` writes **one** animation for all animated objects (`SCENE` and `ACTIONS` write one per object or action, which the offline viewer could not play as a whole);
- forced sampling writes a LINEAR keyframe at every frame from 0 to 48, so each of the seven times is a stored keyframe;
- object, mesh, material and scene custom properties become glTF `extras`, with nested dictionaries, lists of dictionaries, lists of strings, booleans, `null` and double-precision numbers kept as authored;
- material base colors are written as float32 values;
- an export is byte-identical across separate Blender runs when the mesh data are built in a fixed order, but **not** when a sphere is made with `bmesh.ops.create_uvsphere`, whose face order varied from run to run.

### 3.4 The delivered GLB: the finite profile the reader accepts

`assembly.glb` is glTF 2.0 binary (`asset.version` `"2.0"`), written by the exporter whose
version BLENDER-DEPENDENCY.json records, with one embedded buffer and no external URI, no
`extensionsUsed` or `extensionsRequired`, no camera, light, skin or morph target.

- **Scene.** `scene` 0 is the only scene. Its root nodes are exactly the two racks.
- **Nodes.** Exactly 18 nodes, one for each object: each has a `name` (the display path), one
  mesh, translation and rotation properties only (no `matrix`; no `scale`, or a scale of exactly
  `[1, 1, 1]`), and the object record in `extras.assembly` (section 3.5). Each finger is a child
  of its rack and each blade a child of its finger. There is no other node.
- **Meshes.** One primitive in mode TRIANGLES with a float32 POSITION accessor, indices and
  optionally NORMAL. Vertices are in the node's local frame and centred on its origin: a box has
  its corners at ± half its size, a sphere has 32 longitude segments and 16 latitude bands
  (482 distinct positions, 960 triangles), as OK-ENG-002's finite mesh contract states.
  Duplicated face vertices, shared accessors and any triangle order are accepted.
- **Materials.** Each primitive's material has `pbrMetallicRoughness.baseColorFactor` equal to the
  object's appearance as Blender stores it (float32).
- **Animation.** Exactly one animation. Its channels target translation or rotation of animated
  nodes, never scale or weights; each sampler is LINEAR, its input times are seconds from 0 to 2,
  and they include each of the seven observation times within 1e-6 s. A node's pose at an
  observation time is its stored keyframe at that time for an animated property and its static
  property otherwise; nothing between keyframes is evaluated.
- **Frame and units.** glTF 2.0's: right-handed, +Y up, metres, seconds, radians. The reader
  applies no further axis or unit conversion to the GLB; it composes each node's local transform
  with its ancestors' at each observation time to obtain the local-to-world matrix, and reports
  the raw matrix (row-major, translation at indices 3, 7, 11) and its decomposition, rotation as
  W, X, Y, Z. It normalizes no quaternion: the composed quaternion is the product of the stored
  ones along the chain, and C255's predicates admit the binary32 residual with their own bound.

**What the reader refuses and what it reports.** The reader refuses, with a typed fault and no
observation, a file it cannot read as this profile: not a GLB 2.0 container, a bad chunk length,
alignment or type, invalid JSON or a duplicate key, a size or count above its bounds, an external
URI, `extensionsRequired`, a sparse accessor, an accessor out of its buffer view or with a
component type or shape other than this profile's (float32 VEC3 positions and translations,
float32 VEC4 rotations, float32 scalar times, unsigned integer scalar indices), a nonfinite stored
number, a node with `matrix`, a primitive mode other than TRIANGLES, a scene index other than 0, a
node with two parents or a cycle, a channel that targets weights or no node, and an interpolation
other than LINEAR. Everything else is **reported as observed** for the shared checks to judge:
the number of nodes and their keys, roots and hierarchy, every scale (a scale other than 1 then
fails C255's pose predicates), the tessellation, the colors, the stored times (a missing time
leaves its pose missing, which fails C255's pose coverage), shared meshes or accessors (accepted),
`asset.generator` (checked against the recorded exporter, section 4.3), and any extras on nodes,
meshes, materials or the scene other than the two `assembly` records (each fails, section 4.3).

### 3.5 Identity and the delivered meaning

**Identity.** Each node's `extras.assembly.key` is a list of strings equal to one of the 18 admitted
keys of section 1. It is the identity; list order, node index, display name and geometry are not.
The node's `name` is the display path and is compared as the observed `path`. A missing, extra,
duplicated or unknown key fails.

**Object record** (`extras.assembly` of each node). Vectors and sizes are stated in the
**Blender authoring frame** of the object (Blender's own axes, Z up), as authored; section 4
converts them. Numbers are double precision as authored.

| Field | Content |
| --- | --- |
| `key` | The object's key |
| `definition` | `"rack"`, `"finger"` or `"blade"`: the reusable definition in `definitions.py` that built the object |
| `parameters` | Exactly the typed parameters of section 1 under their names there, lengths as `{"value": number, "unit": "m"}`, vectors as `{"value": [x, y, z], "unit": "m"}`, colors as RGBA lists; a rack's `mounts` maps each mount key to its vector quantity. The finger's mounting frame is not repeated here: it is its parent node. A dimension that the design states as an input of an object's geometry, such as a rack's box size, is delivered in `primitive`, not here. |
| `primitive` | `{"kind": "box", "size_m": [x, y, z]}` or `{"kind": "sphere", "radius_m": r}` |
| `placement` | On racks only: `{"frame": "world", "position_m": [x, y, z], "rotation_wxyz": [w, x, y, z]}`, the rack's authored placement in the world; fingers and blades carry none |
| `appearance_rgba` | The RGBA appearance |
| `sites` | The object's authored sites: a list of `{"key": [...], "position_m": [x, y, z], "rotation_wxyz": [w, x, y, z]}` in the object's frame; empty for racks |
| `follow` | On fingers only: `{"key": [...], "parent": [...], "offset_m": [x, y, z], "offset_rotation_wxyz": [w, x, y, z]}` |
| `hinge` | On fingers only: `{"key": [...], "parent_site": [...], "child_site": [...], "axis": [x, y, z], "limits": {"value": [low, high], "unit": "deg" or "rad"}, "initial": {"value": number, "unit": "deg" or "rad"}}`, the axis in the parent site's frame |

No other key appears in a node's `extras`. No object declares a mass, a body or an initial
velocity, in the delivery or in the closure's source, and the delivery uses no physics extension;
the velocity of the move action belongs to the action in the scene record.

**Scene record** (`extras.assembly` of scene 0):

| Field | Content |
| --- | --- |
| `key` | `["keyed-rack", "demo"]` |
| `units` | `{"length": "m", "time": "s", "angle": "rad", "mass": "kg"}`: the units of every unitless number in the records |
| `duration_s` | 2 |
| `gravity_mps2`, `gravity_frame` | `[0, 0, 0]` (Blender authoring frame), `"world"` |
| `actions` | `[{"key": [...], "kind": "tween", "joint": [hinge key], "target": {"value": 45, "unit": "deg"}, "duration_s": 1}, {"key": [...], "kind": "move", "object": [rack key], "velocity_mps": [x, y, z], "frame": "world", "duration_s": 2}]`, the velocity in the Blender authoring frame |
| `events` | `[{"time_s": 0, "mode": "sequence", "start": [[action key], [action key]]}]` in their order |

These records are **producer claims** under the same limit as the OntoKin route's sidecar
(option A): they are compared with C255's independent expectations and, where decoded geometry
and motion determine them, cross-checked against those (section 4.3). Neither route's metadata
is its own proof.

### 3.6 Rebuild rule [Blender] (DEC-009)

The rebuilt `assembly.glb` must be **byte-identical** to the delivered one when it is built from
the same closure with the same Blender executable, exporter and scene settings on the same host.
No field is normalized. If a first comparison differs, that is a failure of REQ-018 on this
route, reported to the owner; a normalization could only come as a new version of this contract
naming the exact fields and the established reason each varies, never as an exemption for a
result already seen. The probe shows that the export is repeatable only when the design builds
its mesh data in a fixed order; that is a property the design must have, not a relaxation of the
rule.

## 4. The common evaluator (shared)

### 4.1 Expectations and predicates

The expectations are C255's independent `semantic_state` and `pose_for` for the case and phase
(V1: 0.65 m at the start, 0.75 m accepted; V2: the reverse; N1: 0.65 m throughout), taken from
`oracle.py` loaded from its file with its SHA-256 pin, as C272 does. The predicates are C255's
unchanged `semantic_check`, `geometry_check` and `pose_check` with layer `delivery`, with C255's
constants and no tolerance of any component's own.
- **[OntoKin]** C255's `evaluate` with its authority record.
- **[Blender]** These three predicates on the observation that section 4.2 assembles; C255's `authority_check` and `provenance_check`, which bind `main.ok` and `hinges.ok`, are replaced by the extension (REQ-015, `checks/EXTENSION-CONTRACT.md`). For the predicates' artifact origins, the field that C255 names `programRevision` holds the route's `sourceRevision` (section 5.1).

**The case judgment [Blender].** A case is judged from the accepted-state record (`authority.json`)
and the route manifest only, never from values that a caller passes beside them:
1. the extension's checks of the record (appendix A.3) against the manifest;
2. every source revision **recomputed** from the closure bytes in the record (A.2) and compared with
   the record's;
3. the scoring of the GLB bytes found **in the record**: the start's and the retained artifact,
   and the rebuild's artifact, each against the expectations of its phase;
4. the **provenance join**, which takes the place of C255's `provenance_check`: for each scored
   delivery, the observation's accepted revision, source revision, source and artifact hashes and
   every origin's artifact hash equal those of the record's state that holds those bytes;
5. the locality gate of section 4.5.

The case passes only when all of them pass. A lower-level scoring call on bytes alone is an aid for
tests and controls, never a case result.

### 4.2 From the Blender delivery to C255's records [Blender]

The scoring step builds C255's observation shapes from what the reader extracts from the actual
bytes, by these fixed rules and no others. Every field keeps the artifact's SHA-256 and the
place it came from (node, accessor, buffer view, or JSON pointer into `extras`).

**Axis conversion** (the exporter's, section 3.3): a position, offset, axis, vector parameter,
velocity or gravity `(x, y, z)` stated in the Blender authoring frame becomes `(x, z, −y)` in the
shared frame; a size or extent `(x, y, z)` becomes `(x, z, y)`; a rotation `(w, x, y, z)` becomes
`(w, x, z, −y)`. Scalars and colors are unchanged. A `-0.0` from the conversion equals 0.

| C255 field | Taken from |
| --- | --- |
| `units`, `scene.id`, `scene.duration_s`, `scene.gravity_mps2`, `scene.gravityFrame`, `actions`, `events` | The scene record: `key` as `scene.id`, `gravity_frame` as `gravityFrame`; actions with `key`→`id`, `kind`→`kind`, `joint`, `object`, `target`→`targetAngle`, `velocity_mps` converted, `frame`, `duration_s`; events with `time_s`, `mode`, and `start` → operations `{"operation": "start", "action": key}` in order |
| `frame` | glTF 2.0's frame, read from `asset.version`: `{"handedness": "right", "up": "+Y", "basis": "world", "quaternionOrder": "WXYZ"}` |
| object `id`, `path` | `extras.assembly.key`; the node's `name` |
| object `definitionId` | `definition` by this table: `rack` → `["entry", "keyed-rack", "definitions", "rack"]`, `finger` → `["package", "example.hinges", "hinges", "definitions", "finger"]`, `blade` → `["package", "example.hinges", "hinges", "definitions", "blade"]`; any other value is reported as it is and fails |
| object `owner` | The key of the node's parent in the GLB hierarchy; none for a root node |
| object `parameters` | `parameters`, vectors converted; for a finger, `parent_frame` = `{"object": key of its parent node}` |
| object `primitive` | `primitive`, sizes converted |
| object `appearance` | `appearance_rgba` |
| object `placement` | The object record's `placement` claim, converted, as `{"kind": "declared", "frame": ..., "position_m": ..., "rotation_wxyz": ...}`; without a claim `{"kind": "undeclared"}`. Section 4.3 cross-checks it against the decoded pose at 0 s and the hierarchy |
| object `matter`, `initialLinearVelocity_mps`, `initialAngularVelocity_radps` | Observed in two places: the delivery (no physics extension, no mass, body or velocity key in any object record) and the closure's source (the extension's scan of its Python tokens, comments and docstrings excluded, for Blender's rigid-body and physics interface: the name tokens `rigid_body`, `rigidbody`, `rigid_body_world`, `rigidbody_world`, `rigid_body_constraint`, `soft_body`, `collision`, `cloth`, `particle_systems`; the attribute `mass` after a dot; and the string tokens `"RIGID_BODY"`, `"SOFT_BODY"`, `"COLLISION"`, `"CLOTH"`, `"PARTICLE_SYSTEM"`). When neither holds a declaration: `{"kind": "no_body", "own_mass_kg": 0, "aggregate_mass_kg": 0}` and zero vectors; otherwise the declaration is reported and fails |
| `sites` | Each authored site of an object record: `id` = its `key`, `owner` and `frame` = the object, position and rotation converted, `size_m` 0, `kind` `"authored"`, `interface` `"hinged.part"` when a delivered hinge names the site as its parent or child site; plus, for each object node, its origin site `{id: key + ["@system", "origin"], owner and frame: the object, position (0, 0, 0), rotation identity, interface "rigid.origin", size_m 0, kind "system"}` |
| `follows` | Each finger's `follow`: `id` = its `key`, `parentFrame` = `parent`, `child` = the finger, `offsetPosition_m` and `offsetRotation_wxyz` converted |
| `hinges` | Each finger's `hinge`: `id` = its `key`, `kind` `"hinge"`, `parentSite`, `childSite`, `axis` converted, `axisFrame` = `parent_site`, `limits_rad` and `initial_rad` from the quantities, `deg` converted with `math.radians` |
| `geometry` | Each node's decoded local vertices and triangles |
| `poses` | Each node's composed local-to-world transform at each observation time, `side` `"after"`; `time_s` is the stored input time of the keyframe that supplies the node's own animated property, or, without one, of its nearest animated ancestor, or, for a chain without animation, the requested time; `scale` is `[1, 1, 1]` when every stored scale along the chain at that time is absent or exactly 1, and otherwise the column norms of the composed 3×3 matrix as computed, which then fail C255's exact comparison |

These rules translate names and frames; they compute no expected value, and none of them fills a
field from an expectation. A field the reader cannot observe stays missing and fails.

### 4.3 Cross-checks of the delivered claims against decoded geometry and motion [Blender]

The minimum, each with C255's delivery limits only (0.001 m, 0.001 rad, 1e-6 s), inclusive, with
quaternion comparisons that are sign-invariant on the stored values of single nodes, at all seven
times where motion is involved:
- each follow's offset, and the finger's `mount_offset` parameter, equal the finger's decoded position relative to its rack, and the follow's offset rotation equals the finger's decoded rotation relative to its rack;
- each finger's `pivot` site lies at the finger's decoded centre (the centre of its decoded mesh), and each blade's `base` site lies at the centre of the blade's decoded −X face;
- each hinge's child site, carried by the blade's decoded transform, lies on the parent site, carried by the finger's; the blade's rotation relative to its finger is about the declared axis, at the declared initial angle at 0 s, and within the declared limits widened by nothing but the 0.001 rad delivery limit;
- the tween's target equals the selected hinge's decoded angle from 1 s on, and the angle at 0 s is the initial angle;
- the move's velocity times the elapsed time equals the first rack's decoded displacement up to the action's duration;
- each rack's `placement` claim equals its decoded pose at 0 s, a node with a placement claim is a root node, and each root node has one;
- each finger's and each blade's `length` parameter equals its blade's decoded extent along its local X, and each object's declared primitive agrees with its decoded mesh (box extents; sphere radius);
- the scene's duration equals the animation's last time;
- each appearance, rounded to float32, equals the bytes of its material's base color;
- `asset.generator` names the exporter version that BLENDER-DEPENDENCY.json records;
- no node, mesh, material or the scene carries extras other than the two `assembly` records.

A claim that disagrees with decoded data fails its property even where it agrees with the
expectation.

### 4.4 The per-property table

For each case and route, a table lists every required property with the observation used, its
origin in the actual bytes, the independent derivation of the expected value, and the outcome; a
property without a trustworthy observation and comparison is listed as incomplete with the reason.
A row whose C255 record is fixed by the format or derived from another observation names the
observation that establishes it and passes only with it: the frame by the 126 decoded poses and
the hinge axis, each origin site by its node and its centred decoded mesh, matter and initial
velocities by the delivery and the source scan of section 4.2.

### 4.5 Locality gate [Blender]

As C272 does for the OntoKin route, a valid case passes only when its start and final deliveries,
both from the record, differ in nothing but the edit:
- the start's and the final's C255 semantic records, built by section 4.2, are equal in every
  field except the selected finger's and the selected blade's `length` parameter, the selected
  blade's primitive size along X and the selected blade's `base` site position along X;
- each of the 16 unrelated objects has the same stored node properties, the same stored keyframe
  values (rotations equal up to sign) and the same mesh data in both GLBs, and the selected finger
  has the same mesh and node properties;
- the closures differ only in `assembly.py`, within the manifest's patch.

For N1 the retained record equals the start in every byte (appendix A.3), so its gate is that
equality.

## 5. What the harness records for each route

### 5.1 Accepted state, decision and exchanges

- **[OntoKin]** As C272's runner writes them from the service's responses and the retrieved
  bytes: C255's authority record, the decision, the exchange log; the service's own revision
  check and store are the accepted state.
- **[Blender]** The harness keeps the accepted state outside the client's directory: a store with
  one directory per accepted revision holding the closure and its `assembly.glb`, and a pointer to
  the current one. A **source revision** is `"sha256:"` + the SHA-256 of the closure's sorted
  lines `PATH<TAB>SHA256<LF>`; an **accepted revision** is the harness's opaque identity of one
  promotion. For each case it writes `authority.json` in the extension's schema
  `ontokin.c273.python-route-authority/1`, which mirrors C255's authority record: `schema`,
  `attemptId`, `caseId`, `start`, `candidate`, `retained`, `rebuild`, `decision`, where `start`
  and `retained` hold `acceptedRevision`, `sourceRevision`, `sourceFiles` (every closure file
  path mapped to its actual bytes; hex in files) and `artifacts` (`{"assembly.glb": bytes}`);
  `candidate` holds `candidateId`, `parentAcceptedRevision`, `sourceFiles` and `artifacts`; and
  the record adds `tools` (the Blender identity and exporter settings) and `notApplicable` (the
  model fields, "not applicable to a scripted client").
- **Decision** (both routes): `status`, `candidateId`, `parentAcceptedRevision`,
  `acceptedRevision`, `boundary` `"staged-before-accepted-replacement"`, `invalidEverAccepted`
  false, and for N1 a `diagnostic` with `code` `"incompatible-dimension"`, `expectedDimension`
  `"length"`, `receivedDimension` `"mass"`, `mechanism` and `message`, beside the route's own
  diagnostic in its own words. `decidedBy` states which part the route's tooling decided and
  which part the harness decided. Mechanisms: **[OntoKin]** `compiler` (the service's type phase);
  **[Blender]** `script_unit_validator` (the route's script-level unit check). A refusal that only
  the harness produced is recorded with the mechanism `harness`, protects the accepted state and
  earns no route credit.
- **Staging and promotion** (both routes): a candidate names its parent accepted revision; a
  candidate whose parent is not the current accepted revision is refused as stale; the candidate
  is staged apart from the accepted state, and only an accepted decision replaces it; a refused or
  failed candidate leaves every accepted byte unchanged. A statement of acceptance from the client
  or an artifact is never used as proof.
- **Exchanges** (both routes): each request, response, diagnostic and outcome is appended to
  `exchanges.jsonl` as it happens.

### 5.2 Rebuild record

A rebuild runs in a new, empty workspace that receives only the declared inputs: **[OntoKin]**
`main.ok`, `hinges.ok` and C272's rebuild entry with the installed wheel; **[Blender]** the
accepted closure, with the recorded executable outside it. The record keeps the workspace listing
before and after, the invocation with labels in place of machine paths, the environment, the tool
identities, the raw bytes of both artifacts, the rule applied (byte identity on both routes) with
this contract's version, and the result. An undeclared extra input in the workspace is reported.
The bytes of one route are never compared with the other's.

## 6. Version and agreement

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-11-29 (UTC) | First version, before any design, reader or extension code (`bf5af364`) |
| 2 | 2026-11-29 (UTC) | Adds appendix A, the exact formats of the route manifest, the Blender route's accepted-state record, its rebuild record and the source revision, because the design worker writes the manifest, the checking worker reads it and the harness writes the records, each without the others' code. No rule of version 1 changes. Committed before either worker started. |
| 3 | 2026-11-29 (UTC) | Settles both workers' first-round objections and questions before either wrote code. The design worker found that "no velocity anywhere" contradicted the move action's velocity: the rule now covers objects only (3.5). The checking worker found that no part replaced C255's provenance check, so origins would only have compared a caller's value with itself: section 4.1 adds the case judgment with recomputed source revisions and the provenance join. It found that decoded binary32 placements met C255's exact, sign-sensitive comparison only by the accident of ±1 and 0: placement is now a claim cross-checked against the decoded pose, as C272's G3 does. It found that section 4.3 lacked G3's checks of the pivot, the base face, the follow rotation and the lengths against the mesh, and that the Blender route had no start-to-final locality gate while the OntoKin route has one: both are added (4.3, 4.5). It found that matter and velocities could not fail: they are now also observed by a scan of the closure's source (4.2). Also: reader faults versus observations (3.4); `kind` in actions; the time and scale of pose rows; no normalization of quaternions; geometry inputs in `primitive` (3.5); the entry holds the whole assembly; no empty closure file; starts equal endpoints; each action spans frames 0 to 48; the exact forms of appendix A.3 (manifest digest, route build, structured `decidedBy`, rebuild fields, `tools`, `notApplicable`, `routeDiagnostic`), the only mechanism this route can earn, the harness-only diagnostic and the token rule of source locality. No tolerance and no expectation changes; the predicates stay C255's. |

The design worker and the checking worker each state their agreement with this version, or their
objections, before they write code; an objection that changes a rule becomes a new version with
its reason.

## Appendix A. Exact formats [Blender]

All JSON is UTF-8 without duplicate keys; numbers are finite. Byte maps in files use C255's hex
transport: each value is `{"encoding": "hex", "data": "<lowercase hex>"}`; in memory they are
actual `bytes`.

### A.1 Route manifest: `blender_route/MANIFEST.json`

```json
{
  "schema": "ontokin.c273.blender-route-manifest/1",
  "route": "blender-python",
  "files": {
    "route/definitions.py": {"bytes": 0, "sha256": "<hex>", "role": "definitions"},
    "route/build.py": {"bytes": 0, "sha256": "<hex>", "role": "build"},
    "route/unit_check.py": {"bytes": 0, "sha256": "<hex>", "role": "unit-check"},
    "start/start-065/assembly.py": {"bytes": 0, "sha256": "<hex>", "role": "entry"},
    "…": "one row for every file of route/, both starts, both endpoints and the candidate"
  },
  "shared": ["route/build.py", "route/definitions.py", "route/unit_check.py"],
  "definitions": ["route/definitions.py"],
  "states": {
    "start-065": "start/start-065/assembly.py",
    "start-075": "start/start-075/assembly.py",
    "endpoint-075": "answers/endpoint-075/assembly.py",
    "endpoint-065": "answers/endpoint-065/assembly.py",
    "candidate-075kg": "answers/candidate-075kg/assembly.py"
  },
  "cases": {
    "V1": {"kind": "valid_edit", "start": "start-065", "candidate": "endpoint-075",
           "parameter": "first.fingers[\"middle\"].length",
           "patch": {"startByte": 0, "endByteExclusive": 0, "expectedText": "<text>", "replacement": "<text>"}},
    "V2": {"kind": "valid_edit", "start": "start-075", "candidate": "endpoint-065", "parameter": "…", "patch": {"…": "…"}},
    "N1": {"kind": "invalid_edit", "start": "start-065", "candidate": "candidate-075kg", "parameter": "…", "patch": {"…": "…"}}
  }
}
```

Paths are relative to `blender_route/`. `role` is one of `definitions`, `build`, `unit-check`,
`support` (any further file of `route/`) and `entry`. `shared` lists every file of `route/`,
sorted; `definitions` lists the files whose bytes a valid edit must keep. `patch` gives the byte
range of the start entry that the case replaces (UTF-8 byte offsets), the exact bytes there, and
the bytes that replace them: applied to the start, it gives the candidate exactly. Only this
manifest's own digest is not inside it.

### A.2 Closure and source revision

A case's closure maps the paths `assembly.py` (the case's entry) and `route/…` (each file of
`shared`) to their bytes. Its **source revision** is `"sha256:"` followed by the SHA-256 of the
UTF-8 text made of one line `PATH\tSHA256_HEX\n` for each closure file, sorted by path.

### A.3 Accepted-state record: `authority.json`

```json
{
  "schema": "ontokin.c273.python-route-authority/1",
  "attemptId": "<opaque>", "caseId": "V1",
  "routeManifestSha256": "<SHA-256 of the MANIFEST.json bytes the harness verified>",
  "start":     {"acceptedRevision": "<id>", "sourceRevision": "sha256:<hex>", "sourceFiles": {"PATH": "<bytes>"}, "artifacts": {"assembly.glb": "<bytes>"}},
  "candidate": {"candidateId": "<id>", "parentAcceptedRevision": "<id>", "sourceFiles": {"PATH": "<bytes>"}, "artifacts": {"assembly.glb": "<bytes>"}},
  "retained":  {"acceptedRevision": "<id>", "sourceRevision": "sha256:<hex>", "sourceFiles": {"PATH": "<bytes>"}, "artifacts": {"assembly.glb": "<bytes>"}},
  "rebuild": {"sourceFiles": {"PATH": "<bytes>"}, "artifacts": {"assembly.glb": "<bytes>"},
              "cleanWorkspace": true, "outsideEveryCheckout": true,
              "declaredInputs": ["assembly.py", "route/…"], "placed": [{"path": "PATH", "bytes": 0, "sha256": "<hex>"}],
              "undeclaredInputs": [], "writtenByBuild": [],
              "determinism": "byte-exact", "rule": "<contract section 3.6>", "result": "passed", "contractVersion": 3},
  "decision": {"status": "accepted", "candidateId": "<id>", "parentAcceptedRevision": "<id>", "acceptedRevision": "<id>",
               "boundary": "staged-before-accepted-replacement", "invalidEverAccepted": false,
               "diagnostic": null, "routeDiagnostic": null,
               "routeBuild": {"status": "built", "exitStatus": 0, "refusalLines": 0, "outputFiles": ["assembly.glb"]},
               "decidedBy": {"route": {"status": "built", "detail": "<text>"},
                             "harness": {"rule": "promoted", "detail": "<text>"}}},
  "tools": {"blender": {"version": "4.3.2", "buildHash": "<hex>", "executableSha256": "<hex>", "bundleManifestSha256": "<hex>",
                        "exporterVersion": [4, 3, 47], "python": [3, 11, 9]},
            "exporterSettings": {"…": "exactly section 3.3"},
            "sceneSettings": {"fps": 24, "fps_base": 1.0, "frame_start": 0, "frame_end": 48, "unit_scale_length": 1.0}},
  "notApplicable": {"model": "not applicable to a scripted client", "modelSettings": "not applicable to a scripted client",
                    "modelUsage": "not applicable to a scripted client"}
}
```

**Fields.**
- `routeManifestSha256` is the SHA-256 of the manifest bytes that the harness verified the route
  against; the case judgment compares it with the committed manifest it is given. The manifest's
  digest is pinned at the reviewed revision by the route admission record.
- `candidate.sourceFiles` is the complete staged closure. `declaredInputs` is the sorted list of
  `retained.sourceFiles`' paths; `placed` lists what the rebuild workspace held after the inputs
  were placed; `undeclaredInputs` and `writtenByBuild` list files in it that are not declared and
  files the build wrote into it; `cleanWorkspace` is true only when the workspace was empty before
  placement, lies outside every checkout and nothing was written into it. `rebuild` describes the
  rebuild of `retained`'s closure (section 5.2), for every case.
- `decision.routeBuild` is what the harness observed of the route's build of the candidate: its
  status (`built`, `refused`, `failed`, or `not_run` for a stale parent), exit status, number of
  `C273-REFUSAL` lines and the files it wrote. `decidedBy.route.status` repeats that status;
  `decidedBy.harness.rule` is `promoted` (accepted), `kept-accepted` (refused or failed) or
  `stale-parent`; each `detail` is text for people.
- `tools.blender` equals the identity in BLENDER-DEPENDENCY.json (`identity.version_string`,
  `identity.build_hash`, `executable.sha256`, `bundle.manifest_sha256`,
  `identity.gltf_exporter.version`, `identity.python_version_info`); `exporterSettings` equals
  section 3.3 exactly; `sceneSettings` is as shown.
- `notApplicable` has exactly the three keys shown, each with the value shown.

**Decision forms.** For V1 and V2, `decision.status` is `"accepted"` with a new
`acceptedRevision`, `routeBuild.status` is `built`, and `diagnostic` and `routeDiagnostic` are
null. For N1, `candidate.artifacts` is `{}`, `retained` equals `start` in every field,
`decision.status` is `"rejected"`, `decision.acceptedRevision` is the starting accepted revision,
and `diagnostic` is one of:
- a refusal by the route: `{"code": <the route's code>, "expectedDimension": <the route's>,
  "receivedDimension": <the route's>, "mechanism": "script_unit_validator", "message": <the
  route's message>}` when the route's `C273-REFUSAL` line names the check
  `"script-level unit check"`, or the same with the mechanism `"unclassified-route-refusal"` when
  it names none; `routeDiagnostic` is that standard-output line exactly as printed: the marker
  `C273-REFUSAL `, then the route's JSON object;
- a rejection by the harness alone (the build failed without a refusal):
  `{"code": "harness-rejection", "expectedDimension": null, "receivedDimension": null,
  "mechanism": "harness", "message": <what the build reported>}`; the harness never recognizes a
  unit, so it states no dimension.

**The route-refusal predicate for N1.** It holds only when `routeBuild` shows status `refused`,
exit status 3, exactly one refusal line and no output file; the line's JSON object has `code`
`"incompatible-dimension"`, `parameter` `first.fingers["middle"].length`, `expected_dimension`
`"length"`, `received_dimension` `"mass"`, `received_unit` `"kg"` and `check`
`"script-level unit check"`; and `diagnostic` repeats those values with the mechanism
`"script_unit_validator"` and the line's `message`. This route has no compiler, and no author
takes part in a scripted run, so `script_unit_validator` is the only mechanism it can earn here;
a harness-only rejection protects the accepted state and earns nothing.

**Source locality.** Compared with Python's `tokenize`, never by executing the entry, the start and
the candidate entry are byte-identical outside the manifest's patch range, and their token
sequences differ only there: for V1 and V2 in exactly one NUMBER token (the selected value), for
N1 in exactly that NUMBER token and the unit token next to it (a STRING or NAME token whose text
changes from the metre to the kilogram). Every other closure file is byte-identical to the start's.
