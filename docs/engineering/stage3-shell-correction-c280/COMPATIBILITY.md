# C280: the compatibility decision for the `knotwise` and `square` section joints

The record of REQ-008 (TASK-011, DEC-008), dated 2026-12-02 (America/Denver). It was written before the
specification's text and before any product code of the option. It rests on the recorded evaluation of
the focused cases ([SMALL-CASES.md](SMALL-CASES.md)) and confirms DEC-008's proposal without change.

Under decision 3 of the direction, a source, protocol, store or export version changes only when its
compatibility contract requires it. Existing meanings and defaults are preserved, and no parallel family
of source language, protocol, store and export is created.

| Identifier | Decision | Reason |
| --- | --- | --- |
| Source profile `parametric-0.1` | **kept** | The option is additive: a section's optional fourth argument gains two values, `"knotwise"` for an interior section and `"square"` for the first or last section. Every existing source keeps its text, its program revision and the curve and surface it denotes; `"smooth"` stays the default and `"bounded"` keeps its meaning. An implementation without the option refuses a source that names it with the existing `OKL-E-PARAMETRIC-SECTION`, so nothing is misread silently. |
| Delivery `ontokin.parametric-glb/0.1` | **kept** | A GLB holds meshes, regions, quality, stated bounds, named boundaries and sharp edges. None of these changes meaning: the option changes only which surface a recipe denotes, and the surface stays a smooth region whose tangents are continuous across every section and along every smooth or bounded knot. |
| Sidecar `ontokin.semantic-export/0.2` | **kept**, byte for byte, for every document whose recipes name neither `bounded` nor the new values | Unchanged meaning. |
| Sidecar `ontokin.semantic-export/0.3` | **kept**, byte for byte, for every document whose recipes name `bounded` and neither new value | Unchanged meaning. |
| Sidecar `ontokin.semantic-export/0.4` | **added**, for a document whose recipes name `"knotwise"` or `"square"` anywhere | A 0.2 or 0.3 reader that met either value could compute the wrong surface without noticing; the new values therefore travel only under a new identifier, which those readers refuse because their list of accepted contracts does not contain it. 0.4 is 0.3 plus the two section joint values, written as a section's `"joint"` field only for a section that names one. A document that names both `bounded` and a new value is 0.4. |
| Interface `ontokin.author/0.2` | **kept** | No operation, argument, result field or outcome changes meaning. The `artifact` handle of kind `semantic` names the sidecar's contract, as before. One help text names the new values. |
| Agent envelope `ontokin.agent/0.2` and the store | **kept** | Unchanged. |
| Diagnostics | **no new code** | A section joint outside `"smooth"`, `"bounded"`, `"knotwise"` and `"square"` keeps `OKL-E-PARAMETRIC-SECTION`, and so does `"square"` named on an interior section. A fourth argument that is not a string stays `OKL-E-TYPE`. |

The checkers compute the option with their own code and accept 0.2, 0.3 and 0.4:
`tools/parametric_deviation_bound.py`, `tools/verify_parametric_glb.py` and
`tools/parametric_shape_check.py`. An executed case (TASK-015) shows the readers of the base revision
refusing a 0.4 document.

The product change lies in `ontokin/parametric/` and in one help text of
`ontokin/authoring/registry.py`. No Python file directly in `ontokin/` changes.

Not proposed: free tangent vectors, a general spline kernel, a welded closure (it would need a second
shared boundary of the mirror), or any change to sections 4.1, 4.3 and 4.6 for sources that do not name
the option.
