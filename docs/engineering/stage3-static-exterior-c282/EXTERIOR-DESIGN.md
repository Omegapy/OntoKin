# C282: the exterior's components, relationships and materials

The design note of TASK-005 (REQ-004 to REQ-008, REQ-021), written on 2026-12-03 and 2026-12-04
(America/Denver), before the components are finished and before the first judged session. It fixes the
division of the body, the glazing, the lamps and the wheels, each component's parameters and the
expressions that tie it to the car's dimensions and its neighbours, and the material subset. The
source is written from one table by [checks/exterior_source.py](checks/exterior_source.py), and the
expressions quoted here are that generator's. TASK-008 measured the first assembled copy before this
note was committed, and the note records the counts of the chosen division (DEC-016).

## What the exterior is built on

The body is C281's accepted shell (D281), whose construction is kept. That covers the eight profile
knots from `top-centre` to `floor-centre`, C279's bounded knot joint at every knot, the knotwise
interior section joint, C280's square closing joint with the slot `closure_gap`, the arch rows, and
the stations of the tail, the arches, the cabin, the cowl and the nose. Two departures are recorded
under "Differences from C281" below.

The car's frame:

- X is lateral; the left half is +X.
- Y is up.
- Z runs forward from the tail (z = 0).

The dimensions are those of the module `ontokin.compact-car-dimensions` 0.1.0 (`dims`), which the
assembly `CarExterior` extends. Each component names only the dimensions it uses. The authored ones are
`wheelbase`, both overhangs, `body_width`, `overall_height`, the tracks, `ground_clearance`, the tire
and the arch clearances. The derived ones it uses are:

| Derived dimension | Expression |
| --- | --- |
| `front_axle_station` | `rear_overhang + wheelbase` |
| `rear_axle_station` | `rear_overhang` |
| `half_width` | `body_width / 2` |
| `roof_height` | `overall_height` |
| `tire_radius` | `tire_nominal_diameter / 2` |
| `hub_height` | `tire_radius` |
| `arch_radius` | `tire_radius + arch_crown_clearance` |
| `front_wheel_offset`, `rear_wheel_offset` | each track / 2 |

The assembly adds `paint` (Color).

## The division

The body is cut at four section stations into **five painted panels**. Each is one section loft,
mirrored about the centre plane (`mirror(…, "yz", "top-centre", "smooth")`). DEC-005 proposed six
panels, with the door sides and the roof as two. They are one panel here, `Cabin`, for two reasons:

- **Cost.** Every component adds to the counted operations of each request, and the first assembled
  copy was already over the ordinary ceiling with five (DEC-016).
- **Openings.** In this profile a window can only be a loft opening between inner sections and knots.
  The side windows and the windshield are then openings of one loft, which also spans the door sides
  beneath them.

DEC-005 allows panels to be merged to fit the ceiling.

| Component (class, identity) | Kind | Sections (from the tail forward) | Knots | Openings |
| --- | --- | --- | --- | --- |
| `RearBumper` (`rear-bumper`) | panel | tail-closure, tail-round, tail, rear-bumper | the 8 of C281 | none; its part `closure_strip` (`ClosureStrip`) closes the tail's slot |
| `RearQuarter` (`rear-quarter`) | panel | rear-bumper, rear-arch-0 … rear-arch-4, rear-joint | 8 + `crown` | `rear-window` (rear-arch-2 → rear-arch-4, crown → top-edge); `rear-arch` (rear-arch-0 → rear-arch-4, arch → floor-outer) |
| `Cabin` (`cabin`) | panel | rear-joint, side-glass-rear, side-glass-front, roof-front, windshield-high, windshield-low, cowl | 8 + `crown` | `side-window` (side-glass-rear → side-glass-front, top-edge → shoulder); `windshield` (roof-front → windshield-low, crown → top-edge) |
| `Hood` (`hood`) | panel | cowl, front-arch-0 … front-arch-4, bumper | the 8 of C281 | `front-arch` (front-arch-0 → front-arch-4, arch → floor-outer) |
| `FrontBumper` (`front-bumper`) | panel | bumper, nose, nose-round, nose-closure | the 8 of C281 | none; its part `closure_strip` (`ClosureStrip`) closes the nose's slot |
| `Windshield` (`windshield`) | glazing | side-glass-front, roof-front, windshield-high, windshield-low, cowl | top-centre, top-edge | none |
| `SideGlazing` (`side-glazing`) | glazing | none of its own; parts `left` (`SideGlassLeft`) and `right` (`SideGlassRight`), each a loft from rear-joint to roof-front | glass-0 … glass-10 | none |
| `RearWindow` (`rear-window`) | glazing | rear-arch-0 … rear-arch-4, rear-joint | top-centre, top-edge | none |
| `HeadLamps` (`head-lamps`) | lamp pair | none; parts `left` and `right` (`HeadLamp`), each a revolved lens | | |
| `TailLamps` (`tail-lamps`) | lamp pair | none; parts `left` and `right` (`TailLamp`) | | |
| `WheelSet` (`wheel-set`) | wheel and tire | none; parts `wheel` (`comp.Wheel`) and `tire` (`comp.Tire`) | | |
| `WheelSetDished` (`wheel-set-dished`) | wheel and tire, the prepared variant | as `WheelSet`, another rim | | |

