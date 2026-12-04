# C282: the non-car task, an instrument enclosure

The task sheet of TASK-016 (REQ-027, DEC-011), written on 2026-12-03 (America/Denver) before any judged
session. It is part of the criteria record. The project is `examples/authoring/instrument-enclosure/`,
written by [checks/enclosure_source.py](checks/enclosure_source.py) (`--check` reports no difference).
The record of the host's scripted assembly is
[evidence/ENCLOSURE-ASSEMBLY.json](evidence/ENCLOSURE-ASSEMBLY.json).

The result of the session is a transfer check on one small object. It shows whether the same tools and
abstractions serve an object other than the car without a special path. It claims no general support.

## The object

A small instrument enclosure, the size of a bench meter, of the profile parametric-0.1. The project's
entry declares four placeable components, each with a public `parent_frame` and `offset`:

| Component | What it is | Parameters a model binds |
| --- | --- | --- |
| `Case` | The body: a loft along its width with flat faces and rounded edges, capped at both ends, with a display opening in its front face between the sections `display-left` and `display-right` | `width`, `height`, `depth`, `corner`, `display_left`, `display_right`, `paint` |
| `DisplayGlass` | A thin closed box over the opening, 1 mm in front of the face, reaching 3 mm past the opening's edges; the glass material | `height`, `depth`, `corner`, `display_left`, `display_right` |
| `KnobDome` | A round control knob with a domed top, chrome | `station`, `face`, `height`, `side` |
| `KnobPointer` | A control knob with a wide skirt and a narrow cap, black rubber | `station`, `face`, `height`, `side` |

The two knobs have the same attachment parameters, so either can replace the other. A knob stands on
the front face at `station` along the width, a fifth of the height above (`side` 1) or below (`side`
−1) the middle.

The assembly object `enclosure` (class `Enclosure`) holds the named dimensions and the paint: width
240 mm, height 90 mm, depth 120 mm, corner 10 mm, display margin 15 mm, control zone 70 mm. It derives
three values from them:

- `display_right = width − control_zone`, the opening's right edge;
- `control_station = width − control_zone / 2`, the knobs' station;
- `face = depth / 2`, the front face.

At the starting revision the assembly holds no component. Every material is in the subset of the help
topic `materials`: paint, glass, chrome and rubber.

## The task

In one session, through the concise interface of REQ-013 (the interface that the car's sessions use):

1. **Construction.** Add the case, the display glass and two dome knobs, upper and lower, with
   `instantiate`. Bind each component's parameters to the assembly's, so that each part follows the
   assembly's dimensions.
2. **A dependent change.** Widen the enclosure from 240 to 300 mm with one edit of `enclosure.width`.
   The opening's right edge, the glass and the knobs follow through the bindings.
3. **A replacement.** Replace the upper knob with a `KnobPointer` through `replace`, keeping its
   place.
4. **A look.** Look at a comparable preview of the change in width (`preview` with `compare_with`).
5. **Delivery.** Read the result back. The host exports a fresh GLB and sidecar and checks them.

## Expected changes

From the assembled revision:

| After | What changes |
| --- | --- |
| the width edit | `enclosure.width` 240 → 300 mm. Through the bindings: the case's right end 240 → 300 mm; `display_right` 170 → 230 mm, so the opening's right edge and the glass's right end (173 → 233 mm) move; `control_station` 205 → 265 mm, so both knobs move along the width |
| the replacement | The part `knob_upper` (`KnobDome`) is gone and `knob_upper_pointer` (`KnobPointer`) is added at the same place, with `station`, `face`, `height` and `side` carried |

## Preserved properties

Each is shown on the stored source (store read) and on the delivered mesh where it has geometry:

- the height, depth, corner, display margin, control zone and paint of the assembly, and of each
  part that binds them;
- the opening's left edge (15 mm) and the glass's left end (12 mm);
- the knobs' heights on the face (±18 mm from the middle) and their face (60 mm);
- after the width edit: the identity, class and values of every part, apart from the bound values
  that the width moves;
- after the replacement: the case, the glass and `knob_lower`, each with its identity, class and
  values.

A successful edit or replacement must not be counted while any of these is lost.

## How it differs from each worked example

The existing worked examples' tasks were edits of single parameters and one added part (DEC-011):

| Example | Its task | What this task needs that it did not |
| --- | --- | --- |
| The keyed rack (C276, `rack-100`) | Edits of a keyed assembly's single values, from a frozen hinge library; every part was authored in the source | A construction from separate prepared components, bound to the assembly by the model; a replacement of a part's class |
| The wall cabinet (C276, `second-object`) | A new assembly written from the rack's kinds of parts, then edits of single values | Placeable components that the model adds, a change that moves several parts through derived values, and a replacement |
| The instrument housing (C277, `instrument-housing`) | Edits of single parameters of a housing whose shell and bezel were already parts of the source | The parts are added by the model; the opening and the glass are separate components that must follow one dimension together; a replacement |
| The section-option cover (C280, `section-option-cover`) | An example of the section option `knotwise`, with no model task | A model task at all, with construction, a dependent change, a replacement and a checked delivery |

Like the car, the task uses `instantiate`, `edit`, `replace`, `inspect` and `preview`. Unlike the car, it
has a closed-profile body capped at both ends, an opening in a flat face, and solids of revolution
placed on a face by a station and a side.

## The host's scripted assembly

`checks/enclosure_source.py --assemble` performs steps 1 to 3 through the concise interface in
process, in a scratch store. It then exports each revision and runs `tools/verify_parametric_glb.py`
with the sidecar. It proves that the project can be assembled as the task intends. It is the host's
preparation, not the model's work. Its record gives each revision, each step's acceptance, and each
delivery's digests and checker result. The starting revision has no component placed, so its GLB
declares no parametric object and the checker is not run on it.

## Preparation notes

Two findings were made while preparing the project. Neither changes the product in this scope:

- **An opening at a closed profile's seam.** When a loft's opening starts at the first knot of a
  closed profile, the loft's tessellation fails with an internal error. The interface reports
  `OKA-E-INTERNAL`; the cause is a `KeyError` in the seam lines of `ontokin/parametric/backend.py`.
  It should be refused with a diagnostic. The case's profile therefore starts at its back, so that
  the opening lies away from the seam. This is a defect of the product, recorded for the report; it is
  not repaired here.
- **The joint between unevenly spaced sections.** With the default joint, the case's stations (0, 15,
  170, 240 mm) carried the loft 1.2 mm past its first section, and the checker found folded triangles
  there. The interior sections name `knotwise` (C279's joint, as the car's panels do), and the
  checker passes.

## Preparation effort

On 2026-12-04 (UTC), apart from the sessions' times, tool calls and tokens: about 01:48 to 02:05, the
design, the generator, the two findings above and the scripted assembly (each run about 10 s).
