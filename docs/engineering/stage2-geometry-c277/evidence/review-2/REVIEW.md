# C277 independent review 2: the completion candidate

Review of the completion of C277 (PHASE-012, TASK-050) against TRD-20261130-6B197D3A, revision 3,
under [ASSIGNMENT.md](ASSIGNMENT.md). I wrote no file of the candidate.

## Verdict

**Not accepted.** Three mandatory findings, M1 to M3, must be closed first. M2 and M3 can be
closed by corrections to the records. M1 needs a recorded disposition, and the records must
change whichever disposition is chosen. Everything else that I could check holds:

- The three specimens rebuild byte for byte at the candidate.
- The material set passes in Blender and in the web GLB view.
- The normal comparison by correspondence passes and its controls fail.
- `instantiate` works through the adapter and refuses what it should.
- The static gate's GLB is reproduced and passes every check.
- No test was weakened.

Ten optional findings follow, O1 to O10. The lines of REQ-038 that only integration and closing
can meet are not yet verifiable, and neither is the completion's routine driver run (see
"Not checked").

## Inspected

- **Candidate:** `cd14b57cab3b8bb775e67a7b861e8ad2f778ecb9` on `work/c277-stage2-geometry`.
  Completion changes: `git diff 504d2ff0 cd14b57c` (60 files). For requirements that hold
  throughout, I also used `git diff 95892ba5 cd14b57c`.
- **My checkout:** `work/c277-review` at `aca3d7d8`. `git diff cd14b57c aca3d7d8` is empty, and
  the working tree was clean when the build started.
- **Requirements:** the TRD in the candidate. Plan phases PHASE-009 to PHASE-012 were read only,
  in the owner's main checkout.
- **What I read:** the whole completion diff of product code and tests. I read the interface and
  parametric specification changes, REPORT (both sections), ACCOUNT, VISUAL-ASSESSMENT,
  OPTIMIZATION, STATIC-GATE, ANIMATED-CASE and MATERIAL-SET. I read the structure and the relevant
  entries of OUTPUTS, SESSIONS, PROTOCOL-CASES and CHECKS. I read the audit's part 2 only to find
  evidence; it is not evidence for any verdict here.
- **Raw records:** sessions 2 to 4 under `OntoKin-local/c277/sessions/`, read only (`stream.jsonl`,
  `given.json`, stores).
- **Review time:** 2026-12-01, about 08:05Z to 08:50Z.
- **Outputs:** `/Volumes/P-SSD/Omegapy/OntoKin-local/c277/review-2/`, outside every checkout.
- **Limits kept:** no `tools/check_local.py`, no model session, no `claude` client. `c277-check`,
  the main checkout, the other worktrees, STATUS, CURRENT and the lease were not touched. No push,
  merge, download or installation.
- **Concurrency:** my Blender builds and test runs (08:11Z to about 08:50Z) overlapped the
  Director's routine driver, whose output directory `checks/driver-12a412b7` showed
  `[unit-tests] running` from 01:04 local time. If a timing-sensitive test of that run fails, it
  may have been disturbed by this load.

## Context I actually received

- The Director's prompt: the candidate, the base and checkpoint commits, my checkout, the paths,
  the environment variables, what not to touch, and the deliverable. It said that the audit's
  part 2 is a self-review.
- This assignment file.
- The project instructions that the application gives every subagent: CLAUDE.md and AGENTS.md.
- The owner's private memory index (MEMORY.md), with three entries: Downloads reads can stall,
  proportionate merges, and invocation text in session records. None affected this review beyond
  keeping findings proportionate.
- No conversation history of the Director. I invoked no skill and started no other worker.
- My model, as my system prompt states it: `claude-opus-5-5`, a `general-purpose` subagent of the
  Claude desktop application. Settings were not otherwise verified.

## Checks I ran

All commands ran in my worktree with `.venv/bin/python` (CPython 3.12.13). Paths under `R/` are in
`OntoKin-local/c277/review-2/`.

