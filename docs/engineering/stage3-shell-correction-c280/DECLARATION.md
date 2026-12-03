# C280 declaration: the section option, its checks and its identifiers

The record of REQ-006 (TASK-011), dated 2026-12-02 (America/Denver). It was committed before the first
commit of product code for the option and before any commit of the corrected whole-shell geometry, with
the specification's text (section 4.7 of
[SPECIFICATION.md](../parametric-geometry/SPECIFICATION.md#47-the-knotwise-and-square-section-joints-c280)),
the [compatibility decision](COMPATIBILITY.md) and the tolerance rows of
[the task's requirements](../../workflow/tasks/C280/REQUIREMENTS.md#tolerances-req-009-req-011-req-014-dec-009).
The construction was chosen by the recorded evaluation of the focused cases,
[SMALL-CASES.md](SMALL-CASES.md), under DEC-006 and DEC-007.

## 1. The option's meaning and supported limits

The option is two values of a section's optional fourth argument:

- `"knotwise"`, on an interior section of a loft: the **constrained knot construction** (DEC-006's
  candidate b). Each knot's across-section tangent, and the change of its handle offset, are the values
  closest to the smooth rule's for which the knot and both its handles meet section 4.6's limit; the
  knot's own tangent is settled first. A sharp knot and an end knot of an open profile have their
  control points limited each on its own interval. The exact rule is in section 4.7.
- `"square"`, on the first or last section of a loft: the one-sided tangent of section 4.3 with its
  station component set to zero (DEC-007 a).

Supported: every loft of section 4.3, open or closed profiles, with or without caps, openings and a
mirror; sections of one loft may mix `"smooth"`, `"bounded"` and `"knotwise"`. Not supported: free
tangent vectors, a joint on a revolution, a welded closure, or a square joint on an interior section
(refused with `OKL-E-PARAMETRIC-SECTION`).

**Why two values.** REQ-005 asks for one named choice for a section's joint and lists anything more
with its reason. `"knotwise"` is that choice. `"square"` is added because the closing ends of the shell
must meet the centre plane smoothly (REQ-010) and no tangent rule for interior sections can change an end
section: under sections 4.3 and 4.6 an end section always takes the one-sided tangent, whose station
component tilts the two mirrored halves against each other (C279's ridge of about 14.5°; 27° on focused
case 4). DEC-007 (b), a further section close to the end, was not needed: (a) is specified soundly in
section 4.7 and passes case 4.

## 2. Its treatment of spacing, extrema, level runs, joins, end sections and degeneracy

| Situation | Treatment | Shown by |
| --- | --- | --- |
| Unequal section spacing | Each limit uses the column's own steps to the two neighbouring sections, so a short span limits only its own sections; the station coordinate takes one tangent for the whole section | case 4 (stations 0, 0.12, 0.30, 0.95, 1.60 m): O1, O2 pass |
| A genuine extremum | A column at a local extreme of a coordinate takes a zero tangent there, so the extremum is not passed | case 2 (dip at s5, peak at s6): no overshoot, O1 does not judge the extremum |
| A level run | A column whose coordinate does not change on one side takes a zero tangent, so the run stays exactly level | cases 1, 2, 4, 5: every declared run at 0.0 mm departure |
| An unrelated level region | Only the knot's own column and its handles' columns enter its rule; another knot never limits it | cases 1, 4, 5 and RH4's example: the sloping line keeps its tangent (`bounded` sets it to zero) |
| Profile-patch joins | The two handles of a smooth or bounded knot keep the form knot ± offset in every across-section control point, so the patches that meet along the knot's iso-curve have equal first derivatives there | all cases: at most 1.8 × 10⁻⁶° (row T8 is 0.01°); pointwise limiting gives 4.03° on case 3 and 0.87° on case 5 |
| Both handles of a sloping knot at an extreme | The knot's tangent is zero there: the shared limit and the continuity together force it. Stated as a limit in section 4.7 | case 3, `mid` at s1 and s2, kept as a failing item |
| End sections | `"square"` zeroes the station component of the one-sided tangent; other ends keep section 4.3's one-sided tangent. In the corrected shell only the nose's and the tail's end sections name it; the cowl and the rear joint, which are component boundaries, keep theirs (REQ-010) | case 4: the halves' normals agree exactly (27° one-sided) |
| Degeneracy | A column with a zero tangent where the normal then has no direction is refused by the validity check, as for `bounded`. At a square end the normal is `(0, 0, Su.x Sv.y − Su.y Sv.x)`: a source keeps every end knot moving into the end and gives the crown a change of height into the end. The thin end profile stays a few tenths of a millimetre off the plane (see the closure below) | case 4: no undefined normal along the end; smallest normal length 9 × 10⁻⁷ m² at the 0.25 mm crown segment |

**The closure of the corrected shell (DEC-007 a).** The nose's and the tail's end sections stay thin
profiles a quarter of a millimetre from the centre plane: every knot at the half gap of a declared slot of
0.5 mm, except the top-centre knot, which is the mirror's boundary and lies on the plane. The gap is a
named dimension of the source and is measured by G1. The slot stays an open boundary, which the end
section already is in the representation, and no record calls it welded or watertight. Where a corner of
the end profile would put a knot at an extreme in both coordinates, its neighbour stands a few
micrometres further out (case 4's 5 µm), well inside G1's 0.01 mm.

*Dated entry, 2026-12-02, after the first readiness record and before any session:* the corrected shell's
declared slot is narrowed from 0.5 mm to 0.25 mm (the half gap from a quarter to an eighth of a millimetre),
because at 0.5 mm it showed as a faint line in the fixed views; [SHELL-CORRECTION.md](SHELL-CORRECTION.md),
change 11, gives the measurement. The form of the closure (DEC-007 a), the rows and their tolerances are
unchanged.

## 3. The outline, evenness and closure checks

Their rows are committed in
[the task's requirements](../../workflow/tasks/C280/REQUIREMENTS.md#new-rows-of-this-scope):

- **O1** (outline at a section) and **O2** (evenness along a span), fraction 0.5, reported by the named
  physical regions nose, hood, windshield, roof, rear window, deck and tail;
- **G1** (closure position or gap): each end knot within 0.01 mm of the declared half gap, the gap below
  1 mm;
- **G2** (closure normals): the halves' limiting normals within 0.01° (row T8);
- the absence of self-intersection in the closing regions, by monotone control-point columns of the
  closing span and the sign of the normal's outward component at every delivered vertex of that span;
- the controls: a straight slope, a level roof, a genuine extremum and a declared crease pass; C279's
  judged shell and a tangent of a tenth of the chord slope fail.

They are implemented in `tools/parametric_shape_check.py` with its own code (TASK-012), and their results
on the controls are recorded in `evidence/CHECK-CONTROLS.json` before the corrected shell is judged.
Rows E1, E2, B1, B2, S1 and T1 to T10 stay as they were.

## 4. Public identifiers

Recorded in [COMPATIBILITY.md](COMPATIBILITY.md): `ontokin.semantic-export/0.4` is added for a document
whose recipes name either value; `parametric-0.1`, `ontokin.parametric-glb/0.1`,
`ontokin.semantic-export/0.2` and `/0.3`, `ontokin.author/0.2`, `ontokin.agent/0.2`, the store and the
diagnostic codes are kept.

## 5. How an independent evaluator reconstructs the surface and bounds the mesh error

A surface of the option **remains a piecewise bicubic Bézier patch net** with one across-section tangent
for each control point at each section (section 4.7). An independent evaluator reads the evaluated
recipe of the 0.4 sidecar (sections, stations, knots, knot joints and section joints), builds the
profiles' Bézier control points by section 4.1 and 4.6, computes the tangents of section 4.7 with its own
code, and evaluates the patches in Bernstein form. The focused cases were evaluated that way by
[checks/candidate_rules.py](checks/candidate_rules.py), and the three checkers do the same, each with
its own code. The mesh bound of
[DEVIATION-BOUND.md](../parametric-geometry/DEVIATION-BOUND.md) depends only on the control net and the
quality, so it applies unchanged. Before it is used for the option, an executed comparison (TASK-016,
DEC-022) shows that the net that `tools/parametric_deviation_bound.py` reconstructs is the net of
section 4.7: points of the checker's net against the independent shape evaluation's surface, and the
product's delivered vertices against both within row T6.

## Continuity and bounds: the argument and the executed cases

[SMALL-CASES.md](SMALL-CASES.md) gives the argument for continuity across sections, continuity along a
knot's iso-curve, the range guarantee and level runs, and records the executed cases. Section 4.7 states
the guarantee of section 4.6 that the option does not keep (the profile moved by one factor between
sections) and the limit at a knot whose two handles are both at an extreme.
