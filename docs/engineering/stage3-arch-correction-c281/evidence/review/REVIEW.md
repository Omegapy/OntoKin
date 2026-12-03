# C281 independent review of the arch-corrected first body shell

The review record of REQ-016 (TASK-019), written on 2026-12-03 (America/Denver). Results in machine form:
[REVIEW-RESULTS.json](REVIEW-RESULTS.json). Notes on the views, written first:
[VIEW-NOTES.md](VIEW-NOTES.md).

## Reviewer, candidate and order

- **Reviewer.** A fresh-context Claude Code subagent, model `claude-opus-5-5` (as reported to it by its
  environment), started by the scope's Director for this review. It wrote no file of the candidate and has
  not seen the author's work session. It worked in its own worktree
  (`OntoKin-worktrees/c281-review`, detached at the candidate, then on branch `work/c281-review`) with
  that worktree's own `.venv`. Its large outputs are under `OntoKin-local/c281/review/` (outside Git).
- **Inspected commit.** `25e8031d` (branch `work/c281-arch-correction`); base `a37914ca`.
- **Order.** VIEW-NOTES.md was committed alone in `310df457`, before the reviewer opened
  `evidence/VISUAL-ASSESSMENT.md`, `READINESS.md`, `REPORT.md`, `REQUIREMENTS-AUDIT.md` or
  `evidence/SLOT-VISIBILITY.json`. This record and REVIEW-RESULTS.json follow in the next commit on the same
  branch. VIEW-NOTES.md lists what was read before it.
- **Scope of the reviewer's writing.** Only `docs/engineering/stage3-arch-correction-c281/evidence/review/`.
  No file of the candidate was changed, nothing was pushed, nothing was installed, no network was used, no
  model session or Unreal editor was started. The sessions' store was copied before it was read.

## The rebuild and its byte comparison

Script: `OntoKin-local/c281/review/scripts/rebuild.py`, `rebuild_from_file.py`, `rebuild_all.py` (the
public concise interface: `AuthoringInterface.create_project(store, "car", bundle, outputs=...)`,
`accepted()`, `call("artifact", {"kind": "glb"})`, `call("artifact", {"kind": "semantic"})`, `close()`).

| What | Revision | GLB SHA-256 | Sidecar SHA-256 | Against the records |
| --- | --- | --- | --- | --- |
| `evidence/judged-bundle.json` (file SHA-256 `cbaba482…e911`), delivered once | `a992c4d9…210c` | `56ad678a…7ba8` (14,228,764 bytes) | `9a0741e0…4fed` | equal to SHELL-CHECKS.json `height` |
| The judged revision's source from the store copy, delivered twice | `a992c4d9…210c` | `56ad678a…7ba8` both times | `9a0741e0…4fed` both times | byte-identical pair; equal to the store's only GLB of that revision |
| `corrected` from the store copy, delivered twice | `5729cdf7…4def` | `80710ff8…444c` both times | `14bff650…0f00b` both times | equal to SHELL-CHECKS.json and to the store's GLB |
| The other six accepted revisions, once each | each equal to its recorded revision | each equal to the record and to the store's GLB | each equal to the record | `front-body`, `front-body-and-cabin`, `constructed`, `wheelbase`, both recoveries |
| C280's judged bundle at the candidate | `81923f59…33f7` | `a142ab05…8601` | `d51a98df…be72` | both hashes are in C280's OUTPUTS.json (REQ-003) |

Each sidecar names its program revision and its GLB's SHA-256.