| # | Command | Result |
| --- | --- | --- |
| 1 | `ONTOKIN_TOOLS=/Volumes/P-SSD/Omegapy/OntoKin/tools .venv/bin/python -B docs/engineering/stage2-geometry-c277/checks/build_specimens.py --output R/specimens` | Exit 0 in 134.6 s; peak RSS 2.2 GB. Results under "Specimens" |
| 2 | Every one of my 12 outputs (3 GLBs, 3 sidecars, 6 preview sheets) compared by SHA-256 with OUTPUTS.json | All 12 equal the manifest's `current` entries from `run-12a412b7` |
| 3 | `C277_MATERIAL_OUT=R/material-set ONTOKIN_TOOLS=… .venv/bin/python -B -m unittest -v docs/engineering/stage2-geometry-c277/checks/test_material_set.py` | 1 test OK (24.7 s) |
| 4 | `C277_NORMALS_OUT=R/normals .venv/bin/python -B -m unittest -v docs/engineering/stage2-geometry-c277/checks/test_render_normals.py` | 2 tests OK. Specimens pass by correspondence. Both controls fail, as required |
| 5 | My own raw JSON-RPC client over stdio against `python -m ontokin.authoring serve` (`R/client/review_client.py`, `housing_revise.py`, `static_edit.py`; logs `R/client/*.log`) | Results under "Adapter" |
| 6 | `tools/verify_parametric_glb.py` and `tools/parametric_deviation_bound.py` on the GLBs of my constructed revisions and on the static assembly's GLB; `verify_three.mjs` with Node 22 on the latter | All pass; details below |
| 7 | `measure/measure_export.py --bundle examples/authoring/static-assembly/bundle.json --mode service --output-dir R/static-gate/service`, under `/usr/bin/time -l` | Succeeded: create and export through the service in 2.32 s (process 3.19 s, peak RSS 106 MB). GLB `655a329a…` equals STATIC-GATE.json's |
| 8 | `view_material_set.mjs` on my housing GLB (`R/web-housing/`) | Loads, no page errors. Used for M3 |
| 9 | In-process probes of the tessellation budget and the static assembly's edit cost (`R/diagnostics.json`) | Results under O4 and M1 |
| 10 | `TMPDIR=<resolved> .venv/bin/python tools/check_authoring.py` (`R/check_authoring.log`) | Passed in 915.0 s, exit 0. Interface and adapter 97 OK (363.2 s); parametric 103 OK (126.0 s); render-framing 5 OK; render-normals 2 OK; C276's render file 13 OK (267.7 s) |
| 11 | `.venv/bin/python docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` | Exit 0, no failures |
| 12 | `.venv/bin/python tools/chat_workflow.py check` | Exit 0: "Workflow structure passed (22 tasks)" |
| 13 | `.venv/bin/python -B docs/engineering/stage2-geometry-c277/checks/preservation.py 95892ba5 cd14b57c --output R/preservation.json` | Passed. The `-c253` to `-c276` directories are unchanged, no existing example changed, and `dependencies = []` |
| 14 | `.venv/bin/python -B -m ontokin.authoring docs --check docs/engineering/authoring-interface` | Exit 0: card and help match the registry |
| 15 | Hashes of the session 2 to 4 `stream.jsonl` files and of the archive beside the clone | Equal to SESSIONS.json and OUTPUTS.json (`637e36f0…`) |

### Specimens (check 1)

| Specimen | Deviation bound (observed) | Validity | Normals on the decoded GLB | Khronos / Three.js | Preview |
| --- | --- | --- | --- | --- | --- |
| Wheel and tire | tire 0.503 mm (0.133), wheel 0.449 mm (0.099) | two closed solids, 0 free edges, positive volume | smooth ≤ 1.2e-6°, sharp ≥ 38.66°, 0 back-facing | 0 issues, r180 | import diff 0.0 m; four views inside the margin |
| Curved panel | 0.880 mm (0.243), and the same for the mirror | open surface, 536 free edges, all declared | smooth ≤ 1.2e-6°; centre boundary identical value for value (61 positions) | 0 issues; material double-sided | as above |
| Instrument housing | shell 0.702 mm, caps 0.441 mm, bezel 0.175 mm | shell open (36 free edges), bezel closed | sharp ≥ 76.96°; both caps' boundaries identical | 0 issues; **shell single-sided** (M3) | as above |

Repeated builds were byte-identical for all three. The quality edits (angular steps 128; panel
divisions 24) changed vertex counts and left identities and names unchanged. The control, the
wheel and tire at 32 angular steps, gives bounds of 2.056 mm and 1.977 mm and fails, as required.

