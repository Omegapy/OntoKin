# Workbench: specification

TASK-009; REQ-005, REQ-009. This specification depends on neither route: it names no tool, file or
syntax of either. Both routes build exactly this. `../geometry.py` computes the expected bounds from it.

## Frame and units

Millimetres. Y is up, X runs along the workbench's length, Z along its depth. The origin is on the
floor at the workbench's centre. The **front** is the +Z side; seen from the front, **left** is −X.
Every part is placed by a translation only.

## Named dimensions (the assembly's own values)

| Name | Meaning | Value |
| --- | --- | ---: |
| `length` | the top's length along X | 1600 |
| `depth` | the top's depth along Z | 700 |
| `height` | the top's upper face above the floor | 900 |
| `top_thickness` | the top's thickness | 40 |
| `leg_size` | a leg's square section | 60 |
| `inset` | a leg's outer faces from the top's edges | 50 |
| `rail_height` | a rail's height | 80 |
| `rail_thickness` | a rail's thickness | 25 |
| `shelf_height` | the shelf's underside above the floor | 150 |
| `shelf_thickness` | the shelf's thickness | 20 |

## Derived values

| Name | Formula | Value at the named dimensions |
| --- | --- | ---: |
| `leg_length` | `height − top_thickness` | 860 |
| `span_x` | `length − 2·inset − leg_size` (between the legs' centres along X) | 1440 |
| `span_z` | `depth − 2·inset − leg_size` (between the legs' centres along Z) | 540 |
| `inner_x` | `span_x − leg_size` (between the legs' inner faces along X) | 1380 |
| `inner_z` | `span_z − leg_size` (between the legs' inner faces along Z) | 480 |

## Parts

Every part is a box with flat faces, except the tapered leg, whose two faces across X slope. `sx` and
`sz` are −1 or +1. Bounds are [min, max] along X, Y and Z.

| Part (class) | Function | Parameters (mm unless noted) | Bounds |
| --- | --- | --- | --- |
| `top` | the work surface | `length`, `depth`, `thickness`, `elevation` (its underside) | X ±length/2; Y elevation to elevation+thickness; Z ±depth/2 |
| `leg` ×4 | carries the top | `size`, `length`, `span_x`, `span_z`, `x_side` (−1 or +1), `z_side` (−1 or +1) | X x_side·span_x/2 ± size/2; Y 0 to length; Z z_side·span_z/2 ± size/2 |
| `rail-long` ×2 | front and back rail under the top, between the legs | `run`, `height`, `thickness`, `top` (its upper face), `span_z`, `z_side` | X ±run/2; Y top−height to top; Z z_side·span_z/2 ± thickness/2 |
| `rail-short` ×2 | left and right rail under the top, between the legs | `run`, `height`, `thickness`, `top`, `span_x`, `x_side` | X x_side·span_x/2 ± thickness/2; Y top−height to top; Z ±run/2 |
| `shelf` | the lower shelf, between the legs | `length`, `depth`, `thickness`, `elevation` (its underside) | X ±length/2; Y elevation to elevation+thickness; Z ±depth/2 |
| `leg-tapered` (the replacement variant) | a leg that narrows toward the floor | as `leg`, and `foot` (its width along X at the floor; default 40) | as `leg`; at the floor its X extent is x_side·span_x/2 ± foot/2 |

The **base bounds** of a part are the bounds of its vertices within 0.5 mm of its lowest Y. For every
box they equal its bounds in X and Z; for the tapered leg they show the foot.

## The assembled workbench and each part's place

| Occurrence | Class | Values bound to | Place (centre of bounds) at the named dimensions |
| --- | --- | --- | --- |
| the top | `top` | length ← `length`, depth ← `depth`, thickness ← `top_thickness`, elevation ← `leg_length` | (0, 880, 0) |
| the front-left leg | `leg` | size ← `leg_size`, length ← `leg_length`, span_x ← `span_x`, span_z ← `span_z`, x_side −1, z_side +1 | (−720, 430, 270) |
| the front-right leg | `leg` | as above, x_side +1, z_side +1 | (720, 430, 270) |
| the back-left leg | `leg` | as above, x_side −1, z_side −1 | (−720, 430, −270) |
| the back-right leg | `leg` | as above, x_side +1, z_side −1 | (720, 430, −270) |
| the front rail | `rail-long` | run ← `inner_x`, height ← `rail_height`, thickness ← `rail_thickness`, top ← `leg_length`, span_z ← `span_z`, z_side +1 | (0, 820, 270) |
| the back rail | `rail-long` | as above, z_side −1 | (0, 820, −270) |
| the left rail | `rail-short` | run ← `inner_z`, height ← `rail_height`, thickness ← `rail_thickness`, top ← `leg_length`, span_x ← `span_x`, x_side −1 | (−720, 820, 0) |
| the right rail | `rail-short` | as above, x_side +1 | (720, 820, 0) |
| the shelf | `shelf` | length ← `inner_x`, depth ← `inner_z`, thickness ← `shelf_thickness`, elevation ← `shelf_height` | (0, 160, 0) |

The four legs are identical-looking occurrences of one component; nothing but their place tells them
apart. So are the two long rails and the two short rails.

## Values that a part rejects

A part rejects a value that gives it an extent of zero or less in any direction: a `size`, `length`,
`thickness`, `height`, `run`, `depth` or `foot` of zero or less, including through a derived value
(for example `top_thickness` ≥ `height` makes `leg_length` zero or less). A rejected value leaves the
accepted design unchanged. Both routes also reject an extent below 0.1 mm; no task uses a value
between 0 and 1 mm.

## Appearance

Not judged. The wooden parts share one opaque material, base colour (0.55, 0.40, 0.25, 1), metallic 0,
roughness 0.6.

## What each route supplies for each part

| Part | OntoKin route | Blender/Python route |
| --- | --- | --- |
| the assembly with its named dimensions and derived values | the assembly object `workbench` with the named dimensions as authored values and the derived values as declarations | the design file's named dimensions and derived values as Python variables |
| `top`, `leg`, `rail-long`, `rail-short`, `shelf`, `leg-tapered` | a placeable component (class) of the project with the parameters above, `parent_frame` and `offset` | a function of the parts file with the parameters above and a `key`, returning one part |
| placing a part | `instantiate` with the assembly, the component, a name and the bindings | a call of the part's function in the design's list of parts, with a key and the values |
| replacing a part | `replace` | changing the part's function in the design |

No part is missing on either route.