**The source of the judged revision and the line.** In a copy of the store (`program-agent.sqlite3`,
SHA-256 `2f2a5a05…7b66`, identical to the original), the source stored for `a992c4d9…` parses to exactly
the JSON of `evidence/judged-bundle.json` (the export in `checks/judged_checks.py` reads `sources.raw` by
revision and writes it with `indent=1`; the reviewer compared parsed JSON, equal). The store holds no
parent links, so the line was read from the requests table, in sequence order: `create` `07302dad` →
`edit` `9dbabdf6` → `77796683` → `306f436a` → `5729cdf7` → `3519bbf2` → `a992c4d9` → refused
(`OKL-E-UNIT`, candidate `fed176a6` stored with `accepted_once` 0, accepted unchanged) → `d467c8f3` → refused
(`OKL-E-REVISION`, expected `5729cdf7`, accepted unchanged) → `724e5bd9`. Every accepted edit names the
previous accepted revision as its expected revision: one linear line of nine revisions, as ACCOUNT.md and
SESSIONS.json say. Request counts: create 1, edit 10, validate 10, inspect 42, discover 7, export 8,
artifact 1,575.

**Views regenerated.** Rendering the judged revision with a fresh framing, and `corrected` under it, through
the scope's unchanged `checks/readiness_views.py` `render()` and the pinned Blender 5.2.5, gave fixed views
and highlight-line views byte-identical to the bound images: `height-views.png` `26528837…661d`,
`height-highlight.png` `5142d3e0…b4ca`, `corrected-views.png` `7841ddf0…e2c6`, `corrected-highlight.png`
`071f0907…f79e`.

## Checks the reviewer ran, with commands and results

All from the reviewer's worktree, `.venv/bin/python -B`, on the reviewer's rebuilt files
(`R = OntoKin-local/c281/review/rebuild`).

