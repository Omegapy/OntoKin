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

## Dated entry, 2026-12-02: the base revision's readers on a 0.4 document (TASK-015)

The executed case did not show what the paragraph above expected of all three readers. Given focused
case 4's 0.4 sidecar (section joints `knotwise` and `square`) and its GLB, the base revision's readers
(`423be7ac`) behaved as follows; the record is
[evidence/CONTRACT-REFUSAL.json](evidence/CONTRACT-REFUSAL.json):

| Base reader | Outcome | What it takes from the recipe |
| --- | --- | --- |
| `tools/parametric_deviation_bound.py` | **refuses**: "expected sidecar contract ontokin.semantic-export/0.2 or ontokin.semantic-export/0.3" | builds the control net from the recipe |
| `tools/parametric_shape_check.py` | **refuses**, with the same message | evaluates the recipe's surface |
| `tools/verify_parametric_glb.py` | **does not refuse**: it judges the delivered normals and passes them | reads the GLB under its own contract `ontokin.parametric-glb/0.1`, which this scope keeps, and from the sidecar only the names of the sharp knots; it never read the sidecar's contract at the base revision and computes no surface from the recipe |

The two readers that compute a surface from the recipe, the risk that the new identifier exists to
prevent, refuse it. The GLB checker cannot misread a section joint, because it reads none; but TASK-015's
acceptance line "each refusing a document of the new contract" is **not met as written** for it, and
nothing at the base revision can be changed to meet it. The candidate's GLB checker does read the
sidecar's contract (0.2 to 0.4) and refuses another one. This entry corrects the paragraph above and does
not replace it. The item is reported to the owner as unmet; only the owner can close it, by a revision of
the requirements document or a decision recorded in OWNER-DECISIONS.md.

## Byte identity at the candidate (TASK-015)

The base revision's product (`423be7ac`, in the check worktree, put first on the import path) and the
candidate's product (`c52e4e44`) each delivered, through the concise interface, the six existing
parametric examples and C279's three sources that name `bounded`; every source was read from the
candidate's checkout. All nine are byte-identical in GLB and sidecar, with the same program revision:
the six examples under 0.2, the body section and the judged shell under 0.3. C279's prepared shell
project names `bounded` in its component classes but places no body part yet, so its delivery carries
no recipe that names it and is 0.2 at both. The judged shell delivered at the candidate has the program
revision, GLB and sidecar that C279 recorded, and rows O1 and G2, applied to it, report the failures
that TASK-012 recorded (O1 at the five sections and five more; G2 at 176.6° and 176.3°). The record is
[evidence/BYTE-IDENTITY.json](evidence/BYTE-IDENTITY.json), written by
[checks/byte_identity.py](checks/byte_identity.py):

    PY=.venv/bin/python; S=docs/engineering/stage3-shell-correction-c280/checks/byte_identity.py
    $PY -B $S deliver --checkout ../c280-check --output DIR/base.json
    $PY -B $S deliver --checkout . --output DIR/candidate.json
    $PY -B $S refuse --checkout ../c280-check --sidecar DIR/unequal-spacing-and-end.semantic.json \
        --glb DIR/unequal-spacing-and-end.glb --output DIR/refusal.json
    $PY -B $S compare --base DIR/base.json --candidate DIR/candidate.json --refusal DIR/refusal.json \
        --judged-sidecar DIR/candidate-judged/shell.semantic.json --work DIR/work \
        --evidence docs/engineering/stage3-shell-correction-c280/evidence/BYTE-IDENTITY.json \
        --refusal-evidence docs/engineering/stage3-shell-correction-c280/evidence/CONTRACT-REFUSAL.json
