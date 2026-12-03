# C281 report: the arch correction of the first body shell

The report of TASK-018 (REQ-020), written on 2026-12-03 (America/Denver). The decision is in
[DECISION.md](DECISION.md). Every number below names its evidence file in [evidence/](evidence/).

## Summary

**The correction.** C280's gate failed at row B2, because its arch's legs stood at ±0.951 of the arch
radius whatever the tire and the declared minimum. At a crown clearance of 30 mm they came within 13.07 mm
of the tire, against a minimum of 20 mm. This scope places the legs by `max(sin 72° r, R + m)`, from the
tire radius `R` and the minimum `m`, and moves the second and fourth sections to 37° on 1.08 r. So the arch
keeps at least `m` for every crown clearance `c ≥ m` ([ARCH-CONSTRUCTION.md](ARCH-CONSTRUCTION.md)). The
change stays in the prepared components FrontBody and RearBody, in a new starting project; no product file
changes.

**Readiness.** Readiness passed before any session, at 18 configurations: crown clearances of 20, 30, 45, 60
and 80 mm, and two tires. B2 measured the predicted value within 0.0003 mm everywhere, and the leg control
reverted to C280's construction failed B2 at 13.068 mm ([READINESS.md](READINESS.md)).

**The sessions.** Two model sessions, the last two of the ceiling of eight, did the work:

- the construction and a correction from the preview (crown clearance 45 → 60 mm);
- the two declared edits and both refusals, each recovered ([ACCOUNT.md](ACCOUNT.md)).

**The result.** Every revision the model accepted, eight of them, passes every check. The judged shell's B2
measures 41.5997 mm at both arches, equal to its prediction. Blender, the web viewer and one Unreal import
pass. The author's assessment passes all six checks of the rubric, with one recorded finding about C280's
closing slot ([evidence/VISUAL-ASSESSMENT.md](evidence/VISUAL-ASSESSMENT.md)). The independent reviewer
rebuilt the candidate byte for byte, reached the same six passes, and accepted the answered records in a
second reading ([evidence/review/](evidence/review/)). **The shell gate passes** ([DECISION.md](DECISION.md)).

## What the host supplied and what the model constructed

