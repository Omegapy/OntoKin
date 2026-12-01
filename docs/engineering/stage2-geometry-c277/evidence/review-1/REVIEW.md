# C277 independent review 1: the checkpoint candidate

Review of TASK-034 (PLAN-20261201-1DEE3381, PHASE-008) under the
[assignment](ASSIGNMENT.md), against TRD-20261130-6B197D3A revision 3 as decision D05 makes it due
at the checkpoint.

## Verdict

**Not accepted as it stands: two mandatory findings (M1, M2).** Both are small. M1 is a defect
in the evidence record, not in the geometry: my own check of the decoded GLB passes. M2 is a
narrow defect in how the interface detects the profile. Every other acceptance line due at the
checkpoint is met, not applicable, or not verifiable for a reason given below. The geometry, the
bound, the openings, the shared boundaries, the identities, the refusals, the framing and the
model session all held when I checked them myself. Optional findings O1 to O8 follow.

## Identity, inputs and context

- **Reviewer:** one subagent of the Claude desktop application. My system context names the model
  `claude-opus-5-5`. No agent identifier or settings are shown to me. I wrote no product, test,
  example, tool or evidence file of the candidate. The branch `work/c277-review` holds earlier
  review-0 commits. The Director's prompt attributes them to this reviewer role. I have no memory
  of them, and I did not re-judge the review-0 records.
- **Inspected commit:** `6433a50c31614a597956994754aa2ea8a7f0ee61` on
  `work/c277-stage2-geometry`, against the scope base `95892ba5`, with current main `3be43f89`
  merged in. My checkout `work/c277-review` stands at `597f46b9`. Its tree
  `b2849ad94a922b1eccb9b66c4da9ad3fc2b2f94b` equals the candidate's, so every run below is a run of
  the candidate's tree. Review time: 2026-12-01, about 04:55Z to 05:25Z.
- **Context I actually received:**
  - The Director's prompt, with the key facts and the limits.
  - The project instructions (CLAUDE.md, AGENTS.md).
  - The owner's private memory index. It has three one-line entries, one of which says that the
    owner rejects disproportionate pre-merge gates. I read no memory file.
  - The application's git-status snapshot of the main checkout.

  I received no conversation history of the Director. I treated the Director's
  REQUIREMENTS-AUDIT only as a list of pointers and checked each pointer I used.
- **Not touched:** `../OntoKin-worktrees/c277-check`, where the Director's driver runs (its
  `driver-6433a50c` output is in progress), the main checkout, every other worktree, STATUS,
  CURRENT and the lease. I ran no push, no merge, no `check_local.py`, no model session, no
  `claude` client, no download or installation, and no hosted CI.
- **My outputs:** `OntoKin-local/c277/review-1/` (outside every checkout). It holds:
  - the logs;
  - `specimens/` with `specimen-checks.json`, SHA-256 `bfa7c600…097d1`;
  - my own scripts in `scripts/`;
  - the base product tree that `git archive 95892ba5 ontokin` extracted, in `base-tree/`;
  - one temporary store for each check.

## Checks I ran