| # | Command | Result |
| --- | --- | --- |
| 1 | `tools/parametric_shape_check.py $R/height/shell.semantic.json --declaration $R/height/declaration.json --output $R/height/shape.json` | exit 0; passed; 55 rows (E1 4, E2 11, B1 5, S1 4, B2 8, O1 10, O2 7, G1 2, G2 2, self-intersection 2), 30 exclusions (O2 at the two square ends, judged by G1 and G2 instead); every row and figure equal to SHELL-CHECKS.json (0 numerical differences above 1e-9) |
| 2 | the same for `corrected` | exit 0; passed; 55 rows; equal to the record |
| 3 | `tools/verify_parametric_glb.py $R/height/shell.glb --sidecar $R/height/shell.semantic.json --output ...` | exit 0; passed; no problem; body open surfaces with every free edge on a declared boundary or opening (cabin 1,102, front and rear body 1,972 free edges each), closed tires and wheels with 0 free edges; normals: 0 back-facing triangles, smooth at most 1.21e-6 degrees, no declared sharp edge |
| 4 | the same for `corrected` | exit 0; passed |
| 5 | `tools/parametric_deviation_bound.py $R/height/shell.semantic.json --glb $R/height/shell.glb --output ...` (455 s) | exit 0; passed; 14 regions; largest bound 0.9227 mm against 1.0 mm (sampled observation at most 0.361 mm); equal to DEVIATION-BOUNDS.json |
| 6 | the same for `corrected` (456 s) | exit 0; passed; largest bound 0.9227 mm |
| 7 | `node@22 docs/engineering/stage2-geometry-c277/checks/verify_three.mjs $R/height/shell.glb`, run in `OntoKin-worktrees/c281-check/tools` (read-only use of its installed `gltf-validator` 2.0.0-dev.3.10 and `three` 0.180.0) | exit 0; 0 errors, 0 warnings, 0 infos, 0 hints; body material clay 0.62/0.60/0.57, metallic 0, roughness 0.55 |
| 8 | the same for `corrected` | exit 0; 0 errors, 0 warnings |
| 9 | `scripts/arch_detail.py` (the arch's top curve and legs at 4,096 samples per cubic piece) on the judged shell | legs 41.5997 mm at both arches; top curve's smallest clearance 60.000 mm, at the crown; shoulder pieces at least 72.17 mm; crown 60.000 mm |
| 10 | `scripts/arch_tangents.py` on the judged shell | top curve tangent continuous at each interior arch joint (direction change 0.0000 degrees, equal handle lengths); leg-to-top corner 50.0 / 44.5 degrees from horizontal at the front arch's ends (mirrored at the rear) |
| 11 | `scripts/own_configs.py`: the judged project at five configurations of the reviewer's choosing (below) | all accepted; the shape check passes every row at all five; B2 equal to the prediction within 0.00044 mm |
| 12 | `scripts/slot_test.py`, `slot_test2.py`: controlled renders of the nose line (below) | the line is the declared slot |
| 13 | `git diff --stat a37914ca 25e8031d -- ontokin tools tests` and of C279's and C280's record directories, `docs/workflow/tasks/C279`, `docs/workflow/tasks/C280` and `examples/authoring/corrected-shell*` | empty: no file differs |
| 14 | `git diff --name-status a37914ca 25e8031d` outside the scope's directory | `docs/workflow/tasks/C281/task.json` (M) and the four new files of `examples/authoring/arch-corrected-shell` and `arch-corrected-shell-engineering` (A); no binary among the changed files |
| 15 | `cmp RUBRIC.md` against C280's | identical (`58bb608e…5746`) |
| 16 | `shasum -a 256 examples/authoring/arch-corrected-shell/bundle.json` | `8bd88588…67cb8`, as PREPARED-PROJECT.md records; its program revision `07302dad…` is the store's first `create` |

**The declaration the shape check needs** was made by the reviewer from dimensions read by hand from the
judged source, not from `inspect`: wheelbase 2.7 m, overhangs 0.85 m, body width 1.8 m, overall height 1.5 m,
ground clearance 0.14 m, tire radius `(16 × 25.4 mm + 2 × 205 mm × 0.55) / 2` = 315.95 mm, crown clearance
`0.06[m]`, minimum 20 mm, closure gap 0.25 mm. These were passed to the scope's `checks/shell_declaration.py`
(which loads C279's unchanged one), and the reviewer checked what it returns against the tolerance rows and
the source: envelope 4.4 × 1.8 × 1.5 m, lowest point 0.14 m; arch axles at stations 3.55 m and 0.85 m at hub
height 315.95 mm, crown 60 mm, minimum 20 mm; closures at half gap 0.125 mm; the roof's level run, the
second form's run over the rear body and its at-most row at the overall height, the cowl's 900 mm, the half
width 0.9 m; the outline regions covering every interior section once (the check's own row confirms). The
tool's row tolerances (`ROWS`) equal C280's tolerance rows (E1 and E2 0.5 mm, B1 and S1 0.01 mm, B2 0.5 mm,
O1 and O2 0.5, G1 0.01 mm, G2 0.01 degrees). B2's "everywhere" row has tolerance 0 against `m`, stricter than
REQ-006's `m − 0.5 mm`.

**The records' checks ran at `e19e22d1`.** Between `e19e22d1` and the candidate no file under `ontokin/`,
`tools/`, `examples/` changes, and of the scope's scripts only later steps' scripts change
(`judged_views.py`, `slot_visibility.py`, the writers, `measure_sessions.py`, `regenerate.py`, the Unreal
scripts); `judged_checks.py`, `configurations.py` and `shell_declaration.py` are unchanged. The reviewer's
results at the candidate equal the records.

## B2: derived, measured, and tested beyond the readiness gate

**Derived from the source.** The judged source places both arches' first and last sections at
`axle ∓ max(0.9510565162951535 · arch_radius, tire_radius + arch_minimum_clearance)` (0.951… is sin 72°), the
second and fourth at `∓ 0.6499602250042121 · arch_radius` (1.08 sin 37°) with their arch knot at
`hub + 0.8625263508510763 · arch_radius` (1.08 cos 37°), the crown at `hub + arch_radius`, the end knots at
`hub + 0.45 · arch_radius`. Each leg is a section profile at one station, so its smallest distance from the
axle in the side plane is that station's distance `d`, reached at hub height, which the leg passes (it runs
from `R + 0.45 r` down to 140 mm). With R = 315.95 mm and c = 60 mm: r = 375.95 mm, `sin 72° · r` =
357.5497 mm, `R + m` = 335.95 mm, so d = 357.5497 mm and the legs' clearance is 41.5997 mm. **Measured: 41.5997
mm at both arches** (`0.04159969768036553` m front, `0.041599697680365866` m rear), crown 60.0000 mm, centre
and crown at the axle station (departure 0). The delivered-mesh probe in the record reads 41.6059 mm
(vertices only), consistent.

**Between the stations.** At 16 times the shape check's sampling the top curve never comes closer than the
crown's 60 mm; its pieces between the legs and the 37 degree sections stay at least 72.17 mm. So the boundary
keeps at least `m` between the stations as well as at them, and the smallest clearance is the legs'.

**At configurations the readiness gate did not try.** The judged bundle with only `car`'s named values
changed (copies in `OntoKin-local/c281/review/own/`), delivered through the interface and judged by every
row:

| Configuration | Tire (R) | Crown height `2R + c` | Predicted | B2 measured (both arches) | Top curve's smallest | All rows |
| --- | --- | --- | --- | --- | --- | --- |
| c = 85 mm, 2,700 / 1,500 (the admitted maximum) | 205/55 R16 (315.95) | 716.9 mm | 65.3761 mm | 65.3762 mm | 85.0 mm (crown) | pass |
| c = 37 mm, 2,700 / 1,500 (just below the switch at 37.33 mm) | 205/55 R16 | 668.9 mm | 20.0000 mm | 20.0001 mm | 37.0 mm | pass |
| c = 38 mm, 2,600 / 1,450 (just above it) | 205/55 R16 | 669.9 mm | 20.6765 mm | 20.6765 mm | 38.0 mm | pass |
| c = 20 mm, 2,700 / 1,500 | 185/65 R15 (310.75) | 641.5 mm | 20.0000 mm | 20.0000 mm | 20.0 mm | pass |
| c = 22 mm, 2,700 / 1,500 | 225/40 R19 (331.3) | 684.6 mm | 20.0000 mm | 20.0004 mm | 22.0 mm | pass |

The construction's claim holds at all five: legs at the predicted clearance, the top curve never inside the
legs' clearance, the crown at `c`. These are five more points, not a proof; ARCH-CONSTRUCTION.md's own
statement of the model's limit stands.

## The nose line at 2,600 mm: the slot reading tested

The author reads the faint vertical line on the nose's front face in the 2,600 mm views as the declared
0.25 mm slot of C280's closing ends (VISUAL-ASSESSMENT.md, SLOT-VISIBILITY.json, which used the engineering
copy at 0.2, 0.25 and 0.5 mm). The reviewer tested it independently on the model's own `corrected`
revision, changing only `closure_gap` (both closing components) in copies of its source, under the judged
views' camera, by the same measure as VIEW-NOTES.md (the darkest one-pixel column against its neighbours two
pixels away, three-quarter panel rows 1300 to 1380):

