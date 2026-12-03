# C280 report: the first body shell corrected after C279

The report of TASK-041 (REQ-027, REQ-028, REQ-037, REQ-041), written on 2026-12-02 (America/Denver) at the
branch's revision after `d0493d51`. The decision is in [FIRST-SHELL-DECISION.md](FIRST-SHELL-DECISION.md).
Every number below names its evidence file in [evidence/](evidence/).

## Summary

**The six steps were carried out in RH4's order.**

1. C279's failure was frozen as a baseline with hashes ([BASELINE.md](BASELINE.md)).
2. The new section joints, the outline and closure checks and the compatibility decision were declared
   before their code ([DECLARATION.md](DECLARATION.md), [COMPATIBILITY.md](COMPATIBILITY.md), [CHECKS.md](CHECKS.md)).
3. The across-section rule was settled on focused small cases ([SMALL-CASES.md](SMALL-CASES.md)).
4. The host corrected the whole shell without a model and passed the readiness gate
   ([SHELL-CORRECTION.md](SHELL-CORRECTION.md), [READINESS.md](READINESS.md)).
5. Three fresh model sessions constructed the shell, corrected it from a preview, made the two declared
   edits and met both refusals ([ACCOUNT.md](ACCOUNT.md)).
6. The judged shell was delivered fresh, checked, viewed, and taken into Blender, the web viewer and one
   Unreal import ([evidence/VISUAL-ASSESSMENT.md](evidence/VISUAL-ASSESSMENT.md)).

**C279's three defects are gone.** The outline check finds no flattening at any interior section, the
closure check finds the nose and the tail meeting the centre plane within 0.01°, and the views read as a
three-box compact saloon. Every check passes at the eight host configurations.

**One numerical row fails on the judged shell: B2, the wheel arch's minimum clearance.** In session 1 the
model corrected the arch crown clearance from 45 to 30 mm, a value the source admits. At 30 mm the arch's
smallest clearance is 13.07 mm against the declared minimum of 20 mm, at both arches and at every revision
after the correction. The cause lies in the arch's construction, which the host supplied unchanged from C279
(FIRST-SHELL-DECISION.md). The decision records the gate's result with the independent review.

## What the host supplied and what the model constructed

