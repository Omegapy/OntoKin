# C280: the two declared edits on the corrected project

The record of REQ-018 (TASK-028). It is committed before the first session of this scope. The pair is
RH3's and C279's, unchanged: the wheelbase from 2,600 to 2,700 mm with both overhangs kept, then the
overall height from 1,450 to 1,500 mm.

The expected values come from the corrected source's expressions in
[examples/authoring/corrected-shell/main.ok](../../../examples/authoring/corrected-shell/main.ok) (DEC-010's
second form) and C279's unchanged `examples/authoring/compact-car-shell/dimensions.ok`, not from any
result. The tables are computed for the starting project's **crown clearance of 45 mm** (arch radius
360.95 mm). They assume a shell assembled as the prepared project intends: each body component's dimension
parameters bound to the same-named dimensions of `car`. The checks compute every expected value from the
judged revision's own expressions (`checks/shell_declaration.py` from its own named dimensions), so a
correction by the model that moves a station or a height is compared against what its own source declares;
a difference from these tables is reported as a finding and is not corrected by hand.

## The car's dependencies that the shell relies on

All are derived values or expressions of the source, with no authored literal of their own:

| Dependency | Expression | Starting value |
| --- | --- | ---: |
| Overall length | `wheelbase + front_overhang + rear_overhang` | 4,300 mm |
| Tire nominal diameter | `rim_diameter + 2 × tire_section_width × tire_aspect_ratio` (16 × 25.4 + 2 × 205 × 0.55) | 631.9 mm |
| Tire radius; hub height (axle height) | `tire_nominal_diameter / 2` | 315.95 mm |
| Rear axle station (z from the rear end) | `rear_overhang` | 850 mm |
| Front axle station | `rear_overhang + wheelbase` | 3,450 mm |
| Wheel centres across | `front_track / 2`, `rear_track / 2` | ±775 mm |
| Half width | `body_width / 2` | 900 mm |
| Roof height (the cabin's and, in the second form, the rear body's) | `overall_height` | 1,450 mm |
| Underside | `ground_clearance` | 140 mm |
| Arch radius | `tire_radius + arch_crown_clearance` (45 mm) | 360.95 mm |
| Front arch stations | `front_axle_station + arch_radius × sin φ`, φ = −72°, −45°, 0°, 45°, 72° | 3,106.7 to 3,793.3 mm |
| Rear arch stations | `rear_axle_station + arch_radius × sin φ` | 506.7 to 1,193.3 mm |
| Rear joint (start of the cabin) | `rear_axle_station + arch_radius + 120 mm` | 1,330.95 mm |
| Cowl (end of the cabin) | `front_axle_station − arch_radius − 120 mm` | 2,969.05 mm |
| Cabin's inner sections | rear joint + f × (cowl − rear joint), f = 0.30, 0.60, 0.76, 0.90 | 1,822.4, 2,313.8, 2,575.9, 2,805.2 mm |
| Greenhouse tops | 920 mm + g × (roof height − 920 mm): the cabin's rear joint, `roof-rear` and `roof-front` g = 1; `windshield-high` 0.72; `windshield-low` 0.28; the rear body's `rear-arch-2` 0.46, `rear-arch-3` 0.86, `rear-arch-4` and rear joint 1 | 1,450; 1,301.6; 1,068.4; 1,163.8; 1,375.8; 1,450 mm |
| The level roof | from the rear body's `rear-arch-4` to the cabin's `roof-front` | 1,120.5 mm |
| The closing ends' slot | each closing component's own `closure_gap`, not bound to `car` | 0.25 mm |

## Edit 1: the wheelbase

`car.wheelbase` changes from **2,600 mm to 2,700 mm**. Both overhangs stay at 850 mm.

| Expected to change | Expected value |
| --- | ---: |
| Overall length | **4,400 mm** (the front body's front end at z = 4,400 mm) |
| Front axle station; the front wheel and tire references' z | 3,550 mm (+100 mm) |
| The front arch: every station and its centre | +100 mm (3,206.7 to 3,893.3 mm), centred on the front axle (B2) |
| The front body: every station | +100 mm, its shape otherwise unchanged |
| The cowl | 3,069.05 mm (+100 mm); the cabin's length 1,738.1 mm (from 1,638.1 mm) |
| The cabin's inner sections | stretched along z by the same fractions: 1,852.4, 2,373.8, 2,651.9, 2,895.2 mm; their profiles unchanged |
| The level roof | 1,180.5 mm (from 1,120.5 mm) |

| Preserved | Value |
| --- | --- |
| Rear axle station, the rear arch, the whole rear body (deck, rear window, tail, closing end), the rear joint, the rear wheel references | unchanged (z of the rear axle 850 mm; the rear joint 1,330.95 mm) |
| The tire dimensions (205/55 R16; nominal diameter 631.9 mm), the hub height (315.95 mm), the arch radius | unchanged |
| Body width, overall height, ground clearance, tracks | unchanged |
| The closing ends' slot | 0.25 mm at the nose and the tail |
| Every component's identity (element identity and class) and every material's factors | unchanged |

## Edit 2: the overall height

`car.overall_height` changes from **1,450 mm to 1,500 mm**, through the named dimension that the
cabin's and the rear body's `roof_height` are bound to. **In the second form the height edit changes the
rear body as well as the cabin** (DEC-010): the rear window and the roof's rear end are part of the rear
body.

| Expected to change | Expected value |
| --- | ---: |
| Roof height; the top centre line from the rear body's `rear-arch-4` through the rear joint to the cabin's `roof-front` | **1,500 mm**, level (E2, in both components) |
| The cabin's windshield sections' tops | 1,337.6 mm (`windshield-high`, from 1,301.6) and 1,082.4 mm (`windshield-low`, from 1,068.4) |
| The rear body's rear-window sections' tops | 1,186.8 mm (`rear-arch-2`, from 1,163.8) and 1,418.8 mm (`rear-arch-3`, from 1,375.8) |
| Overall height (E1) | 1,500 mm |

| Preserved | Value |
| --- | --- |
| Wheelbase, overall length, axle stations | unchanged (the values after edit 1) |
| The tire dimensions, the hub height (axle height), the arch radius, both arches (their stations and knots) | unchanged |
| The front body entirely | unchanged |
| The rear body below the greenhouse: the deck (`rear-arch-0`, `rear-arch-1` at 950 mm), the tail, the closing end, the shoulder (910 mm over the arch), the sides, the floor | unchanged |
| The cabin's profile below the belt (920 mm) | unchanged |
| Every station: the cabin's, the rear body's, the rear joint and the cowl | unchanged |
| Every component's identity and every material's factors | unchanged |

## How it is checked

After each edit, `sessions/verify_session.py` reads the stored source and GLBs directly. It compares every
delivered node's identity, geometry digest and material factors between the two revisions. Then
`tools/parametric_shape_check.py` judges the retained rows E1, E2, B1, B2 and S1 and this scope's rows O1,
O2, G1, G2 and the closing span's self-intersection at the edited revision, with the declaration computed
from its own named dimensions (`checks/shell_declaration.py`). A difference from the tables above, in either
direction, is reported as a finding and is not corrected by hand.

The host's scripted probe made the same two edits on the starting project before the sessions
([PREPARED-PROJECT.md](PREPARED-PROJECT.md)): the wheelbase edit changed the cabin, the front body and the
front wheel references; the height edit changed the cabin and the rear body.
