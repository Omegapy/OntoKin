# C280 independent review of the first-shell candidate

The review record of TASK-044 (REQ-034). Compact results: [REVIEW-RESULTS.json](REVIEW-RESULTS.json).

## Reviewer, candidate and order of work

- **Reviewer.** A fresh-context Claude Code subagent, model Opus 5.5 (`claude-opus-5-5`), launched for this
  review. It wrote no file of the candidate and changed none; its only files in Git are the two under
  `evidence/review-checkpoint/`.
- **Candidate inspected.** `d0493d51` (C280 TASK-043), checked out in a separate worktree with its own
  `.venv`, on the branch `work/c280-review`. Nothing was pushed.
- **Order.** The notes on the views, [VIEW-NOTES.md](VIEW-NOTES.md), were committed alone as
  `69cc9a98fcc402301b959158ad5103be9b789593` (2026-12-02 21:06:58 -0700) before
  `evidence/VISUAL-ASSESSMENT.md` and `READINESS.md` were opened. The reviewer had read the numerical
  evidence, including `SHELL-CHECKS.json`, before writing the notes (the notes say so). This record is the
  second commit.
- Reviewer outputs outside Git: `OntoKin-local/c280/review/` (scripts `rebuild.py`, `run_checks.py`,
  `controlled_render.py`, `hood_line.py`, `hood_raster.py`, `hl_screen.py`; results under `rebuild/`,
  `controlled/`; crops). The sessions store was read only from a copy (`review/store-copy/`).

## Rebuild and byte comparison

Command, from the review checkout: `.venv/bin/python -B ../../OntoKin-local/c280/review/rebuild.py`.
It opens a copy of session 2's store (SQLite SHA-256 `398897df…3766`), exports the accepted source, and
rebuilds through `AuthoringInterface.create_project(...)`, `accepted()`,
`call("artifact", {"kind": "glb"})` and `{"kind": "semantic"}`, `close()`.

| What | Result |
| --- | --- |
| Store's accepted revision | `sha256:81923f59…33f7`, reached by a linear chain `ec9939b5 → e79abf68 → a403b010 → 65d3e06a → 56ba7910 → 61d7c8e6 → 81923f59` of six accepted edits (three `instantiate`, the arch edit, the two declared edits); no other source in the store |
| Bundle exported from the store copy vs committed `evidence/judged-bundle.json` | byte-identical, SHA-256 `76fd5714…790b` |
| Rebuilt judged revision | `sha256:81923f59…33f7`; GLB `a142ab05…8601` (14,228,560 bytes); sidecar `d51a98df…be72`, contract `ontokin.semantic-export/0.4`, naming the revision and the GLB |
| Second build of the judged revision | identical revision, GLB and sidecar |
| Rebuilt corrected revision | `sha256:56ba7910…af69`; GLB `f1a4804b…fa76`; sidecar `b2bf55e8…1ca9` |
| Against `SHELL-CHECKS.json` | every revision, GLB, sidecar and byte count equal; the `judged` block's revision and bundle SHA-256 equal |
| Store artifacts | the store's own GLBs for both revisions have the same SHA-256 as the rebuild |
| Values at the judged revision | wheelbase 2.7 m, overhangs 0.85 m, width 1.8 m, height 1.5 m, ground clearance 0.14 m, tire radius 0.31595 m, crown clearance 0.03 m, minimum clearance 0.02 m, axles at 3.55 m and 0.85 m, closure gap 0.25 mm on both bodies |

`SHELL-CHECKS.json` records `code_revision` `e1a5dcc7` with `tree_clean: false`. Between `e1a5dcc7` and
`d0493d51` no file under `ontokin/` or `tools/` changed; the reviewer's clean rebuild at `d0493d51`
reproduces every recorded hash, so the dirty tree does not change the result (finding A1).

## Checks run by the reviewer

All on the rebuilt judged GLB and sidecar (`OntoKin-local/c280/review/rebuild/height-1/`), with the
declaration computed by the scope's `checks/shell_declaration.py`, read and audited first. Driver:
`.venv/bin/python -B ../../OntoKin-local/c280/review/run_checks.py height-1` (commands recorded in
`rebuild/height-1/commands.json`). The routine driver had exited before any of these ran.