| # | Command (from my checkout unless noted) | Result |
| --- | --- | --- |
| 1 | `ONTOKIN_TOOLS=/Volumes/P-SSD/Omegapy/OntoKin/tools .venv/bin/python -B docs/engineering/stage2-geometry-c277/checks/build_specimens.py --output …/review-1/specimens` | Exit 0 in 2 min 14 s. See the table below |
| 2 | `.venv/bin/python tools/check_authoring.py` | **Passed** in 840.6 s: interface and adapter 86 tests OK; parametric 83 OK (including the six parametric protocol cases); render-framing 5 OK; C276's render file 13 OK (reported separately) |
| 3 | `.venv/bin/python docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` | Exit 0: 29 sources verified, no failure |
| 4 | `.venv/bin/python tools/chat_workflow.py check` | Exit 0: "Workflow structure passed (22 tasks)" |
| 5 | `scripts/refusals_client.py`: my own JSON-RPC client over stdio to `python -m ontokin.authoring serve`. It does not use the product's `StdioClient` | Run on the curved panel and the instrument housing. Results under "Refusals" below |
| 6 | `python3 -I scripts/normals_check.py specimens`: decoded-GLB normals against the smooth and sharp declaration | Passed. The control fails as required (M1) |
| 7 | `python3 -I scripts/opening_check.py CHECKOUT specimens`: opening loops, their distance to independently evaluated iso-curves, and faces in the openings | Passed (REQ-009) |
| 8 | `scripts/entry_differential.py`, run at `base-tree` and at the candidate | Results under "Entry boundary" below |
| 9 | `scripts/identity_check.py`: a quality edit compared across inspection, GLB metadata and sidecar | Unchanged in all three on the wheel and tire (30,720 to 15,360 triangles) and on the panel (15,680 to 6,720) |
| 10 | `scripts/kept_framing_pixels.py`: the wall cabinet is previewed, grown (framing `changed`), narrowed to a width of 0.70 m (framing `kept`), and previewed again | Camera hash kept. Front-view width 148 px, then 130 px: a ratio of 0.878 against a width ratio of 0.875 |
| 11 | Inspections through the interface: the axle, the components, `panel.geometry`, `housing.shell.geometry` | Logged in `axle_inspection.log` and `shared_boundary_inspection.log` |
| 12 | `python -m ontokin.authoring docs --check docs/engineering/authoring-interface` | Exit 0: the card and help match the registry |
| 13 | SHA-256 of every entry of `evidence/OUTPUTS.json` and of the cited archive, regeneration record, driver comparison and raw session files | 97 of 97 entries exist with their size and hash. Archive, inventory, regeneration record, `driver-f624a606-vs-c276-caf2b649.json`, `changed-caf2b649-f624a606.txt`, `stream.jsonl`, `given.json`, `SESSION-RECORD.json` and `VERIFY.json` all match |
| 14 | Pins | Blender executable SHA-256 `80e4b0ef…6d595a` equals `preview_settings.py`. Node `v22.23.5`. CPython 3.12.13. Packages as REPORT states |

Results of check 5:

- **Invalid dimension.** `panel.window_front = 2000[mm]` and `housing.depth = 30[mm]` were each
  `refused`, `invalid_candidate`, `OKL-E-PARAMETRIC-SECTION`. Each named the start revision. The
  accepted revision and the GLB handle stayed unchanged.
- **Recovery.** A valid edit was then `accepted`.
- **Stale revision.** An edit against the start revision was then `refused`, `stale_revision`,
  naming the current revision. That revision and the GLB stayed unchanged.
- **The store.** Read directly after the adapter had closed, the store held exactly the accepted
  revision.

Results of check 8:

- All 4,418 tracked `.ok` files were parsed with `parse_source_unit`. Only the 7 files that name
  `parametric-0.1` differ. The other 4,411 give identical canonical results.
- The keyed rack, the wall cabinet and the frozen C253 `bundle_065` export identical
  `ontokin.glb/0.2` bytes.
- The construction binding still refuses a parametric source (`OKL-E-CAPABILITY-UNSUPPORTED`,
  unsupported). Only the message changed, as ENTRY-BOUNDARY's probe 4 discloses.

### Specimens built by me (check 1)

