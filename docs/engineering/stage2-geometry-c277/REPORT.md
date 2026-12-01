# C277 report: stage 2, geometry and basic materials

The report of task C277 under TRD-20261130-6B197D3A (revision 3) and PLAN-20261201-1DEE3381
(revision 3). This file holds the **checkpoint's section** and, after it, the **completion's
section**. Everything described here is **integrated development** of an experimental
capability, not a release (REQ-039).

## The checkpoint (2026-11-30, America/Denver)

### Its limits, in one place

- **Experimental.** The source profile `parametric-0.1`, its delivery
  `ontokin.parametric-glb/0.1`, the sidecar `ontokin.semantic-export/0.2` and the interface
  `ontokin.author/0.2` are experimental and may change by versioned decisions.
- **One host.** Every measurement, build, render and model session ran on the owner's Mac (Apple
  M3 Ultra, macOS 26.6.2, arm64, CPython 3.12.13). Repeated builds were byte-identical there; no
  other host was tried, and nothing is claimed for one.
- **One model, one session.** The model `claude-opus-5-5` (as the client reported it) worked in
  one session on the three prepared specimens ([SESSIONS.json](evidence/SESSIONS.json)). That is
  engineering evidence about this model with these objects, not a benchmark, and it supports no
  statement about other models, other objects or another workflow.
- **Three specimens and one static assembly.** The wheel and tire, the curved panel, the
  instrument housing, and a 103-part static assembly; no body shell and no complete car exists.
- **Renders are previews.** Blender 5.2.5 renders are pictures for inspection, not a destination
  qualification and not evidence about normals; the existing strict-normal failure stays failed.
- **Engineering targets.** The 1.0 mm deviation target, the checkpoint's box of two to three
  working days and the static scaling gate are targets that RH2 proposed, not manufacturing
  specifications or measured limits. No universal accuracy, part-count limit or comparative
  advantage is claimed; the geometry is an approximation of the denoted curves and surfaces within
  stated bounds, not exact.
- **Not yet done.** The basic materials' test set, the normal-correspondence check, the
  construction action, the model's full exercise, the export optimization and the static gate
  belong to the completion (PHASE-009 to PHASE-013).

### What the checkpoint delivered

