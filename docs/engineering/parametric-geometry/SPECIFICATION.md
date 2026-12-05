# Parametric geometry: profile `parametric-0.1`

Status: **experimental**, C277 (stage 2 of the direction of 2026-11-30). Committed on 2026-11-30
(America/Denver) before the first specimen is judged. A correction is a dated entry under
"Changes" with its reason; the tolerance table of
[C277's requirements](../../workflow/tasks/C277/REQUIREMENTS.md#tolerances-req-013-dec-009) is
never loosened through it. The entry boundary and the identifiers are fixed in
[ENTRY-BOUNDARY.md](ENTRY-BOUNDARY.md); the bound's derivation is in
[DEVIATION-BOUND.md](DEVIATION-BOUND.md).

## 1. What the profile is

`parametric-0.1` is construction-0.1 (language 0.2) plus the constructors of section 3. A source
unit enters it only by naming it:

```text
ontokin "0.2";
module Wheel @ "wheel";
profile "parametric-0.1";
```

Classes, parameters, derived values (`derive`), parts, keyed parts, sites, follows, joints,
methods, functions and scenes keep their construction-0.1 meaning. The constructors of section 3
resolve only inside a unit that names `parametric-0.1`, and they are evaluated, materialized and
delivered only when the entry unit names it too; a construction-0.1 entry that reaches one
through an imported class is refused with `OKL-E-CAPABILITY-UNSUPPORTED`.

**Authority.** The curve or surface that the source denotes (section 4) is authoritative. A
delivered mesh approximates it at a declared tessellation quality (section 5). The quality is set
by the integer arguments of `revolve` and `loft` in the source; changing it changes the source
text and the revision, but not the curve or surface that the source denotes, and no identity,
name or path depends on it.

**Units and frames.** Lengths are in the language's canonical metre after unit conversion
(`mm` is allowed). Every geometry is expressed in the local frame of the object that owns it: a
right-handed frame with axes X, Y, Z. A profile lies in that frame's XY plane. `revolve` turns a
profile about the local +Y axis. `loft` places each section's profile in the plane `z = station`.
The object's placement and follows position that frame in the world as in construction-0.1.

## 2. Values

| Type | Made by | Holds | Storable in a parameter |
| --- | --- | --- | --- |
| `Knot` | `knot(...)` | a name, a point in the profile plane, a joint kind | no |
| `CubicProfile` | `cubic_profile(...)` | a closure and an ordered list of knots | no |
| `Section` | `section(...)` | a name, a station and a profile | no |
| `Opening` | `opening(...)` | a name and four bounding names | no |
| `Material` | `material(...)` | a name, a base color, a metallic and a roughness factor | no |
| `Geometry` | `revolve(...)`, `section_loft(...)`, `mirror(...)` | an evaluated, validated recipe | as in construction-0.1, through `geometry = ...` |

The new values are written inline in a `geometry = ...` expression. Dimensions that a client edits
are ordinary `Length`, `Real`, `Int` and `Color` parameters whose authored literals the
expressions use, so an edit is the existing edit of an authored literal.

## 3. Constructors

Arguments are positional. A name is a string of 1 to 64 characters from `a-z`, `0-9` and `-`,
starting with a letter. All counts below are inclusive.

| Constructor | Parameters | Limits | Diagnostics |
| --- | --- | --- | --- |
| `knot(name, position, joint)` | `String`, `Vec3<Length>`, `String` | `position` has `z = 0`; `abs(x)`, `abs(y)` at most 8 m; `joint` is `"smooth"`, `"sharp"` or `"bounded"` (section 4.6) | `OKL-E-PARAMETRIC-KNOT` |
| `cubic_profile(closure, k1, k2, ...)` | `String`, then `Knot` arguments in order | `closure` is `"open"` (2 to 64 knots) or `"closed"` (3 to 64 knots); names unique; consecutive knots at least 0.1 mm apart (and the last from the first when closed) | `OKL-E-PARAMETRIC-PROFILE` |
| `section(name, station, profile[, joint])` | `String`, `Length`, `CubicProfile`, optionally `String` | `abs(station)` at most 8 m; `joint` is `"smooth"` (the default), `"bounded"` (section 4.6), `"knotwise"` or `"square"` (section 4.7); `"square"` only on a loft's first or last section | `OKL-E-PARAMETRIC-SECTION` |
| `opening(name, first_section, last_section, first_knot, last_knot)` | five `String` | names of a loft's sections and knots, see section 4.3 | `OKL-E-PARAMETRIC-OPENING` |
| `material(name, base_color, metallic, roughness)` | `String`, `Color`, `Real`, `Real` | `metallic` and `roughness` in [0, 1]; color components in [0, 1]; alpha is 1 (opaque) | `OKL-E-PARAMETRIC-MATERIAL` |
| `revolve(name, kind, profile, angular_steps, segment_divisions, material)` | `String`, `String`, `CubicProfile`, `Int`, `Int`, `Material` | `kind` is `"closed_solid"` (closed profile) or `"open_surface"` (open profile); every knot has `x` at least 1 mm; `angular_steps` 8 to 512; `segment_divisions` 1 to 64 | `OKL-E-PARAMETRIC-REVOLVE`, `OKL-E-PARAMETRIC-KIND`, `OKL-E-PARAMETRIC-QUALITY`, `OKL-E-PARAMETRIC-VALIDITY` |
| `section_loft(name, kind, caps, segment_divisions, section_divisions, material, s1, s2, ..., o1, ...)` | `String`, `String`, `String`, `Int`, `Int`, `Material`, then 2 to 32 `Section` arguments followed by 0 to 8 `Opening` arguments | `kind` is `"closed_solid"` or `"open_surface"`; `caps` is `"none"`, `"first"`, `"last"` or `"both"`; divisions 1 to 64 each; see section 4.3 | `OKL-E-PARAMETRIC-LOFT`, `-SECTION`, `-OPENING`, `-KIND`, `-QUALITY`, `-VALIDITY` |
| `mirror(name, geometry, plane, boundary, join)` | `String`, `Geometry` (a `section_loft`), `String`, `String`, `String` | `plane` is `"yz"`, `"xz"` or `"xy"` (through the local origin); `boundary` names an outer boundary of the loft that lies in the plane; `join` is `"smooth"` or `"sharp"` | `OKL-E-PARAMETRIC-MIRROR` |

A wrong argument count or type is `OKL-E-TYPE`. A geometry whose delivered mesh would pass
200,000 triangles, or a scene whose parametric meshes together would pass 2,000,000 triangles,
is refused with `OKL-E-RESOURCE` before any vertex is computed. A source cannot make any
operation produce an unbounded number of segments, sections, openings or triangles: every count
that sizes a mesh is bounded above.

## 4. What the constructors denote

### 4.1 The piecewise cubic profile

Let the knots be `P0 ... Pn-1` in argument order (`n` knots). An open profile has the segments
`Pi -> Pi+1` for `i = 0 ... n-2`; a closed profile also has `Pn-1 -> P0`, and its indices are
taken modulo `n`.

Each knot has an incoming and an outgoing tangent:

- a **smooth** knot with neighbours on both sides has `Tin = Tout = (Pi+1 - Pi-1) / 2`;
- a **sharp** knot has `Tin = Pi - Pi-1` and `Tout = Pi+1 - Pi`;
- the first knot of an open profile has `Tout = P1 - P0`, and the last has `Tin = Pn-1 - Pn-2`,
  whatever their joint.

Segment `i` is the cubic Bézier curve with control points

```text
B0 = Pi,   B1 = Pi + Tout(i) / 3,   B2 = Pi+1 - Tin(i+1) / 3,   B3 = Pi+1
```

over the parameter `t` in [0, 1]. The curve passes through every knot. At a smooth knot it is
continuous with its first derivative; at a sharp knot only with its position. A segment between
two sharp knots is the straight line between them.

### 4.2 Revolution

`revolve` denotes the surface `S(t, θ) = (x(t) cos θ, y(t), -x(t) sin θ)` for each profile
segment `(x(t), y(t))` and `θ` in [0, 2π): the profile turned once about the local +Y axis.
Every knot has `x ≥ 1 mm`, so every control point does, and by the convex-hull property the
curve never reaches the axis.

- `kind = "closed_solid"` requires a closed profile. The surface bounds a solid ring (a solid of
  genus 1, like a tire or a wheel with a bore). Its **positive thickness and absence of
  self-intersection** are established by two checks: the sampled profile polygon at the declared
  quality is simple, and its smallest distance between non-adjacent edges exceeds twice the
  profile's stated chord bound, so the curve itself is simple and encloses an area; and
  `x ≥ 1 mm` keeps the revolved copies of the profile disjoint.
- `kind = "open_surface"` requires an open profile. Its free boundaries are the two circles of
  its first and last knots, named by those knots.

The seam is the half-plane `θ = 0`. It is delivered with duplicated vertices of identical
positions; the closure check of section 6 welds exactly equal positions.

### 4.3 Section loft (`section_loft`)

The sections are given in strictly increasing station order. All their profiles have the same
closure, the same number of knots, the same knot names in the same order and the same joint
kinds; knot `k` of every section lies on the iso-curve named by knot `k`'s name. Let `Cs(u)` be
section `s`'s profile, placed at `z = station(s)`, with `u` running over its segments as in 4.1.
Across the sections the surface interpolates `Cs(u)` with the same cubic rule as 4.1 applied to
the sections in order, every section treated as smooth: interior section tangents are
`(Cs+1 - Cs-1) / 2`, and the first and last sections use one-sided tangents. With two sections
the loft is ruled. Because the rule is linear in its data, the surface is exactly the piecewise
bicubic Bézier patch net obtained by applying the across-section rule to the sections' Bézier
control points (DEVIATION-BOUND.md, section 3).

- **Caps.** With a closed profile, `caps` adds the flat region bounded by the first or the last
  section's curve, or both. A cap requires that the section's sampled curve is star-shaped with
  respect to its centroid (checked; `OKL-E-PARAMETRIC-VALIDITY` otherwise). The edge between a
  cap and the side surface is a sharp edge, and it is the **named shared boundary** with the
  section's name: both surfaces use the same sampled positions.
- **Openings.** An opening removes the cells whose section span lies between `first_section`
  and `last_section` and whose knot span lies between `first_knot` and `last_knot`, with
  `first < last` in both orders; for a closed profile the knot span does not wrap. An opening
  touches no outer boundary: neither the first or last section, nor, for an open profile, the
  first or last knot. Two openings are separated by at least one section span or knot span in
  both directions. The opening's boundary is a closed loop of four named surface curves:
  `NAME:first_section`, `NAME:last_section`, `NAME:first_knot`, `NAME:last_knot`. No trimming of
  arbitrary curves exists.
- `kind = "closed_solid"` requires a closed profile, `caps = "both"` and no opening.
  `kind = "open_surface"` is any other combination; its free boundaries are exactly its named
  outer boundaries (the first and last section without a cap, the first and last knot of an
  open profile) and its openings' loops.

The seam of a closed profile is the iso-curve of its first knot, delivered with duplicated
vertices of identical positions.

**An opening at the first knot of a closed profile (C283).** For a closed profile the opening's
knot span may begin at the first knot (`first_knot` is knot 0), as the rule above admits. The cells
on the opening's side of the seam are then removed over the opening's section spans. Along those
spans no seam is delivered: the iso-curve of the first knot is a free boundary there, carried by
the remaining patch on the profile's last segment, and it is the opening's curve
`NAME:first_knot`. The curve `NAME:seam` holds the duplicated vertices of the section spans where
both sides of the seam exist. Such an opening is valid. The surface, the opening's four curves and
its free boundary are the same, within the tolerance of the tessellation's positions, in every
cyclic order of a closed profile's knots that the rule above admits; only the place of `NAME:seam`
follows the first knot.

### 4.4 Mirror

`mirror` denotes the union of a loft and its reflection in the plane: `"yz"` reflects `x`,
`"xz"` reflects `y`, `"xy"` reflects `z`. The named `boundary` is an outer boundary of the loft
(its first or last section without a cap, or its first or last knot of an open profile) whose
every control point lies in the plane; it becomes the **named shared boundary** of the two
halves, which use the same sampled positions along it. The reflected half has its winding
reversed so that both halves face the same side. `join = "smooth"` declares the boundary inside
a smooth region and `"sharp"` declares a crease; the normal check of section 6 judges the
declaration.

### 4.5 Smooth regions and sharp edges

A region is smooth except across its declared sharp edges: the iso-curves of sharp knots
(revolution circles and loft curves), the cap boundaries, and a mirror boundary declared
`"sharp"`. Vertex normals are the analytic surface normals `Su × Sv`, normalized, not averages of
triangle normals. For a closed profile they point away from the area that the profile encloses
(outward); for an open profile they point along `+Su × +Sv`, with `u` along the profile and `v`
across the sections or around the axis. A loft cap's normal points away from the loft (`-Z` at the
first section, `+Z` at the last); a reflected half carries the reflected normals. A vertex on a
sharp edge is duplicated, once for each side, with that side's one-sided normal. A region of an
open surface is delivered with a double-sided material, so that it shows from both sides.