| # | Command | Exit | Result |
| --- | --- | --- | --- |
| 1 | `.venv/bin/python -B tools/parametric_shape_check.py <sidecar> --declaration <declaration.json> --output shape.json` | 1 | 55 rows, 30 listed exclusions; 53 pass, **2 fail: B2 "clearance everywhere at least its minimum", front and rear, measured 13.068 mm against 20 mm**. E1 4/4, E2 11/11, B1 5/5, B2 6/8, S1 4/4, O1 10/10, O2 7/7, G1 2/2, G2 2/2, SI 2/2 |
| 2 | the same tool with the reviewer's supplementary declaration (not rows of the requirements) | 0 | the hood's centre line and top edge level at 860 mm over `front-arch-0`…`front-arch-4`, and the deck's centre line level at 950 mm over `rear-arch-0`…`rear-arch-1`: departure 0.0 mm each |
| 3 | `.venv/bin/python -B tools/verify_parametric_glb.py <glb> --sidecar <sidecar> --output verify.json` | 0 | passed; 0 problems; smooth-region normal angle at most 1.2 × 10⁻⁶ ° on all three bodies; 0 back-facing triangles; free edges on declared boundaries and openings only |
| 4 | `.venv/bin/python -B tools/parametric_deviation_bound.py <sidecar> --glb <glb> --output bound.json` (424.9 s) | 0 | passed; largest bound 0.9227 mm (front body), 0.8265 mm (rear body), 0.7349 mm (cabin), against 1.0 mm; every observed maximum within its bound |
| 5 | `/opt/homebrew/opt/node@22/bin/node docs/engineering/stage2-geometry-c277/checks/verify_three.mjs <glb>`, run with the existing npm tools of the scope's check worktree as its working directory (nothing installed) | 0 | Khronos validator 2.0.0-dev.3.10: 0 errors, 0 warnings, 0 infos, 0 hints; Three.js r180 loads 14 meshes, every one with normals; body extents x ±0.9, y 0.14–1.5, z 0–4.4 m |
| 6 | `.venv/bin/python -B -m unittest discover -s tests -p test_parametric_section_option.py` | 0 | 15 tests OK |
| 7 | `.venv/bin/python -B -m unittest tests.test_parametric_shape_check tests.test_parametric_body_dimensions` | 1 | 26 tests OK; one loader error only because `test_parametric_section_option` was named without `-s tests` (its helper module is not importable that way); run 6 covers it |
| 8 | `.venv/bin/python -B ../../OntoKin-local/c280/review/controlled_render.py` (pinned Blender 5.2.5, the scope's `checks/readiness_views.render` unchanged, judged framing) | 0 | judged bundle again: GLB, views sheet and highlight sheet byte-identical to the record; quality 23 × 23 (revision `5f301535…`) and no-cabin (revision `4f557c28…`) variants for the hood-line test |
| 9 | `shasum -a 256 OntoKin-local/c280/archive/c280-sessions.tar.gz` | 0 | `f4006e61…a4d`, equal to `SESSIONS.json` |

Units and frames, measured from the rebuilt GLB: envelope 4.400000 × 1.800000 × 1.500000 m, lowest point
0.140000 m (E1); wheel nodes at x ±0.775 m, hub height 0.31595 m, stations 3.55 m and 0.85 m (T3).

**Differences from the author's records.** None in any number: the shape rows and their measured values,
the largest bound (0.922736 mm), the normal results and the Khronos counts equal `SHELL-CHECKS.json`.

**Declaration audit** (the scope's `shell_declaration.py` against REQUIREMENTS.md and the source): the
envelope, the roof's level runs (cabin and rear body over `rear-arch-4`…`rear-joint`), the at-most rows,
the floor runs, the arches (axle positions, crown 30 mm, minimum 20 mm, from the judged values), the
regions (each interior section of each body in exactly one region) and the closure regions with their
half gap 0.125 mm agree with the tolerance table and the committed source. Gaps: no E2 row declares the
hood's or the deck's level run (the reviewer's probes, run 2, pass); `judged_checks.py` passes the front
body's gap for both closures (equal here). Both are advisory (A4, A9).

## Why B2 fails

Each arch is built from five sections at ±72°, ±45° and 0° about the axle (`ARCH_ANGLES` in
`checks/shell_source.py`, the same as C279's `checks/body_source.py`); the `arch` knot lies on the circle
of radius R + c (R the tire's radius, c the crown clearance), and below the ±72° knots the opening's edge
runs down to the floor at the stations ±sin 72°·(R + c). The nearest point to the axle is on that edge at
hub height, so the smallest clearance is

    sin 72° · (R + c) − R = 0.9511 · (315.95 + c) − 315.95  [mm]

It is 13.07 mm at c = 30 mm, 27.33 mm at 45 mm and 41.6 mm at 60 mm (the readiness configurations). The
declared minimum of 20 mm holds only for c ≥ 37.3 mm. Nothing in the source relates
`arch_minimum_clearance` to the geometry (it is a named dimension read by B2 only), the interface accepted
the model's edit to 30 mm with no diagnostic, and the readiness gate tested 45 and 60 mm only. The model's
edit was a supported correction justified by what it saw; the shell it produced breaks a declared shape
condition. This is a constraint of the prepared component's arch construction, expressible in the present
representation (for example arch stations below ±72°, or a declared relation bounding c); it is not
evidence of a missing geometry capability (REQ-036).

## The six checks: the reviewer's verdicts

| Check | Verdict | Evidence |
| --- | --- | --- |
| 1 Proportions and recognition | **pass** | Views read as an original compact three-box saloon (VIEW-NOTES); E1 exact to 1 µm; T3 wheel nodes at the declared track, hub height and stations |
| 2 Surface quality | **pass** | E2 11/11; O1 10/10 (smallest ratio 1.0 against 0.5); O2 7/7 (smallest 0.596 against 0.5); T8/T9: smooth max 1.2 × 10⁻⁶ °, no back-facing triangles; highlight views: no undeclared kink, step or wave. Advisory notes A3, A5, A6 |
| 3 Boundaries and openings | **fail** | **B2 fails at both arches: 13.068 mm against the declared minimum 20 mm.** B1, S1, G1 (largest departure 0.005 mm against 0.01 mm), G2 (0.0° against 0.01°), the closing spans' self-intersection and the free-boundary check pass; the views show real openings and no undeclared crease, and the arch legs visibly close to the tires |
| 4 Model control | **pass** | Every action an adapter tool call, no interventions (SESSIONS.json; the store copy holds only the six accepted edits in a linear chain); the two declared edits change what they declare (VIEW-NOTES pairs; store values 2.7 m and 1.5 m, overhangs unchanged); refusals in session 3 recovered |
| 5 Geometry and delivery | **fail** | Delivery passes in full: fresh, repeatable and byte-identical to the store; structure, normals, bound 0.923 mm, Khronos 0/0, units, frames. The rubric names the shape evaluation as evidence of this check, and it fails on the same B2 rows; no delivery defect was found |
| 6 Destination evidence | **pass** | Image and GLB SHA-256s equal DESTINATIONS.json/OUTPUTS.json; Unreal 5.8.4 editor pin matches C278; extents 4.4/1.8/1.5/0.14 m exact; mirrored control fails as it should; identity and material factors equal. Reviewer did not rerun Unreal or the web viewer (not permitted); advisory A7 on the Unreal renders |

**Result under the rubric: the shell gate fails. Failed kind: shape control.** One declared shape
condition (B2) is not kept by the shell at its judged revision. It is not public construction (every call
worked and the model's correction was accepted and supported), not preservation, performance or delivery
(each of their checks passes). This is C279's kind again, so REQ-035's disposition for a second
shape-control failure applies: the constraint above is the concrete report, and repeating sessions would
not resolve it.

## Requirement verdicts

**Not met:** REQ-014 (B2, an existing tolerance row, fails on the corrected geometry at the judged
revision), REQ-019 (the clearance criterion fails at the corrected revision and at both edited revisions).
**Open:** REQ-034 (until the findings below are answered), REQ-036's reporting clause (until the decision
record), and the outcomes of REQ-035, 037, 039, 040.

| Req. | Verdict | Evidence |
| --- | --- | --- |
| 001 | met | own task record, scope directory and evidence; opening commits `54d37e60`…`86b6f830` on main |
| 002 | met | OWNER-DECISIONS.md asks none of the four decisions |
| 003 | met | commit order follows the six steps (baseline 16:44, rows 16:57, declarations 17:00, product 17:45, shell 18:04–19:50, sessions 20:01, judged delivery 20:12–20:33), one day |
| 004 | met | BASELINE.json identical to C279's record; the candidate changes nothing under `stage3-first-shell-c279/` |
| 005 | met | BYTE-IDENTITY.json: nine projects, GLB, sidecar and revision identical; reviewer's tests 6 and 7 pass |
| 006 | met | `752ebe6b` (declarations) and `7a4e4819` (rows) precede `c52e4e44` (product code) |
| 007 | met | focused cases pass (FOCUSED-CASES.json); judged shell T8 1.2 × 10⁻⁶ °, O1/O2 pass; the reviewer did not re-derive the rule |
| 008 | met | sidecar contract 0.4; the base deviation bound and shape check refuse a 0.4 sidecar (CONTRACT-REFUSAL.json); the GLB verifier does not read the contract, as recorded |
| 009 | met | O1/O2 reject C279's five sections (CHECK-CONTROLS.json) and pass on the candidate (run 1); tolerance fixed at `7a4e4819` before the shell; advisory A2 on the regions' timing |
| 010 | met | G2 0.0°, self-intersection pass; no centre ridge in the views |
| 011 | met | `nose-closure`, `tail-closure` named in source and sidecar; G1 and G2 cover both |
| 012 | met | focused cases at `c52e4e44` before the shell at `b89fe7b2` |
| 013 | met | bound 0.9227 mm ≤ 1.0 mm (run 4); its derivation for the new joints was not audited by the reviewer |
| 014 | **not met** | B2 fails at the judged revision (it passed at the readiness configurations) |
| 015 | met | NONCAR-CHECK.json at clean `99d1a8c7`; SECTION-OPTION-COVER.json |
| 016 | met | `examples/authoring/corrected-shell-engineering/`, recorded as host preparation |
| 017 | met | rear joint at rear axle + arch radius + 120 mm, behind the arch's last station; arch not truncated; greenhouse carried over the rear body with ownership revised together |
| 018 | met | named targets; wheelbase 2.6 → 2.7 m with overhangs 0.85 m fixed; height 1.45 → 1.5 m |
| 019 | **not met** | B2 13.068 mm < 20 mm at `56ba7910`, `61d7c8e6`, `81923f59`; arch centres and T3 pass |
| 020 | met | eight configurations at 45 and 60 mm (SHELL-CONFIGURATIONS.json); the judged 30 mm lies outside them (A8) |
| 021 | met | READINESS second record `a328780f` (19:50) before session 1 (02:51Z = 19:51) |
| 022 | met | starting revision `ec9939b5` holds no body; the model added all three |
| 023 | met | `claude-opus-5-5`, medium, 2.1.332; 3 sessions, ledger 6 of 8; calls 34/80, 34/40, 17/40; times within |
| 024 | met | discovery, inspection, three `instantiate`, preview, correction justified by the image, two edits with previews, invalid edit and stale refusal each followed by recovery |
| 025 | met | no interventions; store copy holds only the model's six accepted edits |
| 026 | met | limits unchanged; no interface redesign in the diff |
| 027 | met | 977,930 of 4,000,000 units, 563,564 of 2,000,000 triangles; no limit changed in `ontokin/` or `tools/`; the 103-part repair's coverage not re-checked by the reviewer |
| 028 | met as recorded | MEASURES.json; not audited |
| 029 | met | the rebuild above |
| 030 | met | Blender, web, Unreal in that order (DESTINATIONS.json); images verified by hash and read |
| 031 | met | editor SHA-256 equals C278's pin; no physics |
| 032 | met | views bound to revisions and GLBs, framing kept; the hood line's cause established by the reviewer (VIEW-NOTES) |
| 033 | met as a rule | the rubric is C279's with additions only; its pass condition is not satisfied (checks 3 and 5) |
| 034 | open | this review; mandatory finding M1 to be answered |
| 036 | met so far | native geometry only; the B2 failure is not a missing capability; the reporting clause awaits the decision record |
| 038 | met in part | archive on the external disk verified (run 9); the internal-disk copy was not checked by the reviewer |
| 041 | met, with A3 | no overclaim found; one inaccurate visual statement (A3) |
| 042 | met | no deferred work in the diff; C279's plan tracker untouched |

Seen of the others at `d0493d51`: REQ-035, no outcome recorded yet (no decision record in the scope);
REQ-037, the deliverables are partly present (no report or decision yet); REQ-039, STATUS's stale
sentence corrected on main at `86b6f830`, closing summaries not yet written; REQ-040, a routine-driver log
exists outside Git (`checks-driver-a10185f5.log`), integration not yet done.

## Findings

**M1 — mandatory.** `evidence/SHELL-CHECKS.json` (rows B2), source `examples/authoring/corrected-shell/main.ok`
(arch sections from `checks/shell_source.py`, `ARCH_ANGLES`). The judged shell's arches keep 13.068 mm
where 20 mm is declared, at both arches; check 3 fails and so the gate cannot pass. The construction keeps
the minimum only for crown clearance ≥ 37.3 mm, the source does not relate `arch_minimum_clearance` to the
geometry, and the readiness gate did not test the accepted range below 45 mm. **To close:** record the
gate as failed, kind shape control, with this constraint as REQ-035's report, without changing a row,
tolerance or the judged revision. A passing gate would need a new candidate whose arch keeps the declared
minimum over every crown clearance the prepared project accepts, judged afresh; whether to attempt one is
the owner's decision.

**Advisory.**

- **A1** `evidence/SHELL-CHECKS.json`: `tree_clean: false` at `e1a5dcc7`. Name the uncommitted files, or
  cite this review's clean rebuild at `d0493d51`, which reproduces every hash.
- **A2** `docs/workflow/tasks/C280/REQUIREMENTS.md` (dated entry, TASK-018 to TASK-020): the regions were
  entered after exploratory runs had judged the shell, and the second form's rear window and deck moved
  (`rear-arch-1` from rear window to deck) after its first set failed O2. The committed regions follow the
  committed geometry (the deck is level over `rear-arch-0`…`rear-arch-1`, run 2) and the tolerance was
  fixed beforehand, but the record should say plainly that the region assignment changed with the source.
- **A3** `evidence/VISUAL-ASSESSMENT.md`: "the ring between tire and arch is thin and even" is not what
  the views show at 30 mm; the ring narrows at the legs (13 mm against 30 mm at the crown). Correct the
  sentence.
- **A4** `checks/shell_declaration.py`: no E2 row for the hood's level run at 860 mm or the deck's at
  950 mm, though both are level by construction. Consider declaring them in a later scope (they pass).
- **A5** `evidence/VISUAL-ASSESSMENT.md` and `tools/parametric_shape_check.py` (O2): the hood's centre line
  bends from about 16° to 0° within the last 40 mm before `front-arch-0` (VIEW-NOTES), visible as a double
  line in the highlight view. The assessment does not mention it, and O2 passes trivially there because the
  span ends with a zero tangent. Record it as a declared, visible feature.
- **A6** `evidence/VISUAL-ASSESSMENT.md`: the hood line near the cowl is, by the reviewer's controlled
  renders, a reflection of the cabin in the polished hood (it disappears with the cabin removed and stays at
  23 × 23), not the edge of an environment band. Both readings say it is not a surface feature; the record
  should cite the established cause.
- **A7** `evidence/DESTINATIONS.json`/the assessment's "Unreal shows the same shell": the Unreal rear view
  has short diagonal bright streaks and faint vertical banding on the end faces, and dark wheels, which the
  Blender views lack. Cause not established; the body's vertex normals point into the body with
  double-sided materials (as in C279's GLB), one possibility. Describe what the renders show.
- **A8** `READINESS.md`: the gate's "pass" covers crown clearance 45 and 60 mm only, while the prepared
  project accepts any value above the minimum. State that limit where the gate's result is cited.
- **A9** `checks/judged_checks.py`: uses `front_body.closure_gap` for both closures; correct only while
  the two are equal (they are here).
- **A10** the plan's TASK-044 targets `evidence/review/`; this review is in `evidence/review-checkpoint/`
  as instructed. Align the tracker.
- **A11** the small closed contour on the rear greenhouse side over the rear axle (VIEW-NOTES) is noted;
  its cause is not established.

## Agreement and disagreement with the author

The reviewer agrees with the author's verdicts on all six checks (1, 2, 4, 6 pass; 3 and 5 fail on B2)
and with the gate's failure. It disagrees on three readings of the views (A3, A5, A6) and on the
completeness of the destination description (A7); none changes a verdict.