The engineering copy places one occurrence of each of the first ten and four `WheelSet`s
(`wheel_front_left`, `wheel_front_right`, `wheel_rear_left`, `wheel_rear_right`): 31 objects. In the
starting project the model adds them with `instantiate` (REQ-021, REQ-022).

The cabin's stations are fractions of the span between the cabin's ends. Its derived values are:

- `cabin_start = rear_axle_station + arch_radius + 120 mm` (the rear joint);
- `cabin_length = (front_axle_station − arch_radius − 120 mm) − cabin_start` (to the cowl).

The fractions are:

| Section | Fraction |
| --- | ---: |
| side-glass-rear | 0.03 |
| side-glass-front | 0.54 |
| roof-front | 0.60 |
| windshield-high | 0.76 |
| windshield-low | 0.90 |

From the rear joint to roof-front the profile is the same at every section: a level-roofed prism.
side-glass-rear and side-glass-front are new and lie inside that prism, so they do not change the
surface.

## Dependencies, in the source's own expressions

Each component declares as public parameters only the dimensions that its geometry and its parts
name. It binds each to the assembly's parameter of the same name (`hood.front_axle_station =
self.front_axle_station`, and `car.front_axle_station` in an `instantiate` argument). The bound
counts below exclude `parent_frame` and `offset`, as `instantiate` counts them. The specification's
bound is eight, and none exceeds it (REQ-013 needs no addition).

| Component | Parameters bound | Count | Derived values it declares |
| --- | --- | ---: | --- |
| FrontBumper | front_axle_station, front_overhang, half_width, ground_clearance, paint | 5 | none |
| Hood | front_axle_station, front_overhang, half_width, ground_clearance, arch_radius, tire_radius, arch_minimum_clearance, paint | 8 | `arch_leg` |
| Cabin | front_axle_station, rear_axle_station, half_width, roof_height, ground_clearance, arch_radius, paint | 7 | `greenhouse`, `cabin_start`, `cabin_length` |
| RearQuarter | rear_axle_station, half_width, roof_height, ground_clearance, arch_radius, tire_radius, arch_minimum_clearance, paint | 8 | `arch_leg`, `greenhouse` |
| RearBumper | half_width, ground_clearance, paint | 3 | none |
| Windshield | front_axle_station, rear_axle_station, half_width, roof_height, arch_radius | 5 | `greenhouse`, `cabin_start`, `cabin_length` |
| SideGlazing | front_axle_station, rear_axle_station, half_width, roof_height, arch_radius | 5 | (in its parts) `cabin_start`, `cabin_length` |
| RearWindow | rear_axle_station, half_width, roof_height, arch_radius, tire_radius, arch_minimum_clearance | 6 | `arch_leg`, `greenhouse` |
| HeadLamps | front_axle_station, front_overhang, half_width | 3 | none |
| TailLamps | half_width | 1 | none |
| WheelSet, WheelSetDished | axle_station, track_offset, side, hub_height, rim_diameter, outer_radius, section_width | 7 | none |

The derived values, each computed once per occurrence rather than repeated at every section:

- `arch_leg = max(0.951057 × arch_radius, tire_radius + arch_minimum_clearance)`: C281's leg, which
  keeps the declared minimum by construction (D281);
- `greenhouse = roof_height − 920 mm`;
- `cabin_start` and `cabin_length`, as above.

`closure_gap` is a parameter of the two bumpers and of `ClosureStrip`. It is not bound to the
assembly, because no design target corresponds to it, and each closing component keeps its declared
0.25 mm. A wheel binds `axle_station` to `car.front_axle_station` or `car.rear_axle_station`, and
`track_offset` to `car.front_wheel_offset` or `car.rear_wheel_offset`. It binds `side` to 1 or −1,
`hub_height` to `car.hub_height`, `rim_diameter` to `car.rim_diameter`, `outer_radius` to
`car.tire_radius` and `section_width` to `car.tire_section_width`.

### How each component follows the dimensions

- **Stations.** The front panels, the cowl and the front arch stand at stations measured from
  `front_axle_station`: the bumper section at `front_axle_station + front_overhang − 300 mm`, the
  nose 120 mm, its rounding section 50 mm and the nose closure 0 mm short of the front end. The rear stand
  at stations from `rear_axle_station` or the tail (`0 m`, `50 mm`, `120 mm`, `300 mm`). The cabin's stand at its fractions.
  A wheelbase change therefore moves the front panels, the head lamps and the front wheels by the
  change, keeps the rear in place, and stretches the cabin and its glazing between its ends.
- **Sections.**
  - Each knot's lateral coordinate is `half_width` less an inset.
  - Its height is either a fixed height of the shell or a dimension. `top-centre` and `top-edge` of
    the cabin and of the rear greenhouse are at `920 mm + f × greenhouse`, and at `roof_height` where
    f = 1. `floor-outer` and `floor-centre` are at `ground_clearance`. The arch knots are at
    `tire_radius + k × arch_radius`.
  - So `overall_height` raises the roof and the glazing with it, `body_width` widens every section,
    and `ground_clearance` moves the floor.
- **Glazing.** The windshield's and the rear window's glazing carry the same sections, stations and
  expressions as the panel under them, through the knots `top-centre` and `top-edge` (`raised`, below).
  The side glazing's knots are linear expressions in `half_width` and `roof_height`, at the stations of
  rear-joint and roof-front. Each glazing follows its cabin by construction, not by a stored offset
  (REQ-005, exercise 4).
- **Lamps.** Each lamp's mounting is `pose(parent_frame, offset + vec3(side × (x), y, z), q)`:
  - head: x = `half_width − 350 mm`, y = 620 mm,
    z = `front_axle_station + front_overhang − 30 mm`;
  - tail: x = `half_width − 330 mm`, y = 700 mm, z = 30 mm.

  So a head lamp keeps its place on the front bumper's face when the wheelbase or the width changes.
  The rotations:
  - head: `quat(0.704416, 0.704416, 0.061628 × side, −0.061628 × side)`, which faces forward, 10°
    outward;
  - tail: `quat(0.704416, −0.704416, −0.061628 × side, −0.061628 × side)`, which faces rearward.
- **Wheels.** A wheel's pose is
  `pose(parent_frame, offset + vec3(side × track_offset, hub_height, axle_station),
  quat(0.7071068, 0, 0, −0.7071068 × side))`, its axis along X with the face outward. Its tire is C277's
  `comp.Tire` between `rim_diameter / 2` and `outer_radius`. The arch is a loft opening whose rows are
  `arch_rows(axle)`, centred on the same axle station at `tire_radius` (the hub height). So wheel and
  arch move together, and B2 holds the declared clearance (REQ-008).

## Shared boundaries

Neighbouring panels meet at one section station. Both panels end there with one-sided tangents and
the same section, so the shared curve is that section's curve in both. Measured on the first assembled
copy's sidecar at 2,600 mm, each half's boundary was sampled with `tools/parametric_shape_check.py`'s
own curve evaluation. The distance from every sample of one curve to the other curve's polyline was
0.000 µm.

| Boundary | Components | Section | Measured |
| --- | --- | --- | --- |
| front end | FrontBumper, Hood | bumper | 0 µm |
| cowl | Hood, Cabin | cowl | 0 µm |
| rear joint | Cabin, RearQuarter | rear-joint | 0 µm |
| rear end | RearQuarter, RearBumper | rear-bumper | 0 µm |
| centre line | each panel's two halves | the mirror boundary `top-centre` | S1 / B1 of the mirror |
| nose and tail closing | each bumper's halves and its `closure_strip` | nose-closure, tail-closure | [CLOSING-CONSTRUCTION.md](CLOSING-CONSTRUCTION.md) |

At the cowl and the rear end, one panel has the knot `crown` and the other does not. `crown` lies on
the level top between `top-centre` and `top-edge`, where the bounded joint keeps the curve straight, so
the curves coincide. Their parameterizations differ, though. C279's row B1 pairs the two curves point
by point and requires equal segment counts, so it cannot judge these two boundaries. The scope's
boundary check measures the distance from each curve to the other instead. That is how the values above
were taken, and the criteria record declares it for these two boundaries.

## Windows and their glazing

| Window | Opening | Glazing | How the glazing meets the opening |
| --- | --- | --- | --- |
| windshield | `Cabin.windshield`: sections roof-front → windshield-low, knots crown → top-edge | `Windshield` | through the panel's own sections from side-glass-front to the cowl, so that at roof-front and windshield-low it has the panel's neighbours and tangents; `OUTSET` = 2 mm above the top and `OVERLAP` = 6 mm past `top-edge` |
| side windows (left and right, the mirror's halves) | `Cabin.side-window`: side-glass-rear → side-glass-front, top-edge → shoulder | `SideGlazing.left`, `SideGlazing.right` | a loft through eleven points of the cabin's cubic segment from top-edge to shoulder, graded towards both ends (`SIDE_T`), each 2 mm along the segment's outward normal, with 6 mm past both ends; from rear-joint to roof-front, past both ends of the opening |
| rear window | `RearQuarter.rear-window`: rear-arch-2 → rear-arch-4, crown → top-edge | `RearWindow` | through the panel's sections from rear-arch-0 to the rear joint, past both ends of the opening, 2 mm above and 6 mm past top-edge; at rear-arch-0 the glazing's one-sided tangent equals the panel's in x and y, because the deck is level from rear-arch-0 to rear-arch-1, and from rear-arch-1 on the glazing has the panel's neighbours |

An opening cannot reach a loft's first knot, which is the mirror's boundary. The windshield and the
rear window are therefore cut from `crown`, 0.1 mm from the centre plane (the profile's minimum knot
spacing). The two halves of each glazing meet at the centre over that 0.2 mm strip, 2 mm above it.

The side glazing's control points are exact for every width and height. In the prism the cubic
segment's Bézier points (parametric specification, sections 4.1 and 4.6) are linear in `half_width`
and `roof_height`, and the generator derives the coefficients. The outward offset of each point is
fixed at the starting dimensions, so at other dimensions the glazing stays 2 mm outside the panel only
approximately. The readiness checks measure each glazing at its opening at every configuration of
REQ-026 (REQ-005).

The glazing is a dark, glossy **opaque** material, `glass` (DEC-006). It is a part with geometry and an
identity of its own, not a coloured region of a panel (REQ-006).

## Lamps

Each lamp is a closed revolved lens about its local +Y axis: radius 70 mm, from 40 mm behind its
mounting point to 15 mm in front, in five knots, with a domed face. The mounting point is set into its
bumper's face, 30 mm inside the closing station. A lens turned 10° outward reaches
26.9 mm in front of its mounting point at its rim, so the lens stays inside the car's length. Each pair is one component, so
the lamps of a pair are inspected and edited together. Each lamp is a part of its own with a stable
identity (`car.head_lamps.left`, …). The front pair is `lamp-clear` and the rear pair `lamp-red`.
Neither emits light, and the records claim none (REQ-007). TASK-008's measurement checks each setback
against the bumper's face, so that the lens shows and stays attached to its panel.

## Wheels and the prepared variant

The wheels are C277's `comp.Wheel` and `comp.Tire` of `ontokin.wheel-tire-components` 0.1.0,
unchanged. They are wrapped in a placeable component, `WheelSet`, that places them at an axle station
and track. The prepared variant `WheelSetDished` has the same parameters, placement and nominal tire.
Its rim differs:

| Rim parameter | Value |
| --- | --- |
| `rim_width` | 178 mm (C277: 165 mm) |
| `flange_height` | 16 mm (C277: 12 mm) |
| `disc_offset` | 12 mm (C277: 40 mm) |
| `dish_depth` | 30 mm (a deeper dish than C277's 18 mm) |

Exercise 2 replaces each `WheelSet` with it through `replace`, which gives the new part a new name and
key (DEC-008, DEC-009). A first value, a dish depth of −28 mm, put the face's knot behind the disc's rear
line and folded the profile. The service refused the replacement (`OKL-E-PARAMETRIC-VALIDITY`), and the
early measurement found it (TASK-008). The face's knot stands at `disc_offset + 5 mm + dish_depth`, which
must stay in front of the disc's rear knots at `disc_offset − 5 mm`, so a dish depth below −10 mm folds the
profile.

## Materials (DEC-006)

| Material | Declared in the source | Used by |
| --- | --- | --- |
| `paint` | `material("paint", self.paint, 0.0, 0.35)`: the assembly's colour, metallic 0, roughness 0.35 | the five panels and the closure strips |
| `glass` | `material("glass", rgba(0.04, 0.06, 0.08, 1), 0.0, 0.05)` | the three glazing components |
| `lamp-clear` | `material("lamp-clear", rgba(0.92, 0.92, 0.86, 1), 0.0, 0.1)` | the head lamps |
| `lamp-red` | `material("lamp-red", rgba(0.7, 0.05, 0.04, 1), 0.0, 0.15)` | the tail lamps |
| tire rubber, wheel finish | C277's, in `comp.Tire` and `comp.Wheel` | the wheels |

All are opaque factor materials of the present model. There is no transparency, transmission or
emission. The specification and the help topic `materials` list them (TASK-012).

## The exercise or relationship each detail serves (DEC-009, REQ-005)

| Detail | Exercise or declared relationship |
| --- | --- |
| panel stations from `front_axle_station` and `rear_axle_station`; the cabin's fractions | exercise 1 (wheelbase 2,600 → 2,700 mm, overhangs kept): the front moves, the cabin stretches, the rear stays |
| the windshield, side and rear glazing through the cabin's expressions | exercise 1 and exercise 4's recovery (`overall_height` 1500[mm]): the windows follow the cabin |
| `greenhouse` and the cabin's heights from `roof_height` | exercise 4's recovery: the roof and the glazing rise |
| `WheelSet` and `WheelSetDished` with equal parameters | exercise 2 (replacement of each wheel): the axle relationship and the arch clearance are kept (T3, B2) |
| `paint` on every painted component and strip | exercise 3 (the paint): one assembly value changes the colour of the five panels and the two strips, and nothing else |
| `floor-outer`, `floor-centre` at `ground_clearance` | exercise 5 (ground clearance 140 → 150 mm against a stale revision, then reconciled) |
| the head lamps from the front end | a lamp stays on its panel (REQ-005), shown by exercise 1 |
| the tail lamps from `half_width` and the tail | a lamp stays on its panel. No exercise moves the tail; the pair is there for completeness (REQ-004: front and rear lamps) |
| the arch rows and `arch_leg` | the declared clearance (REQ-008, B2) at every admitted crown clearance (D281) |
| the closure strips | REQ-009, the closing slot (CLOSING-CONSTRUCTION.md); no exercise |
| `crown` | the windshield's and the rear window's openings; no exercise |
| side-glass-rear and side-glass-front | the side window's opening; no exercise |

## Repairs after the first readiness run

The first readiness run (READINESS.md; [evidence/READINESS-RUN-1.json](evidence/READINESS-RUN-1.json))
failed all ten configurations on four construction faults of this generator. Each was repaired in
[checks/exterior_source.py](checks/exterior_source.py). No criterion, tolerance, limit or budget changed.

| Row | Fault | Repair |
| --- | --- | --- |
| deviation bound | the cabin's stated bound was 1.118 to 1.178 mm, over 1.0 mm (observed 0.32 mm) | the cabin's section divisions 29 → 37 (`PANEL_QUALITY`). Its segment divisions stay at 29, so the sections that it shares with the hood and the rear quarter are tessellated alike |
| O2 | at the nose and the tail every knot's x slope sagged to 0.316 of its end slope | the nose and the tail keep their neighbour's x at every knot (no 0.93 narrowing; the bumper's insets), and a rounding section, `nose-round` and `tail-round`, stands 50 mm from each closure (`rounded`: x 0.85 of the nose's, heights half way down to the closure's). The bumper panels begin at the bumper and rear-bumper sections with one-sided tangents, so a narrowed nose clamped its own tangent to three times a short x step. With equal x that tangent is zero, and the turn in plan begins with zero curvature at the nose |
| GZ, side windows | the glazing cut up to 10.6 mm into the panel near `top-edge`, and 50 of the opening's 112 edge vertices at the roof line were uncovered | eleven points instead of five, graded towards both ends. Each point adds about 580 counted operations to every request, and eleven is the fewest that keeps the glazing 1.5 to 2.3 mm off the panel's curve at every admitted height |
| GZ, rear window | 60 of 348 edge vertices along the opening's lower edge (rear-arch-2) were uncovered: the glazing began at that edge, and the panel's normal there leans rearward | the glazing begins at rear-arch-0, past the opening's lower edge, as the windshield's runs past both of its ends |

**The repair took two attempts.** The first (`1d39b6f8`) turned the whole corner in plan in one closing
span, from the nose to the closure. The surface then curved so sharply just past the nose that the pinned
Blender's import of the custom normals moved a corner normal of the front bumper by 0.18° (0.29° at 29
section divisions). The interface's import check allows 0.1°, so every `preview` of the exterior failed.
That run's configurations were stopped, and its views, interface cases and slot control failed at the
preview. In that first attempt the bumpers' deviation bound also rose to 1.37 mm, and their section
divisions had been raised to 45. The rounding section above replaced both changes. With it, at 29
divisions, every corner normal of every object imports within 0.04°, as before the repair, and the
bumpers' bound is 0.77 mm (front) and 0.81 mm (rear).

Two further changes came with the repair:

- **`side-glass-front` moved from 0.57 to 0.54 of the cabin's length.** At 0.57 the span to roof-front
  was so short that both of its station tangents were clamped to three times its chord. The station
  speed then fell to zero at mid-span, and 36 or 37 section divisions put a sample at that undefined
  normal, or a triangle of less than 10⁻¹² m² beside it (`OKL-E-PARAMETRIC-VALIDITY`). 29 divisions
  had missed it. At 0.54 the speed stays at least a quarter of the chord's. The span lies inside the
  level prism, so the surface is unchanged, and the side window's opening is 3% shorter.
- **The lamps moved forward**, head 45 → 30 mm and tail 40 → 30 mm inside the closing station,
  because the rounded faces recede there. At the old setbacks the head lamps stood only 1.5 mm proud.
  At 25 mm the tail lamps' rims reached 1.9 mm behind the car, and the preview refitted C281's judged
  camera (readiness run 2's SL renders); at 30 mm every rim stays 3.1 mm inside.
  The LP control's violated setback stays 85 mm (`checks/controls.py`).

The repaired exterior's measures, with the same harness and the same steps as the counts below
([measure/early_measures.py](measure/early_measures.py) again):

- [evidence/REPAIR-MEASURES-2.json](evidence/REPAIR-MEASURES-2.json): the repair as it stands;
- [evidence/REPAIR-MEASURES.json](evidence/REPAIR-MEASURES.json): the first attempt, at `1d39b6f8`;
- EARLY-MEASURES.json: the measures before the repair.

| Measure | Before | First attempt | Now | Limit |
| --- | ---: | ---: | ---: | ---: |
| largest request (the replacement) | 87,259 | 92,693 | 95,138 | 100,000 |
| first construction action (FrontBumper) | 49,817 | 53,445 | 55,247 | 100,000 |
| tessellation units | 1,138,300 | 1,346,468 | 1,338,236 | 4,000,000 |
| triangles in the scene | 645,408 | 747,256 | 742,384 | 2,000,000 |
| triangles of the largest geometry (the cabin) | 151,380 | 193,140 | 193,140 | 200,000 |
| mesh memory | 13,659,504 B | 16,157,520 B | 16,058,736 B | 268,435,456 B |
| GLB | 16,363,844 B | 18,869,776 B | 18,770,888 B | 268,435,456 B |
| head lamps proud of / behind the face | 22.92 / 47.74 mm | 13.79 / 56.87 mm | 16.49 / 54.16 mm | |
| tail lamps proud of / behind the face | 27.92 / 42.74 mm | 18.79 / 51.87 mm | 16.49 / 54.16 mm | |

The repair costs the largest request about 7,900 counted operations: the side glazing's six more points,
the two rounding sections and the rear window's two more sections. It stays within the ordinary ceiling,
with less room than before.

The counts below are the chosen division's before the repair, as DEC-016 measured them.

## Differences from C281

1. The arch's expressions name `tire_radius` where C281's named `hub_height`. The two are equal by
   the dimensions module (`hub_height = tire_radius`). The substitution saves Hood and RearQuarter one
   bound parameter each, which keeps them at eight. The arch's sections and knots are otherwise C281's.
2. The cabin and the rear quarter gain the knot `crown`, and the cabin gains the two sections
   side-glass-rear and side-glass-front. Both lie where the surface is level or prismatic, and the
   measurements above show the shared boundaries unchanged.

The closing ends keep C280's slot. A strip fills it (DEC-007), and its probe and choice are
CLOSING-CONSTRUCTION.md's.

## Counts of the chosen division (DEC-016)

Measured with C279's counting harness in its ordinary mode: the service's own budgets, with no ceiling
raised. The run is [measure/early_measures.py](measure/early_measures.py) and its record is
[evidence/EARLY-MEASURES.json](evidence/EARLY-MEASURES.json). The run builds the exterior from the starting
project as the model would: 14 `instantiate` actions, the ten components, then the four wheels. It then
makes DEC-009's edits on one line of revisions. Every request succeeded within the ordinary ceiling of
100,000 operations and 30,000 ms. The largest is 87,259.

| Request | Counted operations |
| --- | ---: |
| create of the starting project | 16,213 |
| first construction action (FrontBumper) | 49,817 |
| last construction action (the fourth wheel, on the 29 objects before it) | 85,116 |
| wheelbase 2,600 → 2,700 mm (exercise 1) | 87,226 |
| replacement of `wheel_front_left` by `WheelSetDished` (exercise 2) | 87,253 |
| paint (exercise 3) | 87,259 |
| overall height 1,500 mm (exercise 4's recovery) | 87,259 |
| export of the constructed revision | 56,600 |

An edit splits into preparing (~30,600), validation (~28,700) and the comparison (~28,000). Before the
narrow repair ([COMPILE-HANDOVER.md](COMPILE-HANDOVER.md)) the comparison compiled the candidate a second
time. The host's engineering copy's wheelbase edit then counted 113,186; with the repair it counts 85,750.

The tessellation of the constructed revision (31 objects), beside the limits of `ontokin/parametric`:

| Measure | Value | Limit |
| --- | ---: | ---: |
| tessellation units | 1,138,300 | 4,000,000 |
| triangles in the scene | 645,408 | 2,000,000 |
| triangles of the largest geometry (the cabin) | 151,380 | 200,000 |
| mesh memory | 13,659,504 B | 268,435,456 B |
| GLB | 16,363,844 B | 268,435,456 B |

The lamps were measured against their bumpers' faces in the delivered GLB, along the car's length at each
lens's centre. Each head lamp stands 22.92 mm proud of the front bumper's face and
reaches 47.74 mm behind it. Each tail lamp stands 27.92 mm proud of
the rear bumper's face and reaches 42.74 mm behind it. So each lens shows and is set
into its panel.
