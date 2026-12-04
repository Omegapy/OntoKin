# C282: the non-car task, judged from the store

TASK-037 (REQ-027). Session 5's instrument enclosure is judged against its task sheet,
[NONCAR-TASK.md](NONCAR-TASK.md), which is part of the criteria record. The judge is
[checks/noncar.py](checks/noncar.py), and its record is [evidence/NONCAR.json](evidence/NONCAR.json), made at code
revision `5aad319e`. The record reads the session's raw event stream, a copy of its store (through the public
`inspect` and the delivered GLB) and the judged checks' record of the enclosure's deliveries
([evidence/NONCAR-CHECKS.json](evidence/NONCAR-CHECKS.json)). It never reads the model's report.

The result is a transfer check on one small object. It claims no general support.

## Result

| Part | Result |
| --- | --- |
| Construction | The model placed the four prepared components with `instantiate` (calls 14 to 17): `case` (`Case`), `display_glass` (`DisplayGlass`), `knob_upper` and `knob_lower` (`KnobDome`). That gave the assembled revision `5b8f5273` |
| Preview | Three previews delivered their images: the assembled revision (one image), then the width edit and the replacement, each with `compare_with` against the revision before (two images each) |
| The width edit, 240 → 300 mm (call 21, `eef1eef6`) | **passed**. `width`, `display_right` and `control_station` moved as declared, and every other value of the assembly stayed. On the delivered mesh, the case's and the glass's right ends moved by 60 mm and their left ends stayed. Each knob moved rigidly by 60 mm along the width only |
| The replacement (call 27, `50a6667e`) | **passed**. `knob_upper` ended. `knob_upper_pointer` has the class `KnobPointer`, its own identity and the carried `station`, `face`, `height` and `side`. The case, the glass and `knob_lower` kept their identity, values and mesh (largest move 0.0 m) |
| Deliveries (DL, structure, normals, Khronos, ID, RS) | pass at all six of the enclosure's accepted revisions |
| Deliveries (T2, the independent deviation bound) | **failed** at all six: the case's bound is 3.2822 mm, and 4.3239 mm after the width edit, against the 1.0 mm target. The bound's error observed at the samples is 0.1005 mm. The glass and the knobs are within the target |
| The product code | No name of either project's own classes or parameters appears in `ontokin/` unread. The hits that were read are listed below |

## The failed bound (T2)

The case is the prepared project's own loft, written by [checks/enclosure_source.py](checks/enclosure_source.py)
with the tessellation arguments the generator gave it (`section_loft("case", …, 6, 6, …)`). The model never chose them.

The scripted assembly of the preparation ran `tools/verify_parametric_glb.py` on each revision, which passed. It did
not run the independent deviation bound, so the bound's failure was first found here.

Section 4 of CRITERIA.md applies T2 to the non-car task's delivery. The target is unchanged, and the judged project
is not changed after its session. The failure stands as measured. It is the host's preparation fault, and it goes to
the decision.

## Corrections of the judge, kept

The first run ([evidence/NONCAR-RUN-1.json](evidence/NONCAR-RUN-1.json), code `a60b153e`) failed the replacement
for one reason only. It compared the store's class key `knob-pointer` with the class's source name `KnobPointer`.
The source declares `public class KnobPointer @ "knob-pointer"`. The judge now compares element keys
(`CLASS_KEYS`), as `compare_revisions` does for the car's wheel sets. Nothing else changed between the runs.

## The product code, read

- **`Enclosure`.** In `ontokin/reach_numeric.py` it has the numerical sense, an interval enclosure of a value.
- **`angular_steps` and `segment_divisions`.** They are arguments of the language's primitives, in the
  `parametric` backend, catalog and recipe.
- **`outer_radius`.** It occurs in examples of the authoring interface's comment and help text, paths from
  earlier projects.
- **The help topic `materials`.** In `ontokin/authoring/registry.py`, lines 244–245, it describes the material
  subset in the car's words: "the car's paint parameter", "the glazing is opaque". This is a finding of
  generality. The help names the subset through the car, so a non-car project reads a car's description. The
  text is part of the frozen interface (REQ-013), so it is recorded and not changed in this scope.

No line of product code was written for the enclosure.
