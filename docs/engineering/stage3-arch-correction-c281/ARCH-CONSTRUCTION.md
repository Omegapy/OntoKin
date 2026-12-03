# C281 wheel arch construction

Design note of 2026-12-03 for TASK-004 (REQ-005 and REQ-006). It states the construction of the wheel
arch in the prepared components FrontBody and RearBody, derives the smallest clearance between the
arch and the nominal tire, and states the range it holds for. The generator is
[`checks/shell_source.py`](checks/shell_source.py) (`arch_stations`). The readiness run measures the
prediction at every configuration of [CONFIGURATIONS.md](CONFIGURATIONS.md).

## Notation

All of these are named dimensions of the car. FrontBody and RearBody now bind them all.

| Symbol | Meaning | Parameter |
| --- | --- | --- |
| `R` | nominal tire radius, which is also the hub height | `tire_radius`, `hub_height` |
| `c` | the arch's clearance at the crown | `arch_crown_clearance` (used only through `arch_radius`) |
| `m` | the declared minimum clearance | `arch_minimum_clearance` |
| `r` | arch radius, `R + c` | `arch_radius` |
| `g` | ground clearance, 140 mm | `ground_clearance` |
| `s` | `sin 72° = 0.9510565…` | `LEG_SINE` in the generator |

Positions are given in the side plane (station `z`, height `y`), relative to the axle at hub height.

## The construction

The arch is the opening between the knots `arch` and `floor-outer`, from the arch's first section to
its last. It has five sections, and C281 places them as follows:

| Section | Station from the axle | Arch knot height above the hub |
| --- | --- | --- |
| first and last (the legs) | `∓ d`, with `d = max(s r, R + m)` | `0.45 r` |
| second and fourth | `∓ 1.08 sin 37° r` | `1.08 cos 37° r` |
| third (the crown) | `0` | `r` |

Every other knot, section and station is C280's. For comparison, C280 placed its sections on the
circle of radius `r`, at ±72°, ±45° and 0°. Its legs therefore stood at `s r` whatever `R` and `m`
were, and `arch_minimum_clearance` appeared in no expression.

FrontBody and RearBody gain two parameters, `tire_radius` and `arch_minimum_clearance`, each bound
to the car's value of the same name. For a crown clearance at or above
`(R + m) / s − R` (37.33 mm at the starting tire), `d = s r`, and the first and last stations are
C280's.

## The legs: derivation

The leg of the first section is that section's profile curve from the arch knot down to
`floor-outer`. The last section's leg is its mirror image. Every point of a leg has the same station
`z = −d`, so in the side plane its distance from the axle point is

    ρ(y) = sqrt(d² + (y − R)²) ≥ d,

with equality exactly at hub height `y = R`. The leg runs from the arch knot, at `R + 0.45 r` above
the ground, down to `floor-outer` at `g`. Since `g < R < R + 0.45 r`, it passes hub height. Its
clearance from the nominal tire is therefore

    L(R, c, m) = d − R = max(s (R + c) − R, m).

**For every `c ≥ m`, `L ≥ m`.** This follows directly from the maximum. Also `L ≤ c`, because
`s r ≤ r` and `R + m ≤ R + c`. The legs therefore never stand further out than the crown.

C280's legs had `L₂₈₀ = s (R + c) − R`. At the starting tire (R = 315.95 mm) that is 3.56 mm at
c = 20 and 13.06 mm at c = 30, and 20 mm only from c = 37.33 mm upward. That was C280's B2 failure.

## The top curve

The top curve is the arch knot's iso-curve across the arch's five sections. Under the knotwise
section joint (specification sections 4.6 and 4.7), its tangent across the sections at an interior
section is the central difference of the neighbouring knots. That tangent is limited in each
coordinate: it is zero at a local extreme, and otherwise at most three times the smaller adjacent
difference. The tangent is taken in the section index, not the station, and the neighbours outside
the arch also enter it: the cowl, bumper, rear bumper and rear joint have their arch knot at a fixed
340 mm.

With C280's knots on the circle, this cubic sags inside the circle between the stations. The design
probe measured C280's top curve at 32.17 mm at c = 45 mm, 12.8 mm below the crown clearance. At
c = 20 mm a sag of that kind alone breaks B2, whatever the legs do. The probe tried the corrected
legs with C280's other knots, at c = 20 mm and the starting tire:

- with the end knot kept at `0.309 r`, the top curve came to 10.74 mm;
- with the end knot on the circle, it came to −13.39 mm.

C281's knots at 37° on `1.08 r`, with the end knots at `0.45 r`, were chosen with the model of
[`checks/arch_model.py`](checks/arch_model.py), a standard-library model of the rule above. The
record is [evidence/ARCH-MODEL.json](evidence/ARCH-MODEL.json). The model covers tire radii from
260 to 380 mm in 10 mm steps and crown clearances from 20 to 140 mm in 1 mm steps, at both arches,
with m = 20 mm:

| Over the grid | C281 | C280 |
| --- | --- | --- |
| top curve less the legs' clearance, away from the crown (`|z| > 0.2 r`) | ≥ +2.35 mm | — |
| distance from the axle less `r`, near the crown (`|z| ≤ 0.2 r`) | ≥ 0 (the crown point itself) | down to −4.58 mm |
| smallest clearance less `m` | ≥ 0, equal to 0 only at `c = m` | down to −22.5 mm |

So, in the model, the top curve stays at least as far out as the legs and outside the crown's
circle. The arch's smallest clearance is then the legs' `L`, and its highest point is the crown at
`c`.

**The model's limit.** The model applies only the knot's own limit interval. The product's knotwise
joint also respects the intervals of the knot's two profile handles. For C280's construction, the
model's top curve matches the product's measured curve in the design probe at two values:

- 32.1691 mm at c = 45 mm;
- 5.5118 mm at c = 20 mm, where the legs were at 3.5575 mm.

That agreement holds for C280's construction only. For C281's, the readiness run measures the
product at every configuration. The model is not a proof for configurations it does not cover.

**Where the design probe is kept.** The probe ran through the product, at 2,600 mm and 1,450 mm with
the starting tire. Its script and outputs are kept outside Git, in `OntoKin-local/c281/design-probe/`
beside the clone. The SHA-256 of `probe.py` is `d02b27fe…`; of `c280.txt`, `b21193e2…`; of `A.txt`,
`b367660d…`; of `B.txt`, `8791594a…`.

## Prediction checked at readiness

At every configuration, row B2's measured smallest clearance of both arches is compared with
`L(R, c, m)`, within 0.05 mm (REQ-005). The measurement uses `tools/parametric_shape_check.py`,
unchanged, on the source-defined surface: 256 points on each cubic piece of the top curve and of each
leg.

A probe of the delivered mesh reads every body vertex outboard of the tire's inner face near the
axle. A control writes the same source with the legs reverted to `s r` and must fail B2 at
c = 30 mm (REQ-006). The predicted clearance for that control is 13.07 mm.

Two configurations were run as a smoke test before the record. Both readings are outputs that are
not kept, and the readiness run measures them again:

- at c = 30 mm with the starting tire, B2 measured 20.0002 mm against the predicted 20.0, and the
  control measured 13.068 mm;
- at c = 80 mm with 195/60 R15, B2 measured 61.0347 mm against the predicted 61.0344.

## The admitted range

**B2.** By the derivation, the legs keep at least `m` for every `c ≥ m` and every `R > g`. By the
model, the top curve keeps at least `L` over its grid. The readiness run measures B2 at crown
clearances of 20, 30, 45, 60 and 80 mm, with two tires.

**The profile.** A separate upper bound comes from C280's fixed styling heights. The crown's height
above the ground, `2R + c`, must stay below the side knot at 720 mm. Above it the arch knot rises over
the side knot, the profile folds, and the product refuses the project (`OKL-E-PARAMETRIC-VALIDITY`,
an undefined surface normal). Observed on 2026-12-03:

| Tire | Crown clearance | Crown height `2R + c` | Result |
| --- | --- | --- | --- |
| 225/45 R18 | 80 mm | 739.7 mm | refused |
| 205/55 R16 | 85 mm | 716.9 mm | accepted |
| 195/60 R15 | 100 mm | 715.0 mm | accepted |

The range admitted for the model's sessions is therefore `m ≤ c` with `2R + c < 720 mm`. At the
starting tire that is 20 mm to 85 mm, the highest value observed to be accepted. The model's
instructions and PREPARED-PROJECT.md state this range. Moving the styling heights would be a change
of C280's shell outside this correction, so this scope does not do it.

**Overhangs.** The model fixes both overhangs at 850 mm, the values of every configuration. Neither
of the sessions' edits changes an overhang.