| Item | Where |
| --- | --- |
| Tolerance table, committed before the geometry it judges (`0e1ebaa4`, before `72170b66`) | [task requirements](../../workflow/tasks/C277/REQUIREMENTS.md#tolerances-req-013-dec-009) |
| Entry boundary: a source enters `parametric-0.1` only through its `profile` line | [ENTRY-BOUNDARY](../parametric-geometry/ENTRY-BOUNDARY.md) |
| The contract: constructors, what they denote, tessellation, validity, identity, delivery | [SPECIFICATION](../parametric-geometry/SPECIFICATION.md) |
| The deviation-bound method and its independent checker | [DEVIATION-BOUND](../parametric-geometry/DEVIATION-BOUND.md), `tools/parametric_deviation_bound.py` |
| The independent GLB checker (closure, Euler characteristic, volume, free edges, winding) | `tools/verify_parametric_glb.py` |
| Native implementation behind one backend boundary (`NativeBackend`) | `ontokin/parametric/` |
| The interface's reach of the profile: discovery, inspection, edits, artifacts, preview | `ontokin/authoring/`, [card](../authoring-interface/CARD.md), [entry document](../../user-guide/authoring-interface.md) |
| Preview framing fitted to projected bounds in both image dimensions | [FRAMING.json](evidence/FRAMING.json) |
| The three specimens, the design targets and the static assembly | `examples/authoring/` |
| The export's phase table at the base tree and on the static assembly | [EXPORT-PHASES](evidence/EXPORT-PHASES.md) |
| The model's session on the prepared specimens | [MODEL-SESSIONS](MODEL-SESSIONS.md), [SESSIONS.json](evidence/SESSIONS.json) |
| The exit decision and the estimate of the rest | [EXIT-DECISION](EXIT-DECISION.md), [ESTIMATE](ESTIMATE.md) |

### The specimens

| Specimen | Kind | Bound (independent checker) | Largest sampled observation | Seams and shared boundaries (REQ-011) |
| --- | --- | --- | --- | --- |
| Wheel and tire | two closed solids of revolution of genus 1 about the named axle frame | tire 0.503 mm, wheel 0.449 mm | 0.133 mm, 0.099 mm | Each revolution's seam is the half-plane θ = 0 of its own frame, delivered with duplicated vertices of identical positions and the same analytic normal on both sides; the bead and seat knots are declared sharp, so their circles are creases with one-sided normals. |
| Curved panel | open surface: one section loft through four sections, mirrored | 0.880 mm | 0.243 mm | No closed-profile seam. The centre line is the named shared boundary of the two halves (`join = "smooth"`); its vertices are identical value for value. Each window's loop is four named curves. |
| Instrument housing | shell: open surface (section loft with both caps and a display window); bezel: closed solid of revolution | shell 0.554 mm, bezel 0.175 mm | 0.102 mm, 0.076 mm | The shell's closed profile has its seam at the iso-curve of its first knot; each cap's boundary is a named shared boundary and a sharp edge, identical value for value. The bezel's seam is θ = 0. |

Values: [DEVIATION-BOUNDS.json](evidence/DEVIATION-BOUNDS.json) and
[SPECIMEN-CHECKS.json](evidence/SPECIMEN-CHECKS.json) (run at `5e64728a`; the geometry code is
unchanged since then, and the run is repeated at the reviewed candidate). The control, the
tire and wheel at 32 angular steps, gives bounds above 1.0 mm and fails, as it should.

**Openings (REQ-009).** Every opening is made by direct bounded topology: an opening argument of
`section_loft` removes whole parameter cells between two named sections and two named knots, and
a revolution's inner bore is the hole of its genus-1 ring. No Boolean operation exists in the
implementation, and Manifold was not used (REQ-032). The 1.0 mm target holds at each opening's
boundary because the boundary is a set of iso-curves of the same patches that the bound covers.

**The non-car case (REQ-010).** The instrument housing is the non-car generalization case of this
capability family, built from the same operations as the car specimens and edited through the same
interface and card. It is to be reused in later stages.

### Design targets and their declared dependencies (REQ-012)

The eight targets are proposals for an original design, compared with no production vehicle
(`examples/authoring/design-targets/targets.ok`). The declared dependencies, each evaluated from
its inputs and each changed by an edit of an input
(`tests/test_parametric_design_targets.py`):

| Derived value | From | Value |
| --- | --- | --- |
| `rim_diameter` | `rim_diameter_inches × 25.4 mm` | 406.4 mm |
| `tire_nominal_diameter` | `rim_diameter + 2 × tire_section_width × tire_aspect_ratio` | 631.9 mm, a nominal diameter, not a measured rolling diameter |
| `overall_length` | `wheelbase + front_overhang + rear_overhang` | 4,300 mm |

The wheel and tire take the rim diameter, the section width and the aspect ratio from these
parameters; the panel's half-width is derived from the body width (half of it, less a side inset).

### The interface's reach (REQ-019, at the checkpoint for the new geometry)

- A routine one-part edit of each specimen returns 1,437 to 1,461 bytes (1,279 to 1,303 without
  the handle's path), lists only the edited part and holds no evaluated state of another part, no
  mesh array and no artifact bytes ([EDIT-SIZES.json](evidence/EDIT-SIZES.json)). C276 measured
  1,495 bytes for the keyed rack's one-part edit and 1,154 for `rack-100`.
- Six executed protocol cases on the wheel and tire through `python -m ontokin.authoring serve`
  with a scripted client: an invalid dimension and a stale revision are refused with the accepted
  revision named and unchanged; a lost response and a call past its time limit are reconciled by
  the request's identity, and a repeated request is applied once
  ([PROTOCOL-CASES.json](evidence/PROTOCOL-CASES.json)). C276's 13 cases pass unchanged.
- The interface's version is `ontokin.author/0.2` because its public behavior changed. The
  historical routes' answers are compared with the base revision in
  [CHECKS.json](evidence/CHECKS.json).
- Not reached by the interface: the 21 other historical routes (`ontokin.agent/0.1` and 0.3 to
  0.22) and their profiles and stores; creating a project, which stays a host command; module
  changes; runs, evaluation steps and resets; surface mesh pages. No store was consolidated and no
  route migrated.

### Public identifiers added or changed (REQ-033)

| Identifier | Status | Compatibility reason |
| --- | --- | --- |
| `parametric-0.1` | new source profile | the entry boundary: no existing source acquires the new meaning |
| `ontokin.parametric-glb/0.1` | new destination contract | `ontokin.glb/0.2` admits only empty, box and sphere geometry |
| `ontokin.semantic-export/0.2` | new sidecar version | the 0.1 admission accepts only box, sphere and empty geometry; 0.1 keeps its bytes and refuses a parametric source explicitly |
| `ontokin.author/0.2` | new interface version | the interface's public behavior changed (a second profile is reachable) |
| `OKL-E-PARAMETRIC-*` | new diagnostic codes | the constructors' own failures |

The command line's default and every historical route's default are unchanged; the delivery
stays glTF 2.0 GLB with a versioned sidecar.

### Shared code that changed, and what covers it (REQ-007, REQ-041)

`ontokin/syntax02.py` (one gated block: a source whose declared profile is `parametric-0.1`) and
`ontokin/construction.py` (three gated blocks reached only for that profile) are the only changed
files of the existing product code; `ontokin/surface.py` and every other geometry module are
unchanged. They change the implementation identity of every route by design (DEC-006). They are
covered by the complete inherited regression cohort of the routine driver (its unit suite and its
source, agent, construction, surface and impulse conformance steps) and by
`tests/test_parametric_operations.py`, which shows that the existing fixtures export the same
bytes as at the base and that the construction binding refuses a parametric source.

### Model session 1 (REQ-021, first acceptance line; REQ-024)

One session, recorded before it ran ([MODEL-SESSIONS](MODEL-SESSIONS.md), committed at
`89518b3d` before the session at `afd45705`): 27 turns, 101.98 s, no intervention, no refusal and
no failure. The model made an accepted edit of the rim width, of the panel's window top and of the
housing's depth, each through the production adapter; a direct reading of the stores showed the
unrelated sibling unchanged in identity, geometry and material after each
([SESSIONS.json](evidence/SESSIONS.json)). It noted on its own that the tire's widths do not follow
an edited rim width, which is the specimen's design (EXIT-DECISION, finding 4).

### Export diagnosis (REQ-025)

The unchanged animated `rack-100` was exported again at the base tree: it fails at the ordinary
30,000 ms ceiling after 31.51 s, as C276 observed, and its time is spent in the exporter's
validation (about 80 %) and motion sampling (about 18 %). The 103-part static assembly of the new
geometry is refused by the ordinary 100,000-operation ceiling while it is constructed, because
tessellation is charged per vertex and per triangle for every curved instance; a diagnosis run
outside the ceiling took 0.98 s and 291,834 operations
([EXPORT-PHASES](evidence/EXPORT-PHASES.md)). That is one animated fixture and one static
assembly on one host, not a limit at 100 parts.

### Findings about the specimens and the representation

These are carried into the completion; [EXIT-DECISION](EXIT-DECISION.md) lists the first ones and
review 1 ([REVIEW](evidence/review-1/REVIEW.md), [RESPONSE](evidence/review-1/RESPONSE.md)) added
the rest.

- **Overshoot.** The tangent rules overshoot beside a smooth knot or section whose neighbours lie
  at one height. On the curved panel the surface reaches 494.0 mm against a highest knot of
  480 mm: about 5 mm across the sections and about 9 mm more along the length, visible in the
  silhouettes. The geometry is as specified; stage 3's body shell needs explicit tangents or knot
  placement that avoids it.
- **The housing's `belly` is a diagonal offset.** The source adds it to the x and the y of every
  knot of the two middle sections, so the shell's middle is shifted 6 mm diagonally instead of
  swelling outward (the Director's visual inspection at `6433a50c`). Corrected in the completion.
- **The wheel and tire follow the assembly's frame**, not the named axle site, whose local pose is
  the identity; an edit of the site's pose would not move them. Their placement height of
  315.95 mm is authored, equal to the derived nominal radius, so an edit of a tire target leaves
  the tire off the ground. Both are changed in the completion.
- **Inspection size.** A parametric part's whole values pass the 16,384-byte result bound;
  property paths work.

### Tool pins (REQ-035)

CPython 3.12.13 in each worktree's `.venv` from the committed lock; Blender 5.2.5 LTS
(macos-arm64, SHA-256 `80e4b0ef3609dfb95b3d350868523458e1e8ac9196d3b9863f9674cf6c6d595a`) beside
the clone; Node.js v22.23.5 (Homebrew `node@22`); the viewer's packages from `tools/package.json`:
`gltf-validator` 2.0.0-dev.3.10, `three` 0.180.0, `esbuild` 0.25.10, `playwright` 1.56.1. No
optional Python package, no Manifold and no OpenCASCADE; `pyproject.toml` keeps
`dependencies = []`.

### Failed, refused, interrupted and void runs (REQ-040)

| Run | Outcome | Cause |
| --- | --- | --- |
| First trial of the framing checks (`OntoKin-local/c277/checks/render-framing-trial`, uncommitted state after `2d411825`) | 1 of 5 failed: the grown object's three-quarter view lay outside the margin | the camera's scale was rounded to six decimals to the nearest value, which can round down; it is now rounded up. **The Director deleted this run's output directory before the second trial**; the failure is known from the session record only. A failed run's outputs should have been kept. |
| Second trial (`render-framing-trial-2`) | 1 of 5 failed: the case "a small edit keeps the framing" | a fresh framing fits with exactly the margin, so the test's widening edit (0.82 m) correctly did not keep it; the test now uses a narrowing edit (0.76 m). The rule and the margin of 1.15 did not change. Outputs of the three passing cases kept. |
| C276's render checks before the framing change, first attempt (`c276-render-before-2d411825`) | stopped and void | `blender_studio.py` was edited in the same worktree while it ran; replaced by a clean run in a separate worktree ([FRAMING.json](evidence/FRAMING.json)) |
| Export of `rack-100` at the base tree | failed, `OKL-E-RESOURCE` (max_elapsed_ms), 31.51 s | the ordinary 30,000 ms ceiling; validation and motion sampling ([EXPORT-PHASES](evidence/EXPORT-PHASES.md)) |
| Export of the static assembly, through the service and directly | refused at construction, `OKL-E-RESOURCE` (max_operations) | tessellation charged per vertex and triangle for every curved instance |
| The deviation-bound control (tire and wheel at 32 angular steps) | fails, as intended | bound above 1.0 mm |
| Drafts during development, before any commit of record | refused or failed and corrected | the wheel's profile with smooth seat knots self-intersected and was refused (`OKL-E-PARAMETRIC-VALIDITY`), so the seat knots are sharp; a draft of the panel at a lower quality had a bound of 3.69 mm, so the panel was committed at 14 by 20 divisions with the 1.0 mm target unchanged; a part-wide inspection exceeded the 16,384-byte result bound (`result_too_large`), so tests and help use property paths; focused tests failed when projects were shared between test classes, so each class has its own project |
| `tools/chat_workflow.py check` on the branch after TASK-017 was marked done | failed: `C277/TASK-017.artifacts: missing file tests/test_parametric_delivery.py` (and the same for TASK-018 and TASK-025) | the ledger named planned test files that were never created, because those tests went into `tests/test_parametric_tessellation.py`, `tests/test_parametric_deviation_bound.py` and `checks/build_specimens.py`; the check was not run between the declaration and the checkpoint's audit, which found it. The ledger now names the actual files. |
| Routine driver at `f624a606` | see [CHECKS.json](evidence/CHECKS.json) | |

No model session failed, and no run was interrupted except the void one above.

## The completion (2026-12-01, America/Denver)

### Its limits, in one place

- **Experimental, integrated development, no release.** The profile `parametric-0.1`, its
  delivery and sidecar, the interface `ontokin.author/0.2` with its construction action, and the
  render path's normal check are experimental.
- **One host, one importer, one viewer.** The owner's Mac (Apple M3 Ultra, macOS 26.6.2, arm64,
  CPython 3.12.13); Blender 5.2.5 LTS for previews and the import check; the repository's offline
  Three.js r180 viewer for the web view. No destination is qualified, and nothing is claimed for
  Unreal: C278 has supplied no evidence yet.
- **One model, four sessions.** `claude-opus-5-5` through Claude Code 2.1.332 in four sessions on
  four small objects ([ACCOUNT](ACCOUNT.md)); no statement about other models, objects or workflows.
- **A small corpus.** Three specimens, one material set, one 103-part static assembly; the static
  gate is RH2's proposed scaling gate for stage 2 on one assembly, not a limit or a promise for
  larger ones. 1.0 mm is RH2's engineering target, not a manufacturing tolerance.
- **What stays failed or open.** The animated `rack-100` export (an owned limitation for stage 4);
  an edit or a construction of the 103-part static assembly through the interface, which fails at
  the operation ceiling in the service's identity gate (review 2, M1); the historical
  strict-normal failure; the curved panel's overshoot of about 14 mm; the findings listed below.

### What the completion delivered

| Item | Requirement | Where |
| --- | --- | --- |
| Rubber, paint and chrome as three opaque factors, editable through the interface on each specimen; decoded factors equal the source's | REQ-017, REQ-019 | `tests/test_parametric_materials.py`, help topic `materials` |
| The material test set rendered in Blender and checked in the web GLB view, with the differences reported | REQ-017 | [MATERIAL-SET.json](evidence/MATERIAL-SET.json) |
| Imported normals compared by face and corner correspondence, with controls at a seam and a sharp edge | REQ-018 | [NORMALS.json](evidence/NORMALS.json), `checks/test_render_normals.py` |
| The independent normal check of the delivered GLB (review 1, M1) | REQ-011 | `tools/verify_parametric_glb.py` `check_normals` |
| Seams and highlights assessed in fixed views against criteria committed first | REQ-018 | [VISUAL-ASSESSMENT](evidence/VISUAL-ASSESSMENT.md) |
| The construction action `instantiate`, specified before it was implemented, with executed protocol cases | REQ-020, REQ-019 | interface [SPECIFICATION](../authoring-interface/SPECIFICATION.md), [PROTOCOL-CASES.json](evidence/PROTOCOL-CASES.json) `construction` |
| Model sessions 2 to 4: a material change with a preview and a justified second edit; an invalid value and a stale revision; a construction and its edit | REQ-021 to REQ-024 | [ACCOUNT](ACCOUNT.md), [SESSIONS.json](evidence/SESSIONS.json) |
| Reuse of one tessellation for equal recipes and the tessellation budget with explicit limits | REQ-026, REQ-029 | [OPTIMIZATION.json](evidence/OPTIMIZATION.json), `tests/test_parametric_budget.py` |
| The static gate, met | REQ-027 | [STATIC-GATE.json](evidence/STATIC-GATE.json) |
| The animated case, an owned limitation | REQ-028 | [ANIMATED-CASE.json](evidence/ANIMATED-CASE.json) |
| The specimens corrected: the housing's swell (V1), the wheel and tire bound to the axle site with the derived hub height (O3, O5) | REQ-008, REQ-010 | `examples/authoring/`; [VISUAL-ASSESSMENT](evidence/VISUAL-ASSESSMENT.md) |
| Outputs manifest with the completion's outputs; regeneration byte for byte | REQ-035 | [OUTPUTS.json](evidence/OUTPUTS.json) |

### The static gate and the animated case

At `2b5caab4` the 103-part static assembly exports through the service in **2.02 s** against the
ordinary 30,000 ms ceiling, with 17,744 ordinary operations, 89,159 tessellation units, 161,464
triangles (99.3 % curved), a 4,368,172-byte GLB and a peak resident memory of 102 MB for the
measuring process; every deviation bound is at most 0.749 mm and the delivered GLB passes the mesh,
normal and Khronos checks. Getting there took two steps on the measured cause: with reuse alone the
assembly fitted the ceiling at the checkpoint's quality (door bound 5.85 mm) and at 16 by 16 and
10 by 10 (98,906 operations, door bound 1.17 mm), but at no quality where every bound holds, because
the tessellation of distinct recipes at the specimens' quality passed the operation ceiling; the tessellation budget, which the direction anticipates for stage 2, moved that
work to explicit limits of its own, declared before it was built and exercised by executed cases.
No ordinary ceiling was raised. The unchanged animated `rack-100` still fails at 32.8 s, its time in
the historical exporter's validation and motion sampling; it is kept as an owned limitation for the
stage that selects authored motion. The static gate does not close it.

### Public identifiers (REQ-033)

No identifier was added or renamed at completion. The interface stays `ontokin.author/0.2`: its
changes are additive (the operation `instantiate`, the help topics `construction` and
`materials`, fields of the preview's import check, and the settings hash that the normal check's
setting changes), and no existing argument, result field or outcome changes meaning, so a 0.2
client keeps working; under REQ-033 a version follows compatibility, not features. The
specification's *Changes* section records each change. The profile, the delivery contract and the
sidecar keep their versions; the GLB of every specimen changed only because its source changed.

### Shared code that changed at completion

No shared module changed after the checkpoint: the completion's product changes lie in
`ontokin/parametric/` and `ontokin/authoring/`. The two gated blocks of `ontokin/syntax02.py` and
`ontokin/construction.py` are those of the checkpoint. The routine driver at the code-final
revision is recorded in [CHECKS.json](evidence/CHECKS.json).

### Findings carried into stage 3 and later

- **Editing a large assembly (first for stage 3):** an edit of the 103-part static assembly fails at
  the ordinary 100,000-operation ceiling. After the candidate's validation, the agent service's
  identity gate inspects the whole revision again: a second compilation and a JSON size measure of
  every record, whose parametric geometry values are large. In a counted run the gate alone had
  used at least 54,670 checks when the ceiling stopped the request, after 20,454 for preparing the
  candidate and 16,937 for compiling it. Export and inspection of the assembly work. The gate is
  shared machinery of every route, so this scope records it rather than change it; stage 3's
  exterior needs it addressed before a model can edit it through the interface (review 2, M1).
- **Shaping control:** the tangent rules' overshoot of about 14 mm (checkpoint finding 1).
- **Changed parts of a material edit:** a material-only change of a parametric part is listed as
  `geometry`, because the material is part of the geometry recipe (session 2).
- **Validity refusals name no source parameter:** they name the geometry, the location and what is
  wrong (session 3; review 1, O8).
- **Unit syntax:** a value must be written in the source's unit syntax (`0.008[m]`); the model
  learned it from a refusal (session 4).
- **Coupled targets:** the wheel and tire share the rim diameter, so an edit of it changes both; the
  tire's widths do not follow the rim width (checkpoint finding 4).
- **Distinct recipes and the tessellation budget:** a scene of many distinct curved recipes can pass
  the budget; stage 3 should measure its exterior against it.

### Failed, refused, interrupted and void runs of the completion

| Run | Outcome | Cause |
| --- | --- | --- |
| The material-set check, first run (`material-set/run-33a88b63-plus`) | 1 failure | the test compared the renderer's version string `5.2.5 LTS` with `5.2.5`; the test now compares the prefix. Outputs kept. |
| The edits of material factors before TASK-036 (exploration) | refused, `not_editable` | the factors were class defaults, not occurrence literals; the specimens now author them on their objects |
| The wheel and tire with `axle_frame = self.axle` (exploration) | refused, `OKL-E-TYPE` | a site is a `SiteRef`; `self.axle.frame` is the frame |
| The static gate's checks at `d72e150b` | failed | the doors' bound 5.846 mm and back-side normals at the fixture's checkpoint quality |
| Door and roof qualities above 16 by 16 at `d72e150b` (exploration) | refused, `OKL-E-RESOURCE` (max_operations) | tessellation charged to the ordinary ceiling; resolved by the tessellation budget |
| `tests/test_parametric_reuse.py` after the budget | 1 failure | it compared ordinary operations, which no longer include tessellation; it compares tessellation units now |
| `tests/test_parametric_budget.py`, first run | 3 failures | the test expected `refused` where a resource limit ends a request as `failed` with reason `limit`, as for the ordinary ceilings; the test now expects that |
| `tests/test_authoring_registry.py` during TASK-036 and TASK-040 | failed | the help topic and the card passed their byte bounds; the text was shortened and split, the bounds are unchanged |
| `instantiate`, first form | a follow-up edit refused (`OKL-E-REVISION`) | values written in the class's part block are owned by the class definition; they are now occurrence initializers in the assembly's object |
| The construction tests, first form | passed on the old code | the at-most-once test counted declarations before the repeat; it counts them after |
| `ProfileDetection` (M2), first form | passed on the old code | the comment form did not reproduce the reviewer's case; the multi-line block comment does |
| The resulting-main protocol cases at `504d2ff0`, first run | 6 errors | the output directory of the case records was not created by the Director; re-run with it, 6 of 6 passed |
| Model session 3, `aspect-zero-1` and `rim-170-stale-1` | refused | as the instructions asked (DEC-013) |
| Model session 4, `add-aux-ring-1` | refused, `OKL-E-SYNTAX` | the model's own: `8 mm` instead of `0.008[m]` |
| The animated `rack-100` export at `2b5caab4` | failed, `OKL-E-RESOURCE` (max_elapsed_ms), 32.8 s | the historical exporter's validation and sampling (an owned limitation) |
| Routine driver at the completion's code-final revision | see [CHECKS.json](evidence/CHECKS.json) | |

No model session failed or was interrupted, and none was replaced.

## Closing (2026-12-01, America/Denver)

### The five handover conditions (REQ-038)

RH2 hands stage 2 over to stage 3 "when the three specimens are reproducible from accepted source,
the model can construct/instantiate and revise supported components through documented public
tools, geometry/material checks pass at declared bounds, previews frame the complete objects, and
a representative static assembly meets the export gate". Each condition, read against the record it
cites:

| Condition | Holds | Evidence |
| --- | --- | --- |
| The three specimens are reproducible from accepted source (REQ-035) | yes | `regenerate.py` in a clean worktree of `9a376952`: every GLB, sidecar and preview of the wheel and tire, the curved panel and the instrument housing matched the manifest's current entries (the final run at `71fab1c8`) byte for byte ([OUTPUTS.json](evidence/OUTPUTS.json) `regeneration_completion`); 171 outputs listed, none tracked. |
| A model constructs and revises supported components through documented public tools (REQ-021, REQ-023) | yes | Sessions 1 and 2 revised the specimens; in session 4 the model added `aux_ring` with `instantiate` and then edited its height; every action a tool call of the production adapter, no intervention ([ACCOUNT](ACCOUNT.md), [SESSIONS.json](evidence/SESSIONS.json)). `instantiate` is in the interface's specification, card and help topic `construction`. |
| Geometry and material checks pass at their declared bounds (REQ-014, REQ-015, REQ-017, REQ-018) | yes | Deviation bounds at most 0.880 mm (panel), 0.702 mm (housing) and 0.503 mm (tire) against 1.0 mm, from the independent checker; the validity checks with their controls ([SPECIMEN-CHECKS.json](evidence/SPECIMEN-CHECKS.json)); decoded material factors equal to the source's and the material set in Blender and the web view ([MATERIAL-SET.json](evidence/MATERIAL-SET.json)); imported normals within 0.040 degrees against 0.1 ([NORMALS.json](evidence/NORMALS.json)). The historical strict-normal check stays failed; it is not one of these bounds. |
| Previews frame the complete objects (REQ-030) | yes | Each view's projected bounds against both image dimensions with the margin 1.15 ([FRAMING.json](evidence/FRAMING.json), `checks/test_render_framing.py`); the previews that the model saw framed the grown wheel of session 2 and the constructed housing of session 4 (audit, REQ-023 and REQ-031). |
| A representative static assembly meets the export gate (REQ-027) | yes | The 103-part assembly exports through the service in 2.02 s under the unchanged 30,000 ms ceiling, every bound at most 0.749 mm, the mesh, normal and Khronos checks passed ([STATIC-GATE.json](evidence/STATIC-GATE.json)). |

All five hold, so stage 2 meets RH2's condition for the handover to stage 3. The remaining
animated-export limitation is recorded as RH2 asks: the animated `examples/authoring/rack-100`
export still fails at the 30,000 ms ceiling (32.8 s), an owned limitation for stage 4
([ANIMATED-CASE.json](evidence/ANIMATED-CASE.json)); the static gate does not close it. Two
conditions travel with the handover: an edit of the 103-part assembly passes the operation ceiling
in the service's identity gate (review 2, M1), which stage 3 needs addressed before a model edits an
exterior at that scale; and the curved panel's overshoot of about 14 mm.

### Every requirement

Every requirement of TRD-20261130-6B197D3A is met, line by line in Part 2 of the
[requirements audit](REQUIREMENTS-AUDIT.md); REQ-038 is met with these closing records. No
requirement is not met. Two lines are met by saying what does not exist: REQ-017 makes no statement
about Unreal, and REQ-041 names the Unreal trial's import and boundary result as wanted before
stage 3 commits to substantial full-car delivery assumptions. **That result does not exist at
closing**, and neither does any Unreal evidence of material mapping: C278 is held at its blocker
B1, the owner's sign-in, Epic's agreements and the installation steps in the Epic Games Launcher
(C278's `OWNER-STEPS.md`, steps 2 to 7). The statement on review 2's M1 for REQ-004, REQ-006 and
REQ-039 is the one in the audit (P2).

### The next unmet gate

- **Stage 3** (the static exterior) is not started. It needs its own requirements and the owner's
  selection. Its first finding from this scope is the identity gate's cost at assembly scale; the
  others are under "Findings carried into stage 3 and later".
- **C278's import and boundary result**, wanted before stage 3 commits to substantial full-car
  delivery assumptions; it waits for the owner's launcher steps.
- **The animated `rack-100` export**, owned by the scope that selects authored motion and to close
  before stage 4 accepts motion delivery.

### The time box and the time used

The box of three working days applied to the checkpoint, which was reached on its first working day,
2026-11-30. The whole scope worked on two calendar days in America/Denver, 2026-11-30 and
2026-12-01: about seven hours of the Director session's wall-clock time from the declaration commit
(19:41) to this closing (about 02:55), of which PHASE-008 to PHASE-013 took about five and a half
hours after the exit decision (21:29). [ESTIMATE.md](ESTIMATE.md) had put PHASE-008 to PHASE-013 at
21 to 32 hours; the estimate is kept as it was, and the time used is no promise for a later stage.
Model sessions: four of the eight authorized, each within 900 s and 40 tool calls.

### Learning closeout

Disposition: **updated**. Through `memory-apply` with its digest guards, three records were added,
`memory-c277-identity-gate-edit-cost-at-assembly-scale`,
`memory-c277-blender-import-keeps-corner-order` and `memory-c277-run-new-tests-on-the-old-code`,
and the limitations and sources of `memory-c276-glb-export-ceiling-at-100-parts` were updated: the
static assembly now exports inside the ceiling, and the animated case still does not. The knowledge
summary did not change; the workflow check passed; `memory-audit --task C277` lists the three new
records as `review_required`, as for every record that no one has reviewed yet.

### The plan tracker (DEC-004)

`plan_state.py validate` and `show PLAN-20261201-1DEE3381` report: status ok, plan status
`ready`, revision 3, canonical SHA-256 `5ecb19b879f718fcc98ace8551195925e0af9243bf19ce978fa3a51716ba0e2c`,
validation pass, canonical not committed. The tracker stays untracked and unchanged in the owner's
main checkout. **The owner is asked for one invocation** of the plan skill that retires this plan,
with a reason naming the task ledger, `docs/workflow/tasks/C277/task.json`, as the record of what
was done; the tracker and the regenerated indexes then go to main in one records-only change under
the lease, which DEC-004's approval covers.

### Scope issues

C276's scope issue [#296](https://github.com/Omegapy/OntoKin/issues/296) was observed open when this
plan was made and is still open; it belongs to C276 and this scope leaves it as it is. This scope's
issue [#298](https://github.com/Omegapy/OntoKin/issues/298) is closed after the closing commit is
read back, with a comment naming the result.

### Branch and worktrees

As [INTEGRATION.json](INTEGRATION.json) `closing` records: the remote branch was deleted on
merge; the unpublished review branch is bundled outside the checkout and deleted, its review files
byte-identical on main; the disposable worktrees are removed, the probe's edits preserved byte for
byte beforehand; the scope's own worktree, the closing worktree and the merged local branch go after
the closing commit is read back.