### Adapter (check 5), through my own client

- **REQ-019 refusals on the wheel and tire.** Each refused request named the unchanged accepted
  revision `1c3c52f9…`. The accepted revision, its source bytes and its artifacts were unchanged.
  The store keeps each refused candidate as a source row with `accepted_once = 0`.
  - Tire aspect ratio `0` was refused as `invalid_candidate` (`OKL-E-PARAMETRIC-VALIDITY`).
  - Rim width `-5[mm]` was refused as `invalid_candidate`.
  - A valid edit, rim width 170 mm, was accepted as `9db18a4e…`.
  - An edit against `1c3c52f9…` was then refused as `stale_revision`, naming `9db18a4e…`. Nothing
    was stored.
- **`instantiate` on the housing.**
  - A `Bezel` named `gauge` was accepted. Its identity is `[…, "housing", "gauge"]`, and the
    three existing identities were unchanged.
  - An edit of `gauge.height`, which `instantiate` had not set, was refused as `not_editable`.
    With `height` set at `instantiate`, a later edit of it (4 to 7 mm) was accepted.
  - These requests were refused before submission with nothing stored, each naming the accepted
    revision:
    - `not_instantiable`: `Shell`, an unknown class, setting `parent_frame`, an undeclared
      parameter, and an assembly that is no top-level object;
    - `duplicate_name`: `gauge`, and `bezel`;
    - `invalid_arguments`: an offset of 9, a boolean in the offset, a value with `;`, and nine
      `set` entries.
  - A value opening a block comment, and a value of the wrong dimension (`3[s]`), were refused as
    `invalid_candidate` by the service. Only a candidate row was stored.
  - An `instantiate` against a replaced revision was refused as `stale_revision`, naming the
    current revision.
  - Repeating request id `inst-1` returned the recorded outcome and changed nothing.
  - The GLBs of both constructed revisions pass `verify_parametric_glb.py`: every object passes,
    the new bezels are closed solids, and the bounds are at most 0.702 mm. One of them includes a
    bezel with inner and outer radius swapped, which is a valid ring.
- **The static assembly.** See M1.

### Visual inspection

I looked at the large sheets of my own build (the bytes are the ones VISUAL-ASSESSMENT names),
then at crops at full resolution. I applied the criteria V-C1 to V-C8 myself.

- **Wheel and tire.**
  - Complete in all four views.
  - The tread shoulders read as creases in the front and rear views. I found no other crease and
    no line or shading step at a seam.
  - The chrome dish reflects the studio as smooth blobs, with no faceting.
  - The bore shows the background: the pixel at its centre is (144, 146, 150), equal to the
    background.
  - In the three-quarter view the tire stands on the floor with a contact shadow.
- **Curved panel.**
  - Complete in all four views.
  - Both silhouettes dip at the centre between two humps, and the roof undulates in the
    three-quarter view. This is the declared overshoot, about 14 mm, already recorded.
  - No line or step along the centre boundary.
  - The window is a clean rectangle with background through it in the side view.
- **Instrument housing.**
  - Complete in all four views.
  - The outline is symmetric and barrel-shaped, so V1 is corrected.
  - The caps meet the shell at crisp creases.
  - The display window shows the dark interior in the three-quarter view. In the side and front
    views, the window's ends make two small steps in the top silhouette, which the opening
    explains.
  - No seam line is visible.
  - In the web view (check 8) the same window shows no interior: the shell is single-sided
    (M3).
- **Material set.**
  - Blender: rubber is near-black and matte; paint is deep red with a soft highlight; chrome is a
    bright mirror that reflects the studio and a sliver of the red ring. The side view shows only
    the chrome ring, as recorded.
  - Web view: rubber is mid-grey, paint is a lighter coral, and chrome is almost black with point
    highlights, with the selection box on the last ring. This agrees with MATERIAL-SET.json's
    description.
  - My Blender images differ in bytes from the recorded ones but have identical pixels. Only the
    embedded binding differs, through its settings hash (O6).

I agree with the visual assessment's findings, apart from what M3 adds about the housing's window
in the web view.

## Findings

### Mandatory

