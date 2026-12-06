# C284 selection of the assemblies

TASK-006 of PLAN-20261206-F7AFD82A; REQ-005, DEC-006. Written and committed before any part of
either route is prepared for a selected assembly. The probe below ran in a scratch directory outside
every checkout and committed nothing.

## Criteria

An assembly is selected only if all of these hold:

1. **Unfamiliar.** No example, test, fixture, trial or model session of the project has used it
   ([FAMILIARITY.md](FAMILIARITY.md)).
2. **Both routes, same means.** Every part can be built on both routes from the same parameters
   with the geometry that both have: on the OntoKin route `parametric-0.1`'s `section_loft` and
   `revolve`; on the Blender/Python route meshes from explicit vertex and face lists. Every part is
   placed by a translation along the assembly's axes, so neither route needs a rotation that the
   other lacks.
3. **The five kinds and the sibling case.** The assembly allows a small construction task of four to
   six parts, an ordinary local edit, a dependent dimension change (a named dimension from which other
   parts' values are derived), a component replacement, and a value that both routes reject. It holds
   at least three identical-looking occurrences of one component, told apart only by their place.
4. **Within the unchanged limits**, measured by the probe before the selection.
5. **Small enough** that one practice attempt can finish well inside the ceilings that the owner
   authorized (DEC-014), and neutral in kind: an ordinary object of no maker.

Together the selected assemblies should use both kinds of geometry of `parametric-0.1` (lofts and
solids of revolution).

## The probe (2026-12-06, 02:20Z to 02:22Z; scratch only)

The probe's times are those of the session record; an earlier version of this record gave an estimate, 02:40Z to 03:05Z, that ran ahead of the clock.

- **OntoKin route.** A scratch project with a flat-faced leg (a `section_loft` of two rectangular
  sections, placed by sign parameters along X and Z) and a lantern (a `revolve` of six knots at 48
  angular steps), bound to an assembly's named dimensions, was created and assembled through the
  concise interface in process (`AuthoringInterface`): four legs and three lanterns by `instantiate`,
  then a dependent edit of the assembly's length. Every request took 0.03 s to 0.32 s against 30 s a
  call and 30,000 ms a request; the delivered GLB of seven parts was 98 kB. The heaviest part is the
  lantern (48 × 6 faces).
- **Rejected values on the OntoKin route.** With the leg's size bound to an authored literal of the
  assembly, `0 mm` was refused with `OKL-E-PARAMETRIC-PROFILE` (knots 0.0 m apart; minimum 0.0001 m),
  `-20 mm` with `OKL-E-PARAMETRIC-SECTION` (stations must increase strictly), and `45 mm` was
  accepted. A lantern radius of `0 mm` was refused with `OKL-E-PARAMETRIC-REVOLVE` (a revolved
  profile needs x of at least 0.001 m). A refused edit left the accepted revision unchanged. A
  part's own parameter that holds only its class default has no authored literal and cannot be
  edited (`not_editable`); the prepared projects therefore bind each editable value to an authored
  literal of the assembly or set it at `instantiate`.
- **Blender/Python route.** In the pinned Blender 5.2.5 (headless, factory settings, offline), the
  same four legs and one lantern were built from explicit vertex and face lists, with each part's key
  and class as custom properties, and exported to GLB twice: both GLBs have the SHA-256
  `ee17841f…e6c0`, and the key and class arrive in each node's `extras`. So DEC-009's build is
  usable, and Blender 4.3.2 is not needed.

Nothing of the probe is committed; its outputs lie under `../OntoKin-local/c284/` (`c284-probe-*`,
`probe-blender/`).

## The selected assemblies

Both are confirmed as DEC-006 proposed them. Units are millimetres; Y is up, the assembly's origin is
on the floor at its centre.

### 1. Workbench (`workbench`)

A rectangular workbench: a **top**, **four identical legs**, **four rails** under the top between the
legs (two long rails at the front and back, two short rails at the left and right) and a **lower
shelf** between the legs. All parts are boxes with flat faces (lofts of rectangular sections).

- Named dimensions: **length** 1600 (along X), **depth** 700 (along Z), **height** 900, with the
  **leg size** 60, the **top thickness** 40 and the **shelf height** 150 (the shelf's underside above
  the floor).
- Derived from them: the legs' places (inset 50 from the top's edges), the legs' length (height less
  the top's thickness), the rails' lengths (between the legs' inner faces) and the shelf's size.
- Replacement variant: a **tapered leg**, the same height, narrowing toward the floor.
- Value that both routes reject: a leg size of zero or less (a section of no width).

### 2. Lamp post (`lamp-post`)

A street lamp post: a **base**, a **pole**, a **crossbar** on top of the pole, and **three identical
lanterns** standing on the crossbar. Base, pole and lanterns are solids of revolution; the crossbar
is a box.

- Named dimensions: **pole height** 3000 and **crossbar length** 1200, with the **pole radius** 50
  and the **lantern radius** 90.
- Derived from them: the crossbar's height above the floor (on the pole's top), the lanterns' stations
  along the crossbar (both ends less a margin, and the middle) and the lanterns' mounting height.