**Names.** A loft's or a revolution's side region carries the geometry's name; a cap is
`NAME:cap-first` or `NAME:cap-last`; a reflected region adds `:mirror`; the seam of a closed
profile is the curve `NAME:seam`. The constructor names of section 3 are reserved inside a unit
of this profile.

### 4.6 The bounded joint (C279)

Added on 2026-12-01 (America/Denver) by C279, before its implementation
([compatibility decision](../stage3-first-shell-c279/COMPATIBILITY.md),
[the recorded evaluation](../stage3-first-shell-c279/BODY-SECTION.md)). A source that does not name it
denotes exactly the curve and surface of sections 4.1 and 4.3.

**Where it is named.** A knot's joint may be `"bounded"`. A section takes an optional fourth argument,
its joint: `section(name, station, profile, joint)` with `joint` either `"smooth"` (the default, the
rule of section 4.3) or `"bounded"`. As with the other joints, every section of a loft has the same
knot joints, while each section names its own joint.

**The rule for a knot.** Let `T = (P[i+1] − P[i−1]) / 2` be the smooth rule's tangent at the knot
(section 4.1), `d0 = P[i] − P[i−1]` and `d1 = P[i+1] − P[i]`. Each coordinate `c` of the profile
plane (x, y) is limited on its own:

```text
T'[c] = 0                                                  when d0[c] · d1[c] ≤ 0
T'[c] = sign(d1[c]) · min(|T[c]|, 3 |d0[c]|, 3 |d1[c]|)    otherwise
```

**The rule for a section.** At an interior bounded section `s`, every Bézier control point `C` of the
section's profile has the across-section tangent `T = (C[s+1] − C[s−1]) / 2` of section 4.3. Each
coordinate `c` (x, y, z) of every such tangent is multiplied by one factor `f[c]`, which is common to
all the control points of the section:

- `f[c]` is the largest value in [0, 1] for which every control point's scaled tangent meets the
  knot rule's limit in that coordinate;
- `f[c] = 0` when the coordinate of any control point is at a local extreme there, that is, when
  `d0[c] · d1[c] ≤ 0` while `T[c] ≠ 0`.

The factor is common so that the section's profile keeps its shape between sections: limiting each
control point on its own would break the continuity of the first derivative along the knots'
iso-curves.

In both rules the incoming and the outgoing tangent are equal, so the curve or surface keeps a
continuous first derivative there. A bounded knot is a smooth knot for the declaration of sharp edges,
the normal check (section 6) and the delivery (section 8). The end knots of an open profile and the
first and last sections keep their one-sided tangents. A bounded knot that is at an extreme in both
coordinates at once has a zero tangent, which makes the surface degenerate there; the validity check
refuses such a surface (`OKL-E-PARAMETRIC-VALIDITY`), so a source avoids that placement.

