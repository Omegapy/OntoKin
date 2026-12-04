# C282: the closing construction of the nose and the tail

The design note of TASK-006 (REQ-009, REQ-010, DEC-007), written on 2026-12-03 (America/Denver), before
the components are finished. The probe is [checks/slot_probes.py](checks/slot_probes.py), and its record
is [evidence/SLOT-PROBES.json](evidence/SLOT-PROBES.json). The images are in the owner's local evidence
directory (`OntoKin-local/c282/slot-probes-1/`) and are not committed (REQ-039). Their SHA-256 digests
are in the record.

## The limitation

C280 closed the nose and the tail by ending each half of a mirrored loft at a square closing section,
with the knots at `closure_gap / 2` from the centre plane. That leaves a slot of `closure_gap` between
the halves. The construction refuses a gap below 0.2 mm, and C280 and C281 declare 0.25 mm. Under C281's
controlled views at the 2,600 mm wheelbase, a faint vertical line shows on the nose's front face. It is
the slot, seen through to the dark interior. In the judged 2,700 mm view it disappears because of the
camera relationship (RH5, section 3, B; C281's SLOT-VISIBILITY.json).

## What changes

Nothing in the halves. Each bumper component gains one part, `closure_strip` (class `ClosureStrip`).
It is a closed box with four sharp knots per section and two sections, capped at both ends
(`section_loft(…, "closed_solid", "both", 1, 1, …)`). It spans `±closure_gap / 2` across the slot. In
height it runs from the closing section's floor to its crown, the same literal heights as the halves'
closing knots (`end()` in the generator). In depth it runs 20 mm, from the closing plane
inward:

| Bumper | Stations | Floor | Crown |
| --- | --- | --- | --- |
| nose | `front_axle_station + front_overhang − 20 mm` to `front_axle_station + front_overhang` | 220 mm | 740 mm |
| tail | 0 m to 20 mm | 240 mm | 840 mm |

- **The outer cap.** It lies in the closing plane, so the slot is closed by a painted face exactly
  where the halves end.
- **The sides.** They lie in the planes of the halves' closing edges (`x = ±closure_gap / 2`), so the
  strip neither overlaps the halves nor leaves a gap beside them.
- **Paint and gap.** The strip takes the bumper's `paint` and `closure_gap` through its part's
  initializers (`paint = self.paint`, `closure_gap = self.closure_gap`). It therefore follows a paint
  change (exercise 3) and any declared gap.
- **Stations.** Its stations come from the same expressions as the bumper's closing station, so it
  follows the wheelbase (exercise 1).

The candidate is "a narrow centre closure part whose two edges are the halves' closing edges", as DEC-007
names it. It uses the present joints and adds no product change. The arch's sections and knots, the
halves' joints and the declared gap are unchanged (REQ-010).

## The candidates and their controlled renders

The probe built both candidates from the generator at C281's dimensions of the line: wheelbase 2,600 mm,
height 1,450 mm, arch crown clearance 45 mm. It rendered each through the concise interface and the
pinned Blender under two framings:

- **judged**: the camera of C281's judged views, under which C281 measured the slot;
- **fresh**: the complete exterior's own fresh framing, a different scale and centre (orthographic
  scale 4.96 against 5.06), which places the slot differently against the pixel grid.

Within each framing the two candidates had the same camera.

| Candidate | What it is |
| --- | --- |
| control | C281's closing construction, with the two `closure_strip` parts removed |
| strip | the same with each bumper's `closure_strip` |

The measurement is taken in a stated window on the nose's front face of the three-quarter panel,
between the head lamps (x 150–280, y 440–660 of the panel). The slot's column is where the control is
darkest against the strip. For each candidate the dip is that column's darkness against its two
neighbours, in grey levels of 255. It is taken over the rows where the control's dip exceeds 1 grey
level. The noise is the largest mean dip of the other columns within 40 pixels.

| Framing | Column | Rows | Control: mean dip, largest | Strip: mean dip, largest | Noise (control, strip) |
| --- | ---: | ---: | --- | --- | --- |
| judged | 211 | 95 | 2.382, 4.5 | 0.063, 3.833 | 0.126, 0.126 |
| fresh | 198 | 13 | 1.654, 3.833 | 1.115, 3.167 | 0.526, 0.551 |

**Reading of the views.** The numbers support the reading and do not replace it. Enlarged crops of the
nose's front face were read for both framings:

- **judged:** the control shows a thin vertical line down the centre of the nose's face, from the
  hood's edge to the bottom. The strip shows none.
- **fresh:** neither shows a line. The control's line is hidden by the camera relationship, as C281
  saw at 2,700 mm. The 13 rows are the image's own texture, and the column's dip there is of the order
  of the noise.

In the judged framing the control's line stands about 19 times above the noise, and the strip's mean dip
(0.063) is below it. The line is the slot, and the strip removes it. In the fresh framing nothing shows
in either candidate.

A first measurement had searched the whole panel. It picked a column through the panel's revision
label, which differs between revisions, so its numbers measured the label. The recorded numbers are
the window's. The probe's `--measure-only` re-measured the same images.

## Checks of the chosen candidate

The chosen candidate is the strip. It is the generator's source as committed, so the engineering copy
and the starting project carry it. On its delivery (the judged render's GLB and the sidecar of the same
revision, `sha256:f9fbdf78…`):

| Check | Result |
| --- | --- |
| G1 (end knots at the declared half gap), nose and tail | passed; largest departure 5 µm (C280's 0.005 mm corner step at the shoulder), tolerance 10 µm |
| G2 (limiting normals of the two halves along the closing section), nose and tail | passed; largest angle 0.0°, tolerance 0.01° |
| the closing span's self-intersection (C280's method), nose and tail | passed; every control-point column monotone, one outward sign |
| `tools/verify_parametric_glb.py` with the sidecar: free boundaries, closure, winding, normals | passed for all 23 objects. Each strip is a closed solid with 0 free edges, 16 triangles and positive volume. Each bumper's free edges all lie on its declared boundary curves. |

## What is left for the readiness checks

The closing construction is judged again at every configuration of REQ-026. That covers G1, G2 and the
self-intersection by the shape check, and the views under the judged sessions' cameras. The criteria
record names the slot row for REQ-009.