- Replacement variant: a **conical lantern** of the same mounting.
- Value that both routes reject: a lantern radius (or pole radius) of zero or less (a revolved
  profile that reaches the axis).

Each assembly's specification ([assemblies/](assemblies/)) gives every part with its parameters,
units, rejected values and place.

## The candidates considered and not selected

| Candidate | Why not selected |
| --- | --- |
| A pergola (posts, beams, identical rafters) | DEC-006's alternative for the workbench. Its parts are all boxes, like the workbench's, so it adds no second kind of geometry; kept in reserve. |
| A signal head (a housing with three identical lens units) | DEC-006's alternative for the lamp post. Its lens units face sideways, so a revolved lens needs a rotation that neither route then gives the same way without new means; kept in reserve. |
| The keyed rack (C253), the wall cabinet (C276), the car, the instrument enclosure and housing, the wheel and tire, the curved panel, every project under `examples/authoring/` | Familiar: used by an example, a trial or a model session (FAMILIARITY.md). |
| A chair or a table with turned legs | A turned leg on a sloped or splayed leg needs a rotation. |
| A bookshelf | Its identical shelves are told apart by height only, like the rack's slots, which C253 to C275 already used. |

## What could favour either route

The comparison measures complete workflows; these features are named before any route is prepared so
that the report can read any difference against them.

| Feature | Could favour | Why |
| --- | --- | --- |
| Derived values (the legs' places, the rails' lengths, the lanterns' stations) | either, depending on preparation | On the OntoKin route the assembly derives them and the parts bind to them, so a dependent change is one edit. On the Blender/Python route the design computes the same values from the same named dimensions in Python, so the same change is one edit of one line. Both starting states hold the same derivations (REQ-009). |
| Construction of four to six parts | Blender/Python | One file write can add every part on the Blender/Python route; the OntoKin route needs one `instantiate` per part, each with its bindings. |
| The replacement of one of several identical parts | OntoKin | `replace` keeps the place and carries the matching values; on the Blender/Python route the agent changes the part's function call and must keep its place and key itself. |
| Recovery from a rejected value | either | Both routes reject the same values by the parts' rules: the OntoKin route at the edit, the Blender/Python route at its build and its submit. |
| Solids of revolution (the lamp post) | OntoKin, slightly | `revolve` is a primitive of the profile; on the Blender/Python route the supplied parts give the same solids by functions, so the agent calls a function either way. |
| Free-form code | Blender/Python | The agent may write any Python, including loops, where the OntoKin route accepts only its operations. |
| Short tool results | OntoKin | The concise interface returns short results by design; the Blender/Python route returns files and build reports. |
