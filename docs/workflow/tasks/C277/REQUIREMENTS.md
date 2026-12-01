# C277 requirements

The requirements baseline is the approved [TRD-20261130-6B197D3A](../../../../TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md),
revision 3, SHA-256 `f6c0b5a47d7a4fa8dc1a8576ff31cb44d64f537b80470c739987e9edb86b7dc9`.
The TRD states each requirement, its sources, its acceptance criteria and its dependencies in
full. This file does not restate them. The titles below are the TRD's own headings, and
`task.json` records status and evidence. A session reads the TRD's sections for the
requirements of the step it carries out. The committed copy of the TRD is byte-identical to
the approved, untracked copy in the owner's main checkout (`cmp` and `shasum -a 256`, run at
about 02:40Z on 2026-12-01, before the declaration commit), as DEC-004 requires.

## Authority and selection

- The owner approved the TRD's presented revision 2 in conversation on 2026-11-30; revision 3
  is its `trd_done` record.
- The owner approved PLAN-20261201-1DEE3381 with its decisions DEC-001 to DEC-021 as written,
  with the words "I approve", and the plan was marked ready (revision 3, canonical SHA-256
  `5ecb19b879f718fcc98ace8551195925e0af9243bf19ce978fa3a51716ba0e2c`), on 2026-11-30.
- The owner then instructed, as a session goal in this Claude Code session: "execute:"
  followed by a table that names PLAN-20261201-1DEE3381 (Stage 2: geometry and basic materials,
  ready, revision 3, `5ecb19b879f718fcc98ace8551195925e0af9243bf19ce978fa3a51716ba0e2c`) and PLAN-20261201-74587994 (Stage 1U: Unreal Engine 5.8.4
  feasibility trial, ready, revision 3,
  `121912376eaeae7a2b51e9342e2685a5d72816c06cf2378cae0d6901704bdf38`). Under DEC-003 this
  instruction is the selection of this scope that REQ-001 requires. No task record, branch,
  worktree, issue or pull request existed for the scope before it.
- That instruction does not give the decisions that stay with the owner inside the scope
  (TRD D12, plan DEC-003):
  - the model with its client, its settings and its authorization (REQ-024);
  - the approval of a revision of the TRD after an exit decision that changes its requirements
    (REQ-004);
  - the preparation of the visual-verification profile in this scope's worktree (DEC-015);
  - the place of the second copy of the raw session records (DEC-019);
  - the word on Manifold if a closed-solid Boolean need is demonstrated (DEC-007);
  - what follows when the checkpoint's box is missed (DEC-016);
  - the selection of stage 3 or of any other scope.

  Each is asked for at its task, recorded in
  `docs/engineering/stage2-geometry-c277/OWNER-DECISIONS.md` and in `task.json` under `owner_decisions`.
  The Unreal installation approval and the four answers of the direction are not asked: REQ-002
  records them as settled.

## Base

RH2, the reviewer's handoff that the TRD reproduces, reviewed main `95892ba5da8017b620b0c0cee13e5984041234b7`. The branch
starts at the same revision. That revision was read from the remote with
`git ls-remote --heads origin` at about 2026-12-01T02:36Z as the only remote head, and no
commit exists after it. The decisions made after it on which this scope relies are listed in
`task.json` under `sources.decisions_after_base`.

## Scope and coordination

One bounded scope in local mode on `work/c277-stage2-geometry`, in the worktree
`../OntoKin-worktrees/c277` with its own `.venv`. The TRD's "In scope" section and the plan's
scope govern. The sibling scope, the Unreal trial, is C278 on `work/c278-unreal-trial` in
`../OntoKin-worktrees/c278`, in its own session (DEC-018 here, DEC-006 there).

- **Owned here:** `ontokin/parametric/`, `ontokin/authoring/`, the semantic sidecar and the
  export, `examples/authoring/`, `docs/engineering/parametric-geometry/`,
  `docs/engineering/authoring-interface/`, `docs/user-guide/authoring-interface.md`,
  `docs/engineering/stage2-geometry-c277/`, `docs/workflow/tasks/C277/`, the record
  `docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md` with its one link (this
  scope started first and writes it), the scope's tools and its tests.