| Supplied by the host (the scope's local agent session, 2026-12-02) | Constructed by the model (`claude-opus-5-5`, effort `medium`) |
| --- | --- |
| The section joints `knotwise` and `square` in `ontokin/parametric/`, the sidecar 0.4, and the three checkers' support (`c52e4e44`) | — |
| The engineering copy of the whole shell and its checks: every change against C279's shell (SHELL-CORRECTION.md); the readiness gate | — |
| The starting project `examples/authoring/corrected-shell` (PREPARED-PROJECT.md): the object `car` with its named dimensions, the four wheel and tire references, the placeable `FrontBody`, `Cabin` and `RearBody`, and no body placed | The body: three `instantiate` actions adding `car.front_body`, `car.cabin` and `car.rear_body`, each dimension parameter bound to the matching dimension of `car` (session 1) |
| The arch's construction: five stations on the circle about the axle, the legs at ±0.951 of the arch radius, unchanged from C279 | The correction from the preview: `car.arch_crown_clearance` 45 → 30 mm, chosen by the model, with its reason |
| The instructions, the adapter, the preview path and the highlight-line view | The two declared edits, wheelbase 2,600 → 2,700 mm and overall height 1,450 → 1,500 mm (session 2); the answers to the two refusals (session 3) |

The model did not design the surface construction and did not repair the interpolation: both are the host's,
recorded as host preparation. The B2 failure comes from the host's arch construction, which admits a crown
clearance whose result breaks the declared minimum; the model's value was within what the source admits.

## The steps

- **Baseline** (`a08d990b`). C279's outputs checked against its manifest; its judged shell delivered again
  with its recorded bytes; its five flattened sections and its 14.5° ridge measured by C279's diagnostic and
  recorded as diagnostics, not verdicts; the earlier overshoot case; the six examples; the sources that name
  `bounded` (evidence/BASELINE.json).
- **Declaration** (`752ebe6b`, before the option's code `c52e4e44`). The joints' meaning and limits, the rows
  O1, O2, G1, G2 and SI with their controls and tolerances (committed at `7a4e4819`), and the identifier
  dispositions.
- **Small cases** (`46c22b82`). Five focused cases, each with an expectation computed without the product's
  code; `knotwise` keeps a sloping outline's tangent beside a level run where `bounded` gives zero, and the
  per-point form is kept as a failing control. In the product: evidence/FOCUSED-CASES.json.
- **The whole shell by the host** (`b89fe7b2` to `56a550ee`). Eleven changes against C279's shell, two forms
  of the cabin, then the closing slot narrowed from 0.5 to 0.25 mm after the first readiness record, because
  the slot showed as a hairline. The readiness gate's second record passes both verdicts at eight
  configurations (wheelbase 2,600/2,700 mm × height 1,450/1,500 mm × crown 45/60 mm), before any session.
- **Sessions** (at `4c7b7225`). Three sessions; the cumulative ledger stands at six of eight, two remaining.
- **Judgment** (`e1a5dcc7` for the checks, `b647a3aa` for the views and destinations). The product code
  (`ontokin`, `tools`, `tests`, `examples`) is the same from `c7ee3aee` to the candidate. The checks' record
  says `tree_clean: false`: three of the scope's scripts used by none of the checks (`checks/judged_views.py`,
  `unreal/run_import.py`, `unreal/import_shell.py`) were untracked and were committed in `ea56e8f0`. The
  independent review rebuilt the judged shell at `d0493d51` on a clean tree and reproduced every hash.
  `checks/judged_checks.py` reads the front body's closure gap for both closures, which is right here because
  both components declare 0.25 mm.

## The judged shell

The revision at which session 2 ends, `sha256:81923f59…33f7` (wheelbase 2,700 mm, height 1,500 mm, crown
clearance 30 mm).

### The delivery and the numerical checks (B2 fails)

[evidence/SHELL-CHECKS.json](evidence/SHELL-CHECKS.json), for the four revisions of the sessions (constructed,
corrected, wheelbase, height):

- two fresh deliveries of each are byte-identical and equal to the session store's GLB; each sidecar names
  its revision and its GLB under `ontokin.semantic-export/0.4`;
- the independent GLB checker (structure, winding, free edges on declared boundaries and openings only), the
  normal rows T8 and T9, Khronos with Three.js, units and frames, identity: pass;
- the deviation bound: at most 0.923 mm, the front body ([evidence/DEVIATION-BOUNDS.json](evidence/DEVIATION-BOUNDS.json));
- the shape evaluation, 55 rows with 30 listed exclusions: every row passes at the constructed revision;
  **at the three later revisions B2 "clearance everywhere at least its minimum" fails at both arches,
  13.07 mm against 20 mm**. The arch's centre, crown and crown clearance (30.0 mm) pass;
- the controls fail as declared: the axle 1 mm away fails B2, the cowl displaced 0.05 mm fails B1, the
  closure declared at 0.30 mm fails G1.

### The views

[evidence/VIEWS.json](evidence/VIEWS.json) binds each image to its revision, GLB, settings and the pinned
renderer; every pair shares the framing fitted on the judged shell. The author's assessment is
[evidence/VISUAL-ASSESSMENT.md](evidence/VISUAL-ASSESSMENT.md). In short: a three-box compact saloon; no
terrace in the outline; no centre crease at the nose or the tail; highlight bands continuous over each
smooth region and broken only at the declared cowl, rear joint, greenhouse top edges and arch openings.
The line across the hood near the cowl, which C279 left unexplained, is a reflection of the cabin in the
hood: the independent review established it with controlled renders (it disappears with the cabin removed).
The review also corrected one reading: at 30 mm the ring between tire and arch narrows toward the arch's
legs, which is B2's defect seen (the assessment's addendum).

### Destinations

[evidence/DESTINATIONS.json](evidence/DESTINATIONS.json), in order:

- **Blender 5.2.5.** The import check of positions and normals passes on every view's GLB, the judged one
  among them.
- **Web.** The offline viewer `examples/visual/viewer.html` in headless Chromium loads the judged GLB with no
  page error. Against Blender: brighter and flatter lighting, softer highlights, the viewer's own camera and
  selection outline. Khronos with Three.js, recorded apart: 0 errors, 0 warnings.
