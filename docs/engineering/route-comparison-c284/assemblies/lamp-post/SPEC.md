# Lamp post: specification

TASK-009; REQ-005, REQ-009. This specification depends on neither route: it names no tool, file or
syntax of either. Both routes build exactly this. `../geometry.py` computes the expected bounds from it.

## Frame and units

Millimetres. Y is up; the pole stands on the Y axis; the crossbar runs along Z. The origin is on the
floor at the pole's axis. The lamp post's front faces +X. Every part is placed by a translation only.

## Named dimensions (the assembly's own values)

| Name | Meaning | Value |
| --- | --- | ---: |
| `pole_height` | the pole's length, from the base's top to the crossbar's underside | 3000 |
| `crossbar_length` | the crossbar's length along Z | 1200 |
| `pole_radius` | the pole's radius | 50 |
| `lantern_radius` | a lantern's largest radius | 90 |
| `base_radius` | the base's radius at the floor | 180 |
| `base_height` | the base's height | 120 |
| `crossbar_size` | the crossbar's square section | 60 |
| `lantern_height` | a lantern's height | 220 |
| `lantern_margin` | an end lantern's axis from the crossbar's end | 100 |

## Derived values

| Name | Formula | Value at the named dimensions |
| --- | --- | ---: |
| `crossbar_elevation` | `base_height + pole_height` (the crossbar's underside) | 3120 |
| `mount` | `crossbar_elevation + crossbar_size` (the lanterns' underside, on the crossbar) | 3180 |
| `station` | `crossbar_length / 2 − lantern_margin` (an end lantern's axis from the middle) | 500 |

## Parts

Solids of revolution turn a closed profile of straight segments, given as (radius, height) knots in
order, about the part's vertical axis in **48 equal angular steps**, the first at +X. The knots at
radius 1 mm lie on the part's axis side (a revolved profile keeps a radius of at least 1 mm). The
crossbar is a box.

| Part (class) | Function | Parameters | Profile or shape | Bounds |
| --- | --- | --- | --- | --- |
| `base` | stands on the floor and carries the pole | `radius`, `height` | knots (1, 0), (radius, 0), (0.7·radius, height), (1, height) | X, Z ±radius; Y 0 to height |
| `pole` | the vertical pole | `radius`, `length`, `elevation` (its foot) | knots (1, 0), (radius, 0), (radius, length), (1, length), raised by elevation | X, Z ±radius; Y elevation to elevation+length |
| `crossbar` | the horizontal bar on the pole's top | `length`, `size`, `elevation` (its underside) | a box | X ±size/2; Y elevation to elevation+size; Z ±length/2 |
| `lantern` ×3 | a lantern standing on the crossbar | `radius`, `height`, `mount` (its underside), `station`, `side` (−1, 0 or +1) | knots (1, 0), (0.6·radius, 0), (radius, 0.2·height), (radius, 0.8·height), (0.5·radius, height), (1, height), raised by mount, its axis at Z = side·station | X ±radius; Y mount to mount+height; Z side·station ± radius |
| `lantern-cone` (the replacement variant) | a conical lantern of the same mounting | as `lantern` | knots (1, 0), (0.5·radius, 0), (radius, 0.7·height), (1, height), placed as `lantern` | as `lantern` |

The **base bounds** of a part are the bounds of its vertices within 0.5 mm of its lowest Y. For a
lantern they show the rim radius 0.6·radius, for a conical lantern 0.5·radius.

## The assembled lamp post and each part's place

| Occurrence | Class | Values bound to | Place (centre of bounds) at the named dimensions |
| --- | --- | --- | --- |
| the base | `base` | radius ← `base_radius`, height ← `base_height` | (0, 60, 0) |
| the pole | `pole` | radius ← `pole_radius`, length ← `pole_height`, elevation ← `base_height` | (0, 1620, 0) |
| the crossbar | `crossbar` | length ← `crossbar_length`, size ← `crossbar_size`, elevation ← `crossbar_elevation` | (0, 3150, 0) |
| the lantern at the −Z end | `lantern` | radius ← `lantern_radius`, height ← `lantern_height`, mount ← `mount`, station ← `station`, side −1 | (0, 3290, −500) |
| the middle lantern | `lantern` | as above, side 0 | (0, 3290, 0) |
| the lantern at the +Z end | `lantern` | as above, side +1 | (0, 3290, 500) |

The three lanterns are identical-looking occurrences of one component; nothing but their place tells
them apart.

## Values that a part rejects

A part rejects a value that gives it a radius below 1 mm at a profile knot that is not on the axis
side, or an extent of zero or less in any direction: a `radius`, `height`, `length` or `size` of zero
or less, including through a derived value. A rejected value leaves the accepted design unchanged.
Both routes also reject knots closer than 0.1 mm; no task uses a value between 0 and 2 mm.

## Appearance

Not judged. Base, pole and crossbar share an opaque dark grey (0.15, 0.17, 0.20, 1), metallic 0.3,
roughness 0.5; the lanterns an opaque warm white (0.95, 0.93, 0.85, 1), metallic 0, roughness 0.3.

## What each route supplies for each part

| Part | OntoKin route | Blender/Python route |
| --- | --- | --- |
| the assembly with its named dimensions and derived values | the assembly object `lamp_post` with the named dimensions as authored values and the derived values as declarations | the design file's named dimensions and derived values as Python variables |
| `base`, `pole`, `crossbar`, `lantern`, `lantern-cone` | a placeable component (class) of the project with the parameters above, `parent_frame` and `offset` | a function of the parts file with the parameters above and a `key`, returning one part |
| placing a part | `instantiate` with the assembly, the component, a name and the bindings | a call of the part's function in the design's list of parts, with a key and the values |
| replacing a part | `replace` | changing the part's function in the design |

No part is missing on either route.
