# C278 reference conditions and tolerances

REQ-012, DEC-011, TASK-012. This record was committed before the first simulation of the
falling box or of the pendulum in the engine. Its commit time and the runs' logs show that
order. No tolerance here is changed after a run in order to pass. A changed tolerance is added
below as a dated entry with its reason, and earlier runs are then reported under both values.

The inputs are the delivered GLBs and sidecars recorded in [INPUTS.json](evidence/INPUTS.json)
and the [trial declarations](declarations/). All reference values are in source units and
source frames: meters, kilograms, seconds, radians, right-handed, +Y up. Measurements in the
engine are converted back into those frames by the declared conversion below before they are
compared.

## The declared conversion between source and engine

The source and the sidecar use right-handed coordinates with +Y up, in meters. The engine uses
left-handed coordinates with +Z up, in centimeters. The declared import conversion C maps a
source position (x, y, z) in meters to the engine position (100 x, 100 z, 100 y) in
centimeters. In matrix form, p_engine = 100 P p_source, where P swaps the second and third axes.
P is a reflection (det P = -1), which turns right-handed coordinates into left-handed ones.

- A source rotation matrix R maps to P R P in the engine.
- As a quaternion, (w, x, y, z) in the source maps to (w, -x, -z, -y) in the engine.
- Comparisons use rotation matrices and the geodesic angle between them. A quaternion and its
  negative are therefore the same orientation.

**Basis of the declaration.** The conversion is taken from documentation and from the
convention of Unreal's glTF code as known before the trial; it has not yet been observed in the
installed build. Before the calibration measurement is compared, the conversion that the
installed build's glTF code applies is read from its shipped source, where the build ships it,
and recorded in `evidence/IMPORT.json`. If that differs from C, the difference is added here as a
dated entry before the comparison, and the import result is reported under both conversions.

**Mirror control.** The calibration check also runs with a mirrored conversion: C followed by
the negation of the engine's Y axis, so that the composite is a proper rotation and no longer a
reflection. With this conversion the check must fail. A mirrored or exchanged axis in the import
is therefore detected.

## Import (calibration object)

These are the output tolerances of OK-ENG-002, used as starting values.

| Quantity | Reference | Tolerance |
| --- | --- | --- |
| Each part's box dimensions, from the imported mesh's vertices in the part's local frame | The sidecar's `geometry.size` | 0.001 m on each axis |
| Each part's world position, from the engine object's location | The part's initial world pose in the sidecar (equal to its GLB node) | 0.001 m |
| Each part's world orientation | Same | 0.001 rad (geodesic angle) |
| Pivot: the mesh's local origin | The part frame's origin, which is the box center in construction-0.1 | 0.001 m (vertex centroid in local coordinates) |
| Pivot: each part's off-center pivot site, mapped through the engine object's transform | The site's world position from the sidecar | 0.001 m |
| Every imported vertex, mapped to world | The GLB vertex mapped by its node transform | 0.001 m |

- **Part correspondence:** every source part maps to exactly one engine object, and every
  imported object maps to one source part. The match must be exact.
- **Source revision:** the accepted revision that the sidecar names is recorded with the import.
  It must be equal.
- **Material sample:** for each part, the base color, metallic factor and roughness factor that
  the engine reports are compared with the sidecar's `material_values`. Every difference is
  recorded as a mapping difference. Equality within 0.001 is reported, but no pass or fail is set
  beyond recording the mapping (REQ-013).
- **Normals:** each imported normal is mapped to world and compared with the GLB normal at the
  corresponding vertex. The largest angle is reported, with the method. No pass or fail is set
  (D16).

## Falling box

- **Conditions:**
  - gravity from the sidecar, (0, -9.81, 0) m/s²;
  - initial pose from the sidecar: center at (0, 1.10, 0) m, rotated 20 degrees about +Y;
  - zero initial velocities, mass 2.0 kg, damping 0 (declaration);
  - floor top at y = 0;
  - duration 2.0 s (sidecar).
- **Physics step:** the run's recorded physics time step Δt. The planned setting is a fixed
  1/60 s step, with no substepping.
- **Reference:** the closed form before contact, y_ref(t) = 1.10 - ½ 9.81 t², with x and z
  constant and the orientation constant. Without penetration, the box's bottom (y - 0.10)
  reaches the floor at t_c = √(2 × 1.0 / 9.81) = 0.4515 s.
- **Window judged:** samples with 0 < t ≤ 0.40 s. Samples at and after contact are reported as
  observed.
- **Tolerance on the center's height:**

  |y_cap(t) - y_ref(t)| ≤ ½ |g| Δt t + 0.001 m

  **Derivation.** A first-order stepping of constant acceleration differs from the closed form
  by g Δt² n / 2 at step n, that is by ½ |g| Δt t at time t:
  - semi-implicit Euler (velocity first) lies below the closed form by that amount;
  - explicit Euler lies above it by that amount;
  - any scheme between them stays inside the bound.

  The added 0.001 m covers single-precision storage and the unit conversion. At Δt = 1/60 s and
  t = 0.40 s, the bound is 0.0327 + 0.001 m.
- **Tolerance on horizontal drift:** x and z each stay within 0.001 m of their initial values in
  the window.
- **Tolerance on orientation:** the orientation stays within 0.001 rad of the initial one in the
  window.