- **Unreal Engine 5.8.4.** One import through C278's Interchange route (95.9 s), editor SHA-256 equal to
  C278's pin. Extents 4.4 × 1.8 × 1.5 m with the lowest point at 0.14 m, equal to the source; the mirrored
  control fails as it should; every part's identity found; material factors equal to the GLB's. The project
  directory changes as in C279 (DefaultEngine.ini and added asset files). The renders show short bright
  streaks and faint banding on the end faces and dark wheels, which Blender's views do not; the cause is not
  established (the body's normals point inward with double-sided materials, as in C279's GLB).

### Measures

[evidence/MEASURES.json](evidence/MEASURES.json). Engineering measurements on one host with one model, not a
scale limit, a benchmark or an advantage. C279's value stands beside each where the inputs are comparable.

| Measure | C280 | C279 |
| --- | --- | --- |
| Parts (parametric, distinct recipes) | 16 (11, 5) | 16 (11, 5) |
| Triangles, of 2,000,000 | 563,564 | 610,660 |
| Tessellation units, of 4,000,000 | 977,930 | 1,075,426 |
| Memory estimate, of 256 MiB | 11.7 MB | 12.9 MB |
| GLB | 14.2 MB | 15.4 MB |
| Largest deviation bound (front body) | 0.923 mm | 0.963 mm |
| Largest delivered tool result, of 16,384 bytes | 9,963 | 12,237 |
| `result_too_large` refusals | 1 | 4 |
| Edit or construction to its preview image | 24.4 to 30.7 s (the preview call 22.5 to 22.8 s) | 24.2 to 31.1 s (23.0 to 23.7 s) |
| Tool calls: construction, edits, refusals | 34, 34, 17 | 37, 40, 14 |
| Counted operations: `instantiate` (each body), the wheelbase edit, an export, of 100,000 | 56,415 to 66,643; 69,441; 34,156 | 57,470 to 68,591; 71,319; 35,107 |
| Interventions | 0 | 0 |

The counted actions ran on the starting project in one process with a fresh memo. The bound per region at
the judged revision: cabin 0.735 mm, rear body 0.826 mm, front body 0.923 mm (the cabin's is 0.673 mm at
the constructed revision; evidence/DEVIATION-BOUNDS.json). The shells differ in their sections, so the counts
compare like actions, not equal geometry.

### The non-car check