- **Owned by C278:** `docs/engineering/unreal-trial-c278/`, `docs/engineering/unreal-editor-boundary/`,
  `examples/unreal-trial/`, `docs/workflow/tasks/C278/` and one link in
  `docs/engineering/semantic-export-c210/UNREAL-INTEROP.md`. No commit of this branch changes them.
- **Integrator only:** `STATUS.md`, `docs/workflow/CURRENT.json` and main, written only by the
  verified holder of the main integration lease, in commits made on top of the observed main
  immediately before a merge. This branch carries no other change of them.
- **Shared contracts:** the sidecar contract `ontokin.semantic-export/0.1` and the export belong
  to this scope; C278 changes no product contract and takes what it needs from main.
- **Independence:** no requirement here waits for a result of the Unreal trial, and a blocker of
  the trial is recorded in the trial's records and holds back no step here. When the machine's
  load makes the two scopes interfere, this scope's checkpoint is completed first and the trial
  runs after it.

## Time box

Three working days for the checkpoint (DEC-016), recorded as a scope-control proposal, not as a
measured duration and not as a promise to finish the stage. A working day is a calendar day on
which the scope's session worked, as the checkpoints show. The first working day is 2026-11-30.
The inspectable result at its end: the three specimens as accepted source with their GLBs,
sidecars and previews; the committed contract and tolerance table; the derived deviation bounds
with their control; the validity, boundary, identity and repeated-build checks; the record of a
model's edits of the prepared specimens; the phase table of the two exports; the corrected
preview framing; and the dated exit decision with the estimate of the remaining work.
`task.json` records the days used and, after the exit decision, the estimate.

## Requirements (titles from the TRD)

| ID | Title |
| --- | --- |
| REQ-001 | Work starts in local mode, after the owner has selected the scope |
| REQ-002 | One dated record holds the owner's Unreal approval and the reaffirmed four answers |
| REQ-003 | The stage and the Unreal trial run beside each other without blocking or racing |
| REQ-004 | The checkpoint is boxed at two to three working days and ends with specimens and an exit decision |
| REQ-005 | One small set of reusable operations builds all three specimens |
| REQ-006 | The new parametric representation has an explicit contract |
| REQ-007 | Existing geometry keeps its meaning |
| REQ-008 | The wheel and the tire are distinct components around an explicit axle frame |
| REQ-009 | The curved panel has a real opening and declares its kind |
| REQ-010 | A small non-car object is built from the same operations |
| REQ-011 | Shared boundaries are named and reused, and smooth regions and sharp edges are defined |
| REQ-012 | The car's design targets are named source parameters with declared dependencies |
| REQ-013 | Tolerances are declared before the implementation that they judge, in four kinds |
| REQ-014 | Mesh deviation is at most 1.0 mm, shown by a bound and not by samples alone |
| REQ-015 | Delivered meshes are valid by their declared kind |
| REQ-016 | Part identity does not depend on triangle or vertex numbering |
| REQ-017 | Rubber, basic paint and chrome reuse the existing opaque factors and are checked in a small test set |
| REQ-018 | Normals of smooth geometry are checked by correspondence, and the strict-normal failure stays visible |
| REQ-019 | The new geometry and materials are reachable through the concise interface |
| REQ-020 | A bounded public construction action exists and is documented |
| REQ-021 | A model revises the specimens through the supported route |
| REQ-022 | The model's sessions include an invalid request and a stale revision |
| REQ-023 | A model constructs or instantiates a supported component through the public action |
| REQ-024 | The owner names and authorizes the model, and the sessions are recorded as engineering evidence |
| REQ-025 | The export cost is measured by phase, on the unchanged animated rack and on a static assembly |
| REQ-026 | The measured cause is what is optimized, and no historical contract loses animation data silently |
| REQ-027 | A representative static assembly of at least 100 visual parts exports within 30,000 ms |
| REQ-028 | The animated 100-part case is resolved under its semantics or kept as an owned limitation |
| REQ-029 | The ordinary ceilings stay, and separate tessellation work has explicit limits and atomic publication |
| REQ-030 | The preview fits the object's projected bounds in both image dimensions |
| REQ-031 | Framing stays comparable while the object fits, and a change of framing is disclosed |
| REQ-032 | Geometry is native first, Manifold only for a demonstrated closed-solid Boolean, and OpenCASCADE is not added |
| REQ-033 | Contracts are versioned by compatibility, and no new family is created |
| REQ-034 | GOAL's invariants hold for the new geometry |
| REQ-035 | Generated outputs stay outside the checkout, and the specimens are reproducible from accepted source |
| REQ-036 | The checks that the changed scope requires are run, and main's known failures are classified |
| REQ-037 | An independent reviewer accepts the exact candidate |
| REQ-038 | The reviewed work is integrated, and the stage hands over to stage 3 on the stated conditions |
| REQ-039 | Results are described within their limits |
| REQ-040 | Failures stay visible, and earlier evidence is preserved |
| REQ-041 | Nothing of a later stage is started, and changes stay focused |