**What it guarantees.** The Bézier control points of a segment lie within the range of its two end
points, coordinate by coordinate, when each end of the segment is a bounded knot or section, a sharp
knot, or an end of an open profile or of a loft. So does the segment itself, by the convex-hull
property. A level run therefore stays level, and no point passes the extreme of its two neighbouring
knots or sections. On a patch whose four sides meet that condition, the surface stays within the
range of the control points of its two bounding sections' profiles. Under a bounded across-section
rule, the station coordinate also stays between consecutive stations.

**Limits and diagnostics.** A joint other than `"smooth"`, `"sharp"` or `"bounded"` keeps
`OKL-E-PARAMETRIC-KNOT`. A section joint other than `"smooth"` or `"bounded"` is
`OKL-E-PARAMETRIC-SECTION`. A section with a fourth argument that is not a `String`, or with more
than four arguments, is `OKL-E-TYPE`. Nothing else changes: counts, quality limits, openings, caps,
mirrors and the tessellation budget are those of sections 3 to 5.

**Effect on the deviation bound.** The bound of DEVIATION-BOUND.md is computed from the control net
whatever the tangents, so it applies unchanged. The product and the independent checker
`tools/parametric_deviation_bound.py` each compute the limited tangents with their own code. The
independent shape evaluation `tools/parametric_shape_check.py` does the same.

**The sidecar.** A recipe that names `"bounded"` anywhere is delivered with the sidecar contract
`ontokin.semantic-export/0.3`. That contract is 0.2 with the knot joint value `"bounded"` and a
section field `"joint": "bounded"`, which is written only for a section that names it. Every other
sidecar stays `ontokin.semantic-export/0.2`, byte for byte.

### 4.7 The knotwise and square section joints (C280)

Added on 2026-12-02 (America/Denver) by C280, before its implementation
([compatibility decision](../stage3-shell-correction-c280/COMPATIBILITY.md),
[the recorded evaluation](../stage3-shell-correction-c280/SMALL-CASES.md),
[the declaration](../stage3-shell-correction-c280/DECLARATION.md)). A source that names neither value
denotes exactly the curve and surface of sections 4.1, 4.3 and 4.6 as they stand, and a section's
default joint stays `"smooth"`.

**Where it is named.** A section's optional fourth argument may be `"knotwise"` or `"square"`.
`"knotwise"` changes the across-section tangents at an interior section; named on the first or last
section it has no effect, as `"bounded"` has none there. `"square"` is allowed only on the first or the
last section of a loft; on any other section it is `OKL-E-PARAMETRIC-SECTION`. The sections of one loft
may name different joints, and each interior section applies its own rule.

**Columns and intervals.** A loft's surface is the patch net of section 4.3: every Bézier control point
of the sections' profiles (section 4.1) has a **column**, its positions `C[0] ... C[m−1]` in the m
sections. At an interior section `s`, a column's smooth tangent is `S = (C[s+1] − C[s−1]) / 2`, and in
each coordinate `c` (x, y, z) its **interval** is section 4.6's limit written as a set: with
`d0 = C[s][c] − C[s−1][c]` and `d1 = C[s+1][c] − C[s][c]`,

```text
I = [0, 0]                                         when d0 · d1 ≤ 0
I = [0, 3 min(|d0|, |d1|)]   or its negative        otherwise, with the sign of d1
```

Every interval contains zero.

**The rule at a knotwise section.** For each knot of the profile and each coordinate `c`:

- A **smooth or bounded knot with neighbours on both sides** has the outgoing handle `H+ = P + e` and
  the incoming handle `H− = P − e` (section 4.1 or 4.6, `e = Tout / 3`). With the smooth tangents
  `S_P`, `S+`, `S−` and the intervals `[a_P, b_P]`, `[a+, b+]`, `[a−, b−]` of the knot's and the
  handles' columns, the knot's tangent is settled first, then the change of the offset:

  ```text
  T_P = clamp(S_P,        max(a_P, (a+ + a−) / 2),   min(b_P, (b+ + b−) / 2))
  T_e = clamp(S+ − S_P,   max(a+ − T_P, T_P − b−),   min(b+ − T_P, T_P − a−))
  T+  = T_P + T_e,        T−  = T_P − T_e
  ```

  where `clamp(v, lo, hi)` is the value of [lo, hi] closest to v. Both ranges are never empty, because
  every interval contains zero. `T_P` is the value closest to the smooth rule's for which the knot and
  both handles can meet their limits, and `T_e` is then the closest for which they do.
- The **first or last knot of an open profile** (one handle) and a **sharp knot** (whose handles need
  no continuity across it) have the knot and each handle take `clamp(S, I)` on their own intervals.

**The rule at a square end.** At the first or last section that names `"square"`, every column takes
the one-sided tangent of section 4.3 (`C[1] − C[0]` or `C[m−1] − C[m−2]`) with its station component set
to zero. The other two components keep their values, so the tangent is not zero where the profile moves
into the end. On a loft that is mirrored in `"yz"`, the surface then meets the end section square to the
station axis: there the normal `Su × Sv` is `(0, 0, Su.x · Sv.y − Su.y · Sv.x)`, which the reflection
leaves unchanged, so the limiting normals of the two halves agree along the whole end section.

**What it guarantees.**

