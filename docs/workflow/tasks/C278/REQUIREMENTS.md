# C278 requirements

The requirements baseline is the approved [TRD-20261130-E9091DAD](../../../../TRDs/trd_stage-1u-unreal-engine-5-8-4-feasibility-trial_2026-11-30.md),
revision 3, SHA-256 `aedbac11979e11567c666ce411d2b080a3532e81f12adacbc481e62ff61fff88`.
The TRD states each requirement in full: its sources, its acceptance criteria and its
dependencies. This file does not restate them. The titles below are the TRD's own headings, and
`task.json` records status and evidence. The committed copy of the TRD is byte-identical to
the approved, untracked copy in the owner's main checkout. This was checked with `cmp` and
`shasum -a 256` at about 02:50Z on 2026-12-01, before the declaration commit, as DEC-004 requires.

## Authority and selection

- The owner approved the TRD's presented revision 2 in conversation on 2026-11-30. Revision 3
  is its `trd_done` record.
- The owner approved PLAN-20261201-74587994 on 2026-11-30, with its decisions DEC-001 to DEC-015
  as written and the words "I approve". The plan was then marked ready at revision 3, canonical
  SHA-256 `121912376eaeae7a2b51e9342e2685a5d72816c06cf2378cae0d6901704bdf38`. The plan helper's
  `validate` read it back at about 02:45Z on 2026-12-01 as ready, revision 3, that SHA-256, and
  validation `pass`.
- At 2026-12-01T02:35Z the owner gave an instruction as a session goal in the C277 Director's
  Claude Code session: "execute:", followed by a table. The table names
  PLAN-20261201-1DEE3381 (Stage 2: geometry and basic materials, ready, revision 3,
  `5ecb19b879f718fcc98ace8551195925e0af9243bf19ce978fa3a51716ba0e2c`) and
  PLAN-20261201-74587994 (Stage 1U: Unreal Engine 5.8.4 feasibility trial, ready, revision 3,
  `121912376eaeae7a2b51e9342e2685a5d72816c06cf2378cae0d6901704bdf38`).
  - Under DEC-003 this instruction is the selection of this scope that REQ-001 requires.
  - DEC-006 runs each scope in its own session, so the C277 Director started this session for
    it.
  - No task record, branch, worktree, issue or pull request existed for this scope before the
    instruction.
- The instruction does not renew the installation approval. The owner's approval of the download
  and installation of Unreal Engine 5.8.4, with the 5.8.x editor target, stands on RH2's report.
  The record of REQ-002 holds it, and it is not asked for again.
- The instruction also does not make the decisions that stay with the owner inside the scope
  (TRD D11, plan DEC-003):
  - every step that needs the owner in person, such as an account sign-in or the acceptance of
    license terms (REQ-006);
  - what follows a confirmed need for software that the approval does not name, such as Xcode
    (REQ-006);
  - the use of another engine or engine family (REQ-022);
  - the place of the second copy of the captures (DEC-013), since answered: "Mac internal disk" (see
    `docs/engineering/unreal-trial-c278/OWNER-DECISIONS.md`);
  - a smaller result when the box of two prepared-environment days is passed (DEC-008);
  - the selection of any following scope.

  Each one is asked for at its task and recorded in `task.json` under `owner_decisions` or
  `blockers`. Steps the owner takes in person are also recorded in
  `docs/engineering/unreal-trial-c278/OWNER-STEPS.md`.

## Base

RH2 reviewed main `95892ba5da8017b620b0c0cee13e5984041234b7`. The branch starts at the same
revision. That revision was read from the remote with `git ls-remote --heads origin` at about
2026-12-01T02:45Z, and at that time no commit of main existed after it. Main later moved through
C277's opening integration (`c2b8864a`, `d9b167fa`, `209d56bb`), which this scope's branches merged. GOAL's wording counts as approved, as
C276's owner-decisions record states. The decisions made after the base on which this scope
relies are listed in `task.json` under `sources.decisions_after_base`.

## Scope and coordination

This is one bounded scope in local mode on `work/c278-unreal-trial`, in the worktree
`../OntoKin-worktrees/c278` with its own `.venv`. The TRD's "In scope" section and the plan's
scope govern. The sibling scope is C277, stage 2, on `work/c277-stage2-geometry` in
`../OntoKin-worktrees/c277`, in its own session (DEC-006 here, DEC-018 there).

- **Owned here:** `docs/engineering/unreal-trial-c278/`,
  `docs/engineering/unreal-editor-boundary/`, `examples/unreal-trial/` and
  `docs/workflow/tasks/C278/`. Also one added link in
  `docs/engineering/semantic-export-c210/UNREAL-INTEROP.md`, and the unchanged TRD.
