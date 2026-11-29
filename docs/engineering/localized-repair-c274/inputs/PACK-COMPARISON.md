# C274 reference packs side by side

TASK-016, under [TRIAL-CONTRACT.md](../TRIAL-CONTRACT.md) version 2, sections 2, 3 and 7. The
packs are `packs/ontokin/` (`1-workflow.md`, `2-language.md`) and `packs/blender-python/`
(`1-workflow.md`, `2-components.md`), sent in that order; their digests are in
[INPUTS.json](INPUTS.json). Equivalence is by kind of information, not by length. Both packs
take the tools' arguments from the route's tool definitions, and every example in them
changes another element or parameter than the one the requests name.

| Kind of information | OntoKin pack | Blender/Python pack | Route difference |
| --- | --- | --- | --- |
| How to inspect the design | `1-workflow.md` "Inspecting the design": `read_file` of the accepted `main.ok`/`hinges.ok`; `inspect` with selector, field groups, `limit`, cursor; the revisions and the source manifest in each response | `1-workflow.md` "Inspecting the design": `read_file` of any working-copy file with `offset`; `assembly.py` already in the first message | OntoKin's service answers structured queries about elements, values and edit targets; the Python route's design is read as text |
| How to change a parameter | `1-workflow.md` "Changing a parameter" (byte patches, `initializer_target`, `writable_spans`, whole-file and class scopes, the library pin; example on the action `travel`); `2-language.md` "Occurrences and overrides" and "Declarations and identity" | `1-workflow.md` "Changing a parameter" (`edit_file`, the layout of `RACKS`, `ACTIONS`, `EVENTS`, `SCENE`; example on the action `travel`); `2-components.md` "route/definitions.py" (how a finger takes its length and tint) | OntoKin changes the accepted program by one `edit` whose patches name their owning element; the Python route edits a working copy by exact text replacement |
| How units are written | `2-language.md` "Units": `value[unit]`, the unit symbols, the dimension aliases, the dimension rules, frames | `1-workflow.md` "Units": `(value, "unit")` pairs, the seven units the route knows, each parameter's dimension, the axes; `2-components.md` "route/quantities.py" | OntoKin has a general dimension system; the Python route has a table for this one assembly |
| How to validate | `1-workflow.md` "Validating": `validate` of a named accepted program or rejected candidate at the evaluated level | `1-workflow.md` "Validating": `build` on a copy of the working copy, its classification and output; `2-components.md` "route/build.py" | Contract section 3.1: the Python route can check its working copy before submitting; OntoKin checks a candidate when `edit` forms it and can recheck it by revision |
| How to submit | `1-workflow.md` "Submitting": `edit` is the submission; how the response shows accepted or not | `1-workflow.md` "Submitting": `submit` stages the working copy; the decision it returns | Contract section 3.1: on OntoKin editing and submitting are one call and the thread names the expected revision; on the Python route the runner names the parent |
| How to decline | `1-workflow.md` "Declining": `refuse` | `1-workflow.md` "Declining": `refuse` | None: the same tool and the same text |
| What a diagnostic means | `1-workflow.md` "Diagnostics": the fields of `ontokin.diagnostic/0.2`, the codes, `protocol_error`; an `OKL-E-UNIT` example of a time given for a length on another parameter | `1-workflow.md` "Diagnostics": the `C273-REFUSAL` line and its fields, exit statuses 3, 2, 1 and 0, an example of a time given for a length on another parameter and one of a length given for a duration; `2-components.md` "route/unit_check.py" | OntoKin's compiler checks every dimension; the Python route's unit check covers its listed lengths, and other dimension errors stop its build with status 2 |
| The supplied component definitions | `2-language.md` "Declarations and identity" (classes, parts, generated parts) with the library `hinges.ok` itself, which the thread reads through `read_file` | `2-components.md`: `definitions.py`, `quantities.py`, `unit_check.py`, `build.py` | OntoKin's definitions are source in the same language; the Python route's are Python modules that the pack describes |

Sizes, measured on the committed files: OntoKin pack 9,906 bytes against a target of about
10,000; Blender/Python pack 8,235 bytes against a target of about 8,000; working rules 726
bytes against a target of about 1,500.