- **M1: the static gate's assembly cannot be edited through the interface, and no record says
  so.**
  - **What I observed.** Through my own client, every edit of
    `examples/authoring/static-assembly` fails with `outcome: failed, reason: limit`. The
    diagnostic is `OKL-E-RESOURCE` "The request exhausted max_operations" (consumed 100,001 of
    100,000). This includes:
    - a no-op edit, `exterior.tire_aspect_ratio` 0.55 to 0.55;
    - a real edit, 0.55 to 0.56;
    - a one-part `instantiate` of the placeable `WheelSet`.
  - **Cause, as far as I measured it.** One compile of the assembly costs 17,744 operations, and
    create plus export succeed in 2.3 s. The edit request runs the candidate's validation and then
    `agent._identity_gate`, which inspects both revisions, all under one ordinary budget. It is
    exhausted inside `program_runtime.inspect_revision` of the base (`R/diagnostics.json`).
  - **What the records say.** None of these mentions this limit: the interface's known failures in
    the registry, card and specification; the REPORT's limits and its "Findings carried into
    stage 3"; STATIC-GATE.json, whose `why_representative` names stage 3's exterior. C276's
    100-part rack, by contrast, is recorded as editable.
  - **Why it matters.** The handover says that a model can construct and revise components through
    the public tools. That holds for the specimens. At the gate's scale, which the records offer as
    representative of stage 3, no edit at all is possible under the ordinary ceilings.
  - **Requirements.** REQ-006 line 5 (known failures in discovery and the card), REQ-039 line 1,
    REQ-040, and REQ-038's statement of limits. The REPORT and the requirements audit also say
    that no reassessment was triggered (REQ-004 line 5). That statement needs the Director's
    explicit disposition in view of this.
  - **To close.** Record the failure with its measured cause as a known failure: registry, then
    card and help; the interface specification; the REPORT's completion limits and stage 3
    findings; STATIC-GATE.json. Record whether it triggers the reassessment of REQ-004 line 5.
    Alternatively, fix the edit path's cost without raising any ceiling. Either way, have the
    changed parts reviewed again.
- **M2: the interface specification's change record is false about the completion.**
  - **The error.** Its *Changes* entry "C277 completion" ends: "The operations, their arguments
    and their bounds are unchanged, so the identifier stays `ontokin.author/0.2`." The completion
    added the operation `instantiate`, with its arguments, bounds and refusals. It also added the
    `help` topics `construction` and `materials`, which extend the `topic` enum. It changed what
    bounds a parametric request: tessellation left the operation ceiling for the tessellation
    budget, with new limit failures. The entry names the topic `materials` and the normal check's
    stale images. It omits `instantiate`, the topic `construction`, the normal check's new
    failure, under which a parametric preview over 0.1° registers no image, and the tessellation
    budget.
  - **The REPORT relies on it.** The REPORT says that "The specification's *Changes* section
    records each change".
  - **The version decision itself.** I judge that it holds under REQ-033: the changes are
    additive, and no existing argument, result field or outcome changes meaning for a 0.2 client.
    REQ-019 line 4 defers to REQ-033, and REQ-033 line 1 forbids a version added only for a
    feature. The decision's documented premise is false, however.
  - **To close.** Correct the entry. Add `instantiate`, the topic `construction`, the normal
    check's failure for parametric previews, and the tessellation budget's effect on requests of
    parametric projects. Give the REPORT's compatibility reason for keeping 0.2.
- **M3: the delivered housing contradicts the delivery contract on `doubleSided`.**
  - **The contract.** The parametric specification, section 8 (dated entry TASK-036), says that a
    region of an open surface is delivered with `doubleSided` true.
  - **The delivery.** The instrument housing's shell is declared `open_surface`, because of its
    display window. Its regions are delivered single-sided (`ontokin/parametric/backend.py`:
    `double_sided = not closed or caps != "both"`; caps always `False`). The Three.js reading in
    my build reports `side: 0` for `housingshell_1` to `_3`.
  - **The visible effect.** In the web GLB view the display window shows no interior, because the
    back faces are culled. Blender's preview shows the dark interior. The independent checker does
    not check this flag, and no record reports the destination difference.
  - **Requirements.** REQ-006 (the contract states what is delivered), REQ-034 line 3 and REQ-039.
  - **To close.** Either deliver every region of a declared open surface double-sided, then
    regenerate and update the manifest, or state the actual rule in section 8 and record the web
    view's difference. A documentary correction is enough.

