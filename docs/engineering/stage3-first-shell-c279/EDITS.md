# C279: the two declared edits

The record of REQ-021 (TASK-034). It is committed before the first session. The expected values come
from the source's expressions in `examples/authoring/compact-car-shell/` and
`examples/authoring/compact-car-shell/dimensions.ok`, not from any result. They assume a shell
assembled as the prepared project intends: each body component's dimension parameters bound to the
same-named dimensions of `car`. If the model binds them otherwise, the comparison reports what
differs as a finding.

The pair is RH3's. No replacement is proposed.

## The car's dependencies that the shell relies on

All are derived values or expressions of the source, with no authored literal of their own (TASK-020):

| Dependency | Expression | Starting value |
| --- | --- | ---: |
| Overall length | `wheelbase + front_overhang + rear_overhang` | 4,300 mm |
| Tire nominal diameter | `rim_diameter + 2 × tire_section_width × tire_aspect_ratio` (16 × 25.4 + 2 × 205 × 0.55) | 631.9 mm |
| Tire radius; hub height (axle height) | `tire_nominal_diameter / 2` | 315.95 mm |
| Rear axle station (z from the rear end) | `rear_overhang` | 850 mm |
| Front axle station | `rear_overhang + wheelbase` | 3,450 mm |
| Wheel centres across | `front_track / 2`, `rear_track / 2` | ±775 mm |
| Half width | `body_width / 2` | 900 mm |
| Roof height | `overall_height` | 1,450 mm |
| Underside | `ground_clearance` | 140 mm |
| Arch radius | `tire_radius + arch_crown_clearance` (45 mm) | 360.95 mm |
| Front arch stations | `front_axle_station + arch_radius × sin φ`, φ = −72°, −45°, 0°, 45°, 72° | 3,106.7 to 3,793.3 mm |
| Rear arch stations | `rear_axle_station + arch_radius × sin φ` | 506.7 to 1,193.3 mm |
| Rear joint (start of the cabin) | `rear_axle_station + arch_radius + 120 mm` | 1,330.95 mm |
| Cowl (end of the cabin) | `front_axle_station − arch_radius − 120 mm` | 2,969.05 mm |
| Cabin's inner sections | rear joint + f × (cowl − rear joint), f = 0.10, 0.25, 0.40, 0.62, 0.78, 0.90 | — |
| Cabin's top at its inner sections | 920 mm + g × (roof height − 920 mm), g = 0.30, 0.86, 1, 1, 0.72, 0.28 | — |

## Edit 1: the wheelbase

`car.wheelbase` changes from **2,600 mm to 2,700 mm**. Both overhangs stay at 850 mm.

| Expected to change | Expected value |
| --- | ---: |
| Overall length | **4,400 mm** (the front body's front end at z = 4,400 mm) |
| Front axle station; the front wheel and tire references' z | 3,550 mm (+100 mm) |
| The front arch: every station and its centre | +100 mm, centred on the front axle (B2) |
| The front body: every station | +100 mm, its shape otherwise unchanged |
| The cowl | 3,069.05 mm (+100 mm); the cabin's length 1,738.1 mm (from 1,638.1 mm) |
| The cabin's inner sections | stretched along z by the same fractions; their profiles unchanged |

| Preserved | Value |
| --- | --- |
| Rear axle station, the rear arch, the whole rear body, the rear wheel references | unchanged (z of the rear axle 850 mm) |
| The tire dimensions (205/55 R16; nominal diameter 631.9 mm), the hub height (315.95 mm), the arch radius | unchanged |
| Body width, overall height, ground clearance, tracks | unchanged |
| Every component's identity (element identity and class) and every material's factors | unchanged |

## Edit 2: the overall height

`car.overall_height` changes from **1,450 mm to 1,500 mm**, through the named dimension that the
cabin's `roof_height` is bound to.

| Expected to change | Expected value |
| --- | ---: |
| Roof height; the cabin's top centre line from `roof-rear` to `roof-front` | **1,500 mm**, level (E2) |
| The cabin's top at its inner sections | 920 + g × 580 mm: 1,094, 1,418.8, 1,500, 1,500, 1,337.6 and 1,082.4 mm for g = 0.30, 0.86, 1, 1, 0.72, 0.28 (from 1,079, 1,375.8, 1,450, 1,450, 1,301.6 and 1,068.4 mm) |
| Overall height (E1) | 1,500 mm |

| Preserved | Value |
| --- | --- |
| Wheelbase, overall length, axle stations | unchanged (the values after edit 1) |
| The tire dimensions, the hub height (axle height), the arch radius, both arches | unchanged |
| The lower body: the front body and the rear body entirely; the cabin's profile below the belt (920 mm) | unchanged |
| The cabin's stations, the rear joint and the cowl | unchanged |
| Every component's identity and every material's factors | unchanged |

## How it is checked

After each edit, `sessions/verify_session.py` reads the stored source and GLBs directly. It
compares every delivered node's identity, geometry digest and material factors between the two
revisions. Then `tools/parametric_shape_check.py` judges rows E1, E2, B1, B2 and S1 at the edited
revision, with the declaration computed from its own named dimensions
(`checks/shell_declaration.py`). A difference from the tables above, in either direction, is
reported as a finding and is not corrected by hand.