- *Continuity across sections.* Every control point keeps one across-section tangent at each section,
  used by both spans that meet there, so the surface keeps a continuous first derivative across every
  section, as in section 4.3.
- *Continuity along a knot's iso-curve.* At a smooth or bounded knot with two handles, every
  across-section control point of the two handle rows is the knot row's point plus or minus the offset
  row's point, so the derivatives across the knot's iso-curve of the two patches that meet there are
  equal at every station. Unlike limiting each control point on its own, the rule keeps this.
- *Bounds.* Every column's tangent lies in its own interval of section 4.6, and at a square end each
  column's first Bézier control point lies one third of the way along its chord (its station unchanged).
  The guarantee of section 4.6 therefore holds for every span whose ends are knotwise, bounded or square
  sections, or the ends of a loft: the control points of each column's span lie within the range of its
  two end values, coordinate by coordinate. A level run stays level and no point passes the extreme of
  its neighbouring sections. This does not make every column's control points monotone; the closure
  checks of a scope judge that where they need it.
- *Planar sections.* All control points of a section share its station, so their intervals and smooth
  tangents in z are equal and the rule gives them one station tangent; every curve of constant
  across-section parameter lies in a plane of constant station.
- *No unrelated knot limits a knot.* A knot's tangent depends only on its own column and its own two
  handles' columns.

**What it does not guarantee, and its limits.** The section 4.6 guarantee that the profile between two
sections keeps its shape, because one factor moves all its points, does not hold: different knots take
different tangents. A knot's tangent can still be reduced by its own handles, and when both handles of a
knot are at a local extreme of a coordinate at a section, their tangents there are zero, and continuity
along the knot's iso-curve forces the knot's tangent to zero as well (case 3 of the focused cases). No
rule that keeps both section 4.6's limit and that continuity can do better. A knot at an extreme in both
coordinates at once, or a column of a square end whose profile position does not change into the end,
gives a zero tangent; where that makes the normal undefined, the validity check refuses the surface
(`OKL-E-PARAMETRIC-VALIDITY`), so a source avoids that placement (the crown of a closing end changes height
into the end).

**Limits and diagnostics.** A section joint other than `"smooth"`, `"bounded"`, `"knotwise"` or
`"square"`, or `"square"` on an interior section, is `OKL-E-PARAMETRIC-SECTION`. Nothing else changes:
counts, quality limits, openings, caps, mirrors, validity and the tessellation budget are those of
sections 3 to 6.

**Effect on the deviation bound.** A surface of the option is still the piecewise bicubic Bézier patch
net of section 4.3, with one tangent for each column at each section, so the bound of DEVIATION-BOUND.md
applies unchanged. The product, `tools/parametric_deviation_bound.py`, `tools/verify_parametric_glb.py`
and `tools/parametric_shape_check.py` each compute the tangents with their own code.

**The sidecar.** A recipe that names `"knotwise"` or `"square"` anywhere is delivered with the sidecar
contract `ontokin.semantic-export/0.4`. That contract is 0.3 with the two section joint values, written
as a section's `"joint"` field only for a section that names one. Every other sidecar stays 0.2 or 0.3,
byte for byte.

## 5. Tessellation

- **Subdivision rule.** Each cubic segment is divided into `segment_divisions` equal parameter
  steps; each section span into `section_divisions` equal steps; a revolution into
  `angular_steps` equal angles `2π k / angular_steps`. Each grid cell gives two triangles split
  along the diagonal from its lower-left to its upper-right parameter corner. A cap is a fan from
  the section's centroid (the mean of its sampled boundary points).
- **Arithmetic.** Source values are converted once to IEEE-754 binary64; every curve and surface
  point is evaluated in binary64 by the Bernstein form, in a fixed order. Positions and normals
  are delivered as IEEE-754 binary32 little-endian, indices as unsigned 32-bit integers.
- **Order of traversal.** Objects in canonical source-path order; within a geometry, regions in
  the order side, first cap, last cap (and, for a mirror, the original half before the
  reflected one); vertices row by row along `u`, rows in increasing `v`; triangles cell by cell
  in the same order.
- **Serialization.** The GLB's JSON is written with sorted keys and no insignificant
  whitespace, padded to 4 bytes with spaces; the binary chunk with zeros. Equal source, quality
  and implementation give byte-identical GLB and sidecar files.
- **Ceilings of source evaluation.** The ordinary ceilings of 100,000 operations and 30,000 ms
  stay as they are and bound the request's source evaluation; materializing a parametric object
  charges one operation to them.
- **The tessellation budget (C277, TASK-044, REQ-029).** Tessellation and the validity check are
  asset processing with their own explicit limits for each request, separate from the operation
  ceiling, as the direction of 2026-11-30 allows for stage 2. They run at the end of object
  resolution in the request's compiler:
  - *Work:* at most 4,000,000 units for the scene, one for each vertex and each triangle that is
    tessellated and one for each vertex that the validity check reads.
  - *Triangles:* at most 2,000,000 delivered triangles for the scene, every instance counted.
  - *Memory:* the meshes that the request holds, estimated as 24 bytes for each vertex (position
    and normal, binary32) and 12 bytes for each triangle, at most 268,435,456 bytes (256 MiB).
  - *Output size:* the GLB at most 268,435,456 bytes, checked before an artifact is registered.
  - *Time and cancellation:* the request's ordinary deadline (30,000 ms by default) covers
    tessellation, which polls it and the request's cancellation at least every 4,096 units.
  A request that passes a limit fails with `OKL-E-RESOURCE`, whose details name the limit
  (`tessellation_units`, `triangles`, `tessellation_memory_bytes` or `glb_bytes`) and its value; a
  passed deadline or a cancellation ends it as for any request. **Atomic publication:** meshes exist
  only inside the request's compiler, and the GLB and the sidecar are registered only after the
  whole delivery succeeded, so a failed or cancelled request registers no artifact, presents no
  handle as ready, and leaves the accepted revision's artifacts with their bytes and states.