### Optional

- **O1.** The REPORT's completion section says that reuse alone brought the assembly under the
  ceiling "only at a quality whose door bound was 5.85 mm". OPTIMIZATION.json and the
  specification's dated entry show that it fitted at 16 by 16 with 98,906 operations and a door
  bound of 1.17 mm. Correct the sentence.
- **O2.** In the ACCOUNT, session 4's call 4 (`inspect`) failed with `service_error`
  (`OKA-E-REQUEST`: "fields requires distinct supported field groups"). The table marks the
  error, but the account does not say what failed or what the model did next. It read help
  `inspect` and inspected again. REQ-024 line 2 asks for every failure with the model's next
  step.
- **O3.** REQ-021 line 4 asks for an unrelated sibling to be unchanged after each accepted edit.
  Session 2's second edit, the rim diameter, couples the wheel and the tire, and that project
  holds no unrelated sibling, as the account says. The line is shown for the material edit and in
  session 4. A later session design could give every edit an unrelated sibling.
- **O4.** In `tests/test_parametric_budget.py`:
  - The output-size case does not assert that the failed handle names `glb_bytes`. I observed that
    it does: details `budget=glb_bytes`, consumed 1,074,820, limit 900,000.
  - The deadline case uses `max_elapsed_ms: 1` and does not show that a deadline ends the request
    during tessellation.
  - Cancellation is shown only with a stand-in exception.

  I executed both end to end through the interface. A real `cancel` during the candidate's
  tessellation gave `cancelled`, with the accepted revision and the GLB unchanged (1,330
  tessellation charges, against 4,358 uncancelled). Deadlines of 300, 800 and 1,500 ms end a
  tessellating edit with `limit`. The behavior holds; the committed cases should show it.
  OPTIMIZATION.json's "the error names the limit" is true but untested for the GLB case.
- **O5.** DEC-012 says that a component is instantiable when "the registry lists" it as such. The
  implementation instead uses a documented structural rule: a public class of the entry with
  `parent_frame: FrameRef` and `offset: Vec3<Length>`. No tool lists which classes qualify.
  - In the three specimens, only `Bezel` qualifies. DEC-012's examples, the wheel, the tire, the
    panel and the housing, do not.
  - The static assembly's `WheelSet`, `DoorPanel`, `RoofPanel` and `Block` do qualify, but see M1.

  This is within DEC-012's intent: one bounded edit, declared kinds, the service's revision rules.
  Consider listing placeable classes in discovery, and saying in the help that only `offset` and
  the values set at `instantiate` can be edited later.
- **O6.** MATERIAL-SET.json and the manifest bind the material set's images to `378700b1` and
  settings `621981…`. At the candidate the settings hash is `475b3562…`, because of
  `normal_check`. My rerun gives the same GLB and web screenshot bytes. Its Blender images have
  identical pixels and a different embedded binding. Say in the record that its images are bound
  to the earlier settings.
- **O7.** The REPORT and the audit cite CHECKS.json for the completion's routine driver. At the
  candidate, CHECKS.json holds only the checkpoint's runs (last changed at `e0866ad0`). The driver
  run was still in progress during this review. When the result is added, it, and its
  classification against main, should be reviewed as an affected change.
- **O8.** The second copy of the session archive is labelled only "Mac internal disk". That is
  consistent with the privacy rule, but no reviewer can verify it from the repository. A
  non-personal location label would make it checkable.
- **O9.** `instantiate` writes values into source text, guarded only by a 96-character pattern
  that excludes `;`, `{`, `}` and line breaks. A value can still open a block comment. In my test
  that made the candidate fail validation, and nothing was stored. That is safe because the
  service validates every candidate, but consider rejecting `/*`, `*/` and `//` in the schema
  pattern.
- **O10.** `recipe_key` serializes recipes with `default=repr`. A value without a JSON form gets
  its `repr`, which may contain an address: equal recipes then miss reuse, which is safe, and
  distinct values could share a `repr`, which is unlikely. A test that recipes hold only JSON
  values would make the reuse rule's premise explicit.

## Requirements

Status at completion (D05). "As at the checkpoint" means that review 1 accepted the line and the
completion did not change what it rests on. I checked that the line's evidence was untouched by
`git diff 504d2ff0 cd14b57c`.

