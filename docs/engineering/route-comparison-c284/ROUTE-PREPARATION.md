# C284 route preparation

TASK-011 and TASK-012; REQ-009, REQ-016, REQ-018, REQ-024, REQ-029. How each route was prepared for the
two selected assemblies, what was checked, and what was repaired. The two specifications
(`assemblies/<assembly>/SPEC.md`) came first, written apart from either route, and `assemblies/geometry.py` computes
from them alone each part's expected values, bounds and place. Both routes are generated from that one source, and
both are judged against it.

## The OntoKin route (TASK-011)

**What the agent receives.** For each assembly, the prepared project is `examples/authoring/workbench` or
`examples/authoring/lamp-post` (`main.ok` and `bundle.json`). Each holds:

- one placeable component (class) for each part class of the specification, with that class's parameters, a
  public `parent_frame` and `offset`;
- an assembly object (`workbench` or `lamp_post`) that holds the named dimensions as authored values and the
  derived values as declarations.

The **empty** starting state is that project with no part. The **assembled** starting state
(`routes/ontokin/starts/<assembly>-assembled.json`) is the source that the concise interface writes when a
scripted construction instantiates every part of the specification's assembled table into the empty project. The
assembly checks that the source it writes is exactly that bundle. The generator, `routes/ontokin/projects.py`,
writes all of it, and its `--check` reports no difference. No existing project under `examples/authoring` changed.

**The scripted assembly.** `projects.py --assemble` runs through the concise interface in process, in a new store:

- for each assembly, the scripted construction of the assembled state;
- from the assembled state, the scripted reference of each **practice** case (`routes/ontokin/reference.py`, whose
  actions are derived from each task's declaration).

No scored variant was run. Their one permitted execution is TASK-018's reference run.

Every state that a task starts from or that a practice case reaches is judged by C279's `check_delivery.check_dir`,
unchanged:

- T2: the independent deviation bound, against 1.0 mm;
- the GLB checks;
- the normals;
- Khronos validation with Three.js.

Each state is also judged by row RS. Its tessellation units are compared with the product's limits, through C283's
`resources`. Each request's counted operations and elapsed time are measured under C279's harness, unchanged, and
compared with 100,000 operations and 30,000 ms.

Run N003 (`../OntoKin-local/c284/ontokin-assembly-3`, 242.8 s) **passed every row in every state**
(`evidence/ONTOKIN-ASSEMBLY.json`):

| Assembly | Largest T2 bound | Largest tessellation units (limit 4,000,000) | Largest counted operations of a request (limit 100,000) |
| --- | ---: | ---: | ---: |
| workbench | 0.001 mm | 412 | 23,449 |
| lamp post | 0.77 mm (LP-P2; 0.63 mm at the named dimensions) | 42,185 | 12,037 |

The empty state holds no mesh, so the rows that judge a mesh record that they do not apply to it.

**One repair (R001).** In run N002, every lamp-post state with a solid of revolution failed T2: the bound was
6.24 mm against 1.0 mm. Each straight profile segment was revolved with one division, and the independent bound of
a 48-step solid with one division exceeds the target. Measured in scratch at the named dimensions:

| Solid | Bound by number of divisions |
| --- | --- |
| Base | 1.85 mm (4), 1.12 mm (8), 0.75 mm (16) |
| Lantern | 0.56 mm (4), 0.38 mm (8) |
| Pole | 0.51 mm (4), 0.31 mm (8) |

A practice case enlarges the base's radius to 220 mm, so the prepared project gives the base 24 divisions and the
others 8. A subdivided straight segment adds no shape: every part's bounds and place are unchanged. The target was
not loosened. The defect belongs to this prepared object, not to the product. The product takes its divisions from
the project, and the project now sets them.

**The product is unchanged.** `git diff 6baa9228 -- ontokin/` is empty. A word search of `ontokin/` finds none of
the assemblies' distinctive class, role or parameter names: Workbench, LampPost, workbench, lamp_post, leg_tapered,
LegTapered, rail_long, RailLong, lantern_cone, LanternCone, crossbar, lantern, shelf, leg_size, top_thickness,
pole_height, crossbar_length, lantern_margin, base_radius. The generic words of the specifications (length, radius,
height, depth, size, base, mount, elevation) appear in it only as the language's and the previewer's own vocabulary.

**A fault of the script (R002).** In run N001, the call of C279's counting harness for an edit passed the
interface's `set` list where the harness takes one change. It was fixed before N002, and no judged result was
affected.

## The Blender/Python route (TASK-012)

**The Blender build.** The route uses Blender 5.2.5 (DEC-009), the build that lay beside the clone at planning
(`../OntoKin-local/tools/blender-5.2.5-macos-arm64`). Its identity is in `evidence/BLENDER-IDENTITY.json`:

- the executable's SHA-256, `80e4b0ef…595a`, the same as C276's record of the dependency;
- a manifest of the 6,500 files of the bundle and one of its glTF exporter's files;
- its code signature, verified;
- two runs of C273's identity probe, which agree.

**What the agent receives.** For each assembly, a starting closure (`designs.py`):

- `assembly.py`, the design the agent edits: an ordinary Python file that holds the named dimensions and the
  derived values as variables, and `PARTS`, one call of a part function for each part, with its key and its values
  bound to the assembly's variables;
- three files the agent may read: `route/build.py`, `route/common.py` and `route/parts.py` (the assembly's part
  functions).

The designs (`routes/blender/designs/<assembly>-{empty,assembled}.py`) are generated from the specifications, and
`designs.py --check` reports no difference.

**The parts.** The part functions (`routes/blender/parts/workbench.py`, `lamp_post.py`) build each part from
primitives shared in `parts/common.py`: a box, a four-sided prism and a solid of revolution with 48 steps and
outward faces. A value that the specification declares invalid raises a `PartError` that names the part, the
parameter and the reason:

- an extent below 0.1 mm;
- a profile radius below 1 mm;
- profile knots closer than 0.1 mm.

**The build.** `routes/blender/build.py` runs inside Blender and works in this order:

1. It executes `assembly.py`.
2. A `PartError` or a repeated key ends the build with C273's refusal marker
   (`C273-REFUSAL {code, part, parameter, message}`), no output and a nonzero exit.
3. Otherwise it converts millimetres to metres and writes each part's key, class and values as custom properties.
4. It exports `assembly.glb` with those properties as glTF extras.

The build follows C273's staging rule and build contract unchanged: closure `route/build.py`, entry `assembly.py`,
output `assembly.glb`. It runs under C274's confined builder and sandbox profile, also unchanged: no network, with
writes only to the output and isolation directories.

**The route check.** `routes/blender/check_route.py` performs the checks below. Run N004
(`../OntoKin-local/c284/blender-route-2`, 22 s) **passed** them all (`evidence/BLENDER-ROUTE.json`):

- It built each of the four starting states twice, confined. Each pair of GLBs is byte-identical.
- It read both assembled starts with the new GLB reader. Each matches its specification: the largest difference is
  0.00011 mm.
- For each part class, it built one design with a value that the specification declares invalid. Each build was
  refused with the part and the parameter named.
- In each assembly, one design repeats a key. Both were refused as `duplicate-key`.
- It searched the supplied files for task-specific helpers. The search lists every function and looks for the
  task identifiers, the words of the recovery cases and the role names that are not also class names. It found none.

**The server.** `routes/blender/serve.py` is the Blender route's MCP server. It offers the agent `card`, `help`,
`state`, `read`, `write`, `edit` (of `assembly.py` only), `build`, `preview` and `submit`. `submit` applies C273's
unchanged `AcceptedStore.submit` to the working closure. `preview` renders with OntoKin's own previewer and settings,
so both routes' previews come from one studio. `reference/CARD.md` and `reference/help/` are its reference
information. The server's protocol cases are run in TASK-014 and TASK-015.

**No repair of the route was needed.** Two faults were found and fixed before any check:

- **Inward faces.** The first draft of the solid of revolution wound its faces inward. The author's own check of
  normals and volumes found this before the first build, and the faces were reversed.
- **A machine path in the record (R003).** The check's own guard refused to write a record that held a machine path
  (run N003). Paths are now replaced by labels. The unlabelled record is kept in the work directory, and any path
  that remains is reported.

## Shared

`scorer/glb_reader.py` is one reader for both routes' GLBs (REUSE.md says why it is new). `scorer/scorer.py` is the
scorer of both routes, written ahead of TASK-016 and tested in TASK-017. Both import neither route's builder. On the
OntoKin route's workbench practice references, every verdict of the scorer passes.

## The code that the runs ran

`ONTOKIN-ASSEMBLY.json` and `BLENDER-ROUTE.json` name `6f47e257` as their code revision: the commit at `HEAD`
when they ran. The scripts they ran (`routes/ontokin/projects.py`, `reference.py`, `routes/blender/check_route.py`,
`build.py`, `designs.py` and `parts/`) were not yet committed then. According to the session record, none of them
changed between their runs (N003 for the OntoKin assembly, N004 for the Blender check) and their commit in
`1b04147e`: the last edits to them came before those runs. Since then, two changes have been made. The scorer and
the GLB reader moved from `checks/` to `scorer/`, so `check_route.py` and `serve.py` now import the reader from
there. The Blender server's preview now keeps its framing. Neither change alters what the runs judged.
