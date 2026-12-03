# The deviation bound of `parametric-0.1` meshes

Method of REQ-014 (C277, TASK-011, DEC-010), committed on 2026-11-30 (America/Denver) before the
implementation that it judges. It derives an analytic bound on the distance between the curve or
surface that a source denotes ([SPECIFICATION.md](SPECIFICATION.md), section 4) and the mesh
that the product delivers at the declared quality (section 5), and it says what the argument
proves and what it does not. The independent checker `tools/parametric_deviation_bound.py`
computes the bound from the evaluated control data and the declared quality alone; it imports no
module of `ontokin/` and calls no tessellation code.

Notation: `|v|` is the Euclidean norm; `Δ` a forward difference of control points.

## 1. What is bounded

Every delivered triangle is the image of a triangle `T` of a parameter grid (section 5 of the
specification): `L(p)` is the affine interpolation over `T` of the surface values at its three
vertices, and `S(p)` the surface. The bound `ε` of a region is such that

```text
|L(p) - S(p)| ≤ ε   for every parameter p of every triangle of the region.
```

So every point of the delivered region lies within `ε` of the surface, and every point of the
surface patch that the region covers lies within `ε` of the delivered region: the symmetric
Hausdorff distance between them is at most `ε`. Profile curves and opening boundaries are
iso-curves whose chords are triangle edges, so the bound covers them. Removed opening cells are
removed from both sides.

## 2. Linear interpolation on a triangle

**Theorem** (S. Waldron, "The error in linear interpolation at the vertices of a simplex",
SIAM J. Numer. Anal. 35, 1998). Let `f` be twice continuously differentiable on a triangle `T`
with `|D²f(x)[d, d]| ≤ |d|²` for all `x` in `T` and all directions `d`, and let `Lf` be its
linear interpolant at the vertices. Then `|f(x) - Lf(x)| ≤ R² / 2`, where `R` is the radius of
the smallest disc that contains `T`.

**Vector-valued surfaces.** For a unit vector `w`, `w · S` is scalar and
`|D²(w · S)[d, d]| ≤ |D²S[d, d]|`. Taking `w` along `L(p) - S(p)` gives the same bound for
`|L(p) - S(p)|`.

**Anisotropic second derivatives.** Let `Muu`, `Mvv` and `Muv` bound `|Suu|`, `|Svv|` and `|Suv|`
on a cell. Then `|D²S[d, d]| ≤ Muu du² + 2 Muv |du dv| + Mvv dv²`, and for any `α > 0`,
`2 |du dv| ≤ α du² + dv² / α`, so `|D²S[d, d]| ≤ A du² + B dv²` with `A = Muu + α Muv` and
`B = Mvv + Muv / α`. In the metric `A du² + B dv²` the theorem applies with unit bound. A grid
cell of steps `hu` and `hv` is split into two right triangles with legs `hu` and `hv`; in that
metric their legs are `√A hu` and `√B hv`, their smallest containing disc is the circle on the
hypotenuse, and `R² = (A hu² + B hv²) / 4`. Choosing `α = hv / hu`:

```text
ε_cell = ( Muu hu² + 2 Muv hu hv + Mvv hv² ) / 8.
```

For a curve (one parameter) the same theorem gives the classical chord bound `M h² / 8`.

## 3. Second-derivative bounds from Bézier control points

All bounds below hold because the derivatives of a Bézier curve or tensor-product patch are
convex combinations of scaled differences of its control points.

**A cubic segment** `C(t)` with control points `B0 ... B3` over `t` in [0, 1]:

```text
|C''(t)| ≤ 6 max( |B0 - 2B1 + B2| , |B1 - 2B2 + B3| )
|C'(t)|  ≤ 3 max( |B1 - B0| , |B2 - B1| , |B3 - B2| )
```

**A revolution** `S(t, θ) = (x(t) cos θ, y(t), -x(t) sin θ)` of a segment:
`|Stt| = |C''(t)|`, `|Sθθ| = |x(t)|`, `|Stθ| = |x'(t)|`. Hence, on a cell,

```text
Mtt = 6 max |Δ² B|,   Mθθ = max_k x(Bk),   Mtθ = 3 max_k |x(Bk+1) - x(Bk)|,
ht = 1 / segment_divisions,   hθ = 2π / angular_steps.
```

**A loft cell** lies in one bicubic patch between sections `s` and `s + 1` and over one profile
segment. With the section curves' Bézier control points `Cs[i]` (four for the segment) and the
across-section tangents `Ts[i]` of the specification's rule (section 4.3), the patch's net is

