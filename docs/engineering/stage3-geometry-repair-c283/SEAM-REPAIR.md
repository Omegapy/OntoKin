# C283 seam repair: an opening at the first knot of a closed profile

The design note of TASK-009 (REQ-012, REQ-015, REQ-031; DEC-009). Written on 2026-12-04
(America/Denver) by the scope's Director before the backend changes.

## The defect

`ontokin/parametric/recipe.py` admits an opening of a closed profile whose knot span begins at
the first knot: it asks only `first_knot < last_knot` and, for a closed profile, no distance from
the first or last knot. The specification (section 4.3) agrees. The loft's tessellation in
`ontokin/parametric/backend.py` then collects the seam from the first and the last segment of every
section span:

```python
seam.add(name, u_line(span, 0, 0) + u_line(span, seg_count - 1, nu))
```

`u_line` reads the table of patches, which holds no patch that an opening removed. For an opening
from knot 0 the patches `(span, 0)` of its section spans are removed, and the lookup raises
`KeyError((span, 0))`, which the interface reports as `OKA-E-INTERNAL`. C282's enclosure avoided it
by starting its case profile at the back (C282's `NONCAR-TASK.md`, "Preparation notes"); a run at
planning placed the case written from `front-low` and met the error.

## The repair

The seam is collected only from patches that exist. For each section span it takes the first
segment's row at `u = 0` and the last segment's row at `u = 1` when both patches exist. Where an
opening has removed the first segment's patch, the seam has no second side over that span. The
iso-curve of the first knot is then a free edge of the last segment's patch, and the opening's own
curve `NAME:first_knot` already names it: the backend emits that curve from
`(span, (k0 - 1) mod segments)` at `u = 1`, which for `k0 = 0` is the last segment.

Nothing else in the loft changes. The sharp-edge curves already skip removed patches, and the caps
are not affected, because an opening never touches the first or last section.

The last segment of a closed profile, from the last knot back to the first, is never removed: an
opening's knot span does not wrap, so its last knot is at most the profile's last knot. The repair
therefore needs no case for a removed last segment.

## Why the result does not depend on the knot order

The closed profile's segments are fixed by its knots, their cyclic neighbours and their joints. A
cyclic rotation of the knot order gives the same segments in another order, so the patch net is
the same set of patches. The opening removes the same cells, named by the same knots. Only the
place of the seam and of the duplicated vertices moves with the first knot. The regression case
(`tests/test_parametric_seam_opening.py`, TASK-010 and TASK-011) checks this on the delivered
geometry for every admitted order.

## Compatibility (REQ-031)

- No constructor, public identifier, sidecar field, limit or contract version changes.
- A source whose lofts have no opening at a closed profile's first knot builds the same patches and
  the same seam lists as before, so its delivered bytes do not change. TASK-010 confirms this by
  delivering C282's judged revision and the existing examples after the change.
- A source with such an opening failed before with `OKA-E-INTERNAL`. It is now accepted and
  delivered as section 4.3 states. That is the only change in behaviour.
- The specification's change entry is dated 2026-12-04 and precedes the backend's commit.
