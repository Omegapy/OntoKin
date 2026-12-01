# Design targets of the compact car (C277)

Proposed dimensions of an original compact passenger car, exterior only, kept from RH2
([Unreal approval and the four answers](../../../docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md)).
They are proposals for an original design, not measurements of a production vehicle, and no
record compares them with one.

- `targets.ok` is the module `ontokin.compact-car-targets` 0.1.0 with the class
  `CompactCarTargets`: eight targets as named parameters with units, and the tire designation
  205/55 R16 as its section width, aspect ratio and rim diameter in inches.
- Two declared dependencies are derived values with no authored literal:
  `tire_nominal_diameter = rim_diameter + 2 × tire_section_width × tire_aspect_ratio`, which
  evaluates to `16 × 25.4 + 2 × 205 × 0.55 = 631.9 mm`, and
  `overall_length = wheelbase + front_overhang + rear_overhang = 4,300 mm`. The nominal diameter
  is a calculated value, not a loaded rolling diameter.
- `main.ok` authors every input in one object, so each can be inspected and edited through the
  concise interface; `bundle.json` is built from the two files by
  `docs/engineering/stage2-geometry-c277/specimens/bundles.py`.

| Target | Value | In the source |
| --- | --- | --- |
| Overall length | 4,300 mm | derived: `overall_length` |
| Body width, excluding mirrors | 1,800 mm | `body_width` |
| Overall height | 1,450 mm | `overall_height` |
| Wheelbase | 2,600 mm | `wheelbase` |
| Front and rear track | 1,550 mm | `front_track`, `rear_track` |
| Front and rear overhang | 850 mm each | `front_overhang`, `rear_overhang` |
| Nominal ground clearance | 140 mm | `ground_clearance` |
| Nominal tire | 205/55 R16; nominal diameter 631.9 mm | `tire_section_width`, `tire_aspect_ratio`, `rim_diameter_inches`; derived `tire_nominal_diameter` |