- **Reuse.** Within one scene, an object whose recipe equals an earlier object's recipe in every
  field except the source locations receives the same local mesh and validity result without being
  tessellated again; each such reuse is charged one unit of the tessellation budget. Every
  instance's triangles still count toward the scene's triangle limit, and the delivered GLB is the
  same as without reuse.
- **Reuse across compilations in one process (C279).** One process, such as an adapter's service,
  compiles the same revision several times for one edit: to find the edit's target, to validate
  it, to compare identities and to deliver it. It may therefore keep, in its own memory, the local
  mesh and the validity result of a recipe that it has already tessellated:
  - the key is the recipe in every field except the source locations;
  - at most 64 recipes and 2,000,000 triangles are kept, and the least recently used are dropped
    first;
  - nothing is kept on disk or shared between processes, and a failed tessellation is not kept.

  A kept recipe is charged exactly as if it were tessellated again: the same tessellation units, in
  the same steps with the same polling of the deadline and of cancellation, the same memory and the
  same validity units. Every count, limit, diagnostic and delivered byte is therefore the same as
  without it; only the time differs.

## 6. Validity (REQ-015)

Every delivered mesh is checked before it is published; a failure refuses the request with
`OKL-E-PARAMETRIC-VALIDITY`, and the accepted revision and its artifacts stay as they were.

- Every coordinate and normal component is finite, every normal has length 1 within 1e-6.
- Every triangle has an area of at least 1e-12 m² (nondegenerate).
- Winding is consistent: after exactly equal positions are welded, every edge used by two
  triangles is used once in each direction.
- A declared **closed solid** is closed: after welding, every edge is used by exactly two
  triangles, the signed volume is positive, and the welded mesh has Euler characteristic 0 for a
  ring of revolution and 2 for a capped loft.
- A declared **open surface** is not rejected for being open: after welding, its edges used by
  one triangle form exactly the loops and curves of its named outer boundaries and openings, each
  vertex of which lies on the named curve.
- Corner normals at one welded position inside a smooth region agree within 0.01° (tolerance T8),
  and across a declared sharp edge differ by more than 0.01° (T9).

## 7. Identity (REQ-016)

The identities, names and paths of objects, parts, regions, boundaries, sharp edges and
openings come from the source: object paths and element identities as in construction-0.1, and
the names given to `revolve`, `loft`, `mirror`, knots, sections and openings. No identity is
derived from a vertex or triangle index, and a change of quality, which renumbers vertices and
triangles, changes no identity.

## 8. Delivery: `ontokin.parametric-glb/0.1`

A glTF 2.0 GLB with:

- one node for each object, named by its source path, with its world translation and rotation
  at the evaluated initial state, and `extras.ontokin.element_id`;
- one mesh per object with one primitive per region, each with `POSITION`, `NORMAL` and
  indices, and one material per region whose `pbrMetallicRoughness` holds the region's base
  color, metallic and roughness factors, written as JSON numbers whose binary64 values equal the
  evaluated source values (the shortest representation that reads back to the same binary64 number),
  with `doubleSided` true for a region of an open surface; box, sphere and empty geometry of construction-0.1 are
  delivered as their existing meshes with the object's appearance color, metallic 0 and
  roughness 0.7, as the construction exporter does;
- document `extras.ontokin`: the contract, the profile, the program revision, the entry
  source's SHA-256, and for each parametric object its regions, their tessellation quality,
  their stated deviation bound in metres, its named boundaries, sharp edges, openings and shared
  boundaries (each as the region and the vertex indices that lie on it), and the number format.

The contract is static: a source of this profile that authors actions or events is refused at
delivery with `OKL-E-CAPABILITY-UNSUPPORTED`, and joints are delivered at their initial values.

**The stated bound.** The product states, for each region, the bound of DEVIATION-BOUND.md
computed from its control data and quality, plus a fixed quantization term of 1e-6 m for the
binary32 positions (coordinates are at most 8 m). The independent checker
`tools/parametric_deviation_bound.py` computes the bound again without the product's
tessellation code; its value is the one judged against 1.0 mm (tolerance T2).

## 9. Semantic sidecar: `ontokin.semantic-export/0.2`

A JSON document bound to one program revision and one GLB (by SHA-256): the profile, the units
(metre, radian), each object's path, element identity, class and world placement, and each
parametric geometry's evaluated recipe (operation, kind, knots with their names, positions and
joints, sections with stations, openings, caps, mirror plane and join, quality, material
factors), its regions and named boundaries. It records data, not meshes. A recipe that names the bounded
joint is delivered under `ontokin.semantic-export/0.3` (section 4.6), and one that names the knotwise or
square section joint under `ontokin.semantic-export/0.4` (section 4.7); every other sidecar keeps 0.2 and
its bytes. The 0.1 sidecar keeps
its contract; a request for it on a source of this profile is refused with
`OKL-E-CAPABILITY-UNSUPPORTED`.

