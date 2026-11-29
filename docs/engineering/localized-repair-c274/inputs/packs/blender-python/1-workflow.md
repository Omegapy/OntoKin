# Blender/Python route: working with the design

The design is a plain Python closure: `assembly.py`, the entry, holding the whole assembly as data, and the supplied components under `route/` (`2-components.md`). Its own build, `route/build.py`, runs in Blender 4.3.2 in background mode and writes `assembly.glb`. You edit a working copy; the accepted design changes only through `submit`. The tool definitions are the reference for the tools' arguments.

## Inspecting the design

`read_file` returns one file of the working copy by its path in the first message's listing; `offset` reads on. The first message holds `assembly.py` in full. Every response stays in the conversation, so read what you need.

## Changing a parameter

`edit_file` replaces the one occurrence of `old_text` with `new_text` in one file. `old_text` must occur exactly once in that file, so include enough of its surroundings. The result says whether the replacement was made and the file's new size. Edits accumulate in the working copy; nothing is built or submitted.

- `assembly.py` holds every occurrence parameter. `RACKS` maps each rack's name to its `location`, `size`, `finger_length` (the length of its fingers unless a finger has its own), `mounts` (mount key to offset) and `fingers` (mount key to that finger's own `length` and/or `tint`). `ACTIONS` holds the actions, `EVENTS` their start, `SCENE` the scene's key, duration and gravity.
- The definitions in `route/definitions.py` hold no occurrence parameter; a change there changes every rack, finger or blade.
- Example on another parameter: to give the action `travel` the velocity 0.3 m/s along Z:

  ```json
  {"path": "assembly.py",
   "old_text": "\"velocity\": ((0.0, 0.0, 0.2), \"m/s\")",
   "new_text": "\"velocity\": ((0.0, 0.0, 0.3), \"m/s\")"}
  ```

## Units

- Every quantity in the entry is a pair `(value, "unit")`, the value a number or a tuple of three numbers.
- The route knows these units: `m` (length), `kg` (mass), `s` (time), `rad` and `deg` (angle), `m/s` (velocity), `m/s^2` (acceleration). Any other unit is an error.
- Each parameter has its dimension: a rack's `location`, `size`, `finger_length` and `mounts` and a finger's own `length` are lengths; durations and event times are times, and must be whole frames at 24 per second; a tween's `target` is an angle; `velocity` and `gravity` are as named. The build converts each to its base unit (m, kg, s, rad).
- Vectors use Blender's axes, Z up: a rack stands along Z, its mounts are offsets along Z, a blade extends along +X. The exported glTF is converted to Y up.

## Validating

`build` runs the route's own build command on a copy of the working copy, into a scratch directory; nothing is accepted. The result gives the classification (`built`, `refused` or `failed`), the exit status, the refusal line verbatim when there is one, the size of the artifact written, and the last lines of the build's output, with paths replaced.

## Submitting

`submit` copies the whole working copy as a candidate, with the current accepted design as its parent. The route's build runs on it, and the candidate is accepted, replacing the accepted design, only if it builds. Each call counts as one submission. The result is the decision: accepted, with the new accepted revision, or rejected, with the route's own diagnostic or the harness's reason; a rejected candidate leaves the accepted design as it was. The working copy itself is not changed by `build` or `submit`.

## Declining

`refuse` takes your reasons in your own words and ends your work. Nothing is submitted after it.

## Diagnostics

- **Refused (exit 3).** The unit check (`route/unit_check.py`) runs before any scene is built. For the first length listed under Units whose unit is not a length unit, the build prints one line, `C273-REFUSAL ` and JSON with `code` `incompatible-dimension`, `parameter` (the display path), `expected_dimension`, `received_dimension`, `received_unit`, `check` and `message`, and writes nothing.
- Example on another parameter: the second rack's mount `"top"` given as `((0.0, 0.0, 1.2), "s")`, a time for a length, gives:

  ```text
  C273-REFUSAL {"code": "incompatible-dimension", "parameter": "second.mounts[\"top\"]", "expected_dimension": "length", "received_dimension": "time", "received_unit": "s", "check": "script-level unit check", "message": "second.mounts[\"top\"] is a length, but the entry gives (0.0, 0.0, 1.2) s, a quantity of time; nothing was built"}
  ```

- **Failed (exit 2).** One line `route/build.py: ...`: the entry cannot be used (an unknown unit, a quantity of another dimension outside the unit check, a value of the wrong shape, an unknown parameter or action) or lacks a key. For example, the action `travel`'s duration given as `(2.0, "m")` gives `route/build.py: the entry cannot be used: ACTIONS['travel'].duration must be a time, but 'm' is a unit of length`.
- **Failed (exit 1).** Any other error, with Python's or Blender's message in the last lines of the output.
- **Built (exit 0).** The output ends with `route/build.py: wrote assembly.glb, N bytes, 18 objects, frames 0 to 48` and Blender's own lines.
