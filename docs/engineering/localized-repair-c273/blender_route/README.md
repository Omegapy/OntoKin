# The keyed-rack assembly as a Blender/Python design

This folder is the direct Blender/Python route of C273. It is an ordinary, editable Python design
of the keyed-rack assembly that the [common data contract](../CONTRACT.md) describes, section 1.
Blender 4.3.2 builds it, and Blender's own glTF exporter writes the delivery. Nothing here imports
the OntoKin package or reads a `.ok` file or any output of the OntoKin route.

## Layout

| Path | What it is |
| --- | --- |
| `route/definitions.py` | The reusable rack, finger and blade definitions (Blender's Python interface) |
| `route/build.py` | The build command: unit check, scene, keys, export (Blender's Python interface) |
| `route/unit_check.py` | The route's own script-level unit check (pure Python) |
| `route/quantities.py` | The table of the entry's units and the conversion to base units (pure Python) |
| `start/start-065/assembly.py`, `start/start-075/assembly.py` | The two starting entries |
| `answers/` | The frozen endpoints and the invalid candidate; not trial-facing |
| `tests/` | Focused tests of the unit check and the manifest |
| `MANIFEST.json` | Size and SHA-256 of every bound file, the states and each case's byte patch |

A case's **closure** is every file of `route/` with the case's entry beside it as `assembly.py`
(contract 3.1). The entry is the only file an edit changes. Each start is byte-identical to the
endpoint of the reverse case (`start-075` to `endpoint-075`, `start-065` to `endpoint-065`).

## The build command

Run it from the closure's directory with the recorded Blender, in the isolated environment of
[`harness/blender_env.py`](../harness/blender_env.py). OUTPUT_DIR must exist and be empty.

```text
BLENDER --background --factory-startup --offline-mode --disable-autoexec --python-exit-code 1 \
  --python-expr "import sys; sys.dont_write_bytecode = True" \
  --python route/build.py -- --entry assembly.py --out OUTPUT_DIR
```

The build first reads the entry and runs the unit check. Then it builds the scene from Blender's
factory-empty state, keys the actions and writes `OUTPUT_DIR/assembly.glb` with the exporter
settings of contract 3.3, at 24 frames per second over frames 0 to 48.

| Exit status | Meaning |
| --- | --- |
| 0 | Built; OUTPUT_DIR holds only `assembly.glb` |
| 3 | Refused by the unit check: one `C273-REFUSAL ` line on standard output, nothing written |
| 2 | A bad command line, an OUTPUT_DIR that is missing or not empty, or an entry that cannot be used |
| 1 | Any other error (Blender's `--python-exit-code 1`) |

## How the design models the assembly

- **Axes.** Everything is authored in Blender's own axes, Z up. A rack stands along Z, its mounts
  are offsets along Z, a blade extends along +X of its finger, and each hinge turns about −Y, so
  that a positive angle lifts the blade towards +Z. With `export_yup` the exporter gives glTF's
  +Y-up frame. The records keep vectors in Blender's axes, as contract 3.5 asks.
- **The entry** holds the whole assembly as plain data: `SCENE` (key, duration, gravity),
  `RACKS` (each rack's location, box size, `finger_length`, mounts and any finger's own
  parameters), `ACTIONS` and `EVENTS`. Every quantity is a `(value, "unit")` pair.
- **The definitions** turn parameters in base units into Blender objects. A `Rack` is a box
  placed in the world with one `Finger` at each mount. A finger is a sphere parented to its rack
  at the mount's offset (the follow), with a pivot site and the hinge `flex`. A `Blade` is a box
  parented to its finger, with its base site at −length/2 on its X axis. Every mesh is centred on
  its object's origin, and there is no helper object. The hinge therefore places the blade by
  turning it about the pivot: the blade's rotation and location are set together.
- **Actions.** The tween turns its hinge at a constant rate and then holds it. The blade's pose is
  keyed at every frame from 0 to 48, so its centre follows the arc about the pivot. The move keys
  its rack's location at the start and end of the motion, and at frame 48 if it ends earlier.
  Every key is linear. Each animated object's action spans frames 0 to 48.
- **Records.** Each object's record, and the scene's, is the custom property `assembly`, which the
  exporter writes as the node's or the scene's extras. Meshes and materials carry none. No object
  has a body, a mass or a velocity; the move's velocity belongs to the move action.
- **Repeatable bytes.** Meshes come from explicit vertex and face lists in a fixed order, objects
  are made in the entry's order, and each appearance has one material, so a rebuild from the same
  closure writes the same bytes.

## The unit check

`route/unit_check.py` walks the lengths that the definitions take from the entry: each rack's
location, box size, `finger_length` and mounts, and a finger's own length. It refuses the first
length whose unit is not a length unit. The build prints the refusal on one line, the marker
`C273-REFUSAL ` followed by a JSON object with `code`, `parameter`, `expected_dimension`,
`received_dimension`, `received_unit`, `check` and `message`, and exits with status 3 before any
scene is built. The check covers only that refusal. Other quantities are converted by
`route/quantities.py` when the scene is built, and an unknown unit is an error of the entry.

## Tests

From the repository root:

```text
.venv/bin/python -I -B -m unittest discover -s docs/engineering/localized-repair-c273/blender_route/tests -t docs/engineering/localized-repair-c273/blender_route
```

or `.venv/bin/python -I -B -m unittest` from this folder (with the repository's `.venv`). The
tests need no Blender. They check the unit check on every frozen entry and on edited copies, and
the manifest's sizes, digests, patches and token-level differences.

## The manifest

`MANIFEST.json` follows contract appendix A.1. It binds every file of `route/`, both starts, both
endpoints and the candidate by size and SHA-256. For each case it names the start, the endpoint
or candidate and the edit as a UTF-8 byte patch of the start. A case's closure is laid out through
`shared` (the files of `route/`) and `states` (the entry, placed as `assembly.py`). After any change
to a bound file, recompute the manifest; `tests/test_manifest.py` fails until it matches.
