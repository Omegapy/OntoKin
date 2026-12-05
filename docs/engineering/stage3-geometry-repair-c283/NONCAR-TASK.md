# C283: the non-car task, an instrument enclosure

The task sheet of TASK-015 (REQ-013, REQ-014, REQ-022, DEC-010, DEC-011), written on 2026-12-04
(America/Denver) before any judged session. It is part of the criteria record. It is C282's task sheet
([NONCAR-TASK.md](../stage3-static-exterior-c282/NONCAR-TASK.md)) with the differences that the section
"What differs from C282's task sheet" lists; the task itself is unchanged. The project is
`examples/authoring/instrument-enclosure-fine/`, written by
[checks/enclosure_source.py](checks/enclosure_source.py) (`--check` reports no difference). The record of
the host's scripted assembly is [evidence/ENCLOSURE-ASSEMBLY.json](evidence/ENCLOSURE-ASSEMBLY.json).

## What differs from C282's task sheet

| What | C282 | C283 | Why |
| --- | --- | --- | --- |
| The project | `examples/authoring/instrument-enclosure/` (keeps its bytes) | `examples/authoring/instrument-enclosure-fine/` | C282's records and examples keep their bytes (REQ-003) |
| The case's divisions | 6 along each profile segment and 6 across each section span | 13 and 13 | C282's case delivered a deviation bound of 3.28 mm at 240 mm and 4.32 mm at 300 mm against the unchanged target of 1.0 mm (T282 REQ-027 not met). At 13 and 13 the bound is 0.70 mm assembled and 0.92 mm widened (REQ-013, DEC-010; the section "The selected divisions") |
| The case's profile | starts at its back | unchanged: starts at its back | DEC-009: the corrected enclosure differs from C282's only in its divisions. C282's reason for it, the seam defect, is repaired (SEAM-REPAIR.md) |
| The scripted assembly | checks each delivery with the independent GLB checker | judges each state by every row: the deviation bound T2, the GLB checker, the normal rows, the Khronos validator and RS | REQ-014: the bound is part of the preparation of every prepared object |
| The task, its steps, its expected changes and its preserved properties | as written | unchanged | DEC-011 |

Every other line of the project's source is C282's: the four components, their parameters, the materials,
the assembly's dimensions and derived values.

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

`checks/enclosure_source.py --assemble WORK_DIR --tools TOOLS_DIR` performs steps 1 to 3 through the
concise interface in process, in a scratch store. It then exports the three states that the task reaches
(assembled, widened, replaced) and judges each by row T2 (`tools/parametric_deviation_bound.py` for every
region of every part, against 1.0 mm), the GLB checker, the normal rows, the Khronos validator with the
Three.js loader (C279's `check_delivery.check_dir`, unchanged) and row RS (the tessellation and output
limits, and each request of the assembly under C279's counting harness beside 100,000 operations and
30,000 ms). It is the host's preparation, not the model's work.

## The selected divisions

DEC-010 started from 13 divisions in each direction, the handoff's candidate, and allowed more if a state
failed. None did, so 13 and 13 are kept. The glass (1 and 1) and the knobs (48 and 4) keep C282's settings:
their bounds are within the target. The case's bound, from the record:

| State | Width | The case's bound | Target |
| --- | ---: | ---: | ---: |
| assembled | 240 mm | 0.700 mm | 1.0 mm |
| widened | 300 mm | 0.922 mm | 1.0 mm |
| replaced | 300 mm | 0.922 mm | 1.0 mm |

The bound grows with the width because the divisions are counted per span, so a longer span has longer
cells. The record gives every region's bound and the largest request's operations.

## Preparation notes

C282's two findings, with what C283 did about them:

- **An opening at a closed profile's seam.** In C282 an opening that starts at the first knot of a
  closed profile failed inside the loft's tessellation (`OKA-E-INTERNAL`). C283 repaired it
  (SEAM-REPAIR.md, `evidence/SEAM-CASES.json`): such an opening is valid, and C282's enclosure written
  from `front-low` assembles and passes the GLB checker. The case keeps its profile's start at the back
  (DEC-009).
- **The joint between unevenly spaced sections.** With the default joint, the case's stations (0, 15,
  170, 240 mm) carried the loft 1.2 mm past its first section, and the checker found folded triangles
  there. The interior sections name `knotwise` (C279's joint, as the car's panels do), and the
  checker passes.

## Preparation effort

Recorded in [EFFORT.md](EFFORT.md) (category preparation), from the scope's effort record.