| Render (same camera, `kept` framing) | `closure_gap` | Column 1235 against neighbours | Darkest column more than one pixel away |
| --- | --- | ---: | ---: |
| judged `height` (2,700 mm), fresh framing, byte-identical to the bound image | 0.25 mm | -0.02 | -0.39 (noise) |
| `corrected` (2,600 mm), byte-identical to the bound image | 0.25 mm | **-4.45** | -0.24 |
| `corrected`, gap changed | 1 mm | **-12.92** | -0.27 |
| `corrected`, gap changed | 2 mm | **-24.15** | -0.26 |
| `corrected`, gap changed | 0.1 mm and 0.01 mm | refused at creation: `OKL-E-PARAMETRIC-PROFILE`, "Knots 'top-centre' and 'top-edge' are 5e-05 m apart; the minimum is 0.0001 m" | — |

Images: `OntoKin-local/c281/review/slot-test/` and `slot-test-2/`; measures in `slot-measures.json` beside
them. The line sits in the same column whatever the gap, its depth grows with the gap (sublinearly, as a
partly covered pixel would), and the judged shell's view (2,700 mm) shows nothing at that column. The
refusals show that the gap cannot be narrowed below 0.2 mm in this closing construction: the closing
section's `top-edge` knot stands at half the gap from the centre knot, and the profile's minimum knot spacing
is 0.1 mm. So the 0.25 mm slot is close to the narrowest this construction admits, and the author's 0.2 mm
render (dip 2.4 in its measure) already shows it. The author's reading is confirmed: the line is the declared slot of
the nose closure, made visible at 2,600 mm by where the nose's centre falls on the pixel grid under this
camera. It does not show on the judged shell. **Bearing on the verdicts:** none on check 3 for the judged
shell; the rubric's sentence "the slots of the closing ends are below 1 mm and do not show" is met by the
judged shell's views only because of where the nose stands, and is not met by the views of the two 2,600 mm
revisions. The author reports that C280's own 2,600 mm views show the same line, unnamed by C280's assessment
(the reviewer did not open C280's images). This is a
property of C280's closing construction (REQ-004 keeps it), recorded as finding A1.

## The six checks: the reviewer's verdicts

| # | Check | Verdict | Evidence the reviewer checked |
| --- | --- | --- | --- |
| 1 | Proportions and recognition | **pass** | VIEW-NOTES.md: a plain compact three-box sedan in every view; wider than tall; wheels in the arches. E1 on the rebuilt sidecar: length 4.4 m, width 1.8 m, height 1.5 m, lowest 0.14 m, departure 0. T3 in the record (units and frames passed at every revision); the Unreal record's wheel locations equal the source within 1e-5 cm |
| 2 | Surface quality | **pass** | Highlight bands even over every smooth region; every break at a declared component boundary or opening; the 37 degree knots tangent continuous (measured). E2 (11 rows, departure 0), O1 and O2 (smallest ratios 1.000 and 0.588 against 0.5), T8 (smooth at most 1.2e-6 degrees) and T9 (no declared sharp edge) on the rebuilt files |
| 3 | Boundaries and openings | **pass** | B1 0.0 at the rear joint and the cowl and on each mirror boundary; S1 0.0; B2 41.5997 mm at both arches against 20 mm, crown 60.000 mm, centre at the axle; G1, G2 and the closing spans' self-intersection pass; every free edge on a declared boundary or opening; real arch openings with the tires inside in every view. The nose slot does not show on the judged shell (finding A1 for the 2,600 mm revisions) |
| 4 | Model control | **pass** | The store's requests: every accepted revision an `edit` or `instantiate` of the model through the adapter, on one line, with both refusals leaving the accepted revision unchanged; session records: 12 adapter tools only, no interventions, exit 0, no limit reached. Difference images under one camera: the correction changes the arches (and, faintly, the cowl and rear joint that depend on the arch radius); the wheelbase edit changes only the front; the height edit only the greenhouse. EDITS.md's store reads agree |
| 5 | Geometry and delivery | **pass** | The reviewer's rebuild: the judged revision's GLB and sidecar equal the records, two deliveries byte-identical, the sidecar naming the revision and the GLB; all eight accepted revisions reproduced; the independent GLB checker, the deviation bound (0.9227 mm), Khronos with Three.js (0 errors, 0 warnings) and the shape evaluation pass |
| 6 | Destination evidence | **pass** | The reviewer reproduced Blender's fixed and highlight-line views byte for byte. The web screenshot and Unreal's four renders match their recorded hashes and show the same shell; the Unreal record shows extents 4.4 × 1.8 × 1.5 m, the mirrored control failing, 11 parts by identity, factors equal to the GLB. The reviewer did not run Blender's import check, the viewer or Unreal itself (finding A4 on the unexplained marks in Unreal's renders) |