My GLB, sidecar and both preview PNGs of each specimen match, byte for byte, the hashes recorded in
`evidence/SPECIMEN-CHECKS.json` (Director's run at `5e64728a`). Repeated builds in fresh stores were
byte-identical.

| Specimen | Bound by `tools/parametric_deviation_bound.py` (mm) | Observation (mm) | Independent GLB checker | Khronos / Three.js r180 | Shared boundaries, binary32 | Preview frame report, import check |
| --- | --- | --- | --- | --- | --- | --- |
| Wheel and tire | tire 0.5026, wheel 0.4486 | 0.1332, 0.0989 | passed (closed, Euler 0, positive volume) | 0 errors, 0 warnings, 0 infos, 0 hints | none in this specimen | 4 views inside with the margin; max difference 0.0 m |
| Curved panel | 0.8802 (both halves) | 0.2432 | passed (536 free edges, all declared) | clean | `centre`: 61 positions identical | inside; 0.0 m |
| Instrument housing | shell 0.5544, caps 0.4414, bezel 0.1746 | 0.1017, (caps not sampled), 0.0756 | passed | clean | `back`, `front`: 64 each, identical | inside; 0.0 m |
| Control: tire and wheel at 32 steps | 2.0564, 1.9773 | | | | | **fails, as required** |

### What I saw in the previews of my own build

I looked at each compact sheet and at full-resolution crops of the views.

- **Wheel and tire.**
  - Front and rear views show the tire edge-on.
  - The side view shows a complete ring with the chrome wheel inside. The bore reads as a real
    hole, with background grey through it. The three-quarter view shows the bore as a hole with
    its inner wall.
  - The object is complete and unclipped in every view. Nothing looks wrong.
- **Curved panel.**
  - The side view shows a clean rectangular window, with background through it. Both windows
    align, since background shows through both. In the three-quarter view the near window reads
    clearly as an opening onto the floor's shading.
  - The object is complete and inside the frame in every view.
  - In the front and rear views the side walls are seen edge-on and appear only as hairlines.
    That is correct for an open surface without thickness.
  - **What looks wrong:** the roof is visibly wavy. The front and rear silhouettes dip at the
    centre line between two humps, and in the three-quarter view the roof and the rear corner
    undulate. See O2.
- **Instrument housing.**
  - In the three-quarter view the display window on the top reads as an opening into a dark
    interior, and the chrome bezel reads as a ring on the front cap.
  - The 6 mm belly shows in the side view. The window appears there as a small step in the top
    silhouette.
  - The object is complete and unclipped in every view. Nothing looks wrong.
- **Wall cabinet (check 10).** In the kept-framing sheet the cabinet is complete and inside the
  frame in every view.

## Things the assignment asked me to judge

- **A source without the profile line compiles and delivers as at the base.**
  - In the parser and the compiler, yes. Check 8 covers all 4,411 non-parametric `.ok` files and
    three construction bundles, with identical GLB bytes. The gated blocks in `syntax02.py` (one)
    and `construction.py` (three) run only for `parametric-0.1`.
  - The implementation identity changes by design (DEC-006, owner-approved).
  - The concise interface's own detection is a separate regex, and it fails in one case (M2).
- **No specimen-specific branch.** A search of `ontokin/parametric/`, `ontokin/authoring/`,
  `syntax02.py` and both checkers finds "tire" and "panel" only in the catalog's example strings.
  No branch is specific to a specimen.
- **The deviation-bound checker is independent of the tessellation code.**
  - It imports only the standard library and has its own tangent rule.
  - It was committed at `fc300a92`, before the implementation at `72170b66`.
  - It reads the sidecar's evaluated knots, not the product's stated bound. Those knots agree with
    the source: for example the tire's `sidewall-rear` is at x = 253.9375 mm = 203.2 + 0.45 ×
    112.75.
  - Its observations, which measure the distance from its own surface to the delivered triangles,
    stay at 0.08 to 0.24 mm. That would be impossible if the two codes disagreed about the
    surface.
  - I also checked the derivation in DEVIATION-BOUND.md: Waldron's bound R²/2 under the
    anisotropic metric with α = hv/hu, the Bézier second-difference bounds, the revolution's
    Sθθ = x and Stθ = x′, the cap and the quantization term. I found no error.
- **The openings are real and their loops are closed.**
  - The window of the panel (both halves) and the display of the housing each form one closed loop
    of degree-2 vertices (68, 68 and 36).
  - Each loop lies on the declared iso-curves within 2.8e-7 m, measured against curves evaluated
    by the checker's own code.
  - The triangle counts equal 2 × (cells − removed cells) × divisions², so no face fills an
    opening.
  - The tire and the wheel are genus-1 rings (Euler 0) with no vertex inside 203.2 mm or 30 mm.
- **Shared boundaries are identical value for value.** The binary32 position sets are identical
  for `centre`, `back` and `front`, by my build and by `build_specimens.py`.
- **The audit's evidence exists where it says.** I checked every file and hash I used (check 13).
  Every test name in REQUIREMENTS-AUDIT exists. Exception: SPECIMEN-CHECKS presents the product's
  self-report as a delivered result (M1).
- **The report's list of failed runs.** I compared it with `OntoKin-local/c277/`:
  - The framing trials, the void C276 render run, the failed `rack-100` export, the refused static
    assembly, the control, the drafts, the workflow-check failure and the `f624a606` driver are
    listed. The report itself discloses that the first trial's output was deleted.
  - Both measurement trials (`measures/trial-wall-cabinet*`) succeeded.
  - `protocol-cases/run-6433a50c`, `specimens/run-6433a50c` and `checks/driver-6433a50c` are the
    Director's runs at the candidate, made after the candidate's commit. They are not judged
    here.
  - I found no unlisted failure.
- **Changed existing tests.**
  - `tests/test_authoring_preview.py` and `tests/test_check_authoring.py` only gain tests.
  - `tests/authoring_support.py` changes the pinned `SERVICE_IDENTITY` to the new implementation
    identity. That is a disclosed consequence of DEC-006, and the comparison is still exact.
  - `tools/check_authoring.py` no longer counts C276's render checks in its verdict. See O1.

## Verdict per requirement

D05 makes due: REQ-004 to REQ-016, REQ-019 for the new geometry, the first line of REQ-021,
REQ-024, REQ-025, REQ-030 and REQ-031. REQ-001 to REQ-003, REQ-032 to REQ-036 and REQ-039 to
REQ-041 hold throughout. "L1", "L2" and so on number the acceptance lines in the TRD's order.

| Requirement | Verdict | Line by line |
| --- | --- | --- |
| REQ-001 | **met as recorded** | L1, L3, L4, L5: met. The task record names `local` and `95892ba5`. C277 first appears in `8614922e`, after the plan's approval. L2: not verifiable. The startup report was given in conversation; SESSION.md records its elements, among them `git ls-remote` at about 02:36Z |
| REQ-002 | **met** | L1: DECISION.md changes by one link only. L2: the approval sentence is quoted exactly. L3: who decided, the four answers and the eight targets as proposals are all there. L4: no sentence awaits the owner. L5: the record is on main through PR300 (`d9b167fa`), before the first product commit `72170b66` |
| REQ-003 | **met** | L1: owned paths, integrator-only files and C278 are named in both task records. L2: no C277 commit touches a C278 path (C278's files arrived only through main), and no branch-only commit touches STATUS or CURRENT. L3, L4: recorded; no machine-load event. L5: the sidecar and the export are assigned to C277 in both records |
| REQ-004 | **met** | L1: the box is 3 working days; 1 was used. L2: a dated exit decision, "continue", with each specimen's evidence. L3: not applicable (the box did not expire). L4: ESTIMATE.md. L5: not applicable at this point; see O2. L6: not applicable (no narrowing) |
| REQ-005 | **met** | L1: every constructor with its limits, all counts bounded, triangle caps of 200,000 per geometry and 2,000,000 per scene. L2: the specimens use `revolve`, `section_loft` and `mirror`. The housing uses only `revolve` and `section_loft`, though it is the only specimen that lofts closed sections and uses the loft's cap option. L3: no specimen branch. L4: no Boolean and no trimming; openings remove whole cells |
| REQ-006 | **not met (M2)** | L1: SPECIFICATION was committed at `fce17163`, before the first specimen (`09fd5a9e`). L2: met. **L3: met for the parser, the compiler and delivery (check 8); not met in the interface's create and reopen path (M2).** L4: met. My builds are byte-identical, repeated and against the Director's run, on this Mac only. L5: met with O6 |
| REQ-007 | **met as far as I could check** | L1: not verifiable at the candidate by me, because the driver at `6433a50c` is still running. At `f624a606` the recorded run differs from main's only by main's known baseline (one failure, three skips). Since then only `ontokin/authoring/` and one test changed, which my check 2 covers. L2: `surface.py` is unchanged, and the changed shared files are listed with their tests. L3: no existing example, fixture or frozen file changed |
| REQ-008 | **met** | L1: two element identities; inspection lists both with parameters. L2: met with O3. The site `axle` is reported with its local pose through `fields: ["relations"]`. L3: declared limits. L4: genus-1 rings with no vertex inside the inner radii; I saw the bore as a hole. L5: six accepted edits leave the other component unchanged (my check 2); see O4. L6: 631.9 mm within T1, called nominal |
| REQ-009 | **met** | L1: curved, not planar. L2: named curves `window:*` with editable dimensions; closed loops on the declared boundary; no face inside (check 7). L3: declared and inspected kind `open_surface`; open-surface checks apply. L4: `window_rear` and `window_top` edits were accepted and the opening stayed real. L5: the report says the openings are direct bounded topology |
| REQ-010 | **met** | L1: the housing is no part of the car; its window is real by REQ-009's criteria (check 7). L2: inspected, edited (the depth, also in my client) and previewed through the same operations and card. L3: no branch. L4: named as the non-car case for reuse |
| REQ-011 | **met in substance; evidence defect M1** | L1: `centre` is named and an inspection of `panel.geometry` reports it. The housing's cap boundaries are named by their sections. L2: identical binary32 sets (my build). **L3: my own decoded-GLB check passes (largest smooth spread 1.21e-6°, smallest sharp spread 38.66°, every corner normal on its triangle's winding side, sharp-edge curves equal to the sidecar's inner sharp knots), and its control fails. The candidate has no such check, and its record presents the product's self-report as one (M1).** L4: the report gives seams per specimen |
| REQ-012 | **met** | L1: eight named parameters. The tire designation is three parameters: section width in mm, aspect ratio and rim size in inches as dimensionless reals. L2: derived, 631.9 mm, changed by edits. L3: three dependencies listed and each changed by an edit. L4: met, with O5. L5: proposals, no production vehicle |
| REQ-013 | **met** | L1: the table was committed at `0e1ebaa4`, before `72170b66`, and is unchanged since. L2: T1 equals ENG-001, T2 is 1.0 mm, T3 to T7 are unchanged. L3: visual quality has no number. L4: T8 to T10 come before the code, S2 before the framing test (`5e64728a`), and nothing was loosened |
| REQ-014 | **met** | L1: every bound is at most 0.880 mm, at each specimen's declared quality. L2: an analytic method, with the sampled maximum labelled as an observation. L3: independent (see above). L4: the control fails. L5: the report states the bound's limits |
| REQ-015 | **met** | L1: finite values, area, winding (checker), plus normals on the winding side (my check 6). L2: closure by exact-position weld, positive volume, Euler 0; the specification states the notion. L3: **not applicable**, because no specimen declares a closed thin solid (the specification's §11 does not support them). The rings' zero-thickness and crossing refusals exist; see O8. L4: free edges only on declared curves; see O8. L5: refusals leave the accepted revision and artifacts unchanged (check 5) |
| REQ-016 | **met** | L1: my check 9 covers inspection, GLB metadata and sidecar. The candidate compares the sidecar only; see O7. L2: identities come from source, not from indices. L3: `test_identities_do_not_depend_on_the_quality` and the specimen quality edits |
| REQ-019 (new geometry) | **met, except where M2 applies** | L1: discovery, inspection, edits, GLB and sidecar handles and previews all work; the entry document, the card and the help say how. L2: EDIT-SIZES records 1,437 to 1,461 bytes beside C276's 1,495 and 1,154; my edits returned 1,516 and 1,583 bytes. L3: met (check 5, plus the committed lost and late cases passing in check 2). L4: `ontokin.author/0.2`. The historical routes' answers differ only in the identity fields (CHECKS.json, `f624a606`, DEC-006) and in the disclosed refusal message; the interface path itself has M2. L5: registry and report met. L6: materials are due at completion |
| REQ-021, first line | **met** | Session 1's `stream.jsonl`, which I read read-only: 26 tool calls, all `mcp__{wheel,panel,housing}__*`, and no user content beyond tool results. Accepted edits: `wheel_tire.rim_width`, `panel.window_top` and `housing.depth`. The other lines are due at completion |
| REQ-024 | **met** | L1: MODEL-SESSIONS (`89518b3d`) precedes the session (`afd45705`) and names the model, the client and its version, the settings, how a session starts, what a session sees, and the authorization with its ceiling. L2: SESSIONS.json gives per-call bytes and durations, with no intervention. L3: no account identifier, email or home path in the committed files (my search). L4, L5: met |
| REQ-025 | **met as recorded** (not re-run by me) | L1: `rack-100` at the base tree, 31.51 s, failed at the ceiling, beside C276. L2: the phase table for both runs, absent phases marked. L3: commands, revision, interpreter and host are given. L4: "not a limit at 100 parts" |
| REQ-030 | **met** | L1: frame report for each view (my build: all inside). L2: the margin 1.15 is in the settings hash. L3: compact, long panel and grows: 5 of 5 in my check 2. L4: `test_an_image_made_under_other_settings_is_not_current` passed |
| REQ-031 | **met** | L1: kept framing shows the change in pixels (my check 10); the committed test checks only the camera hash (O7). L2: `changed` with a reason and a fresh overview. L3: the binding names the revision, GLB, renderer, settings and camera, plus the framing state. L4: only the framing code changed |
| REQ-032 | **met** | `dependencies = []`; one backend entry point (`backend.tessellate`); no Manifold; no OpenCASCADE |
| REQ-033 | **met** | Four identifiers with reasons. Sidecar 0.1 refuses a parametric program (`OKS-E-PROFILE`) and keeps its bytes for existing sources. The defaults are unchanged. One transport |
| REQ-034 | **met** | Dimensions are unit source values. Refusals are atomic (check 5). The metadata states the quality, the bound and the number format. The import check gave 0.0 m on each specimen |
| REQ-035 | **met as far as I could check** | L1: no binary added; 97 of 97 manifest entries verified. L2: the regeneration record exists, and my build reproduced the recorded bytes. L3: the first archive copy matches; the second copy, on the Mac's internal disk, is outside my allowed reads and not verifiable. L4: pins verified |
| REQ-036 | **partly not verifiable** | L1: my runs cover the specimens with Khronos, Three.js and a visual look, the protocol cases, the documentation verifier, the workflow check and the focused subset. The routine driver, the unit suite and conformance at the candidate are pending, and the assignment excluded them from my runs. L2: met with O1. L3: recorded at `f624a606`; pending at the candidate. L4, L5: met for what is recorded |
| REQ-039 | **met** | The limits are stated in one place, with no over-claim (my search). The scope is described as integrated development |
| REQ-040 | **met** | L1: the list is complete as far as I can see. L2: the `-c253` to `-c276` directories are unchanged (my diff, and PRESERVATION). L3: no expectation was loosened; SERVICE_IDENTITY is disclosed |
| REQ-041 | **met** (L3 at closing) | No body shell, motion or Unreal installation; every changed file serves a requirement; the shared code is listed with its tests |

## Findings

### Mandatory

- **M1 — REQ-011 line 3: the delivered normals are not checked on the decoded GLB, and the record
  says they are.**
  - `build_specimens.py` copies `validity` out of the GLB's own `extras.ontokin`. That object is
    the product's pre-encoding self-check (`ontokin/parametric/validity.py` on the binary64 mesh).
  - SPECIMEN-CHECKS' `reading` ("Inside smooth regions corner normals agree within 1.7e-6 degrees")
    reports these values as a delivered result, and REQUIREMENTS-AUDIT cites them for REQ-011(3).
  - `tools/verify_parametric_glb.py` does not read normals against the declaration.
  - The substance holds: my decoded-GLB check (check 6) passes, and its control (one seam normal
    rotated by 1°) fails.
  - To close: commit an independent decoded-GLB normal check with a control, or cite this review's
    check. Correct the reading and the audit line to say what was checked.
- **M2 — REQ-006 line 3 and REQ-019 line 4: the interface detects the profile by a regex that
  disagrees with the parser.**
  - `interface.source_profile` matches the first `^\s*profile "…";` line in the first 4,096 bytes.
    It decides the service binding both at `create_project` and when a store is reopened
    (`_stored_profile`).
  - A construction-0.1 source with a block comment before its profile line holding
    `profile "parametric-0.1";` is refused by `create_project` at the candidate ("The project could
    not be created from the bundle"). The construction runtime compiles it (5 objects), and the
    base interface served it (`profile_detector.log`, variant B).
  - The case is contrived and the impact low. Still, a source that does not name the profile no
    longer reaches the interface as at the base.
  - To close: take the profile from the lexed header, for example
    `parametric.entry.declared_profile` or the linked entry's `ast.profile`, and add the case as a
    test.

### Optional

- **O1 — the focused subset's gate.** `tools/check_authoring.py` no longer lets C276's render
  checks decide its verdict. Yet all 13 pass under the corrected framing (FRAMING.json and my
  check 2). DEC-017 permits this, but as things stand it only weakens the gate. Consider counting
  that file again.
- **O2 — the exit decision understates the panel's overshoot.**
  - The checker's own evaluation puts the declared surface at 494.0 mm, against a highest knot of
    480 mm. That is about 5 mm across the section and about 9 mm along the length between the two
    window sections (the across-section rule).
  - The waves show in the silhouettes of the front, rear and three-quarter views, not only in the
    highlights.
  - Name both directions in finding 1 of EXIT-DECISION and the report before stage 3 relies on
    them.
- **O3 — the axle frame is coupled to the components by coincidence.** Both components follow
  `self.frame`, not the named site `axle`, whose frame is `wheel_tire.axle.frame` with an identity
  local pose. An edit of the site's pose would not move them. Bind the components to the site's
  frame, or state the coupling.
- **O4 — the "wheel radius" edit.** The test's "wheel radius" edit is the flange height. The rim
  radius is reachable only through `rim_diameter_inches`, which by design also moves the tire's
  inner radius. Say so in REQ-008's evidence.
- **O5 — the wheel and tire's placement height.** The wheel and tire scene's placement height is
  an authored `315.95[mm]`, equal to the derived nominal radius. An edit of a tire target leaves
  the tire off the ground. Derive it, or note it.
- **O6 — the card.** The card does not mark `parametric-0.1` itself as experimental, and does not
  list the tangent-overshoot known failure that SPECIFICATION §11 lists.
- **O7 — partial checks in the candidate.**
  - REQ-016: `build_specimens.py` compares identities across quality in the sidecar only.
  - REQ-031: `test_render_framing.py` asserts kept framing by the camera hash, and does not measure
    the length change in pixels.
  - My checks 9 and 10 cover both. Consider committing equivalents.
- **O8 — robustness of the validity checks.**
  - The free-edge check (`validity.py`, `verify_parametric_glb.py`) classifies a free edge by its
    two end vertices only. An edge joining vertices of two different declared curves would pass.
    My check 7 confirms the actual loops.
  - The ring-thickness refusal names the geometry and the separation, not the source parameter.
    That matters for the completion's REQ-022.

## What I could not check, and why

- The routine driver, the unit suite and conformance at the candidate. The assignment excluded
  them, and the Director's run at the candidate (`checks/driver-6433a50c`) was still in progress.
- The second copy of the session archive on the Mac's internal disk: it is outside my allowed
  reads.
- What was said in conversation: the startup report, and the owner's words of approval. I relied
  on the records.
- The export measurements of REQ-025. I did not repeat them, because the assignment did not ask
  for it; I relied on the records.
- Anything on another host.