## 10. Public identifiers added or changed

| Identifier | Status | Reason |
| --- | --- | --- |
| `parametric-0.1` | new source profile | the entry boundary (ENTRY-BOUNDARY.md) |
| `ontokin.parametric-glb/0.1` | new destination contract | `ontokin.glb/0.2` admits only empty, box and sphere geometry |
| `ontokin.semantic-export/0.2` | new sidecar version | the 0.1 admission accepts only box, sphere and empty geometry |
| `ontokin.semantic-export/0.3` | new sidecar version (C279) | only for a recipe that names the bounded joint, whose meaning a 0.2 reader does not know (section 4.6) |
| `ontokin.semantic-export/0.4` | new sidecar version (C280) | only for a recipe that names the knotwise or square section joint, whose meaning a 0.2 or 0.3 reader does not know (section 4.7) |
| `ontokin.author/0.2` | new interface version | the interface's public behavior changes (the new profile is reachable) |
| `OKL-E-PARAMETRIC-*` | new diagnostic codes | the constructors' own failures |

## 11. Supported behavior, limits and known failures

- Experimental: profile, contract and sidecar may change by versioned decisions.
- Supported: the constructors above; closed solids of revolution of genus 1; open surfaces of
  revolution; lofts with caps and cell-aligned openings; one mirror of a loft; three-factor
  opaque materials; static delivery.
- The documented material subset (C282, REQ-007). The static exterior and its prepared projects use only
  these materials, each opaque with the three factors of section 3's `material(...)`. They are values
  of a source, not built-in names: a source may write other factors within the constructor's limits,
  and a material outside this list is supported as before but is not documented as part of the
  exterior's set. The help topic `materials` of `ontokin.author/0.2` gives the same list, and
  `examples/authoring/exterior-material-set` holds one swatch of each.

  | Name | Base color | Metallic | Roughness | Use |
  | --- | --- | ---: | ---: | --- |
  | `paint` | the car's `paint` parameter (default `rgba(0.1, 0.22, 0.42, 1)`) | 0 | 0.35 | body panels, closure strips |
  | `glass` | `rgba(0.04, 0.06, 0.08, 1)` | 0 | 0.05 | glazing; opaque, no transparency |
  | `lamp-clear` | `rgba(0.92, 0.92, 0.86, 1)` | 0 | 0.1 | head lamps |
  | `lamp-red` | `rgba(0.7, 0.05, 0.04, 1)` | 0 | 0.15 | tail lamps |
  | `rubber` | `rgba(0.05, 0.05, 0.05, 1)` | 0 | 0.9 | tires |
  | `chrome` | `rgba(0.9, 0.9, 0.92, 1)` | 1 | 0.15 | wheels |

  Limits: each factor and color component lies in [0, 1] and alpha is 1, else
  `OKL-E-PARAMETRIC-MATERIAL` (section 3). There is no texture, normal map, clearcoat,
  transparency, transmission or emission; the delivered `pbrMetallicRoughness` holds exactly the
  three factors (section 8). A preview shows them under the studio's fixed lighting, not as a
  destination would.
- Not supported: Boolean operations of solids, trimming by arbitrary curves, closed thin solids,
  textures, normal maps, clearcoat, transparency, authored motion in delivery, revolutions that
  reach the axis, and a profile point outside 8 m.
- Known failures and limits found at C277's checkpoint (EXIT-DECISION.md of
  `docs/engineering/stage2-geometry-c277/`):
  - Tessellation was charged to the ordinary 100,000-operation ceiling for every instance, so the
    103-part static assembly needed about 291,834 operations and was refused. With reuse alone it
    needed 87,597, and at a quality at which every bound holds it was still refused, because
    distinct curved recipes at the specimens' quality cost most of the ceiling. Since TASK-044
    tessellation has its own budget (section 5); the ordinary ceilings are not raised.
  - The tangent rules of sections 4.1 and 4.3 overshoot next to a smooth knot or section whose
    neighbours lie at one height. On the curved panel the surface reaches 494.0 mm against a
    highest knot of 480 mm: about 5 mm across the sections and about 9 mm more along the length
    between the two window sections. It shows as waves in the silhouettes and the highlights. The
    geometry is as specified and passes its checks; explicit tangents are not supported.
  - Since C280 a source can name the knotwise section joint and the square end (section 4.7) to keep
    a sloping line's tangent beside an unrelated level region and to close a mirrored loft square on
    its plane; its limit is stated there.
  - A part's whole evaluated values can pass the interface's 16,384-byte result bound; one
    property's path is inspected instead.
  - Until C279 an edit of a scene as large as C277's 103-part static assembly passed the ordinary
    operation ceiling in the agent service's identity gate, which inspected the whole candidate
    revision again and measured every record (review 2, M1). Since C279 the parametric binding
    compares occurrence identities on compiled programs, and an edit or a construction of that
    assembly completes under the ordinary ceilings (about 78,000 counted operations on the
    reference Mac); nothing is claimed for larger assemblies.

## Changes

