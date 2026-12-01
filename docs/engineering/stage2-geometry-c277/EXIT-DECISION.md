# C277 checkpoint: exit decision

Date: **2026-11-30** (America/Denver), at the end of the feasibility checkpoint (TASK-031,
REQ-004, DEC-016). Working days used: **1 of the box of 3** (2026-11-30); the box is a
scope-control proposal, not a measured duration.

## Decision

**Continue with the representation** `parametric-0.1` as specified, with the native backend.
Neither narrowing the admitted geometry nor changing the implementation or the backend is
needed: each of the three specimens can be represented, delivered and edited coherently, as the
recorded checks below show. No requirement of TRD-20261130-6B197D3A becomes unmeetable as written,
so no revision of the requirements document is proposed. No closed-solid Boolean need appeared, so
Manifold is not raised (REQ-032).

## Specimen by specimen

| Specimen | Represented | Delivered | Edited | Evidence |
| --- | --- | --- | --- | --- |
| Wheel and tire (`examples/authoring/wheel-tire`) | Two named components, each a closed solid of revolution of genus 1 about the assembly's explicit axle frame; the tire's nominal diameter 631.9 mm from the design targets; a real inner opening in both (no face inside 203.2 mm and 30 mm) | GLB under `ontokin.parametric-glb/0.1` with the 0.2 sidecar; independent bounds 0.503 mm (tire) and 0.449 mm (wheel), observations 0.133 and 0.099 mm; closed, positive volume, Euler 0; Khronos and Three.js clean; byte-identical repeated builds and regeneration | Six component edits through the interface, each leaving the other component unchanged (tests); in the model's session an edit of the rim width, the tire's geometry, materials and identity unchanged | [SPECIMEN-CHECKS](evidence/SPECIMEN-CHECKS.json), [DEVIATION-BOUNDS](evidence/DEVIATION-BOUNDS.json), [SESSIONS](evidence/SESSIONS.json), `tests/test_parametric_wheel_tire.py` |
| Curved panel (`examples/authoring/curved-panel`) | An open surface lofted through four sections and mirrored about its centre line (a named, smooth shared boundary); a real window on each side made of whole parameter cells; half-width from the target body width | Bound 0.880 mm, observation 0.243 mm; free edges only on declared boundaries and the two window loops; shared boundary identical bit for bit; clean in Khronos and Three.js | A window edit through the interface moves the opening and keeps it real (test); in the model's session an edit of the window top | as above, `tests/test_parametric_curved_panel.py` |
| Instrument housing (`examples/authoring/instrument-housing`), the non-car object | A section-loft shell with flat caps and a display window (an open surface) and a revolved chrome bezel (a closed solid): the same operations, no object-specific branch | Bounds at most 0.554 mm; caps share their boundaries bit for bit; clean | A depth edit through the interface (test); in the model's session an edit of the depth, the bezel's geometry, materials and identity unchanged | as above, `tests/test_parametric_instrument_housing.py` |

The contract ([SPECIFICATION](../parametric-geometry/SPECIFICATION.md)), the entry boundary
([ENTRY-BOUNDARY](../parametric-geometry/ENTRY-BOUNDARY.md)) and the bound method
([DEVIATION-BOUND](../parametric-geometry/DEVIATION-BOUND.md)) were committed before what they
judge; the tolerance table is in [the task's requirements](../../workflow/tasks/C277/REQUIREMENTS.md#tolerances-req-013-dec-009).
The preview's framing now fits both image dimensions ([FRAMING](evidence/FRAMING.json)).

## Findings carried into the completion and stage 3

1. **Shaping control.** The specification's tangent rule (Catmull-Rom at smooth knots) overshoots
   next to a knot whose neighbours lie at one height; on the curved panel, whose centre join must be
   horizontal to be smooth, this reads as small waves in the roof's highlights (about 5 mm). The
   checks pass and the geometry is as specified; the visual assessment of PHASE-009 judges it, and
   stage 3's body shell may need explicit tangents or careful knot placement. It is recorded, not
   changed now.
2. **Inspection size.** A parametric part's whole `values` pass the interface's 16,384-byte result
   bound; property paths work, and the model in session 1 used them unprompted. The help says so.
3. **The export gate's measured cause.** The 103-part static assembly is refused by the ordinary
   100,000-operation ceiling during construction, because tessellation is charged one unit per
   vertex and per triangle for 13 curved instances of four definitions (291,834 operations outside
   the ceiling, labelled as a diagnosis); its time, 0.98 s, is far inside 30,000 ms
   ([EXPORT-PHASES](evidence/EXPORT-PHASES.md)). The completion's optimization (TASK-044) addresses
   that cause; no ceiling is raised. The animated rack's cost is the exporter's validation (80 %)
   and motion sampling (18 %) of `ontokin.glb/0.2`, which the static route does not use.
4. **A specimen observation of the model.** In session 1 the model noted that the tire's widths do
   not follow an edited rim width. The assembly couples the two through the rim diameter only; this
   is the specimen's design, not a fault of the representation, and is recorded for stage 3's
   wheel and tire definitions.
5. **Shared modules.** Two gated blocks in `ontokin/syntax02.py` and `ontokin/construction.py`
   change the implementation identity of every route (DEC-006); the complete inherited regression
   cohort of the routine driver is the governing check of the checkpoint's integration.

## What follows

The checkpoint is integrated on its own as integrated development after its checks and its
independent review (PHASE-008), and the completion (PHASE-009 to PHASE-013) proceeds as planned,
with the estimate in [ESTIMATE.md](ESTIMATE.md). The plan tracker PLAN-20261201-1DEE3381 stands at
revision 3 (`ready`, canonical SHA-256 `5ecb19b8…ba0e2c`, validation `pass`); the outcome is to
continue and the estimate changes no task of the later phases, so no revision of the plan is
requested (DEC-004).

## Correction after review 1 (2026-11-30)

Finding 1 understated the overshoot (review 1, O2). Evaluated with the independent checker's own
code, the panel's declared surface reaches 494.0 mm against its highest knot of 480 mm: about
5 mm across the sections (485.3 mm at the two window sections) and about 9 mm more along the
length between them (493.9 mm halfway), so about 14 mm in all. It shows in the front, rear and
three-quarter silhouettes, not only in the highlights. The decision does not change: the geometry
is as specified and every declared check passes; stage 3's body shell needs explicit tangents or
knot placement that avoids it, and the completion's visual assessment (PHASE-009) judges it.
