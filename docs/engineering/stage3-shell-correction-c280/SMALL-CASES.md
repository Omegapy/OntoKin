# C280 focused cases: which across-section construction is taken, and why

Recorded on 2026-12-02 (America/Denver) by TASK-009, under DEC-006 and DEC-007, before the
specification's text and before any product code of the option (REQ-006, REQ-012). The cases are the
committed data of [tests/parametric_section_cases.py](../../../tests/parametric_section_cases.py), written
and committed (`b0a1cdb3`) before any candidate was evaluated on them, with what each case judges. The
evaluation is [checks/candidate_rules.py](checks/candidate_rules.py), which imports nothing of
`ontokin/`: the profile rule of the specification's sections 4.1 and 4.6, every across-section rule and
every measure are written there. Its compact record is [evidence/SMALL-CASES.json](evidence/SMALL-CASES.json);
the full detail (SHA-256 `83453fd60df76f788053203788aa8c30dbb8a029727a07f2cc1663dc0d5004f0`) stays
outside Git under the scope's output directory, `small-cases/candidates.json`, and the script writes it
again.

    .venv/bin/python -I -B docs/engineering/stage3-shell-correction-c280/checks/candidate_rules.py \
        --output DIR/candidates.json --evidence docs/engineering/stage3-shell-correction-c280/evidence/SMALL-CASES.json

## The cases

| # | Case | What it judges |
| --- | --- | --- |
| 1 | `sloping-beside-flat-run` | a top rising 0.1 m per section beside a foot that leaves a level run at s2 |
| 2 | `extremum-and-level-roof` | a level roof over s2 to s4, a dip at s5 and a peak at s6 |
| 3 | `adjoining-patches` | a rising knot `mid` whose lower neighbour moves up and down, so the heights of mid's handles change unlike mid's own; the two patches meeting along mid's iso-curve |
| 4 | `unequal-spacing-and-end` | stations 0, 0.12, 0.30, 0.95, 1.60 m and a closing end at the half gap of a 0.5 mm slot, mirrored about x = 0 |
| 5 | `non-car-cover` | an instrument cover: an arch-shaped profile whose crown rises while its shoulders are level and then rise |
| control | `rh4-example` | RH4's example: heights [0, 1, 2] beside [0, 0, 0.1] |

## The rules evaluated

`smooth` (section 4.3), `bounded` (section 4.6, one factor per coordinate for the whole section) and
`pointwise` (each control point limited on its own) are the known forms and serve as controls.
`knot-group` is DEC-006's candidate (a), one factor per coordinate for each knot and its adjacent handles.
`constrained` is DEC-006's candidate (b). For each knot, coordinate and interior section that names the
option, with the smooth rule's tangents S of the knot P and of its handle offset e (the handles are
P + e and P − e), and the intervals I of section 4.6 for the knot and each handle:

1. the knot's tangent T_P is the value closest to S_P in I_P ∩ [(a₊ + a₋)/2, (b₊ + b₋)/2], where
   [a₊, b₊] and [a₋, b₋] are the handles' intervals;
2. the change of the offset T_e is the value closest to S_e for which T_P + T_e lies in the outgoing
   handle's interval and T_P − T_e in the incoming one's.

Each interval contains zero, so both steps always have a value. A knot with one handle (the first or
last of the profile) and a `sharp` knot, which asks for no continuity across it, have the knot and each
handle limited on their own intervals. End sections were evaluated with `one-sided` (section 4.3) and
`square` (DEC-007: the one-sided tangent with its station component set to zero).

## Results

O1 and O2 are the rows of DEC-009, judged on the knots that each case names; C1 is the largest angle
between the normals of the two patches that meet along an interior knot's iso-curve (0.01°, row T8);
range is the largest distance of a column's Bézier control point outside the range of its span's two end
values; level is the largest departure of a declared level run.

| Case | smooth | bounded | pointwise | knot-group | constrained |
| --- | --- | --- | --- | --- | --- |
| 1 | range 16.7 mm, level 7.4 mm | **O1 fails**: top-centre, top-edge at s2 (tangent 0) | passes | passes | passes |
| 2 | O2 fails; range 33.3 mm, roof 14.8 mm above its level | passes | passes | passes | passes |
| 3 | range 22.2 mm | O1 fails: mid at s1, s2, s3 | **C1 fails: 4.03°** | O1 fails: mid at s1, s2, s3 | O1 fails: mid at s1, s2 only (see the limit) |
| 4 | O2 fails; range 83.3 mm | O1 fails at 7 knot-sections | passes | O1 fails: side at tail | passes |
| 5 | range 0.83 mm | O1 fails: crown at s2 | C1 fails: 0.87° | passes | passes |
| RH4 | tangent 1.0 | **tangent 0.0** | 1.0 | 1.0 | 1.0 |

