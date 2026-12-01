# C279 step 2: the body section and its three subjects

The record of REQ-009 (TASK-021 to TASK-026). It settles three subjects on a small
representative body section before the whole shell is assembled: control of the source-defined
shape, shared boundaries, and a wheel arch. Rows E1, E2, B1, B2 and S1 are declared in
[the task's requirements](../../workflow/tasks/C279/REQUIREMENTS.md#tolerances-req-010-dec-008),
which were committed at `b524b1d2`, before any body-section geometry.

## The body section

The section is written by [checks/body_source.py](checks/body_source.py) into
`examples/authoring/body-section/main.ok`. It takes every dimension that has a counterpart among
the design targets from the named dimensions of
`examples/authoring/compact-car-shell/dimensions.ok` (TASK-020). It holds two components of one
assembly object `car`, both at the car's scale:

- `car.front`, the **front body** from the cowl to the nose. It has a hood, fenders, the front
  wheel arch and a closing nose.
- `car.cabin`, a **strip of the cabin**: the level roof, the windshield and the cowl.

The two components join at the cowl section, which is a **boundary between two components**.

Each component is a `section_loft` of an open half cross-section, mirrored about the car's centre
plane (`mirror`, plane `yz`, boundary `top-centre`, join `smooth`). The mirror boundary is the
**mirror boundary** of REQ-014. Each profile has eight knots and runs from the top centre line down
the side and back along the floor to 0.2 mm short of the centre plane:

| Knot | Role |
| --- | --- |
| `top-centre` | the centre line of the hood, roof or deck; the mirror boundary |
| `top-edge` | the edge of the flat crown, level with `top-centre` (the smooth mirror needs a level tangent there) |
| `shoulder` | the beltline or the fender's shoulder |
| `side` | the widest point, at half the body width |
| `arch` | low on the side; inside the arch's sections it lies on the arch's circle |
| `rocker` | the bottom of the side |
| `floor-outer` | the floor's outer edge, at the ground clearance |
| `floor-centre` | the floor, 0.2 mm from the centre plane |

The floor stops 0.2 mm short of the centre plane. If the two halves' floor edges met on the plane,
the delivery's closure check would weld them into a seam that is not declared, and it refused that
form (`OKL-E-PARAMETRIC-VALIDITY`, "A declared boundary or opening … is not free in the mesh").

The **wheel arch** is a loft opening between the knots `arch` and `floor-outer`, over the seven
sections `front-arch-0` to `front-arch-6`. Neither of those knots is an end knot of the profile,
so the opening touches no outer boundary, as section 4.3 requires. The arch's sections stand at
`front_axle_station + R sin φ` for φ = −70°, −48°, −24°, 0°, 24°, 48° and 70°, where
`R = arch_radius = tire_radius + arch_crown_clearance`. On those sections the knot `arch` stands at
`hub_height + R cos φ`. The arch therefore follows the axle, and it follows the tire's nominal
diameter.

## Shape control (TASK-021, TASK-022, DEC-009)

### The first form: knot placement alone

The first form uses the existing rules alone, with every knot `smooth` (sections 4.1 and 4.3). The
`rocker` knot was first declared `sharp`. The delivery refused that form: in the closing end
section the profile is a straight line, so the normals on both sides of that knot agree
(`OKL-E-PARAMETRIC-VALIDITY`, "Across a declared sharp edge … corner normals differ by only
0.0°").

It was delivered through the concise interface at the four dimension sets of REQ-011. The edits
of `car.wheelbase` and `car.overall_height` were accepted by the interface. The results are in
[evidence/BODY-SECTION-SHAPE.json](evidence/BODY-SECTION-SHAPE.json):

| Row | 2,600 / 1,450 mm | 2,700 / 1,450 mm | 2,600 / 1,500 mm | 2,700 / 1,500 mm |
| --- | ---: | ---: | ---: | ---: |
| E1 body width (departure) | +47.6 mm | +47.6 mm | +47.6 mm | +47.6 mm |
| E1 overall height | +51.1 mm | +51.1 mm | +55.9 mm | +55.9 mm |
| E1 lowest point against the ground clearance | −12.1 mm | −12.1 mm | −12.1 mm | −12.1 mm |
| E2 roof centre line level | 11.0 mm | 11.0 mm | 12.0 mm | 12.0 mm |
| E2 front body at or below the hood's highest knot | 1.9 mm | 1.9 mm | 1.9 mm | 1.9 mm |
| B1 shared boundary at the cowl; mirror boundary in the plane | pass | pass | pass | pass |
| S1 reflected halves; extents about the centre plane | pass | pass | pass | pass |
| B2 arch centre and crown at the axle; clearances | pass | pass | pass | pass |

**Knot placement alone does not hold.** It fails E1 and E2 at every set, already at the starting
dimensions. The reason is the smooth rule itself, not the particular placement:

- **Level runs.** A smooth knot's tangent is `(P[i+1] − P[i−1]) / 2`. When the two neighbours lie
  on opposite sides of a level through the knot, the tangent crosses the level, and the segment on
  the level side overshoots. The flat crown is such a run: `top-centre` and `top-edge` must be
  level so that the mirror is smooth, while `shoulder` is lower. So is the level roof between the
  lower rear-window and windshield sections. The overshoot on the panel of the shape check's test
  is `|Δ| / 6 · 3 / 4`.
- **The widest point.** The `side` knot stands at the half width with both neighbours inboard. Its
  tangent is not parallel to the side, so the surface passes the half width.
- **The floor.** `floor-outer` stands at the ground clearance with `rocker` above it, so the
  surface dips below the clearance.

Placement can move these departures but not remove them while the shape keeps its intent.
Removing them needs every such knot to be `sharp`, which declares creases that the design does not
intend. A sharp knot also cannot stand in the closing end sections, as shown above. Adding knots
does not help either: every section must have the same knots, and each added smooth knot is
another place where the overshoot arises.

### Decision (2026-12-01, America/Denver)

**One limited, explicit option is added: the `bounded` joint.** It can be named on a knot, for the
profile direction, and on a section, for the across-section direction. Its tangent is the smooth
rule's, limited for each coordinate:

- at a local extreme of the three points the tangent is zero;
- elsewhere the tangent is at most three times the shorter neighbouring step.

Continuity of the first derivative is kept at the knot or the section. On a segment between two
bounded ends (or an end of an open profile, or a sharp knot), every coordinate stays within the
range of its two end points. A source that does not name the option keeps exactly the curve and
surface of sections 4.1 and 4.3.

[COMPATIBILITY.md](COMPATIBILITY.md) decides the identifiers. The specification's text (section
4.6) is committed before any product code changes (TASK-023). It waits for the repair's merge,
because both branches would otherwise change the parametric specification.

A finer tessellation is no remedy and is not presented as one. The departures above belong to the
source-defined surface, which the independent shape evaluation measures without any tessellation.
The deviation bound (4.3 mm at 12 by 12 divisions) and the normals' back-facing triangles are a
separate finding of this form: quality is set with the second form, and the normals are judged
again on it.
