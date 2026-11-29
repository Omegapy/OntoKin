# The supplied components under route/

## route/definitions.py

Each definition builds Blender objects from parameters in base units (m, rad) and Blender's axes.

- `Rack(scene, scene_key, name, *, location, size, finger_length, mounts, fingers)`: a box of `size` at `location` in the world, appearance (0.45, 0.45, 0.5, 1). It makes one `Finger` at each mount; that finger's length is `fingers[mount]["length"]` when given, else `finger_length`, and its tint `fingers[mount]["tint"]` when given, else the default. A key of `fingers` that is not a mount is an error.
- `Finger`: a sphere of radius 0.06 m at its mount's offset, a child of its rack, tint (0.2, 0.6, 0.9, 1); a site `pivot` at its origin; it owns a `Blade` of its own length and tint and the hinge `flex` from `pivot` to the blade's `base`, axis (0, -1, 0) in Blender's axes (a positive angle turns the blade from +X towards +Z), limits -45 to 45 deg, initial 0.
- `Blade`: a box (length, 0.08, 0.08) m with its site `base` at (-length/2, 0, 0), so at rest the base lies on the pivot and the blade's centre is length/2 along +X of its finger.
- Each object's record goes into its custom property `assembly`, which the glTF exporter writes into the node's extras: key, definition, parameters with their units, primitive, appearance, sites and, on a rack its placement, on a finger its follow and hinge. Keys extend the scene key: rack name; then `"fingers"` and the mount; then `"blade"`. Display paths: `second`, `second.fingers["top"]`, `second.fingers["top"].blade`.

## route/quantities.py

`UNITS` maps each unit the route knows to its dimension and its factor to the base unit. `split(quantity, where)` checks a `(value, unit)` pair of finite numbers, `dimension(unit, where)` gives a unit's dimension, and `magnitude(quantity, expected, where)` converts to the base unit and requires the dimension `expected`. Each raises `EntryError` with a message naming the parameter (`where`); the build reports it with exit status 2.

## route/unit_check.py

`check(entry)` walks, in order, each rack's `location`, `size`, `finger_length` and `mounts` and each finger's own `length`, and returns the refusal of the first whose unit is not a length unit, or None; `refusal_line` formats it. The check covers that refusal and nothing more.

## route/build.py

The build command, run in the closure's directory:

```text
BLENDER --background --factory-startup --offline-mode --disable-autoexec --python-exit-code 1 --python-expr "import sys; sys.dont_write_bytecode = True" --python route/build.py -- --entry assembly.py --out OUTPUT_DIR
```

In order: `OUTPUT_DIR` must exist and be empty; `assembly.py` is run; the unit check runs; every quantity is converted to base units and checked (`read`); the scene is built from Blender's factory-empty state at 24 frames per second; the actions are keyed (a tween turns its hinge at a constant rate, then holds; a move has a constant velocity in the world); the glTF exporter writes `OUTPUT_DIR/assembly.glb` with fixed settings (Y up, extras, animation sampled at every frame).
