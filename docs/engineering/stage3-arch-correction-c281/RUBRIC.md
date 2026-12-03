# C280: the rubric of the first-shell decision

The record of REQ-033 (TASK-029). It is C279's rubric
([../stage3-first-shell-c279/RUBRIC.md](../stage3-first-shell-c279/RUBRIC.md)), committed in this scope's
records before the first recorded session of this scope, before any judged view or result of a session
exists. Nothing is removed or loosened. The one addition is this scope's outline check and closure check,
named as evidence under checks 2 and 3; they supplement the view criteria and replace none. Every other
line is C279's, word for word, except the links, which point to this scope's records.

The six checks are RH3's, with their passing evidence as the requirements document reproduces it
(TRD-20261201-B433CF40, "RH3's ordered work and acceptance", step 4). The gate passes only when all
six checks pass and the independent review accepts the candidate (REQ-033, REQ-034). Visual checks
are judged in the views, and numerical checks by their checkers: no visual judgment is passed by a
numerical tolerance, and no numerical check is passed by an image.

| # | Check | Passing evidence (RH3) | How it is judged in this scope |
| --- | --- | --- | --- |
| 1 | Proportions and recognition | The fixed views consistently read as an original compact passenger car. Dimensions and wheel placement agree with the source. | The views are read by the criteria below. E1 (`tools/parametric_shape_check.py`) on the judged revision's sidecar for the dimensions, and T3 on the delivered wheel nodes for the wheel placement. |
| 2 | Surface quality | Smooth areas have no unintended waves or kinks; declared sharp features remain deliberate. | The highlight-line view and the fixed views by the criteria below. E2 for the declared level and bounded runs. The normal check (T8, T9) on the delivered GLB. Added in C280: the outline check, rows O1 and O2 by named region, on the judged revision's sidecar (`tools/parametric_shape_check.py`). |
| 3 | Boundaries and openings | No unintended cracks, overlaps or shading steps; real wheel arches and coherent shared boundaries. | B1, B2 and S1 on the sidecar. The independent GLB checker's free-boundary check (open edges lie only on declared boundaries and openings). The views by the criteria below. Added in C280: the closure check, rows G1 and G2 and the closing span's self-intersection, at the nose's and the tail's named closure regions. |
| 4 | Model control | The model's recorded edits visibly produce the intended changes through public tools, with declared dependencies and unrelated properties preserved. | The session records and the adapter's log: every action is a tool call. The store-read comparison against [EDITS.md](EDITS.md) after each edit. Before-and-after pairs under one framing. |
| 5 | Geometry and delivery | Fresh GLB and semantic sidecar match the accepted source; relevant mesh, normal, unit, identity and deviation checks pass. | A fresh delivery of the judged revision: the sidecar names the GLB's SHA-256 and the accepted revision. The independent GLB checker, the deviation bound (T2, 1.0 mm), the Khronos validator with Three.js, and the shape evaluation. |
| 6 | Destination evidence | The actual shell is checked in Blender and the web viewer, then imported through C278's route with dimensions, orientation, identity and supported material factors inspected. | Blender's import check (T7, T10) and the fixed views. The offline Three.js viewer check. One import into the installed Unreal Engine 5.8.4 editor through C278's Interchange route, with extents, a mirrored control that must fail, identity and material factors. |

## Criteria for reading the views (checks 1 to 4)

The Director records what is seen in each view before giving a verdict, as C277's visual
assessment did. The independent reviewer forms its own verdicts from the same images and evidence.

- **Completeness and framing.** The whole shell is in each view, nothing is clipped, and the four
  wheel references show at their places.
- **Proportion and recognition.** The side view shows a low hood, a raised cabin and a short deck in
  the compact car's proportions. The wheels sit in the arches. A person would call it a car, not a
  box or a boat. The front and rear views show a body wider than tall, standing on its four wheels.
- **Shared boundaries.** No gap, overlap or shading step shows where two components meet (the rear
  joint and the cowl) or along the centre line. A deliberate crease that the record declares is
  named as such.
- **Openings.** Each wheel arch is a real opening over its wheel, with the tire visible inside it.
  No arch is a painted region. No other opening shows except the declared ones; the slots of the
  closing ends are below 1 mm and do not show.
- **Highlight continuity (highlight-line view).** Lines run evenly across each smooth region: on the
  hood, the roof, the sides and the deck. They bend smoothly where the surface curves. A kink, a
  doubled line or a sudden wave in a smooth region that the declared shape does not explain is a
  defect. A break of the lines at a declared crease, a component boundary declared as a crease, or
  an opening is deliberate and is named.
- **Sharp edges.** Each crease that shows is one that the source declares or that the record names as
  a component boundary.
- **Materials.** The body shows the neutral clay (opaque, base color 0.62/0.60/0.57, metallic 0,
  roughness 0.55). The wheels show the existing chrome and rubber. No transparency, clearcoat or
  texture appears (REQ-031).
- **Before-and-after pairs (check 4).** Each pair shares one framing. Where a view reports a changed
  framing, a second pair under the later framing is used. The change that EDITS.md declares is
  visible, and nothing else changes visibly.

## Result

Each check gets **pass** or **fail**, with its evidence. The decision record states one of RH3's
three results (REQ-034):

- the shell gate passes;
- the shell gate fails, with the failed kind named: shape control, public construction,
  preservation, performance or delivery;
- the box is exhausted, with the inspectable result and the exact remaining gate.