**Outcome the reviewer would record under the rubric's "Result": the shell gate passes.** All six checks pass
on the evidence above, and no finding below is mandatory. The independent review's acceptance is this
record, subject to its second reading after the author answers the findings (REQ-016).

## Requirements due now

| REQ | Verdict | Evidence |
| --- | --- | --- |
| 001 | met | `task.json`: `execution_mode` local, `base_sha` `7a571161…` with its `ls-remote` observation, TRD-20261203-3B4BDCFD. The reviewer did not verify the order of selection and creation beyond the records |
| 002 | met (so far) | `task.json` `time_tallies`: one working day used (2026-12-03) of one target and two cap; the line closes at the decision |
| 003 | met | `git diff` empty for both earlier record directories and `examples/authoring/corrected-shell*`; C280's judged bundle delivered at the candidate gives `a142ab05…` and `d51a98df…`, both in C280's OUTPUTS.json |
| 004 | met | `git diff` empty under `ontokin/`, `tools/`, `tests/`; no tolerance row changed (C280's REQUIREMENTS.md unchanged; `ROWS` in the unchanged tool equal the rows) |
| 005 | met | Source expressions name `tire_radius` and `arch_minimum_clearance` (both arches, both legs); ARCH-CONSTRUCTION.md derives `L = max(s(R + c) − R, m) ≥ m`; the reviewer's derivation agrees; prediction against measurement within 0.0003 mm at readiness (record), 0.00044 mm at the reviewer's five configurations, 0 at the judged shell |
| 006 | met | B2 evaluated at 256 points per piece of the top curve and both legs (the tool), and by the reviewer at 4,096: the minimum is the legs', the crown equals `c`; the leg control failing at 13.068 mm is in READINESS-CHECKS.json (the reviewer did not rerun it; C280's B2 failure measured 13.07 mm by the same formula) |
| 007 | met | CONFIGURATIONS.md committed at `ae152ca7` (07:50) before the run at `aa53d712` (08:08); 18 configurations including 2,700/1,500 at 30 mm and 195/60 R15 at 80 mm. The reviewer did not rerun the 18 |
| 008 | met | READINESS.md at `bd483b7f` (08:13:32), before session 1 (08:13:40); it states the host's assessment, runtime and effort. The reviewer looked at the readiness side views at 20 mm (narrow ring round the tire), C280's construction at 20 mm (legs on the tire) and 80 mm with 195/60 R15 (widest ring, squarer top): as recorded |
| 009 | met | Bundle `8bd88588…` and revision `07302dad…` as recorded; the source diff against `corrected-shell` touches only the arch sections, the two new parameters and comments; the range "85 mm with this tire" is in session 1's instructions |
| 010 | met | Session records: Claude Code 2.1.332, `claude-opus-5-5`, effort medium, every message from that model; limits 1,800 s / 80 and 900 s / 40; 211.4 s / 38 and 180.12 s / 28 calls; exit 0, not stopped, no interventions; ledger 8 of 8. Raw records outside Git; no home path or email address in the committed records (searched). The reviewer cannot itself verify that no API key was read, nor the second archive copy |
| 011 | met | Store line and ACCOUNT.md; session 2 started at `5729cdf7…`; the stale revision declared before the launch and made stale by the session's own edit, no second client |
| 012 | met | Every source change is a model `edit`/`instantiate` request; no product file changed, so no limit changed |
| 013 | met | All eight accepted revisions reproduced by the reviewer, equal to the store and the records; the judged and corrected revisions checked by every tool; MEASURES.json present beside C280's |
| 014 | met | DESTINATIONS.json and the images; order Blender, web, Unreal per the commits. That the owner was told before the editor started is taken from the records |
| 015 | met, with A2 | RUBRIC.md equal to C280's; VIEWS.json binds every image (hashes verified, two images reproduced byte for byte); pairs share one camera; the author's six verdicts with evidence; the nose line tested with controlled renders. A2: the copy was committed after the sessions |
| 018 | met | No binary tracked; outputs under `OntoKin-local/c281`; the reviewer's own regeneration reproduces the judged GLB, sidecar and both judged images byte for byte. The reviewer did not audit every entry of OUTPUTS.json or the archive's second copy |
| 020 | met | REPORT.md "Limits" states one shell, one model, one host and denies a stage 3 pass, a complete exterior, destination support and comparison; a search found no claim beyond them; no deferred work started |