| Requirement | Verdict | Line by line, where useful |
| --- | --- | --- |
| REQ-001 | met | As at the checkpoint; the task record and mode are unchanged |
| REQ-002 | met | The record is unchanged on main; no text presents the approval or an answer as awaiting the owner |
| REQ-003 | met while open | (2) No completion commit touches a path that C278's `task.json` (at `504d2ff0`) names as owned. (1), (3) to (5) as at the checkpoint |
| REQ-004 | met, with M1 | (1), (2), (4) as at the checkpoint. (5) The model made useful edits on the specimens and the checks pass. The assembly-scale edit failure (M1) needs a recorded disposition on whether it triggers the reassessment. (3), (6) do not apply |
| REQ-005 | met | No operation added. `instantiate` and the materials use existing constructors. A code search finds no specimen-specific branch (only help examples) |
| REQ-006 | not met (M1, M3) | (1) to (4) met: the contract is committed, tessellation is a setting, and my builds repeated byte for byte. (5) The known failures omit M1. (2) Section 8 misstates `doubleSided` (M3) |
| REQ-007 | met in what I could check; driver not verifiable | No existing route test or fixture changed; preservation passed. No shared module changed at completion. The driver's conformance, construction and surface steps for the completion are not yet recorded (O7) |
| REQ-008 | met | (2) The components follow the axle site, with the hub height derived. (4) The bore shows the background. Other lines as at the checkpoint; my build reproduces them |
| REQ-009 | met | My build: the panel's window is real, open-surface checks pass, and the window shows the background in the side view |
| REQ-010 | met | The housing has a real window and is edited and constructed through the same interface; V1 is corrected; no specific branch |
| REQ-011 | met | Shared boundaries are identical value for value. Normals follow the declarations: smooth ≤ 1.2e-6°, sharp ≥ 38.66°. Seams carry no visible line |
| REQ-012 | met | As at the checkpoint |
| REQ-013 | met | T10 (0.1°) was declared at `0e1ebaa4`, before `ce9d842b`. The gate fixture's quality was raised, never loosened, before its test |
| REQ-014 | met | Bounds ≤ 0.880 mm (specimens), ≤ 0.749 mm (static assembly) and ≤ 0.702 mm (my constructed revisions). The control fails |
| REQ-015 | met | All three specimens, my constructed revisions and the static assembly pass. (3) No closed thin solid is admitted, so it does not apply. (5) Refused requests leave the accepted revision and artifacts unchanged |
| REQ-016 | met | Quality edits and `instantiate` keep every existing identity, as shown by my client and my build |
| REQ-017 | met, with O6 | (1) to (3) The test passes and the images are bound. (4) The web view and the differences are reported, and I confirmed both by looking. (5) No Unreal statement. (6) No extension or texture |
| REQ-018 | met | (1) Correspondence on all three: corners compared 92,160, 47,040 and 17,568; largest angle 0.040° against 0.1°. (2) The seam and sharp-edge controls fail. (3) STATUS and the report keep the strict-normal failure. (4) Seams and highlights assessed; I agree, except M3 for the web view |
| REQ-019 | met for the specimens | (1) Materials are reachable; help topic `materials`. (3) Both refusals were reproduced with my own client. (4) The version reasoning holds, but its change record is false (M2). (5) `instantiate` is in the registry. (6) Met. M1 limits the reach at assembly scale |
| REQ-020 | met | (1) Specified at `79425925` (00:45) before the implementation at `18683eca` (00:55); the later rewording of "what it does" is recorded as a failed first form. (2) to (4) Reproduced by my client. Bounded by the declared kinds; runs as one ordinary-ceiling edit. O5 |
| REQ-021 | met, with O3 | (2) Session 2: chrome roughness 0.15 to 0.35; the preview arrived as an image (the tool result has an `image` block, and W7SK is quoted); the second edit's reason refers to the preview. (3) 18 adapter calls; no user message after the first, which equals the committed instructions. (4) The store diff shows only `wheel_roughness` changed; O3 for the second edit |
| REQ-022 | met | Session 3: the aspect ratio 0 was refused and 0.5 accepted; the stale edit was refused, naming `10bf4bfc…`, then inspected and accepted. The account says how each arose. Both reproduced by my client |
| REQ-023 | met | Session 4: `instantiate` of `aux_ring` was accepted after the model's own syntax refusal, and the height was edited. The store diffs show only the added part, then only its height. No intervention. My own constructed revisions pass the checks |
| REQ-024 | met, with O2 | Model, client, settings and limits are in `given.json`. The instructions were committed at `269d8649` (07:58:06Z) before session 2 (07:58:17Z). No identity data in the committed account. Raw records outside Git; stream hashes match |
| REQ-025 | met | As at the checkpoint; the rack was measured again at `2b5caab4` |
| REQ-026 | met | (1) Each step is recorded with its measured phase and measures. (2) The historical exporter is unchanged; existing fixtures keep their bytes. (3) No delivery without tracks |
| REQ-027 | met | My own service create plus export took 2.32 s, with GLB bytes identical to STATIC-GATE.json's. Bounds ≤ 0.749 mm; verify passes; Khronos 0 issues; Three.js r180 loads 104 meshes. The quality was raised before the gate run. M1 does not affect this export gate |
| REQ-028 | met for completion; STATUS line at integration | The rack is unchanged (`git diff 95892ba5 cd14b57c -- examples/authoring/rack-100` is empty), and its limitation is in the specification's known failures. STATUS gets the limitation at closing |
| REQ-029 | met, with O4 | (1) No ceiling raised; client budgets cannot exceed 100,000 operations or 30,000 ms; the tessellation budget is not client-settable. (2) Limits declared at `a0a13b2b` (00:21:40), unchanged since, implemented and tested at `2b5caab4` (00:36:57). Units, triangles, memory and GLB size are exceeded in executed cases. I executed the deadline and the cancellation end to end. (3) Nothing registered and no handle ready |
| REQ-030 | met | Every view of my three builds is inside the margin |
| REQ-031 | met | As at the checkpoint; the bindings name the settings hash, and earlier images are reported stale |
| REQ-032 | met | `dependencies = []`; no Manifold or OpenCASCADE; one backend boundary |
| REQ-033 | met, with M2 | Under REQ-033 the reasoning for keeping 0.2 holds; the change record does not (M2). No new transport; the CLI and historical defaults are unchanged |
| REQ-034 | met, with M3 | (1), (2), (4) met; the import check differs by 0.0 m on all three. (3) The metadata states the quality, bound and number format; M3 concerns the material flag |
| REQ-035 | met in what I could check | (1) Nothing tracked. (2) My build matched the manifest byte for byte, in a clean worktree at the candidate rather than a fresh clone; the regeneration record exists with the hash the manifest gives. (3) The archive beside the clone matches; the internal-disk copy was not verifiable (O8). (4) Pins stated |
| REQ-036 | not verifiable for the driver | My focused subset, documentation and workflow checks pass, and so do the exporter and viewer checks above. The completion's `check_local.py` run and its classification are not in CHECKS.json at the candidate (O7) |
| REQ-037 | open | This review does not accept the candidate |
| REQ-038 | not yet verifiable | (2) The checkpoint was integrated as such. (1), (3) to (5) belong to integration and closing |
| REQ-039 | not met (M1) | The limits are stated in one place but omit M1. No advantage, release or destination is claimed |
| REQ-040 | met in what the records show, with M1 | The failure list matches the run directories beside the clone and the raw session records, as far as I compared them. The unlisted trial directories show no failure: `material-set/trial` holds a web view only, without errors, and `normals/trial` holds the same results as the recorded run. The Director's own session record was not available to me. M1 is a failure no record carries yet |
| REQ-041 | met | No body shell, motion, simulation or Unreal installation; every changed file serves a requirement |

## Not checked, and why

- **The routine driver (`tools/check_local.py`).** The assignment excludes it, and the Director
  runs it. Its result for the completion was not recorded at the candidate.
- **Model sessions.** None were run, as instructed. I judged the account from the raw records.
- **The internal-disk copy of the archive.** It is outside my allowed reads.
- **A fresh clone's regeneration.** My build ran in my clean worktree at the candidate's tree,
  not in a fresh clone.
- **Unreal mapping of the materials.** No evidence exists.
- **The Director's session record**, which would show failed runs outside the output directories.
  It was not available to me.
- **REQ-038's integration and closing lines.** They are not yet due.