| Supplied by the host (the scope's local agent session, 2026-12-03) | Constructed by the model (`claude-opus-5-5`, effort `medium`) |
| --- | --- |
| The arch's construction: the legs by `max(sin 72° r, R + m)` with their knot at `0.45 r`, the second and fourth sections at 37° on `1.08 r`, and FrontBody's and RearBody's new parameters `tire_radius` and `arch_minimum_clearance` (ARCH-CONSTRUCTION.md) | — |
| The starting project `examples/authoring/arch-corrected-shell` ([PREPARED-PROJECT.md](PREPARED-PROJECT.md)): `car` with its named dimensions, the four wheel and tire references, the placeable `FrontBody`, `Cabin` and `RearBody`, no body placed | The body: three `instantiate` actions, each dimension parameter bound to the matching dimension of `car`, the two new ones included (session 1) |
| The instructions, which state the admitted range of crown clearances (20 to 85 mm at this tire) | The correction from the preview: `car.arch_crown_clearance` 45 → 60 mm, "to open up that thin gap above the tires", chosen by the model |
| The adapter, the preview path and the highlight-line view, all C280's | The two declared edits, wheelbase 2,600 → 2,700 mm and overall height 1,450 → 1,500 mm; the answers to the two refusals (session 2) |

The model designed neither the surface nor the arch. Both are the host's, recorded as host preparation.

## The steps

- **Baseline** (`a37914ca`, opening; `ae152ca7`, the construction commit). C279's and C280's outputs were
  checked, and C280's judged shell was delivered again with its recorded bytes ([evidence/BASELINE.json](evidence/BASELINE.json)).
- **Construction** (`ae152ca7`). The design note, the standard-library model and its grid
  ([evidence/ARCH-MODEL.json](evidence/ARCH-MODEL.json)), the generator's change and the new starting project.
- **Readiness** (`aa53d712` for the checks, `502a22f5` for the views). Both verdicts passed, recorded at
  `bd483b7f` with the sessions' declaration ([MODEL-SESSIONS.md](MODEL-SESSIONS.md)).
- **Sessions** (at `bd483b7f`). Two sessions; the cumulative ledger stands at eight of eight, none remaining.
- **Judgment.** The checks ran at `e19e22d1` with a clean tree. The views, the destinations and the
  controlled renders followed (`7c8ee422` to `3cb60acd`), then preservation, the manifest and the
  regeneration (`0f2731c1`, `c8c42837`).

## The judged shell

The revision of the height edit, `sha256:a992c4d9…210c`: wheelbase 2,700 mm, height 1,500 mm, crown
clearance 60 mm.

### Delivery and the numerical checks: pass

[evidence/SHELL-CHECKS.json](evidence/SHELL-CHECKS.json) covers all eight revisions the model accepted,
which ran in 514 s:

- **Partial revisions.** The front body alone, then with the cabin: two fresh deliveries, C279's delivery
  check and the store's GLB.
- **Whole-body revisions.** The constructed shell, the correction, the wheelbase edit, the height edit, and
  the two recoveries after the refusals: every row as at readiness.

At every revision:

- two fresh deliveries are byte-identical and equal to the session store's GLB, and each sidecar names its
  revision and its GLB under `ontokin.semantic-export/0.4`;
- the independent GLB checker, the normal rows T8 and T9, Khronos with Three.js (0 errors, 0 warnings),
  units and frames, identity under a changed quality, and the budget pass;
- the deviation bound is at most 0.9268 mm, at the front body of the body-width recovery
  ([evidence/DEVIATION-BOUNDS.json](evidence/DEVIATION-BOUNDS.json)). At the judged revision it is 0.733 mm
  for the cabin, 0.826 mm for the rear body and 0.923 mm for the front body;
- the shape evaluation passes: 55 rows, with 30 listed exclusions.

**B2 against the prediction.** The prediction `max(sin 72° (R + c) − R, m)` holds at every whole-body
revision within 0.0002 mm:

| Revision | Crown clearance | Predicted | Measured (both arches) |
| --- | --- | --- | --- |
| constructed | 45 mm | 27.3338 mm | 27.3340 mm |
| corrected, wheelbase, height | 60 mm | 41.5997 mm | 41.5997 mm |
| ground-clearance and body-width recoveries | 60 mm | 41.5997 mm | 41.5999 mm |

The probe of the delivered mesh reads 41.6059 mm at the judged shell.

**Controls** at the judged revision, each failing as declared:

- the axle declared 1 mm away fails B2;
- the cowl displaced 0.05 mm fails B1;
- the closure declared at 0.30 mm fails G1.

### The views

[evidence/VIEWS.json](evidence/VIEWS.json) binds each image to its revision, GLB, settings and the pinned
renderer. Every pair shares the framing fitted on the judged shell. The author's assessment, in short:

- a three-box compact saloon;
- a light band all round each tire, down both legs to the sill. Under the same camera, C280's judged shell
  shows the legs meeting the tire's sides;
- highlight bands continuous over each smooth region, with no break at the arch's new knots;
- every declared edit visible, with its declared dependencies.

**One finding, tested with controlled renders** ([evidence/SLOT-VISIBILITY.json](evidence/SLOT-VISIBILITY.json)).
A faint vertical line on the nose's front face shows in the views of the 2,600 mm revisions. It is the
declared 0.25 mm slot of C280's closing ends, and its contrast follows the declared gap. It does not show on
the judged shell or on C280's judged shell under the same camera. C280's views of its 2,600 mm revisions
show it too. The arch correction does not touch the closing construction. The reviewer confirmed the
reading with a sweep of the gap, and found that the product refuses a gap below 0.2 mm. The decision
carries it as a known limit of C280's closing construction.

### Destinations

[evidence/DESTINATIONS.json](evidence/DESTINATIONS.json), in order:

- **Blender 5.2.5.** The import check of positions and normals passes on every view's GLB.
- **Web.** The offline viewer in headless Chromium loads the judged GLB (`56ad678a…`) with no page error.
- **Unreal Engine 5.8.4.** One import through C278's route, in 79.7 s, with the editor's SHA-256 equal to
  C278's pin:
  - the extents are 4.4 × 1.8 × 1.5 m with the lowest point at 0.14 m, equal to the source;
  - the mirrored control fails;
  - all 11 parts are found by identity, with material factors equal to the GLB's;
  - the project directory changes as in C280 (`Config/DefaultEngine.ini`);
  - the arch openings render with the tire visible inside, their outline faceted;
  - the rear view shows, as in C280's import, short diagonal bright streaks right of the centre and faint
    vertical banding on the end face. Blender's views do not show them. Their cause is still not
    established, and this scope did not investigate it.

### Measures

[evidence/MEASURES.json](evidence/MEASURES.json) records engineering measurements on one host with one model.
They are not a scale limit, a benchmark or an advantage.

| Measure | C281 | C280 |
| --- | --- | --- |
| Parts (parametric, distinct recipes) | 16 (11, 5) | 16 (11, 5) |
| Triangles, of 2,000,000 | 563,564 | 563,564 |
| Tessellation units, of 4,000,000 | 977,930 | 977,930 |
| Memory estimate, of 256 MiB | 11.7 MB | 11.7 MB |
| GLB | 14.2 MB | 14.2 MB |
| Largest deviation bound | 0.923 mm (judged); 0.927 mm (body-width recovery) | 0.923 mm |
| Largest delivered tool result, of 16,384 bytes | 16,224 | 9,963 |
| `result_too_large` refusals | 2 | 1 |
| Edit or construction to its preview image | 25.5 to 31.4 s (the preview call 24.0 to 24.7 s) | 24.4 to 30.7 s (22.5 to 22.8 s) |
| Tool calls | 38 (construction), 28 (edits and refusals) | 34, 34, 17 |
| Counted operations: `instantiate` (each body), the wheelbase edit, an export, of 100,000 | 56,927 to 67,399; 70,329; 34,586 | 56,415 to 66,643; 69,441; 34,156 |
| Interventions | 0 | 0 |

The tessellation does not change: the arch's knots move, and the sections and their quality stay the same.
The counted operations rise by about 1% with the two new parameters of FrontBody and RearBody.

### Outputs and regeneration

- **Manifest.** [evidence/OUTPUTS.json](evidence/OUTPUTS.json) lists every kept output under
  `OntoKin-local/c281` with its size, SHA-256, command and code revision. No GLB, image, engine output or raw
  session record is tracked by Git ([evidence/PRESERVATION.json](evidence/PRESERVATION.json)).
- **Archive.** The sessions' raw records are held as `c281-sessions.tar.gz`, 114,612,741 bytes, in two
  places with one SHA-256 (ACCOUNT.md).
- **Regeneration.** [evidence/REGENERATE.json](evidence/REGENERATE.json) records [regenerate.py](regenerate.py),
  run in a fresh detached checkout of `0f2731c1` (53 s). The GLBs and sidecars of the starting project and the
  judged shell match the manifest byte for byte. The judged shell's views and highlight-line view match their
  bindings, and both images are byte-identical. Every digest is compared without its `sha256:` prefix.

### Preservation

[evidence/PRESERVATION.json](evidence/PRESERVATION.json) compares the candidate with the base `a37914ca`:

- C279's and C280's directories are unchanged, and so are every other engineering record and every existing
  example, `corrected-shell` and `corrected-shell-engineering` among them;
- nothing under `ontokin/`, `tools/` or `tests/` changes, and `dependencies = []` holds at both revisions;
- the ordinary limits read at both revisions are equal: 100,000 operations, 30,000 ms, and the tessellation
  and memory limits;
- no binary output is tracked.

## Pins

| Pin | Value |
| --- | --- |
| Python | CPython 3.12.13, macOS arm64 |
| Blender | 5.2.5, the pinned executable beside the clone |
| Unreal Engine | 5.8.4 (`5.8.4-58902052+++UE5+Release-5.8`), editor SHA-256 `029ddb22…0608b`, C278's pin |
| Node | 22, for the web checks |
| Model and client | `claude-opus-5-5`, effort `medium`; Claude Code 2.1.332, headless |

## Failures and interrupted runs

- **Model sessions.** None failed, was repeated, was interrupted or reached a limit. Two tool calls returned
  `result_too_large` in session 2, each leaving the accepted revision unchanged (ACCOUNT.md). The two
  refusals of session 2 are the intended ones.
- **Design.** The design probe's first trials of the corrected legs with C280's other knots failed B2 between
  the stations, at 10.74 mm and −13.39 mm. This led to the knots at 37° (ARCH-CONSTRUCTION.md).
- **The profile's limit.** One readiness configuration, 225/45 R18 at 80 mm, was refused by the product
  (`OKL-E-PARAMETRIC-VALIDITY`), because its crown would stand above the side knot. It was replaced by
  195/60 R15, and the limit is recorded (ARCH-CONSTRUCTION.md).
- **Renders, the Unreal import and the regeneration.** None failed.
- **Checks.** The routine driver failed at its unit suite only by main's known baseline: one test and three skips,
  the same by test ID and reason as main's recorded run. Nothing is new or worsened (CHECKS.json).

## Limits

- An experimental capability, integrated as development, not a release.
- One host, the owner's Mac.
- One model: two sessions in this scope, eight in all.
- One shell. One tire family in the sessions, and two tires at readiness.
- **The arch's range.** The construction keeps `m` by derivation for the legs, and by a model and 18
  measured configurations for the top curve between the stations. It is not proven for configurations
  outside the model's grid. The admitted range of crown clearances is bounded above by C280's fixed styling
  heights (`2R + c < 720 mm`).
- The renders are previews for inspection.
- One application of C278's import route.
- The 1.0 mm bound, the box and the declared tolerances are engineering targets.
- Nothing here claims curvature continuity or Class-A surface quality.
- Nothing here says that:
  - OntoKin is better than another workflow, or that a comparison was run;
  - the geometry is exact;
  - Unreal or another destination is supported;
  - the car's exterior is complete;
  - stage 3 has passed.
- The isolated wheel-and-axle qualification is separate work and has not started. No physics case, capture,
  mass or physical value was run or added.

## Checks of the checkpoint

[evidence/CHECKS.json](evidence/CHECKS.json) records them, written by
[checks/write_checks.py](checks/write_checks.py), this scope's copy of C280's writer.

- **The routine driver.** `tools/check_local.py --full` ran at `0f2731c1` in the clean detached worktree
  `c281-check`, with the visual-verification profile and Node 22, and took 2,130 s. Against the opening
  commit `a37914ca`, `ontokin`, `tools` and `tests` are unchanged, and `examples` only adds the two
  `arch-corrected-shell` projects. Later commits change records and the scope's own scripts only.
  - 29 of its 30 steps passed, the conformance steps among them; the unit suite did not.
  - The unit suite ran 5,345 tests with one failure and three skips. Compared by test ID with main's recorded
    run (C280's code-final run at `a10185f5`, whose product equals main's at `a37914ca`, on the same Mac):
    the same failure (`test_force_contract…test_original_corpus_and_author_remain_byte_identical`) and the
    same three skips with the same reason. That is main's known baseline.
  - Every test that passed there passes here; none was added or removed. Nothing is new or worsened.
  - Agent/0.5 does not apply: no Agent/0.5 file changed, and no file under `ontokin/`, `tools/` or `tests/`
    changed.
- **Notice.** The plan the owner approved states that the run takes about half an hour and that the owner is
  told before it runs. In the session the run was announced as it started, not in a separate message before
  it; the plan's statement was the only notice beforehand.
- **Other checks.** The documentation verifier (29 sources), the workflow check (25 tasks) and the scope's
  session tests (8, none skipped) pass at `40ae49cb`. They run again at the final candidate (INTEGRATION.json).