```text
P[i][0] = Cs[i],  P[i][1] = Cs[i] + Ts[i] / 3,  P[i][2] = Cs+1[i] - Ts+1[i] / 3,  P[i][3] = Cs+1[i].
```

The interpolation across sections is linear in its data and each section point is a fixed
Bernstein combination of its control points, so this net reproduces the loft exactly. Then

```text
Muu = 6 max over i in {0, 1}, j of |P[i+2][j] - 2 P[i+1][j] + P[i][j]|
Mvv = 6 max over i, j in {0, 1} of |P[i][j+2] - 2 P[i][j+1] + P[i][j]|
Muv = 9 max over i, j in {0, 1, 2} of |P[i+1][j+1] - P[i+1][j] - P[i][j+1] + P[i][j]|
hu = 1 / segment_divisions,   hv = 1 / section_divisions.
```

**A cap** is a fan from a centroid `c` to the sampled section curve. Its triangle `(c, bk, bk+1)`
is `{c + s (L(t) - c)}` over the chord `L` of the arc from `bk` to `bk+1`, and the cap's true
sector is `{c + s (C(t) - c)}`. Pairing points with equal `s` and `t` gives a distance of
`s |C(t) - L(t)|`, so the cap's bound is the section curve's chord bound `max Muu hu² / 8`.

**A mirror** is an isometry: each half has the bound of the loft.

## 4. The stated bound

The bound of a region is the largest `ε_cell` over its cells (for a cap, its chord bound), plus
a fixed term of `1e-6 m` for the binary32 quantization of delivered positions with coordinates
of at most 8 m: half a binary32 unit in the last place at 8 m is about `4.8e-7 m`, times `√3`
for three coordinates, about `8.3e-7 m`. Evaluation in binary64 contributes errors of order
`1e-15 m`, inside that term. This is the value judged against 1.0 mm (tolerance T2).

## 5. Known answer

A profile whose knots are all sharp and all at the same `x = R` is a straight line parallel to
the axis: `Mtt = 0`, `Mtθ = 0`, `Mθθ = R`. Its revolution, a cylinder, has the bound
`R hθ² / 8`, which exceeds the sagitta `R (1 - cos(hθ / 2))` by a relative difference of about
`hθ² / 48`. At `R = 315.95 mm` and 40 angular steps the sagitta is 0.97397 mm and
the bound 0.97447 mm; at 64 steps they are 0.38058 mm and 0.38065 mm.

## 6. What the argument proves and what it does not

It proves, for every delivered region of the admitted operations, that the region's triangles
lie within `ε` of the declared surface at equal parameters, and that the surface patch lies
within `ε` of the triangles, under these conditions: the recipe that the checker reads is the
one that the source denotes (it comes from the evaluated source, not from the mesh); the mesh
follows the subdivision rule of the specification; and coordinates stay within 8 m.

It does not prove:

- that the mesh is free of self-intersection, closed, or consistently wound; the validity checks
  of the specification's section 6 do that;
- anything about normals, shading, seams or visual quality;
- for a cap, that the continuous section curve is star-shaped with respect to the centroid: the
  product checks the sampled curve, which within the chord bound of the curve establishes it
  except for curves that turn back within that distance;
- tightness: the bound can be larger than the actual deviation, mostly through the cross term
  and the maximum over a whole segment. The checker therefore also reports, as an observation,
  the largest distance it measures from points of the declared surface, evaluated by its own
  code, to the delivered triangles. A sampled maximum is never reported as the bound.

## 7. The independent checker

`tools/parametric_deviation_bound.py` reads the semantic sidecar of an accepted revision under the
contracts `ontokin.semantic-export/0.2`, `ontokin.semantic-export/0.3` (the bounded joint,
specification section 4.6) and `ontokin.semantic-export/0.4` (the knotwise and square section joints,
section 4.7), and refuses any other. The sidecar records each region's evaluated knots, sections and
their joints, openings, caps, mirror and quality. It derives the Bézier control points with its own
implementation of the specification's tangent rules, computes the bounds of sections 3 and 4, and, given the GLB,
measures the sampled observation. It imports only the Python standard library; a focused test
checks its imports. Its tests include the cylinder of section 5 and two controls that must fail:
a quality too coarse for 1.0 mm, and a delivered mesh with one vertex moved by 2 mm.