On every case the constrained rule gives C1 within 1.8 × 10⁻⁶° (the evaluation's sampling), the across-
section derivatives of the two spans that meet at a section equal to within 1.4 × 10⁻¹⁵, no control point
outside its span's range, and every declared level run exactly level.

Case 4's closing end: with `one-sided` the normals of the two halves differ by 27° along the end
section; with `square` they agree exactly (0°), no normal is undefined, the closing span's control-point
columns are monotone in each coordinate and the normal's component along the outward direction keeps
its sign. The smallest normal length along the end, 9 × 10⁻⁷ m², is at the 0.25 mm crown segment of the
thin end profile.

## Decision

**The constrained knot construction, DEC-006's candidate (b), is taken, with the square end of DEC-007.**
Candidate (a) was tried first, as DEC-006 orders, and does not meet REQ-007: it still flattens a sloping
knot line through one of its handles, `side` at `tail` in case 4 and `mid` at s3 in case 3, where only
one handle is at an extreme. Candidate (b) keeps the slope in both places and meets every judged item
except the one below, which no construction under DEC-006's constraints can meet.

## The limit, stated for the specification

In case 3, at s1 and s2, both handles of `mid` are at a local extreme of their height while `mid` itself
rises. Section 4.6's limit then gives each handle a zero tangent in y. Continuity along mid's iso-curve
needs the handles to stay P ± e at every across-section control point, so their tangents sum to twice
the knot's: T_P = (T₊ + T₋)/2 = 0. A construction that keeps both the shared limit (which carries the
range guarantee) and that continuity therefore cannot give `mid` a tangent there; it is a property of the
constraints, not of the formula. The record keeps the failing item as committed. The specification
states this limit (REQ-007's last acceptance line), and row O1 judges every knot of the corrected
shell, so if the limit occurs on the shell it is found there and handled under REQ-036.

## Why the construction keeps its guarantees

- **Continuity across sections.** Each control point keeps one across-section tangent at each section,
  used by both spans that meet there.
- **Continuity along a knot's iso-curve.** At a `smooth` or `bounded` knot the incoming and outgoing
  handles are P ∓ e and P ± e at every section. With T for the handles set to T_P ± T_e, every
  across-section control point of the two handle rows is the knot row's point ± the offset row's point,
  so the derivatives of the two patches across the iso-curve are 3e on both sides at every station.
- **Bounds.** Every control point's tangent lies in its own interval of section 4.6, which is the
  condition from which section 4.6 derives the range guarantee and level runs; they therefore hold as for
  `bounded`.
- **What section 4.6 gives for `bounded` and the option does not.** The profile between two sections is
  no longer the sections' profiles moved by one factor per coordinate, because different knots take
  different tangents. A knot's tangent may be reduced, and in the limit above set to zero, by its own
  handles, but no longer by an unrelated knot.

## The cases in the product (TASK-014, TASK-016)

Recorded on 2026-12-02 after the option's product code (TASK-013) and before any commit of the corrected
whole-shell geometry. Each case was compiled with its interior sections naming `"knotwise"` (case 4's end
section naming `"square"`), delivered by the product and judged by the three independent checkers, none of
which imports `ontokin/`. The tests are
[tests/test_parametric_section_option.py](../../../tests/test_parametric_section_option.py); the record is
[evidence/FOCUSED-CASES.json](evidence/FOCUSED-CASES.json), written by
[checks/focused_cases.py](checks/focused_cases.py); the GLBs and sidecars stay outside Git under the scope's
output directory, `focused-cases/`.

    .venv/bin/python -B docs/engineering/stage3-shell-correction-c280/checks/focused_cases.py \
        --work DIR/focused-cases --output docs/engineering/stage3-shell-correction-c280/evidence/FOCUSED-CASES.json

| Case | Contract | Quality | Bound (T2) | Sampled observation | Vertices vs independent (T6) | O1 | Closure |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 sloping beside a flat run | 0.4 | 48 × 48 | 0.24 mm | 0.15 mm | 0.0 | passes | — |
| 2 extremum and level roof | 0.4 | 48 × 48 | 0.39 mm | 0.17 mm | 0.0 | passes | — |
| 3 adjoining patches | 0.4 | 48 × 48 | 0.54 mm | 0.10 mm | 0.0 | `mid` at s1, s2 (the stated limit) | — |
| 4 unequal spacing and end | 0.4 | 48 × 48 | 0.37 mm | 0.08 mm | 0.0 | passes | G1, G2, SI pass |
| 5 non-car cover | 0.4 | 16 × 16 | 0.09 mm | 0.05 mm | 0.0 | passes | — |
| RH4's example | 0.4 | 48 × 48 | 0.15 mm | 0.08 mm | 0.0 | passes | — |

Every GLB passes the container check and the normal check (rows T8 and T9), every declared level run is
exactly level, and the product's tangents equal the independent tool's exactly: the delivered vertices
depart from the independent evaluation of the specified surface by 0.0 m. RH4's example keeps a vertical
tangent of 1.0 at the middle section under `knotwise`, where `bounded` gives 0.0. The known failing forms
stay controls: `bounded` flattens case 1, and pointwise limiting breaks continuity on case 3 (4.03°), as
the independent evaluation above records.

**Quality.** At the quality of TASK-009's evaluation, 16 × 16, the bounds of cases 1 to 4 and RH4's
example exceed row T2's 1.0 mm (their spans are up to 1 m long and their columns turn sharply). The
quality is a setting of the source, chosen so that T2 holds (C277's S1), so these cases are delivered at
48 × 48; the cover stays at 16 × 16. The change of the cases' quality alters no value of the independent
evaluation: `evidence/SMALL-CASES.json` was written again and is byte-identical.

**The mesh bound (TASK-016).** A loft of the option remains a piecewise bicubic Bézier patch net
(DECLARATION §5). `tools/parametric_deviation_bound.py` builds its net with its own code; the test
compares that net with the net of the independent shape evaluation (`tools/parametric_shape_check.py`) at
every control point, within 1 × 10⁻¹²; on C279's judged shell the changed checker's bounds equal the base
revision's checker's.
A control at 4 × 4 has a bound above 1.0 mm and fails. The sampled observation is an observation, not
the bound.

## The new tests on the old code

Each new test was run first on the base revision's code (`423be7ac`, in a temporary detached worktree,
removed afterwards), with the new test files copied in:

- `tests/test_parametric_section_option.py`: 10 of 15 fail there, as expected. The old product refuses
  `"knotwise"` and `"square"` with `OKL-E-PARAMETRIC-SECTION`, so no case compiles; it has no
  `apply_section_joints`; and the old checkers refuse a 0.4 sidecar ("expected sidecar contract 0.2 or
  0.3"). The 5 that pass there test behaviour the base already has: the refusal of an unknown joint, of
  `square` on an interior section (refused there for being unknown), and of a knot naming a section joint;
  the 0.3 and 0.2 contracts of documents that name no new value; and the failing forms of
  `candidate_rules.py`, which needs no product code.
- `tests/test_parametric_shape_check.py` (TASK-012): all 11 new tests fail on the old tool, which has no
  rows O1, O2, G1, G2 or SI and refuses 0.4; its 7 old tests pass.

## The non-car example (TASK-017)

[examples/authoring/section-option-cover](../../../examples/authoring/section-option-cover/main.ok) is a
small instrument cover, no part of the car: an open arch-shaped profile from one foot over the crown to the
other, lofted through five sections, whose three inner sections name `"knotwise"`. The crown rises 5 mm per
50 mm section; the shoulders stay level over the first three sections and then rise. A scripted client
delivered it through the production MCP adapter (`python -m ontokin.authoring serve`), no model, at the
commit that added it (`cc568fb0`); the record is
[evidence/SECTION-OPTION-COVER.json](evidence/SECTION-OPTION-COVER.json), written by
[checks/section_option_cover.py](checks/section_option_cover.py). The sidecar is
`ontokin.semantic-export/0.4` and its recipe names `knotwise` on s1 to s3. The GLB passes the container
and normal checks; the bound is 0.09 mm at 16 × 16 (sampled observation 0.05 mm); O1 holds at every
inner section (smallest ratio 1.0), O2 holds and both shoulders' level runs are exact. The same sidecar
with its inner sections naming `bounded`, judged by the shape check alone, fails O1 at the crown at s2,
where the shoulders' run ends: the flattening that the option removes. No name of the car's classes,
components or parameters occurs in the example.