- **2026-11-30 (America/Denver), before any specimen was judged.** Two constructor names changed:
  `profile(...)` is `cubic_profile(...)`, because `profile` is a keyword of the language, and
  `loft(...)` is `section_loft(...)`, because `loft` is the surface-0.1 constructor and the
  compiler resolves that family's names first; a distinct name also keeps one meaning for each
  name. Section 4.5 states the orientation of normals, the double-sided material of open
  surfaces and the names of caps, reflected regions and seams exactly; nothing that a source
  denotes changed. Found by the first focused tests of TASK-015.
- **2026-11-30 (America/Denver), after the checkpoint's exit decision.** Section 11 lists the
  known failures and limits that the checkpoint found, in place of "none recorded yet". Nothing
  that a source denotes changed.
- **2026-11-30 (America/Denver), review 1 of the checkpoint (O2).** The overshoot in section 11
  was understated as "about 5 mm"; it is about 14 mm in both directions together, as measured
  with the independent checker's evaluation of the panel's declared surface.
- **2026-12-01 (America/Denver), TASK-036.** Section 8 states how material factors are written
  (as JSON numbers equal to the evaluated binary64 values) and that a region of an open surface is
  double-sided, as the exporter has done since the checkpoint; nothing that a source denotes
  changed.
- **2026-12-01 (America/Denver), TASK-044.** Section 5 adds the reuse of one tessellation for
  equal recipes within a scene, charged one unit for each reuse; section 11 records the effect.
  Delivered bytes do not change; nothing that a source denotes changed.
- **2026-12-01 (America/Denver), TASK-044, before its implementation.** Section 5 declares the
  tessellation budget and its limits: tessellation and the validity check leave the ordinary
  operation ceiling for a separate budget of explicit limits (work, triangles, memory, output size,
  the request's deadline and cancellation) with atomic publication. Measured reason: with reuse,
  the static assembly fits the ceiling only at a quality whose door bound is 1.17 mm; at any
  quality where every bound holds, distinct recipes at the specimens' quality pass it (evidence in
  OPTIMIZATION.json). Nothing that a source denotes changed.
- **2026-12-01 (America/Denver), review 2.** Section 11 records that an edit of the 103-part
  static assembly passes the operation ceiling in the service's identity gate. Every region of a
  declared open surface is now delivered double-sided as section 8 states; a capped loft with an
  opening had been delivered single-sided. Nothing that a source denotes changed.
- **2026-12-01 (America/Denver), C279.** Section 11's item on editing the 103-part static
  assembly records the repaired identity comparison of the parametric binding
  ([design note](../stage3-first-shell-c279/IDENTITY-COMPARISON.md)). Nothing that a source
  denotes changed.
- **2026-12-01 (America/Denver), C279, before its implementation.** Section 4.6 adds the bounded
  joint, for a knot and (by an optional fourth argument) for a section, on the recorded evaluation
  of the body section ([BODY-SECTION.md](../stage3-first-shell-c279/BODY-SECTION.md)) and the
  [compatibility decision](../stage3-first-shell-c279/COMPATIBILITY.md). The profile stays
  `parametric-0.1`, the delivery `ontokin.parametric-glb/0.1`. A sidecar whose recipes name the
  joint is `ontokin.semantic-export/0.3`. Nothing that an existing source denotes changed.
- **2026-12-01 (America/Denver), C279, before its implementation.** Section 5 allows a process to keep
  the meshes of recipes it has tessellated across compilations, charged exactly as without the memo.
  An interactive edit of the shell compiles one revision about six times, and tessellation is 96 % of
  each compilation (3.1 of 3.2 s for 610,660 triangles). Nothing that a source denotes, no count
  and no delivered byte changes.
- **2026-12-02 (America/Denver), C280, before its implementation.** Section 4.7 adds the section joints
  `"knotwise"` (an interior section) and `"square"` (a loft's first or last section), on the recorded
  evaluation of the focused cases ([SMALL-CASES.md](../stage3-shell-correction-c280/SMALL-CASES.md)) and
  the [compatibility decision](../stage3-shell-correction-c280/COMPATIBILITY.md). The profile stays
  `parametric-0.1`, the delivery `ontokin.parametric-glb/0.1`. A sidecar whose recipes name either value
  is `ontokin.semantic-export/0.4`. Sections 3, 9, 10 and 11 name them. Nothing that an existing source
  denotes changed.
- **2026-12-03 (America/Denver), C282 (TASK-015, REQ-007).** Section 11 lists the documented
  material subset of the static exterior with its factors and limits, as the help topic `materials`
  does. It names values that sources write; no constructor, limit or delivered byte changes, and
  nothing that a source denotes changed.
- **2026-12-04 (America/Denver), C283 (TASK-009, REQ-012, REQ-031), before its implementation.**
  Section 4.3 states what a loft delivers when an opening of a closed profile begins at its first
  knot, a case that the rule for openings already admits but whose tessellation failed inside the
  backend (`OKA-E-INTERNAL`, a `KeyError` in the seam's collection; C282's NONCAR-TASK.md). The seam
  holds only the section spans where both its sides exist, and the opening's curve `NAME:first_knot`
  bounds the rest ([design note](../stage3-geometry-repair-c283/SEAM-REPAIR.md)). Compatibility: no
  constructor, public identifier, sidecar field, limit or contract version changes; the profile
  stays `parametric-0.1`, the delivery `ontokin.parametric-glb/0.1`, and the sidecar keeps its
  version rule. Every source that was accepted before keeps its delivered bytes and its meaning,
  because the change touches only lofts that could not be tessellated before. Nothing that an
  existing source denotes changed.