## Tolerances (REQ-013, DEC-009)

Committed by TASK-008 on 2026-11-30 (America/Denver), before any commit that implements the
geometry these rows judge. A later change of any value is a dated entry below the table with its
reason, made before the implementation that it judges is committed; no value is loosened after
a failure in order to pass. Each row names its kind; the four kinds of REQ-013 are kept apart.

| Row | Kind | Value | Source |
| --- | --- | --- | --- |
| T1. An evaluated dimension equals its authored or derived value | source dimensions | at most `max(1e-12, 1e-12 × abs(reference))` in the quantity's canonical unit | OK-ENG-001 section on numerical checks ("other scalar error"), the evaluator's tolerance; not looser |
| T2. Largest distance between the declared parametric curve or surface and its delivered mesh, over surface interiors, opening boundaries and profile curves, at car scale | mesh approximation error | at most `1.0 mm` (`0.001 m`), judged on the bound of the independent checker (DEC-010), not on a sampled maximum | REQ-014 |
| T3. Exported world position | export and import numerical error | `0.001 m` maximum absolute component error | OK-ENG-002, unchanged |
| T4. Exported orientation | export and import numerical error | `0.001 rad` | OK-ENG-002, unchanged |
| T5. A source key time represented in the file | export and import numerical error | `0.000001 s` | OK-ENG-002, unchanged |
| T6. Local vertex error of a delivered surface vertex against its constructed position (quantization to the file's number format) | export and import numerical error | `0.00001 m`, or the caller's stricter position tolerance | OK-ENG-003, unchanged |
| T7. The render path's import check (positions imported by Blender against the GLB) | export and import numerical error | `0.000001 m` | the interface's specification, unchanged |
| T8. Corner normals at one shared position inside a declared smooth region (including along a named shared boundary between two smooth surfaces) agree | declared by the scope (REQ-011) | angle at most `0.01°` | DEC-009 |
| T9. Corner normals across a declared sharp edge differ | declared by the scope (REQ-011) | angle greater than `0.01°` | DEC-009 |
| T10. Imported normals compared with the GLB's normals by face and corner correspondence | declared by the scope (REQ-018) | angle at most `0.1°` | DEC-009 |

**Visual quality** has no number in this table. It is judged in fixed views by the criteria that
REQ-017 and REQ-018 state (proportion, seams, highlight continuity, materials), and no numerical
tolerance above is reported as a statement about visual quality.

**Settings, entered before the test that checks them** (they are no tolerances):

| Setting | Value | Reason |
| --- | --- | --- |
| S1. Tessellation quality | declared in the source of each specimen as a count of subdivisions for each cubic segment and a count of angular steps for each revolution, bounded by the specification's limits; chosen for each specimen so that T2 holds | Under DEC-010 the bound follows from these counts. For a revolution, the chord sagitta `R(1 - cos(π/N))` at the nominal tire radius of 315.95 mm needs `N ≥ 40` steps to stay at or under 1.0 mm (`N = 40` gives about 0.974 mm). |
| S2. Preview margin | the existing factor `1.15`, applied to the object's projected bounds against both image dimensions | REQ-030, DEC-017 |

### Dated changes of this table

None.