**Falling due later.** REQ-016: this record and VIEW-NOTES.md (commit order as above); the second reading
after the author's answers is still to come. REQ-017: no DECISION.md yet. REQ-019: CHECKS.json records the
driver's run at `0f2731c1` classified against main's known baseline; the reviewer did not rerun it, and the
integration under the lease has not happened.

## Findings

None is mandatory.

**A1 (advisory). The nose slot shows at 2,600 mm.** Files: `evidence/VISUAL-ASSESSMENT.md` (finding stated,
verdict "pass for the judged shell"), C280's closing construction (`examples/authoring/arch-corrected-shell/main.ok`,
`nose-closure`, `closure_gap` 0.25 mm). Defect: the rubric's "the slots ... do not show" holds on the judged
shell only by camera placement; at 2,600 mm the slot shows as a one-pixel line, confirmed by the reviewer's
gap sweep. It does not change a verdict of the judged shell. Narrowing the gap is not available: below
0.2 mm the product refuses the profile (`OKL-E-PARAMETRIC-PROFILE`, minimum knot spacing). To close:
DECISION.md carries it as a known limit of C280's closing construction (the author reports C280's 2,600 mm views
showing it too), and names it as work for a later scope, not this one.

**A2 (advisory). RUBRIC.md was copied into this scope after the sessions.** File: `RUBRIC.md`, added in
`a205bc5e` (08:32), after both sessions (08:13 to 08:20) and the judged checks (`e19e22d1`). Its text,
C280's byte for byte, says it was "committed in this scope's records before the first recorded session of
this scope". That sentence is true of C280's file, which is the rubric in force and unchanged since
2026-12-02, and the plan places the copy in PHASE-005, so no tailoring was possible. To close: one sentence
in DECISION.md (or REPORT.md) saying the binding rubric is C280's file, fixed before the sessions, and that
the byte-identical copy was added at `a205bc5e`.