- **Observed and not judged:**
  - the time of first contact, which is the first sample whose height departs from the
    free-fall formula by more than the tolerance, or whose vertical velocity stops decreasing;
  - the largest penetration, which is the lowest corner of the declared box below y = 0, from
    the captured pose;
  - the state of rest: the pose and speed over the last 0.5 s.
- **Control run (REQ-017):** gravity (0, -4.905, 0) m/s² from the declaration. Its motion before
  contact must agree with the same formula with |g| = 4.905, within the same bound. At t = 0.40 s
  it must also differ from the 9.81 reference by more than the bound. The predicted difference is
  ½ (9.81 - 4.905) 0.16 = 0.392 m.

## Pendulum

- **Conditions:**
  - the anchor is fixed;
  - the hinge runs between the sites `pendulum.pivot` and `pendulum.bar.top`, about +Z of the
    parent site;
  - the limits are ±π/2 and the initial angle is π/6 (sidecar);
  - the bar has mass 1.0 kg and its center of mass at its center, d = 0.30 m from the hinge
    (declaration);
  - inertia about its center of mass about Z is I_zz = 0.0301333 kg m² (declaration);
  - gravity is (0, -9.81, 0) m/s² (sidecar), zero initial angular velocity, damping 0, and a
    duration of 3.0 s (sidecar).
- **Reference:** the motion of the actual extended body about its hinge, I_h θ'' = -m g d sin θ,
  with I_h = I_zz + m d² = 0.1201333 kg m². It is integrated numerically by the scope's
  reference calculation (fourth-order Runge-Kutta, h = 1e-4 s). θ is the bar's rotation about
  the hinge axis relative to the anchor, zero when the bar hangs straight down. No point-mass
  formula is used: a point mass at 0.30 m would have a small-angle period of 1.099 s, while the
  bar's is 1.269 s.

| Check | Measured as | Tolerance |
| --- | --- | --- |
| Setup: the constraint's frames | The engine's own report of the constraint's reference positions and axes, mapped to source frames, against the two declared sites and the axis | 0.001 m and 0.001 rad |
| Separation of the two constraint points | Distance between the world positions of the anchor's site and the bar's site, at every sample | 0.002 m |
| Deviation of the rotation axis | Angle between the bar's hinge axis and the anchor's hinge axis in world, at every sample | 0.01 rad |
| Period of the first swings | Twice the mean interval between the first five zero crossings of θ in either direction (two periods, at about 0.32 s to 2.9 s), by linear interpolation, against the same from the reference | 1 % of the reference period |
| Angle over time | \|θ_cap(t) - θ_ref(t)\| for 0 ≤ t ≤ 3.0 s at every sample | 0.05 rad |

- **Observed and not judged:** the amplitude after two periods, and the energy over time.
- **Basis of the tolerances:**
  - At a 1/60 s step, a first-order integrator's phase error over 3 s is a small fraction of
    0.05 rad, because ω Δt ≈ 0.08.
  - The joint solver's position correction can lose energy or leave a small separation. 2 mm and
    0.01 rad are bounds that a car's wheel joint in stage 5 could live with.
  - These are the scope's choices. They are not a claim about the engine's accuracy in general.

## Capture route test

A prescribed motion that is not simulated is recorded by the same route: a linear translation and
a rotation at a constant rate. Every sample must agree with the prescription at its recorded time
within 0.001 m and 0.001 rad. This test also fixes what a sample's time means: the simulation time
of the state that the sample holds. A route whose samples are offset by one step fails it.

## Replay

Each replay applies the captured transforms to the same bodies without simulating them, and is
recorded by the same route. At each recorded time, the largest difference between replayed and
captured transforms must be within 0.001 m and 0.001 rad, taken over all tracked parts and all
samples.

## Identity

In every run, at import, in the capture and in the replay, every track belongs to exactly one
source part and every tracked source part has exactly one track. Tracks are keyed by the source
part's element ID, never by a display name or an identifier that the engine generated alone.
This is judged exactly.

## Repeatability

Repeatability is reported and not judged: for each compared quantity, the largest difference
between the three runs, and whether the three captures are identical.

## Dated entries

### 2026-12-01: time alignment of a simulated body

Added before any route-test or case run in the engine, after the calibration import. The capture
route test above prescribes a motion that is not simulated. It shows what a sample's time means
for engine-driven kinematic motion. It does not show that for a simulated body, whose state is
advanced by the physics step. The falling box and the pendulum are simulated bodies. A second
route-test run is therefore added:

- The crate simulates with gravity off on its own body, damping 0, inertia conditioning off and
  no collision.
- In one editor tick physics is turned on and the crate gets the linear velocity v and an
  angular velocity ω about one of its principal axes.
- Torque-free rotation about a principal axis keeps that axis and rate. The motion is therefore
  p(t) = p_0 + v t and q(t) = q_axis(ω t) q_0.
- **Tolerance:** every sample within 0.001 m and 0.001 rad, the same as the capture route test,
  with t from the mapping in CAPTURE-ROUTE.md.
- **Reason:** without this check a one-step offset between the route's times and the physics
  states would shift the falling box by up to g Δt t (0.065 m at 0.40 s). That is larger than its
  tolerance, and the shift would be attributed to the engine's physics instead of to the
  recording.

No existing tolerance changes.
