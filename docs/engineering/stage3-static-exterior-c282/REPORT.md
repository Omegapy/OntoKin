# C282 report: the complete static exterior and verified edits

The report of TASK-041 (REQ-021, REQ-040, REQ-002), written on 2026-12-04 (America/Denver) by the scope's
Director, the local agent session. The decision is in [DECISION.md](DECISION.md), and the result table, built from
the evidence files, is [RESULTS.md](RESULTS.md). Every number below names its evidence file in [evidence/](evidence/).

**The result: stage 3's gate is not passed, and comparison readiness is not reached.** Exterior completeness
(the line at the closing ends), Geometry (SL's control and missing records) and the non-car task (T2) fail
(DECISION.md). The next unmet gate is stage 3's gate. What follows is the owner's selection.

## Summary

**The exterior.** The host prepared a five-panel exterior of an original compact car as reusable components:

- the front bumper, the hood, the cabin, the rear quarter and the rear bumper, each meeting its neighbour at one
  shared section;
- the windshield, the side glazing and the rear window over loft openings;
- head and tail lamps;
- C281's arches with four wheel sets, and a dished variant;
- a closure strip at each closing end;
- a material subset: paint, glass, two lamp materials, chrome and rubber.

The model added every part itself in sessions 1 and 2, binding each parameter to the car's named values
([ACCOUNT.md](ACCOUNT.md)).

**Readiness.** The readiness gate needed three runs and two repairs of the prepared generator. No criterion, limit
or budget changed. The owner decided twice on row SL's measure, before any judged session ([READINESS.md](READINESS.md)).

**The sessions.** Five model sessions of the six authorized did the work, with 159 tool calls and no
intervention. All five ran on one interface, the frozen `ontokin.author/0.2` (served hash `sha256:f3172cca…1f86`).
The contingency session was not used ([evidence/SESSIONS.json](evidence/SESSIONS.json)).

**The results.**

- **The exercises.** All five pass, judged from the store and the delivered GLBs. Exercises 1, 2 and 4 count
  toward the two structural successes ([EXERCISES.md](EXERCISES.md)).
- **The rows.** Every numerical row passes at the nine whole revisions of the car, and the delivery rows, ID and
  RS at all 22 accepted revisions. The 13 partial revisions were judged by those rows only. The largest
  independent deviation bound is 0.8933 mm ([evidence/EXTERIOR-CHECKS.json](evidence/EXTERIOR-CHECKS.json)).
- **Destinations.** Blender, the web viewer and one Unreal import pass ([evidence/DESTINATIONS.json](evidence/DESTINATIONS.json)).
- **Regeneration.** A fresh checkout reproduces the four prepared projects and the judged revision byte for
  byte, with the judged revision's fixed and highlight-line views
  ([evidence/REGENERATE.json](evidence/REGENERATE.json)). The other revisions' deliveries were reproduced by the
  reviewer's rebuild (28 of 28; [evidence/review/REVIEW.md](evidence/review/REVIEW.md)).
- **The views.** Eight of the rubric's nine criteria pass. Openings fails: a faint line shows at both closing
  ends (below).
  - The author's assessment first passed every criterion.
  - It was corrected after the review's finding R1
    ([evidence/VISUAL-ASSESSMENT.md](evidence/VISUAL-ASSESSMENT.md), "After the review").
  - The reviewer's verdicts are the same ([evidence/review/REVIEW.md](evidence/review/REVIEW.md)).


**What fails.**

- **SL's control.** The control of row SL, a copy without the closure strips, did not fail as declared in
  both framings at the judged revision. The criteria require every decisive control to fail there, so the
  Geometry area fails on its own evidence ([evidence/CONTROLS.json](evidence/CONTROLS.json), RESULTS.md).
- **The closing ends' line.** The front and rear views of every revision show a faint light line on each closing
  end's lower rounding, below the closure strip. It is C280's open floor-centre slit (0.6 mm, narrowing to
  0.25 mm), which the generator keeps. The rubric's Openings criterion asks that no line or slot shows there, so
  exterior completeness fails on the views (review finding R1). Row SL does not see it: it reads one window on
  the nose's face and detects dark lines only.
- **The non-car task.** The model built the enclosure and made both changes correctly. Its deliveries fail T2:
  the prepared case's independent bound is 3.28 mm, and 4.32 mm after the width edit, against the 1.0 mm target
  ([NONCAR.md](NONCAR.md)).

All three lie in what the host prepared or in its checks, not in the model's actions. None was repaired after
the sessions.
The decision is DECISION.md's.

## What the host supplied and what the model constructed

| Supplied by the host (the scope's local agent session and its workers) | Constructed by the model (`claude-opus-5-5`, effort `medium`) |
| --- | --- |
| **The design of every surface and component.** The exterior's generator ([EXTERIOR-DESIGN.md](EXTERIOR-DESIGN.md)): the division into five panels, the shared sections, the profiles and their knots, the windows as loft openings, the glazing's construction, the lamps' places, the closing construction ([CLOSING-CONSTRUCTION.md](CLOSING-CONSTRUCTION.md)), the dished wheel variant and C281's arches | — |
| The starting project `examples/authoring/static-exterior` with the car's named dimensions and paint and no part placed ([PREPARED-PROJECT.md](PREPARED-PROJECT.md)); its engineering copy; the swatch set `exterior-material-set` | The exterior: 14 `instantiate` actions in sessions 1 and 2, each parameter bound to the car's values by the model |
| The non-car project `examples/authoring/instrument-enclosure`: the case, the display glass and two knob classes, and the enclosure's named values ([NONCAR-TASK.md](NONCAR-TASK.md)) | The enclosure: four `instantiate` actions, its width edit and its knob replacement (session 5) |
| Three interface additions, specified and frozen before any judged session: `preview` with `compare_with`, `inspect` with `parameters`, and `replace` ([INTERFACE-ADDITIONS.md](INTERFACE-ADDITIONS.md)); DEC-016's narrow repair of the operation count | Its use of them: comparable pairs after each edit, focused inspections, five replacements |
| The instructions and system text of each session ([sessions/](sessions/)); the stale revision's value in session 4's instructions | The five exercises' edits, the recoveries from both refusals, and the decision to make no correction after its previews |
| The criteria record, the exercises' declarations and the readiness configurations, frozen before the sessions ([CRITERIA.md](CRITERIA.md)) | — |

The model designed no surface and no component. It assembled the host's components through the public tools,
bound their parameters and made the declared changes. That is constrained authoring, and it is reported as such.

### Preparation effort, apart from the sessions

| Prepared item | Where its effort is recorded |
| --- | --- |
| The exterior's generator, the closure strip, the starting project (about 00:10 to 02:10 UTC on 2026-12-04, before the repairs) | [PREPARED-PROJECT.md](PREPARED-PROJECT.md), "Preparation effort" |
| The two repairs after readiness runs 1 and 2, and the tail lamps' move | [EXTERIOR-DESIGN.md](EXTERIOR-DESIGN.md), "Repairs after the first readiness run"; READINESS.md |
| The interface additions (a worker on `work/c282-interface`) | No time was recorded as it went. The commits bound it: specification `a9e06b9e` at 17:09 −07:00 on 2026-12-03, merge `0ad602aa` at 18:42 −07:00 |
| DEC-016's narrow repair | No time was recorded as it went. The commits bound it: specification `f2b2a00b` at 17:52 −07:00, implementation `fdd9bed4` at 18:10 −07:00 |
| The checks (a worker on `work/c282-checks`, TASK-017) | No time was recorded. Its one commit `fe40b6b2` is at 19:34 −07:00 and its merge at 19:45 −07:00; its start is not recorded |
| The non-car project (about 01:48 to 02:05 UTC on 2026-12-04) | [NONCAR-TASK.md](NONCAR-TASK.md), "Preparation effort" |

The commit times bound the spans; they do not measure effort, and the workers ran in parallel with the Director.
REQ-021 asks for the times to be recorded, so its line stays not met for the three rows without a time of their
own ([REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md)). The readiness repairs run from `e0b60510` (run 1's record,
20:19 −07:00) to `cd5175d7` (22:00 −07:00).

The sessions took 1,075.21 s in all, with 159 tool calls (ACCOUNT.md). The preparation took most of two working
days.

## The steps

- **Opening and baseline** (`0aa39fe8` on main; `d9bbf92c`, `89b8b982`): the task record, the worktree and the
  preservation baseline at `69b5bbfd` ([evidence/BASELINE.json](evidence/BASELINE.json)).
- **Design and the early measurement** (`ff47730e` onward): the generator, the slot probes, DEC-016's stop at
  113,186 operations and the owner's narrow repair (`f2b2a00b`, `fdd9bed4`).
- **The interface** (merged `0ad602aa`, frozen `50c92412`), and **the checks** (merged `49a3bc8e`).
- **Readiness** (runs at `d7baf7ba`, `1e6992ee` and `cd5175d7`; recorded at `3e6c3600`).
- **The sessions** (at `3eb0f35c`, 05:59:44Z to 06:19:49Z on 2026-12-04).
- **Judgment.**
  - The controls ran at `1897e85a`.
  - The checks of every accepted revision ran from `1897e85a` to `824ae439`; no imported file changed in
    between (commit `11010d51`).
  - The exercises ran at `65673997` and the views at `8140bcbb`.
  - The destinations followed, then the non-car result (`5aad319e`), the manifest and the regeneration
    (`c7c60c2c`), and the preservation record (`c7c60c2c`).

## The judged exterior

The judged revision is session 3's last, the paint edit, `sha256:3dc401e0…cfaa` (CRITERIA.md section 5). Session 4's
two revisions are judged by the same rows.

### Delivery and the numerical rows

[evidence/EXTERIOR-CHECKS.json](evidence/EXTERIOR-CHECKS.json), at all 22 accepted revisions of sessions 1 to 4:

- **Deliveries.** Each revision was delivered twice byte-identically, and each delivery equals the session
  store's GLB. The judged GLB is `abb80e81…f0bf` (18,771,080 bytes) with sidecar `ffa460fc…c643`.
- **Rows on every whole exterior.** Every whole-exterior revision passes every row: the shape rows of section 4,
  GZ, LP, SB, T3, B2 with its mesh probe, E1, ID and the materials.
- **Delivery checks.** Structure, normals, the deviation bound and Khronos with Three.js pass at every revision.
  The largest bound is 0.8933 mm, at 1,500 mm height ([evidence/DEVIATION-BOUNDS.json](evidence/DEVIATION-BOUNDS.json)).
- **Partial revisions.** The partial revisions of sessions 1 and 2 pass the delivery checks.

Row SL ([evidence/SLOT-VISIBILITY.json](evidence/SLOT-VISIBILITY.json)) passes at the six revisions of the line in
both framings. The controls, at the judged revision ([evidence/CONTROLS.json](evidence/CONTROLS.json)):

| Row | The violated control | Fails as declared |
| --- | --- | --- |
| B2, SB, GZ, LP, G1, PR | each its declared violation | yes |
| SL | the copy without its two closure strips | **no**: its dip is 0.257 against noise 0.091 in the judged framing, and 0.10 against 0.136 in the fresh framing |

At 2,700 mm the open slot itself barely shows under these cameras. In readiness run 3, at the start configuration
(2,600 mm), the same control failed in both framings (READINESS.md). The control shows the slot at `complete`,
`height` and `clearance` in both framings, and at `paint`, `wheelbase` and `replaced` in one framing or neither
(VISUAL-ASSESSMENT.md, "The closing ends").

### The exercises

[EXERCISES.md](EXERCISES.md) and [evidence/EXERCISES.json](evidence/EXERCISES.json). All five pass against their
declarations: the wheelbase 2,600 → 2,700 mm; the four wheel sets replaced by the dished variant; the paint; the
unitless height refused (`OKL-E-UNIT`) and then 1,500 mm; the stale revision refused (`OKL-E-REVISION`) and then
the clearance 150 mm. No part that must stay changed in any exercise.

Three findings are recorded there. The successors carry the model's names. The replacement's `set` repeats the
carried bindings. The stale recovery used the revision the refusal named. Between the refusal and the recovery
the model made one call, an `inspect` (call 14), and no `reconcile` or `state`.
Exercise 5 does not count toward the two structural successes, so the path difference changes no count.

### The views

[evidence/VIEWS.json](evidence/VIEWS.json): every image is bound to its GLB, and every exercise's pair shares one
framing, fitted on the line's largest envelope. The first run refitted the framing for the taller revisions, and
its record is kept as [evidence/VIEWS-RUN-1.json](evidence/VIEWS-RUN-1.json). The author's assessment first
passed every criterion of the rubric. After the review's finding R1 it fails Openings: the line at the closing
ends ([evidence/VISUAL-ASSESSMENT.md](evidence/VISUAL-ASSESSMENT.md), "After the review"). It also records the SL
control finding, the low contrast of the red tail lamps on red paint, and the Unreal streaks. The reviewer's
verdicts agree: eight criteria pass and Openings fails ([evidence/review/REVIEW.md](evidence/review/REVIEW.md)).

### Destinations

[evidence/DESTINATIONS.json](evidence/DESTINATIONS.json), on the judged GLB, in the order Blender, web, Unreal:

- **Blender 5.2.5.** The import check of positions and normals passes for every view.
- **Web viewer.** The offline viewer in headless Chromium loads the GLB with no page error; the Khronos validator
  reports no error.
- **Unreal Engine 5.8.4.** One import through C278's route: the extents, the mirrored control, the identity of
  every part and the material factors pass.
- **What is lost.** The glazing is delivered opaque, as the material subset declares, so no destination shows
  transparency. The lamps carry no emission. Unreal's rear capture shows thin bright streaks and faint
  striations that Blender and the web viewer do not show on the same GLB; their cause is not established.

### Measures and resources

[evidence/MEASURES.json](evidence/MEASURES.json):

- **Replays.** Every request of the sessions was replayed from the revision before it and reached the session's
  revision.
- **The largest request.** 95,176 operations in 4,681.1 ms, against 100,000 and 30,000 ms.
- **Results.** Every result is within 16,384 bytes.
- **Resources.** Every revision's tessellation, triangles, memory and GLB are within the unchanged limits (row RS).

These are engineering measurements on one host with one model, not a benchmark.

### Outputs, regeneration and preservation

- **Outputs.** [evidence/OUTPUTS.json](evidence/OUTPUTS.json) lists every output under `OntoKin-local/c282` with
  its size and SHA-256. No binary output is tracked. The sessions' raw records are archived in two places with
  one SHA-256, `11fb7189…109e` (ACCOUNT.md).
- **Regeneration.** At `c7c60c2c`, in a fresh detached checkout, the four prepared projects and the judged
  exterior regenerate byte for byte, the judged views included. C281's judged shell, delivered again at
  `deef0c5d` by C281's unchanged script, has the GLB and sidecar that C281's manifest records
  ([evidence/REGENERATE.json](evidence/REGENERATE.json)).
- **Preservation.** [evidence/PRESERVATION.json](evidence/PRESERVATION.json), against `69b5bbfd`:
  - the records of C275, C279, C280 and C281 and of the direction of 2026-11-30 keep their trees;
  - so does every existing example;
  - `dependencies = []` holds at both revisions, and the limits are equal;
  - every changed file outside the scope maps to a requirement.

## The non-car task

[NONCAR.md](NONCAR.md) and [evidence/NONCAR.json](evidence/NONCAR.json).

- **What passed.** The model placed the case, the glass and two knobs, widened the enclosure from 240 to 300 mm,
  and replaced the upper knob by a `KnobPointer`. Each change passes against the task sheet in the store and on
  the delivered mesh.
- **Deliveries.** DL, structure, normals, Khronos, ID and RS pass at all six revisions. T2 fails at all six on
  the case, whose tessellation the host's generator set.
- **Product code.** No name of the enclosure's or the car's own classes is in the product code.
- **A finding.** The help topic `materials` describes the material subset in the car's words. That text is part
  of the frozen interface.

The non-car result is a transfer check on one small object.

## Findings

1. **SL's control at 2,700 mm** (above). The control does not reliably show the slot at the dimensions of the
   judged revision. So row SL there can only show that neither image shows a slot.
2. **The enclosure's case and T2** (NONCAR.md). The preparation's scripted assembly ran the GLB verifier but not
   the independent deviation bound, so the failure was first seen in the judged checks.
3. **A loft opening at a closed profile's seam** fails with `OKA-E-INTERNAL` instead of a diagnostic, a product
   defect recorded in NONCAR-TASK.md and not repaired.
4. **`frame_report`** gives a mirrored pair's extents about the shared frame centre, so both halves report the
   same extents (the task record's PHASE-006 checkpoint). The interface is frozen, so it is recorded and not
   repaired.
5. **The `materials` help topic** speaks of the car (`ontokin/authoring/registry.py`, lines 244–245; NONCAR.md).
6. **The exercises' request differences**: the names, `set` and the stale path (EXERCISES.md).
7. **Unreal's streaks** in the rear capture (above).
8. **The judged checks' revision.** The record names `824ae439`, the HEAD at its end, not `1897e85a`, where it
   started. No imported file changed between them (commit `11010d51`).
9. **Two judges corrected after their first runs, each first run kept.** The views' framing
   (VIEWS-RUN-1.json) and the non-car class comparison (NONCAR-RUN-1.json).
10. **Two runs started without the notice of their own.** The Unreal editor and the checks' `--full` run. The owner was told at 06:24:13Z that PHASE-007
    included the visible Unreal start and that each would be announced beforehand. The editor then ran for 102 s
    and the next message, at 06:47:17Z, reported it after it had closed. The approval of the run stands
    (OWNER-DECISIONS.md); the notice before it was missed. The `--full` run of the checks was started at 07:29:57Z,
    also without a message of its own before it.
11. **Records the audit found missing** ([REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md)). No record covers:
    - GZ, LP, T3 and B2 at the partial revisions on which glazing, lamps or wheels already stand (REQ-005, REQ-008);
    - SL's renders at `crown20`, `crown85`, `low` and `high`, and at C281's crown clearance of 60 mm. CONFIGURATIONS.md
      names `start` (45 mm) as S281's configuration, but C281's record has 60 mm (REQ-009, REQ-026);
    - the result bytes of inspecting the parameters the exercises edit, and the inspections at each configuration
      (REQ-012, REQ-026);
    - the preparation time of the interface additions, the repair, the checks and the readiness repairs (REQ-021);
    - the measured sessions behind the seconds and tool-call ceilings (REQ-024);
    - identities and material factors read in Blender, and extents, identities and factors in the web viewer (REQ-031).

    They are recorded as not met. None is filled in after the fact.
12. **Record errors, kept.** ACCOUNT.md says that session 2 added ten components; it added nine (`edits_in_store`
    5 → 14). PREPARED-PROJECT.md's digest table is malformed: three digests stand in one cell. Both files were
    committed before the judgment and keep their bytes; this report corrects them here.
13. **An answer's size depends on the host's path** (review advisory A9). `result_bytes` includes the output
    directory's absolute path, so the reviewer's replays measured 5 bytes less. The largest replayed answer is
    2,228 bytes against 16,384 (MEASURES.json), so no outcome depends on it.
14. **The exercise judge's first record** listed only the mutating calls between exercise 5's refusal and its
    recovery. It is kept (EXERCISES-RUN-1.json); the judge now lists every call (review finding R2; EXERCISES.md).

## Pins

| Pin | Value |
| --- | --- |
| Python | CPython 3.12.13, macOS arm64 |
| Blender | 5.2.5, the pinned executable beside the clone |
| Unreal Engine | 5.8.4 (`5.8.4-58902052+++UE5+Release-5.8`), C278's pin |
| Node | 22, for the web checks |
| Model and client | `claude-opus-5-5`, effort `medium`, headless Claude Code (MODEL-SESSIONS.md) |
| Interface | `ontokin.author/0.2`, served hash `sha256:f3172cca…1f86` (INTERFACE-ADDITIONS.md, the freeze) |

## Failures and interrupted runs

- **The early measurement.** It hit DEC-016's stop: the wheelbase edit counted 113,186 operations against
  100,000. The owner chose the narrow repair; the edit then counted 85,750.
- **Readiness run 1** (`d7baf7ba`) failed all ten configurations on four construction faults: the cabin's
  deviation bound, O2 at the nose and tail, and GZ on the side and rear glazing.
  - The first repair failed Blender's import check at 0.18°, and its runs were stopped.
  - The second added rounding sections at the nose and tail (EXTERIOR-DESIGN.md).
- **Readiness run 2** (`1e6992ee`) passed every numerical row and failed SL, on the tail lamps' rims and a
  refitted camera. The tail lamps moved to 30 mm.
- **Readiness run 3** (`cd5175d7`) failed SL in one fresh framing, on the face's top edge. The owner decided twice
  on the measure's window and rows. Measured again on the same images, it passed.
- **Sessions.** None failed, was repeated, was interrupted or reached a limit. They had 7 errors, 3 refusals
  (two intended), 1 rejected candidate and 1 `not_found`, each listed by call in ACCOUNT.md.
- **Judgment.**
  - The views' first run refitted the framing.
  - The non-car judge's first run compared a class key with a class name.
  - Every enclosure delivery fails T2.
  - SL's control fails as declared in one framing only.

  All are kept as run.
- **Checks.** See "Checks of the candidate".

## Limits

- An experimental capability, integrated as development, not a release.
- **Scale.**
  - One host, the owner's Mac.
  - One model, in five sessions.
  - One car exterior and one small non-car object.
- **The exterior is RH5's minimum.** It has five panels, glazing, lamps, wheels and tires, with declared
  relationships. It has no interior, no opening panels and no engine bay.
- **Materials.** The material subset is opaque, with three factors. There is no transparency, transmission,
  emission, clearcoat or texture.
- **Renders and destinations.** The renders are previews for inspection. Unreal had one application of C278's
  import route.
- **Targets.** The 1.0 mm bound, the box and the tolerances are engineering targets. Nothing here claims
  curvature continuity, Class-A surface quality or exact geometry.
- **Nothing here says that:**
  - OntoKin is better than another workflow, or that a comparison was run;
  - Unreal or another destination is supported;
  - the interface is general, or the result holds for other objects, other models or repeated sampling;
  - stage 3 has passed, unless DECISION.md says so.
- **Work that did not start.** No interior, vehicle physics, opening doors, texture library, authored motion,
  engine simulation, isolated wheel-and-axle qualification or formal comparison was started.

## Checks of the candidate

[evidence/CHECKS.json](evidence/CHECKS.json), compared with main's recorded run (C281's code-final run at
`0f2731c1`, whose code equals main's at `69b5bbfd`, on the same Mac). The product code is final at `30c1c378`;
later commits change records and the scope's own scripts only.

- **The routine driver with `--full`** at `30c1c378` in the clean detached checkout `c282-check`: 5,403 unit
  tests against main's 5,345. It failed:
  - by main's four known baseline results (one failure, three skips, the same IDs and reasons);
  - by the documents step, which main passes: PLAN.md linked to the plan tracker under `Implementation_Plans/`,
    which the driver's isolated workspace does not copy;
  - by two new skips of this scope's own pair cases, which look for the pinned Blender beside the repository and
    do not find it in that workspace.
- **The fix and the rerun.** PLAN.md names the tracker's path as code (`645a5c79`). The default profile ran again
  at `645a5c79`, with `C276_BLENDER` naming the pinned Blender. Its unit tests show main's known baseline only:
  the two pair cases pass, and there is no regression and no new failure, error or skip. Its documents step
  failed only on REPORT.md's links to DECISION.md and evidence/CHECKS.json, which did not yet exist. The
  documentation verifier passed at `adb0e62c`, once both existed. A first attempt of that rerun was stopped
  after a minute, to add `C276_BLENDER`, and is kept (`driver-645a5c79`).
- **Other checks**:
  - `tools/check_authoring.py`: 349 tests and the render steps, none skipped; the interface's protocol cases
    run through the adapter;
  - the scope's check, swatch and session-tool tests, the swatch test with the visual profile;
  - `tools/chat_workflow.py check`;
  - the documentation verifier.
- **Result.** Nothing is new or worsened against main once the scope's own documents fault was fixed
  (`baseline.no_new_or_worsened_failure` true). The Agent/0.5 check does not apply: no Agent/0.5 file changed.
- **Notices.** The `--full` run started without a notice of its own before it (finding 10). Each later run was
  announced in a message of its own.