**A3 (advisory). Wording in the author's assessment.** File: `evidence/VISUAL-ASSESSMENT.md`.
(a) The correction pair says "Nothing else visible changes"; the difference image also shows faint changes
at the windshield's base and the rear window, where the cowl and the rear joint move 15 mm with the arch
radius (a declared dependency the same file explains for the C280 pair). (b) The crease table lists "the
greenhouse's top edges" as "declared: the profile's top-edge and shoulder knots"; the source declares no
sharp edge (the verifier finds none, and smooth normals), and C280's review named these "not a crease". They
are explained, not declared, creases. (c) For C280's judged shell it says the legs "meet the tire's sides";
they stand 13.07 mm off, a narrow band that shows on enlargement (that wording is right for C280's
construction at 20 mm in READINESS.md, 3.56 mm). To close: correct the three sentences, or note them in the
response.

**A4 (advisory). Unexplained marks in Unreal's renders.** Files: `evidence/DESTINATIONS.json`,
`evidence/VISUAL-ASSESSMENT.md`. Unreal's rear render shows short bright curved streaks right of the centre
of the end face, and the side render a few light specks near the front arch; Blender and the web viewer do
not. REPORT.md names the rear streaks ("cause not established"), but the assessment's check 6 row does not,
and DESTINATIONS.json names the renders without their hashes (they are in OUTPUTS.json). They do not bear on
the geometry (the GLB is the one Blender renders without them, and Unreal's extents, identities and factors
pass). To close: name the marks in the assessment's check 6 row, as REPORT.md does.

**A5 (advisory, observation). The arch's shape.** The corrected arch reads squarer than a circle: vertical
legs, shoulders up to 15 mm wider than the crown's band (72 to 75 mm against 60 mm at c = 60 mm), a flatter
top, and a slight fore-aft asymmetry of the leg corners (50.0 against 44.5 degrees) from the knotwise joint's
use of the cowl and bumper. Tangent continuous and every row passes; READINESS.md recorded the flatter top at
large clearances. Not a defect; worth carrying into the decision as a styling property of this construction.

**A6 (advisory). The judged shell is not the last accepted revision.** The two recoveries
(`d467c8f3…`, ground clearance 150 mm; `724e5bd9…`, body width 1,820 mm) come after it on the line. This was
declared before the sessions (MODEL-SESSIONS.md), both recoveries pass every row, and the reviewer agrees
with the choice; DECISION.md should state which revision the gate judges and why, so that nobody reads the
store's accepted revision as the judged shell.
