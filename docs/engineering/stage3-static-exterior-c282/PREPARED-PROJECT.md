# C282: the prepared starting project

The record of TASK-014 (REQ-021, REQ-022, REQ-010), written on 2026-12-03 (America/Denver) before any
judged session.

## The project

`examples/authoring/static-exterior/` is the starting project of the car's sessions. Its source is
written by [checks/exterior_source.py](checks/exterior_source.py) `--starting`, and `--check` reports
no difference. Its entry declares:

- the placeable components (each with a public `parent_frame` and `offset`): the five painted panels
  `FrontBumper`, `Hood`, `Cabin`, `RearQuarter` and `RearBumper`; the three glazing components
  `Windshield`, `SideGlazing` and `RearWindow`; the lamp pairs `HeadLamps` and `TailLamps`; the wheel
  and tire set `WheelSet` and its variant `WheelSetDished`;
- the parts that those components place themselves and that no model adds: `SideGlassLeft`,
  `SideGlassRight`, `HeadLamp`, `TailLamp` and `ClosureStrip`;
- the assembly class `CarExterior`, which extends `ontokin.compact-car-dimensions` with the paint, and
  the object `car` with the named dimensions of C281's starting project (wheelbase 2,600 mm, height
  1,450 mm, arch crown clearance 45 mm, tire 205/55 R16).

The object `car` holds no component: no body, panel, glazing, lamp or wheel is placed. No prepared
component contains the complete exterior. Each panel is one of the shell's five parts, and the model must
place all ten components and the four wheels and bind each one to the car's dimensions and paint
(EXTERIOR-DESIGN.md). The host's assembled copy, `examples/authoring/static-exterior-engineering/`,
comes from the same generator with every component placed. It is the host's preparation and is not
given to the model.

| Item | Value |
| --- | --- |
| `bundle.json` SHA-256 | `bc2b3420dbe0e03839de47dccb2714917ec18c669b89fc562c2afa0518fad918
d4d2a8db967fa79520dbd477d23732e98dab058c2acbd89aa659079a627672c2
491aed8255c81ba52827839b19904c24baa1730f173887a2a672b6a2f8ef884b` |
| `main.ok` SHA-256 | `` |
| Program revision accepted at creation through the concise interface (`python -m ontokin.authoring create`, scratch store) | `sha256:ec6eea48dae564cdf975e221d6bc4cd34e28948053ae12f29eb0ed6d60e49a35` |
| The assembled copy's `bundle.json` SHA-256 | `` |

These are the values after the repair that followed the first readiness run (READINESS.md;
EXTERIOR-DESIGN.md, "Repairs after the first readiness run"). Before it, at `e0b60510`, they were
`3a89928d…7ebf7`, `638172ca…bbaa1`, `sha256:e0ccc281…4a092` and `86d07683…87d3a`.

The bundle carries the three modules of C281's project byte for byte: `ontokin.compact-car-targets`,
`ontokin.wheel-tire-components` and `ontokin.compact-car-dimensions`.

## Every difference of the arches from C281's project

[checks/arch_differences.py](checks/arch_differences.py) reads both sources and compares each arch
section of the panel that holds the arch's opening, knot by knot. The front arch is in C281's
`FrontBody` and here in `Hood`. The rear arch is in C281's `RearBody` and here in `RearQuarter`. The
rear window's glazing reuses the names of `rear-arch-0` to `rear-arch-4` for its own raised sections.
Those are not arch sections and are not compared. The script reports 25 differences, of four kinds.
None changes a value.

| Difference | Where | Equal by | Why it was needed |
| --- | --- | --- | --- |
| The first and last sections' station: `axle ∓ max(0.951… * self.arch_radius, self.tire_radius + self.arch_minimum_clearance)` is written `axle ∓ self.arch_leg` | 4 sections | `arch_leg` is a `derive` of the panel with exactly that expression | REQ-032: the value is computed once for each occurrence, not at each section that names it |
| The arch knot's height: `self.hub_height + k * self.arch_radius` is written `self.tire_radius + k * self.arch_radius` | all 10 sections | the dimensions module derives `hub_height = tire_radius` | REQ-022 and REQ-013: a component's bindings fit one `instantiate` (at most 8 values), so no panel names both |
| On the cabin's greenhouse (`rear-arch-2` to `rear-arch-4`), the top's height: `920[mm] + k * (self.roof_height − 920[mm])` is written `920[mm] + k * self.greenhouse`, and at `rear-arch-4` (`k = 1.0`) `self.roof_height` | 6 knots in 3 sections | `greenhouse` is a `derive` equal to `self.roof_height − 920[mm]` | REQ-032, as for `arch_leg` |
| An added knot `crown`, 0.1 mm from the centre plane at the top's height, between `top-centre` and `top-edge` | the 5 rear arch sections | the knot lies on the level top, whose two neighbours have the same height, under the bounded joint; the surface keeps its place | REQ-006: the rear window is a loft opening of `RearQuarter`, which cannot start at the first knot (the mirror's boundary); every section of a loft has the same knots |

The sections' joints, their order, the other knots (`top-centre`, `top-edge`, `shoulder`, `side`,
`rocker`, `floor-outer`, `floor-centre`), the openings' sections and knots, and the quality are as in
C281. ARCH-CONSTRUCTION.md's guarantee for C281 (the legs keep at least `arch_minimum_clearance` from
the nominal tire for every crown clearance at or above it) therefore holds unchanged.

## Preparation effort

Recorded apart from the sessions' times, tool calls and tokens. All times are on 2026-12-04 (UTC).
They come from the commits and the host's runs.

| Interval | Prepared item | Work |
| --- | --- | --- |
| about 00:10 to 01:10 | the generator of the exterior: the five panels, glazing, lamps, closure strips and the wheel variant | the division into panels and its counts on the engineering copy, the shared boundaries, the windows as loft openings, the lamps (commit `ff47730e`) |
| about 01:10 to 01:14 | the closure strip | the controlled probes of the slot's two candidates, about 4 min of renders (commit `09898082`) |
| about 01:20 to 01:45 | the starting project and the instantiate plan | the early measures through 14 `instantiate` actions, each about 10 to 20 s; the variant's dish depth corrected after the replacement was refused (commit `50c92412`) |
| about 01:50 to 02:10 | this record | the creation through the interface and the comparison of the arches |

The non-car project's effort is in [NONCAR-TASK.md](NONCAR-TASK.md).
