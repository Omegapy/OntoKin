# C284 reference comparison

TASK-013; REQ-009, REQ-010. What each route gives its agent, side by side: the parts with their parameters and
units, the starting states, and the reference information by kind. The reviewer of REQ-026 judges the equivalence of
the parts and of the reference information as separate items. This record sets out what they judge.

## 1. The parts (REQ-009)

On both routes, every part class of a specification is one reusable unit with the same parameters. The OntoKin route
supplies a placeable component (class) in the prepared project, which `instantiate` adds and `replace` exchanges. The
Blender route supplies a part function in `route/parts.py`, which a call in the design's `PARTS` adds. Parameters are
lengths in millimetres, except the sides, which are the numbers −1, 0 or +1.

- **OntoKin:** a length is written with its unit (`60[mm]`), and a side is a `Real`.
- **Blender:** a length is a plain number in millimetres (`60`), and a side is an `int`.

Each part's place follows from its values on both routes.

- **Route additions:** OntoKin's components also carry `parent_frame` and `offset`. These are the interface's
  placement contract (`instantiate` takes an `offset`), and every task places parts with a zero offset. A Blender
  call also takes the part's `key`, the name that OntoKin's `instantiate` takes as `name`.
- **Defaults:** OntoKin's components have defaults: the specification's values at its named dimensions. Blender's
  functions have none, so every value is passed in the call. In both starting designs every value is bound to the
  assembly's named or derived values, so neither route relies on a default.

### Workbench

| Part class | Function | Parameters (mm unless noted) | OntoKin supplies | Blender/Python supplies |
| --- | --- | --- | --- | --- |
| top | the work surface, a box with its underside at `elevation` | length, depth, thickness, elevation | class `Top` | `top(key, length, depth, thickness, elevation)` |
| leg | a square leg on the floor at a corner | size, length, span_x, span_z, x_side (−1/+1), z_side (−1/+1) | class `Leg` | `leg(key, size, length, span_x, span_z, x_side, z_side)` |
| leg-tapered | a leg placed like `leg` that narrows to `foot` along X at the floor (the replacement of WB-P4 and WB-S4) | the leg's six, and foot | class `LegTapered` | `leg_tapered(key, …, foot)` |
| rail-long | a rail along X between the legs, its upper face at `top` | run, height, thickness, top, span_z, z_side | class `RailLong` | `rail_long(key, run, height, thickness, top, span_z, z_side)` |
| rail-short | a rail along Z between the legs | run, height, thickness, top, span_x, x_side | class `RailShort` | `rail_short(key, run, height, thickness, top, span_x, x_side)` |
| shelf | the lower shelf, a box with its underside at `elevation` | length, depth, thickness, elevation | class `Shelf` | `shelf(key, length, depth, thickness, elevation)` |

### Lamp post

| Part class | Function | Parameters (mm unless noted) | OntoKin supplies | Blender/Python supplies |
| --- | --- | --- | --- | --- |
| base | a solid of revolution on the floor, narrowing upward | radius, height | class `Base` | `base(key, radius, height)` |
| pole | a vertical cylinder with its foot at `elevation` | radius, length, elevation | class `Pole` | `pole(key, radius, length, elevation)` |
| crossbar | a square bar along Z, centred on the pole | length, size, elevation | class `Crossbar` | `crossbar(key, length, size, elevation)` |
| lantern | a lantern standing on the crossbar at Z = side·station | radius, height, mount, station, side (−1/0/+1) | class `Lantern` | `lantern(key, radius, height, mount, station, side)` |
| lantern-cone | a conical lantern with the same mounting (the replacement of LP-P4 and LP-S4) | radius, height, mount, station, side | class `LanternCone` | `lantern_cone(key, radius, height, mount, station, side)` |

**The assembly's dimensions.** Both routes hold the named dimensions and the derived values in the same place:

- **OntoKin:** the assembly object (`workbench`, `lamp_post`) holds the named dimensions as authored values and the
  derived values as declarations of its class.
- **Blender:** the design holds both as variables.

The names and the expressions are the specification's on both routes.

**No part is missing on either route.** Each route also has one thing the other lacks, and each is offered to every
task alike:

- **Validity.** On OntoKin, the product checks validity and refuses an invalid edit (`OKL-E-PARAMETRIC-*`). On
  Blender/Python, the part functions check it and the build refuses the design (`C273-REFUSAL`, `invalid-value`).
- **Replacement.** On OntoKin, `replace` exchanges one instantiated part for another component as one edit. On
  Blender/Python, the agent changes the part's function in its call and keeps the key and the values, as the help
  topic `design` says.

## 2. The starting states (REQ-009)

A check that depends on neither route's builder (`checks/start_states.py`, record `evidence/START-STATES.json`) reads
what each route delivered for each of the four starting states with the comparison's GLB reader, and reads the
starting sources as text. It passed for all 20 tasks:

| Starting state | Tasks | Parts | Largest place difference from the specification | Largest bounds difference from the specification | Largest bounds difference between the routes |
| --- | --- | ---: | ---: | ---: | ---: |
| workbench, empty | WB-P1, WB-S1 | 0 | — | — | — |
| workbench, assembled | WB-P2 to P5, WB-S2 to S5 | 10 | 0.000007 mm | 0.000029 mm | 0.00003 mm |
| lamp post, empty | LP-P1, LP-S1 | 0 | — | — | — |
| lamp post, assembled | LP-P2 to P5, LP-S2 to S5 | 6 | 0.000081 mm | 0.000114 mm | 0.000114 mm |

