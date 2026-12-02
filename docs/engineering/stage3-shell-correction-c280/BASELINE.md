# C280 baseline: what the correction is compared with

Recorded on 2026-12-02 (America/Denver) by TASK-006 and TASK-007, at the base revision
`423be7ac514e93895dd998da3a613ba107432b7e` plus records only, before any change of geometry code
(REQ-004). The numbers and hashes are in [evidence/BASELINE.json](evidence/BASELINE.json), written by
[checks/baseline.py](checks/baseline.py). C279's records, scripts, sources and examples are read and
run, never changed.

## C279's external outputs (TASK-006, REQ-038)

Every entry of C279's [outputs manifest](../stage3-first-shell-c279/evidence/OUTPUTS.json) was
hashed under the directory beside the clone (`OntoKin-local/c279`) by
[checks/hash_c279.py](checks/hash_c279.py): **239 entries checked, 239 match** in size and SHA-256,
1,318,431,581 bytes. None is missing or differs. These outputs are used below only after this check.

## C279's judged shell, delivered again

C279's `regenerate.py`, run unchanged in this scope's worktree at the base revision with a new output
directory, delivered the judged shell again from its committed bundle
(`evidence/judged-bundle.json` of C279) with the recorded bytes:

| Item | Value |
| --- | --- |
| Program revision | `sha256:c48a2aaa138a2dff326b578b6c5ba80191f39181493f8b12c3ea144e2f173934` |
| GLB SHA-256 | `1e936bc12cfeab768fa8ce98fbe2ab3328b2ddd5993764bd9e9ad24a23367d3d` |
| Sidecar SHA-256 (`ontokin.semantic-export/0.3`) | `44ce6c54266c0a6fb1f4b63b1c4c5eeafa5c7734fb43bfc45d722bd25f73d03d` |
| Fixed views (image SHA-256) | `ad357438a0f2db2db97a4bc51ead29f58318193bc17efb9b513aca343593bf8b` |
| Highlight-line view (image SHA-256) | `3cbb6913a068a8ff24f4cbdabaf9d12f7e3b6015c9c5264749106bbf1fd39ff7` |
| Dimensions | wheelbase 2,700 mm, overall height 1,500 mm, arch crown clearance 60 mm |

All five agree with C279's manifest, the views byte for byte. The old shell is reproducible as the
old shell.

## The old shell's recorded failures, as diagnostics

C279's diagnostic `checks/view_measures.py`, run unchanged on the kept judged delivery (whose bytes
match the manifest), gives a record identical to C279's
[VIEW-MEASURES.json](../stage3-first-shell-c279/evidence/VIEW-MEASURES.json). Its own label applies:
these are **diagnostics of the views; no tolerance row and no verdict**. The acceptance checks of this
scope are the new rows O1, O2, G1 and G2 of
[the task's requirements](../../workflow/tasks/C280/REQUIREMENTS.md), evaluated independently.

| Section | Part | Station | Top-centre chord slope | Silhouette slope at the station | Factors (x, y, z) |
| --- | --- | ---: | ---: | ---: | --- |
| `windshield-low` | cabin | 2.8832 m | −1.165 | −0.083 | (0, 0, 1) |
| `bumper` | front body | 4.100 m | −0.215 | −0.042 | (0, 0, 1) |
| `nose` | front body | 4.280 m | −0.267 | −0.037 | (0.3993, 0, 1) |
| `tail` | rear body | 0.120 m | 0.333 | 0.050 | (0.3679, 0, 1) |
| `rear-bumper` | rear body | 0.300 m | 0.134 | 0.010 | (0, 0, 1) |

The centre-line ridge, as the angle between the two mirrored halves' normals near the centre plane:
front body at its nose end 14.52° (13.75° to 15.37° over 139 vertices), rear body at its tail end
14.50° (13.72° to 15.37° over 126 vertices). The terrace heuristic finds one terrace, at 2.877 m on the
cabin.

## The earlier overshoot case

C277's curved panel (`examples/authoring/curved-panel/bundle.json`), the case of the smooth rule's
overshoot next to a smooth knot or section whose neighbours lie at one height. The independent shape
evaluation `tools/parametric_shape_check.py` measures its surface at most **13.979 mm** above its
highest knot (1.380 m; the surface reaches 1.39398 m). C277 recorded about 14 mm. It stays a control:
the new option must not bring this departure back where a source names it.

## The six existing parametric examples

C279's `checks/byte_identity.py`, run unchanged at the base revision, built `curved-panel`,
`design-targets`, `instrument-housing`, `material-set`, `static-assembly` (the 103-part assembly)
and `wheel-tire`. Every GLB and every sidecar (all `ontokin.semantic-export/0.2`) is byte-identical to
C279's [BYTE-IDENTITY.json](../stage3-first-shell-c279/evidence/BYTE-IDENTITY.json); the hashes are in
BASELINE.json.

## C279's sources that name `bounded`

`examples/authoring/body-section/main.ok` and `bundle.json`,
`examples/authoring/compact-car-shell/main.ok` and `bundle.json`, and C279's judged bundle. Their
SHA-256 are in BASELINE.json; they must deliver their present bytes after the option is added
(REQ-005). The instrument housing's source does not name `bounded`.

## Outputs

Kept under `OntoKin-local/c280/baseline` beside the clone: the output check, the regeneration's
REGENERATE.json and log, the diagnostic's record and the examples' build record. They are listed in
the scope's outputs manifest at closing.
