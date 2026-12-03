# C280 outline and closure checks: controls and C279's judged shell

Recorded on 2026-12-02 (America/Denver) by TASK-012, before the corrected shell exists. The rows O1, O2,
G1 and G2 and the closing span's self-intersection method are declared in
[the task's requirements](../../workflow/tasks/C280/REQUIREMENTS.md#new-rows-of-this-scope) and
implemented in `tools/parametric_shape_check.py`, which imports nothing of `ontokin/` (a focused test
checks its imports) and also computes the knotwise and square joints of the specification's section 4.7
with its own code. The record is [evidence/CHECK-CONTROLS.json](evidence/CHECK-CONTROLS.json), written by
[checks/check_controls.py](checks/check_controls.py); the full results stay outside Git under the scope's
output directory, `check-controls/`.

## Controls

The controls are the data of [tests/parametric_check_controls.py](../../../tests/parametric_check_controls.py).
Every one passes or fails as declared:

| Control | Declared | Result |
| --- | --- | --- |
| a straight slope | O1, O2 pass | pass (smallest ratio 1.0) |
| a deliberately level roof | O1, O2, E2 pass | pass; the roof's start is not an O1 section |
| a genuine extremum | O1, O2 pass | pass; the peak is not an O1 section |
| a declared crease (two components meeting at a slope change) | O1, O2 pass | pass; the boundary is an end section of each |
| a tangent of a tenth of the chord slope (`bounded`, factor 0.1) | O1 fails | fails with ratio 0.1: small, not zero |
| a closure square on its plane (focused case 4) | O1, O2, G1, G2 and the self-intersection row pass | pass; G2 0.0°; the square end's parameter is a listed exclusion of O2 |
| the same closure with the one-sided end | G2 fails | fails with 27.0° |

## C279's judged shell

Read from C279's kept delivery, whose sidecar's SHA-256 equals the delivery that TASK-007 made at the base
revision (`44ce6c54…`), with the regions and closures of
[checks/declarations/c279-shell.json](checks/declarations/c279-shell.json).

**O1 fails and names all five sections**: `windshield-low` (top-centre, top-edge), `bumper` and `nose`
(top-centre, top-edge, shoulder), `tail` and `rear-bumper` (the same knots), each with a slope of zero
against a chord that slopes. It also finds five losses of slope that C279's diagnostic, which judged only
the top-centre silhouette, did not look at: the arch knot's height at the first and last arch sections of
both bodies (`front-arch-0`, `front-arch-4`, `rear-arch-0`, `rear-arch-4`), and the top-edge's width at
`rear-window-low`. Each has the same cause, the whole section's common factor set to zero by another
control point.

**G2 fails at both ends.** Along the visible end, from the top-edge down to the rocker, the halves'
limiting normals at the end section itself are 16.3° to 19.4° apart; C279's diagnostic measured the same
ridge as 14.5° (13.7° to 15.4°) on delivered vertices 20 to 100 mm from the centre plane, where the
surface has turned slightly further. Toward the floor-centre the angle rises to 176.6° at the nose and
176.3° at the tail: there the thin end profile folds into a fin almost in the centre plane. The top-centre
segment, which lies on the plane, is at 0°.

**G1 fails at both ends**, because C279's source declares no gap: its end knots stand 0.2 to 0.5 mm from
the plane, offsets chosen to avoid a knot at an extreme in both coordinates.

The self-intersection row passes at both ends: the closing spans' control-point columns are monotone and
every nonzero outward component of the normal has one sign. 62 vertices of each closing span, on the crown
at its inner section where `bounded` set the slope to zero, have a zero outward component; they are listed
(see the dated entry of 2026-12-02 in the requirements).

## C279's diagnostic

`docs/engineering/stage3-first-shell-c279/checks/view_measures.py` is unchanged since the base revision
(compared by `git diff` against `423be7ac`). It is not run by this check, stays a diagnostic, and no
record of this scope presents it as an acceptance gate.