The tolerances are the protocol's: 0.5 mm for a place and 0.05 mm for bounds. On both routes, the named dimensions
equal the specification's, and every part's parameters are bound to the same named or derived value, or to the same
literal (a side). Each GLB read is the one its route's own record names. Each task's entry records the SHA-256 of the
starting source on both routes, which the runner verifies before an attempt.

The check finds a fault when one is planted. Shifting a part by 50 mm is found three times over: by place, by bounds
and between the routes. Changing a named dimension, or one side of one part in a design, is found as a difference of
dimensions and of bindings.

## 3. The reference information (REQ-010)

Each route's reference information is its `card` and its `help` topics:

- **OntoKin:** the product's own, unchanged. Its copy is in `routes/ontokin/reference/`, and
  `routes/ontokin/reference_pack.py --check` holds the copy equal to what the product serves.
- **Blender/Python:** the route's, in `routes/blender/reference/`.

Their sizes are comparable: a card of 402 words and 11 topics of 1,071 words on OntoKin; a card of 301 words and 7
topics of 526 words on Blender/Python. OntoKin's card and topics also cover what these tasks do not use: materials,
the construction profile, artifacts and limits.

| Kind (REQ-010) | OntoKin route | Blender/Python route |
| --- | --- | --- |
| How to inspect the design | card; `inspect` (paths, `fields ["parameters"]` with each parameter's value, unit, source text and dependencies), `discover`, `state`; topic `inspect` | card; `read` of `assembly.py` and of `route/` (the whole source), `state` (parts with key, class and bounds); topics `overview`, `parts` |
| How to change a dimension | `edit` with the parameter's path and its new source text; dependents follow; topic `edit` | change the variable in `assembly.py` with `edit` or `write`; parts bound to it follow; topics `design`, `overview` |
| How to place a part | `instantiate` (assembly, component, name, offset, `set`); topic `construction` | add a call of a part function to `PARTS` with a new key; topics `design`, `parts` |
| How to replace a part | `replace` (part, component, new name, `set`), values carried where the new component has them; topic `replace` | change the call's function, keep its place by keeping its values; topic `design` |
| How units are written | a length's source text carries its unit (`200[mm]`, `0.75[m]`); `inspect` gives each parameter's unit; topics `edit`, `inspect` | plain numbers in millimetres, stated in the topics `overview`, `parts` and `build`, the design's own docstring and the parts file |
| How a result is checked | the edit's own result (outcome, changed parts, GLB handle); `preview` (four views, Blender 5.2.5, and a before/after pair with `compare_with`); `artifact`; topics `preview`, `artifacts` | `build` (parts with key, class and bounds, or the refusal) accepts nothing; `preview` (the same four views, renderer, settings and kept framing; no before/after pair); topics `build`, `preview` |
| How a result is submitted | an accepted edit is its own submission: the accepted revision is the result | `submit` builds the working copy and accepts it only when the build succeeds; topic `submit` |
| What a rejection means | a refused edit changes nothing and carries its diagnostic (`OKL-E-…`); `reconcile` gives the full diagnostics; topic `refusals` | a refused build is `C273-REFUSAL` with its code, part, parameter and message, and nothing is accepted; a failed build gives its traceback; topic `refusals` |

Every kind is present on both routes. The Blender route's preview has no before/after pair: its build reports every part's bounds in millimetres after each change, which states what a pair of images would show, and OntoKin's edit result names the changed parts. The routes differ in how a result is submitted: OntoKin accepts each edit as it
is made, while the Blender route has a working copy and an explicit `submit`. The difference is the routes' own. The
protocol (section 2) credits the protection of the staging rule to neither route.

## 4. No worked solution (REQ-009, REQ-010)

`checks/worked_solutions.py` (record `evidence/WORKED-SOLUTIONS.json`) searches every file that each route supplies
to an attempt of each task:

- **OntoKin:** the card and topics, and the task's starting project; 13 or 14 files.
- **Blender/Python:** the card and topics, `route/build.py`, `route/common.py`, the parts file and the task's
  starting design; 12 files.

It derives from each of the 20 declarations, practice and scored alike, what a worked solution would contain (178
patterns in all):

- the task's identifier;
- the requested or fallback value assigned to the dimension it sets, in either route's syntax;
- a replaced part's key on one line with its new class, or with the new class's requested value;
- for a construction, any part it adds that is already present in its starting source;
- the words that would mark an expected outcome: preferred, fallback, scored, reserved, practice, expected.

**It found nothing.** Planted solutions in each route's syntax are found: `shelf_height = 200`,
`shelf_height = 200[mm];`, `shelf_height=180,`, `leg_tapered("leg_front_left", …, foot=40)`,
`leg_front_left.foot = 40[mm];`, and the parts of the assembled sources for a construction task. A value that is not
the requested one, `shelf_height = 2000`, is not found.

TASK-012's helper search (`evidence/BLENDER-ROUTE.json`) finds no function in the Blender route's supplied files
whose only use is one task. The OntoKin route supplies no function of its own: its parts are the prepared project's
classes, and each serves every task of its assembly.

The task statements and `tasks/SYSTEM.md` are given to both routes alike. `checks/manifest.py` checks them for marks
of an expected outcome and for either route's syntax (`evidence/MANIFEST-CHECK.json`).
