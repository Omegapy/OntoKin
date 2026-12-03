# C281 prepared starting project

Recorded on 2026-12-03 for TASK-005 and TASK-009 (REQ-009), before the first model session.

## The project

`examples/authoring/arch-corrected-shell/` is a directory of its own. Its source is written by
[`checks/shell_source.py`](checks/shell_source.py) `--starting`, and `--check` reports no
difference. It holds:

- the three reusable body components, placeable classes;
- the named dimensions of the object `car`, from `ontokin.compact-car-dimensions`;
- the four wheel and tire references at the axles.

It holds no body component.

| Item | Value |
| --- | --- |
| `bundle.json` SHA-256 | `8bd88588420449088298925695431e0b97f5105215a5322e69b0577f31f67cb8` |
| `main.ok` SHA-256 | `a4445052c9a2db48afd424b1a0c5addf9ffd31231bb17b309f37ef323bcdc085` |
| Program revision (accepted at creation through the concise interface) | `sha256:07302dad675a05f949083680b8777588fde2990df7d219ebbc4d0ed0b9d57e06` |
| Code revision of the record | `ae152ca7` (the construction commit), on `work/c281-arch-correction` |

For comparison, C280's `examples/authoring/corrected-shell` is unchanged. Its bundle SHA-256 is
`20b40314…c49c` and its program revision is `sha256:ec9939b5…ea63`.

## Every difference from `examples/authoring/corrected-shell`

The two `main.ok` files differ in 52 changed lines, all of them listed here:

| Difference | Lines | Reason |
| --- | --- | --- |
| The module's and the scene's name and key: `ArchCorrectedShell`, `arch-corrected-shell` | 1 pair each | A project of its own beside C280's, which keeps its bytes (REQ-003). |
| The header comment names C281 and its generator, and states the arch's leg placement | 3 replaced by 5 | So that the source says what it is. |
| FrontBody and RearBody each gain `public param tire_radius` (default 315.95 mm) and `public param arch_minimum_clearance` (default 20 mm) | 4 added | The legs are placed by the tire's nominal radius and the declared minimum (REQ-005). The model binds them to `car.tire_radius` and `car.arch_minimum_clearance`, as it binds every other dimension parameter. |
| In each arch, the first and last sections stand at `axle ∓ max(0.9510565162951535 * self.arch_radius, self.tire_radius + self.arch_minimum_clearance)`, and their arch knot is at `self.hub_height + 0.45 * self.arch_radius` (C280: `± 0.951… * arch_radius`, knot at `0.309… * arch_radius`) | 8 pairs | The legs keep at least `m` outside the nominal tire for every `c ≥ m` ([ARCH-CONSTRUCTION.md](ARCH-CONSTRUCTION.md)). |
| In each arch, the second and fourth sections stand at `axle ∓ 0.6499602250042121 * self.arch_radius`, and their arch knot is at `self.hub_height + 0.8625263508510763 * self.arch_radius` (C280: ±45° on `r`) | 8 pairs | The top curve stays at least as far from the tire as the legs, and outside the crown's circle (ARCH-CONSTRUCTION.md). |
| The crown's knot is written `self.hub_height + self.arch_radius` instead of `self.hub_height + 1.0 * self.arch_radius` | 2 pairs | The generator writes the five knots from one table. The value is the same. |

Nothing else differs: no other knot, section, station, joint, quality, material, dimension, wheel
reference or import. `bundle.json` differs only by carrying the new entry; its three modules are
byte-identical to C280's.

## The range of crown clearances

This range is stated in session 1's instructions and here.

- **B2 by construction.** The arch's legs keep at least `arch_minimum_clearance` from the nominal
  tire for every `arch_crown_clearance` at or above `arch_minimum_clearance`, whatever the tire. The
  smallest clearance is `max(0.951 (R + c) − R, m)`.
- **The profile.** The profile stays valid while the crown's height `2R + c` is below the side knot's
  fixed 720 mm. At the starting tire, 205/55 R16, the admitted range is therefore 20 mm to 85 mm, the
  highest value observed to be accepted.
- **The instructions.** Session 1's instructions say: "Their wheel arches keep at least the car's
  minimum arch clearance from the tires for every arch crown clearance from that minimum up to 85 mm
  with this tire."

## Readiness

The numerical checks are in
[evidence/READINESS-CHECKS.json](evidence/READINESS-CHECKS.json), at the 18 configurations of
[CONFIGURATIONS.md](CONFIGURATIONS.md). The host's visual assessment is in
[READINESS.md](READINESS.md).

## Preparation effort

All times are on 2026-12-03 (UTC).

| Interval | Work |
| --- | --- |
| About 14:24 to 14:50 | The host prepared the construction, from the baseline to the construction commit `ae152ca7`. That covers the design probes through the product (about 15 s each), the model's search and grid (about 6 s), the generator's change, and the two-configuration smoke run (about 500 s, with two workers). |
| 14:51 onward | The readiness run. READINESS.md gives its runtime. |