- **Owned by C277:**
  - `ontokin/parametric/` and `ontokin/authoring/`;
  - the semantic sidecar and the export;
  - `examples/authoring/`;
  - its documents under `docs/engineering/` and `docs/user-guide/`;
  - `docs/workflow/tasks/C277/`;
  - the record `docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md` with its one
    link (C277 started first and wrote it);
  - its tools and its tests.

  No commit of this branch changes them.
- **Integrator only:** `STATUS.md`, `docs/workflow/CURRENT.json` and main. Only the verified
  holder of the main integration lease writes them, in commits made on top of the observed main
  immediately before or after a merge. This branch carries no other change to them.
- **Shared contracts:** the sidecar contract `ontokin.semantic-export/0.1` and the export belong
  to C277. This scope changes nothing in `ontokin/` and no product contract, and takes the sidecar
  and the export from main as they are.
- **Independence:** this scope waits for no result of C277, and a blocker of this trial holds
  back no step of C277. If the machine's load makes the two scopes interfere, C277's checkpoint is
  completed first and the trial runs after it. `task.json` records any such event under
  `ownership.machine_load_events`.
- **Download gate:** nothing is downloaded before the record of REQ-002 is on main (DEC-005).

## Time tallies and the box

`task.json` keeps three lines (DEC-008):

1. **Preparation:** the host inspection, the download, the installation and the first start of
   the editor. The time the session waited for the owner's steps is noted apart. This line has
   no box.
2. **Engine-free inputs (PHASE-004):** the three source objects, the declarations, the reference
   conditions and tolerances, and the reference calculations with the comparison code and its
   tests.
3. **Trial in the prepared environment (PHASE-005 to PHASE-007):** planned against a box of at
   most **two prepared-environment days**. A prepared-environment day is a calendar day on which
   the session worked on PHASE-005 to PHASE-007.
   - **Inspectable result at the end of the box:** the table of the five results (import,
     physical reconstruction, capture, identity, replay) for the three runs, with the result
     record.
   - **Named smaller result:** the import and identity result alone.

The box and the estimates are scope-control proposals, not measured durations. No duration of
the installation is derived from the box. An installed engine is not a completed trial.

## Requirements (titles from the TRD)

| ID | Title |
| --- | --- |
| REQ-001 | Work starts in local mode, after the owner has selected the scope |
| REQ-002 | One dated record holds the owner's Unreal approval and the reaffirmed four answers |
| REQ-003 | The trial and stage 2 run beside each other without blocking or racing |
| REQ-004 | The host is inspected before the installation, against Epic's requirements for the version |
| REQ-005 | Unreal Engine 5.8.4 is installed under the recorded approval, and its build and location are recorded |
| REQ-006 | A sign-in, missing space or an incompatible toolchain is a specific technical blocker, and the owner's own steps stay the owner's |
| REQ-007 | The engine, the project and their outputs lie outside every checkout, and the installation is reused |
| REQ-008 | Preparation time is recorded apart from trial time, and the trial is boxed at two prepared-environment days |
| REQ-009 | Unreal's interpreter and OntoKin's environment stay separate |
| REQ-010 | The trial's objects reach the engine as GLB files with their revision-bound sidecars |
| REQ-011 | Every physical value that the engine uses is declared and bound to the source revision |
| REQ-012 | Reference conditions and tolerances are declared before the runs |
| REQ-013 | An asymmetric, dimensioned object is imported and checked |
| REQ-014 | A falling box is built from its declarations, simulated and recorded |
| REQ-015 | A pendulum is reconstructed from its declared anchor and constraint frames and measured |
| REQ-016 | Collision proxies are simple or convex and are chosen apart from the visual mesh |
| REQ-017 | The recorded motion is simulated by the engine, not replayed from the GLB |
| REQ-018 | Simulated transforms are recorded automatically by a tested engine-side route |
| REQ-019 | The captured motion is replayed and compared |
| REQ-020 | Stable part identities survive import, simulation, capture and replay |
| REQ-021 | The bounded case runs three times on the same host, with separate results and observed variability |
| REQ-022 | The trial ends with a bounded pass or a precise reproducible blocker |
| REQ-023 | A new Unreal editor boundary document pins the build, the tested mapping, the capture route and the limits |
| REQ-024 | The evidence is actual engine execution, kept outside the checkout with committed manifests |
| REQ-025 | The trial stays within the 5.8.x editor with ordinary rigid bodies and constraints |
| REQ-026 | The checks that the changed scope requires are run, and main's known failures are classified |
| REQ-027 | An independent reviewer accepts the exact candidate and its evidence |
| REQ-028 | The result is integrated, and the scope closes with what later stages can rely on |
| REQ-029 | Results are described within their limits |
| REQ-030 | Failures stay visible |

## Tolerances

The reference conditions and tolerances of REQ-012 are recorded in
`docs/engineering/unreal-trial-c278/REFERENCE-AND-TOLERANCES.md` (DEC-011). That record is
committed before the first simulation of the falling box or of the pendulum in the engine.
