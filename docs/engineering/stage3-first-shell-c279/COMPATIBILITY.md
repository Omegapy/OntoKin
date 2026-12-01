# C279: the compatibility decision for the `bounded` joint

The record of REQ-012 (TASK-022, DEC-009), dated 2026-12-01 (America/Denver). It was written before
the specification's text and before any product code of the option. It rests on the recorded
evaluation in [BODY-SECTION.md](BODY-SECTION.md).

Under decision 3 of the direction, a source, protocol, store or export version changes only when
its compatibility contract requires it. Existing meanings and defaults are preserved, and no
parallel family of source language, protocol, store and export is created.

| Identifier | Decision | Reason |
| --- | --- | --- |
| Source profile `parametric-0.1` | **kept** | The option is additive. A knot's joint gains the value `"bounded"`, and `section(name, station, profile)` gains an optional fourth argument, `"smooth"` (the default) or `"bounded"`. Every existing source keeps its text, its program revision and the curve and surface it denotes. A source that names the option is new text. An implementation without the option refuses it with the existing diagnostics (`OKL-E-PARAMETRIC-KNOT`, `OKL-E-TYPE`), so nothing is misread silently. |
| Delivery `ontokin.parametric-glb/0.1` | **kept** | A GLB holds meshes, regions, quality, stated bounds, named boundaries and sharp edges. None of these changes meaning. A bounded knot is a smooth knot for the sharp-edge declaration and the normal check, because its tangent is continuous. |
| Sidecar `ontokin.semantic-export/0.2` | **kept for every document that does not use the option**, byte for byte; **`ontokin.semantic-export/0.3`** for a document whose recipes name `bounded` anywhere | A 0.2 reader that met `"bounded"` could take it for another joint and compute the wrong curve without noticing. The new value therefore travels only under a new contract identifier, which such a reader refuses. 0.3 is 0.2 plus two things: the knot joint value `"bounded"`, and a section's `"joint": "bounded"`, written only for a section that names it. The delivery writes 0.3 only when needed, so existing documents keep their bytes. |
| Interface `ontokin.author/0.2` | **kept** | No operation, argument, result field or outcome changes meaning. The `artifact` handle of kind `semantic` names the sidecar's contract, as before. |
| Agent envelope `ontokin.agent/0.2` and the store | **kept** | Unchanged. |
| Diagnostics | **no new code** | A wrong joint value keeps `OKL-E-PARAMETRIC-KNOT`. A wrong section joint is `OKL-E-PARAMETRIC-SECTION`. A fourth argument that is not a string is `OKL-E-TYPE`. |

The checkers compute the option themselves, as DEC-009 requires: `tools/parametric_deviation_bound.py`,
`tools/verify_parametric_glb.py`, where a bounded knot is smooth, and `tools/parametric_shape_check.py`.
Each accepts both sidecar contracts and computes the limited tangents with its own code.

Not proposed: free tangent vectors, a general spline kernel, or any change to sections 4.1 and 4.3
for sources that do not name the option.
