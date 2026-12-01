# C277 visual assessment of the specimens (TASK-039)

REQ-018, REQ-004, REQ-013. Visual quality has no number in the tolerance table; it is judged in
the preview's four fixed views by the criteria below. The criteria were written and committed
before the views of the corrected specimens (after TASK-036) were looked at; the Director had
seen the checkpoint's previews of the earlier sources, which this assessment does not use.
Numerical checks (the deviation bound, the normal checks, the import check) are reported elsewhere
and are not statements about visual quality here.

## Method

- **Images.** For each specimen, the compact sheet (1,024 by 768) and the large sheet (2,048 by
  1,536) of one fresh preview through the concise interface, rendered with the pinned Blender 5.2.5
  under the committed studio settings; the record below names each image's binding. Where a
  criterion needs it, a crop of the large sheet at full resolution.
- **Who looks.** The Director, recording what is seen in each view; the independent reviewer of
  the completion views the same images (REQ-037).
- **How it is recorded.** For each specimen and each criterion: what was found, in which view,
  and whether it is explained by the declared shape, by the studio, or by neither.

## Criteria

| Id | Criterion | What counts as a finding |
| --- | --- | --- |
| V-C1 | Completeness and framing | Any part of the object outside a view, or cut by the frame. |
| V-C2 | Seams | At a declared seam (a revolution's θ = 0, a closed section profile's first knot), a visible line, crack, shading step or break in a highlight in a view where the seam faces the camera. |
| V-C3 | Shared boundaries | Along a named shared boundary declared smooth, a gap, an overlap, a line or a shading step; along one declared sharp (a cap's edge), the absence of a crisp crease. |
| V-C4 | Highlight continuity | Across a smooth region, highlights that band, kink or ripple. A ripple that the declared shape produces (the tangent rule's overshoot) is named as such and is not counted as a tessellation fault. |
| V-C5 | Sharp edges | A declared sharp edge that does not read as a crease, or a crease where none is declared. |
| V-C6 | Openings | An opening that does not read as an opening (no background or interior through it), or whose edge is ragged. |
| V-C7 | Materials | Rubber that does not read dark and matte, paint that does not read coloured with a soft highlight, chrome that does not read reflective, under the studio's lighting. Differences between destinations are reported, never judged as correct (TASK-037). |
| V-C8 | Proportion | A visible skew, offset or proportion that the declared dimensions do not explain (such as the diagonal offset V1 that review 1 recorded). |

## Findings

Images: one fresh build of the corrected specimens at `f0089c36` (the commit that carries the
criteria above), `docs/engineering/stage2-geometry-c277/checks/build_specimens.py --output
../OntoKin-local/c277/specimens/run-f0089c36`, whose record lies beside the images. Looked at on
2026-12-01 (America/Denver) by the Director: the three compact sheets, and a full-resolution crop
of the wheel and tire's side view.

| Specimen | Compact sheet | Large sheet | GLB | Renderer | Settings | Framing |
| --- | --- | --- | --- | --- | --- | --- |
| wheel-tire | `a5457b97009b…` | `0ba364b1438f…` | `50e0a2463eb5…` | Blender 5.2.5 LTS | `475b35626c10…` | new |
| curved-panel | `55c9f009deff…` | `d24cb6a63f2a…` | `67b44aa14548…` | Blender 5.2.5 LTS | `475b35626c10…` | new |
| instrument-housing | `0f710adc8f71…` | `cddc0bf57e33…` | `1847980c52cf…` | Blender 5.2.5 LTS | `475b35626c10…` | new |

| Specimen | V-C1 | V-C2 | V-C3 | V-C4 | V-C5 | V-C6 | V-C7 | V-C8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Wheel and tire | Complete in all four views. | No line or shading step at either revolution's seam in the side or three-quarter view. | No shared boundary declared. | Tire: smooth shading over the sidewalls and the crown. Wheel: in the crop, the chrome dish reflects the studio's area lights as smooth blobs and the floor and horizon as a continuous dark band; no faceting or banding. | The tread and bead edges read as creases on the tire's outline in the front and rear views; no crease elsewhere. | The bore reads as a hole: background grey through it in the side view. | Rubber dark and matte; chrome a bright mirror. | Proportion as declared: the tire's nominal diameter against the rim; the assembly now stands on its own origin with the axle site at the hub. |
| Curved panel | Complete in all four views. | No closed-profile seam. | The centre line, declared smooth, shows no line or step in the three-quarter view. | **Waves**: the front and rear silhouettes dip at the centre between two humps, and the roof undulates in the three-quarter view. Explained by the declared shape: the tangent rules' overshoot of about 14 mm (EXIT-DECISION, correction after review 1). Not a tessellation fault. | No crease declared; none seen. | Both windows read as openings, with background through them in the side view and clean, straight edges. | Paint red with a soft highlight. | The waves above are the only departure from the intended shape; they come from the declared tangents, not from a skew or offset. |
| Instrument housing | Complete in all four views. | No line at the shell's seam (its first knot, at the right side low) in the three-quarter view. | The front and back caps meet the shell at crisp creases, as declared. | Smooth shading over the swell; no banding. | Only the caps' edges read as creases. | The display window reads as an opening into the dark interior in the three-quarter view; in the side view it shows as two small steps in the top silhouette. | Paint blue-grey with a soft highlight; the bezel chrome. | **Corrected.** The front and rear outlines are symmetric and barrel-shaped, and the side view bulges equally at the top and the bottom: the middle sections now swell outward (V1 of review 1 corrected at `33a88b63`). |

**Summary.** No criterion found a fault of the representation or of the delivery. The curved
panel's waves are a property of the declared tangent rules and remain the shaping finding for
stage 3. The housing's diagonal offset is corrected.