[evidence/NONCAR-CHECK.json](evidence/NONCAR-CHECK.json) at `99d1a8c7`, by a scripted client: the unchanged
instrument housing discovered, inspected, edited, delivered (its unchanged-source GLB equals the base's) and
previewed. [evidence/SECTION-OPTION-COVER.json](evidence/SECTION-OPTION-COVER.json): the small non-car loft
`examples/authoring/section-option-cover` names `knotwise` and passes the shape, continuity and deviation
checks under 0.4. No name of the car's classes or parameters is in `ontokin/`. This is a regression and
generalization check, not the non-car task of the direction's resume condition.

### Outputs and regeneration

- **Manifest.** [evidence/OUTPUTS.json](evidence/OUTPUTS.json) lists every kept output under
  `OntoKin-local/c280` with its size, SHA-256, command and code revision. No GLB, image, engine output or
  raw session record is tracked by Git (evidence/PRESERVATION.json).
- **Archive.** The sessions' raw records, 208,955,131 bytes as `c280-sessions.tar.gz`, are held in two
  places with one SHA-256 (ACCOUNT.md).
- **Regeneration.** [evidence/REGENERATE.json](evidence/REGENERATE.json) records [regenerate.py](regenerate.py),
  run in a fresh detached checkout of `f503cfba` with its own environment and the pinned Blender (47 s).
  - For the starting project and the judged shell, the GLBs and sidecars match the manifest byte for byte.
  - For the shell, the fixed views and the highlight-line view match their bindings (GLB hash and
    settings), and both images are byte-identical to the recorded ones. The first run, at `9a084b02`, said
    the highlight-line image differed: the script compared a `sha256:`-prefixed digest with a bare one
    (review finding N1); its produced hashes equal the second run's.

## Public identifiers

[COMPATIBILITY.md](COMPATIBILITY.md) holds the decision: `ontokin.semantic-export/0.4` is added for
documents that name `knotwise` or `square`; `parametric-0.1`, `ontokin.parametric-glb/0.1`, the sidecars 0.2
and 0.3 (byte for byte, evidence/BYTE-IDENTITY.json), `ontokin.author/0.2`, `ontokin.agent/0.2`, the store and
the diagnostic codes are kept. One line is not met as written: the base revision's GLB checker does not
refuse a 0.4 document, because at the base it reads no sidecar contract and computes no surface from the
recipe. The two readers that compute a surface refuse it. The owner decides how the line is closed.

## Pins

| Pin | Value |
| --- | --- |
| Python | CPython 3.12.13, macOS 26.6.2 arm64 |
| Blender | 5.2.5 LTS, executable SHA-256 `80e4b0ef…6d595a`, beside the clone |
| Unreal Engine | 5.8.4 (`5.8.4-58902052+++UE5+Release-5.8`), editor SHA-256 `029ddb22…0608b`, C278's pin |
| Node | 22.23.5 for the web checks |
| Model and client | `claude-opus-5-5`, effort `medium`; Claude Code 2.1.332, headless |

## Failures and interrupted runs

- **The judged shell.** B2 fails at the three revisions after the model's correction (above).
- **The base GLB checker on a 0.4 document.** It does not refuse (Public identifiers).
- **The engineering copy's first floor edge** (0.2 mm) failed the closing span's self-intersection row and
  the GLB normal check (back-facing triangles, four at the nose and two at the tail); 0.3 mm passes
  (SHELL-CORRECTION.md, change 6).
- **The cabin's first form** did not meet the proportion criterion; the second form did (SHELL-CORRECTION.md).
- **The first readiness record.** Its views showed the 0.5 mm slot as a hairline at the nose; the slot was
  narrowed and every check run again. That record's O1 figure was misstated and is corrected in the second
  record, its text kept as committed (READINESS.md).
- **Model sessions.** None failed, was repeated, was interrupted or reached a limit. Two tool calls returned
  an error, each leaving the accepted revision unchanged: session 1, call 9, `OKL-E-REVISION` (a cursor sent
  without its filter); session 2, call 5, `result_too_large` (ACCOUNT.md). The two refusals of session 3 are
  the intended ones.
- **Renders and the Unreal import.** None failed.
- **Checks.** In the driver's unit suite, one test failed and three were skipped: main's known baseline
  (CHECKS.json). The scope's own attribution tests always skipped until `9a084b02`, because their guard
  named C279's session directories; corrected, they run on the raw records and pass.

## Limits

- An experimental capability, integrated as development, not a release.
- One host, the owner's Mac.
- One model, in three sessions of this scope (six of eight in all).
- One shell.
- The renders are previews for inspection.
- One application of C278's import route.
- The 1.0 mm bound, the box and the declared tolerances are engineering targets.
- The new joint gives continuous first derivatives across sections (C1). Nothing here claims curvature
  continuity or Class-A surface quality.
- Nothing here says that:
  - OntoKin is better than another workflow, or that a comparison was run;
  - the geometry is exact;
  - Unreal or another destination is supported;
  - the car's exterior is complete;
  - stage 3 has passed.
- The isolated wheel-and-axle qualification is separate work, after the shell, because a usable, correctly
  shaped shell has priority. No physics case, capture, mass or physical value was run or added.

## Checks of the checkpoint

[evidence/CHECKS.json](evidence/CHECKS.json) records them, written by
[checks/write_checks.py](checks/write_checks.py).

- **The routine driver.** `tools/check_local.py --full` ran at `a10185f5` in the clean detached worktree
  `c280-check`, with the visual-verification profile, and took 1,906 s. The product (`ontokin`, `tools`,
  `tests`, `examples`) is the same from `c7ee3aee` to the candidate.
  - 29 of its 30 steps passed, the conformance steps among them; the unit suite did not.
  - The unit suite ran 5,345 tests with one failure and three skips. Compared by test ID with main's recorded
    run (C279's code-final run at `09aefcc7`, whose product equals main's at the base `423be7ac`, on the same
    Mac): the same failure (`test_force_contract…test_original_corpus_and_author_remain_byte_identical`, one
    digit of `acceptance.json`) and the same three skips with the same reason. That is main's known baseline.
  - Every test that passed there passes here, and none was removed. The 31 added tests are this scope's
    (`test_parametric_section_option`, `test_parametric_shape_check`, `test_parametric_body_dimensions`), and
    all pass. Nothing is new or worsened.
  - Agent/0.5 does not apply: no Agent/0.5 file changed, and none imports a changed module.
- **Other checks.** The documentation verifier, the workflow check and the scope's session tooling tests
  (seven, none skipped) pass at the candidate.
