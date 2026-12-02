# C279: independent review of the first-shell checkpoint candidate (REQ-033)

## Reviewer, candidate and context

- **Reviewer.** A fresh-context subagent started from the Director's Claude Code session, model
  `claude-opus-5-5` (Opus 5.5, as the harness states it). I wrote none of the candidate.
- **Inspected commit.** `180748f4e46e1dcda3305aa1f6f8176d4b5f87e0` on `work/c279-first-shell`, in the
  clean detached checkout `/Volumes/P-SSD/Omegapy/OntoKin-worktrees/c279-review-checkpoint` (verified:
  `git rev-parse HEAD`, clean `git status`). No file of that checkout was changed. Nothing was
  committed or pushed.
- **Date.** 2026-12-01 (America/Denver), about 18:33 to 18:50.
- **Context I received.** The Director's assignment message. The harness also loaded the
  repository's `CLAUDE.md`/`AGENTS.md`, a git-status snapshot of the main checkout, and **the owner's
  private auto-memory index** (`MEMORY.md`, four one-line entries: Downloads reads can stall,
  proportionate merges, invocation text in session records, act on owner GUI steps). I saw that
  index; none of it bears on this review except the owner's preference for proportionate process,
  which I kept in mind when classifying findings.
- **Order of work.** I viewed the images and wrote `VIEW-NOTES.md` (next to this file) before reading
  `VISUAL-ASSESSMENT.md`, `VIEW-MEASURES.json`, `REPORT.md` and `FIRST-SHELL-DECISION.md`. Before that
  I had read only `RUBRIC.md` and `judged-1/RESULTS.json` (for file names and framing bindings).

### What I could not check

- The web glTF view: I did not load the shell into `examples/visual/viewer.html` (no file-upload
  path in my tools without touching another checkout). See finding M3.
- I did not re-run the Unreal import; I read its run record and renders and verified that the
  committed `unreal/import_shell.py` has the SHA-256 the run recorded (`d883298e…`).
- I did not run the routine driver (`tools/check_local.py --full`), as instructed; its result is
  pending in `evidence/CHECKS.json`.
- The repair (REQ-004 to REQ-008) was reviewed separately under REQ-007; I read its records but
  re-ran none of its cases.
- The second copy of the session archive ("Mac internal disk") — I verified only the
  `OntoKin-local/c279/archive` copy (`6ca1d2d7…d109f9f`, matches SESSIONS.json).
- REQ-001's startup report to the owner (conversation, not a file).

## What I ran (outputs under `/Volumes/P-SSD/Omegapy/OntoKin-local/c279/review-checkpoint/`)

| Check | Command / script | Result |
| --- | --- | --- |
| Fresh build from accepted source | `scripts/rebuild_and_check.py`: `AuthoringInterface.create_project(tmp, "car", evidence/judged-bundle.json, outputs=…, call_timeout=600)`, then `artifact` glb/semantic and `inspect` of the nine named dimensions | accepted revision `sha256:c48a2aaa…3934`; GLB `1e936bc1…7d3d` (15,400,040 B) and sidecar `44ce6c54…d03d` — **byte-identical** to judged-1, SHELL-CHECKS.json, OUTPUTS.json, DESTINATIONS.json; sidecar names the GLB; build 14.2 s |
| Shape (E1, E2, B1, B2, S1) | `tools/parametric_shape_check.py` with `checks/shell_declaration.py` and the revision's dimensions | 31 rows, all pass; equal to judged-1 row for row (arch crown clearance 60 mm, least clearance 40.9 mm ≥ 20 mm) |
| Deviation bound (T2) | `tools/parametric_deviation_bound.py` `judge(sidecar, glb)` | pass; **largest bound 0.963 mm** (front body), cabin 0.890, rear 0.928; largest observation 0.361 mm |
| GLB structure, free edges | `tools/verify_parametric_glb.py` `check` | pass; free edges 1,218 / 1,972 / 1,972 on the body (declared boundaries and openings) |
| Normals (T8, T9) | `verify_parametric_glb.check_normals` | pass; smooth max 1.2e-6°, no back-facing corner; tire sharp min 54.5° |
| Khronos + Three.js | `node@22 docs/engineering/stage2-geometry-c277/checks/verify_three.mjs shell.glb` (cwd `tools/`) | 0 errors, 0 warnings; Three r180; clay 0.62/0.60/0.57, metalness 0, roughness 0.55, two-sided |
| Wheel placement (T3) | node translations read from my GLB | front axle z 3.55, rear 0.85 (wheelbase 2.70 m), x ±0.775 (tracks 1.55 m), hub 0.31595 m |
| View measures | `checks/view_measures.py` on my GLB/sidecar and `judged.png` | every key equal to evidence/VIEW-MEASURES.json (ridge 14.52° / 14.50°; shading steps 3.81 / 2.08; five forced-zero sections) |
| Centre-line crease, own script | `scripts/centre_crease.py` (uses the checker's GLB reader) | the two halves' normals at the nose and tail end sections differ (example vertex: n = (−0.142, 0, −0.990), i.e. ~16° between halves); across the top-centre mirror boundary the halves' normals agree within 1e-6° |
| Byte identity of existing sources at the final candidate | `checks/byte_identity.py --checkout .` at `180748f4` | all six examples (curved panel, design targets, instrument housing, material set, 103-part assembly, wheel/tire) equal the hashes in BYTE-IDENTITY.json, i.e. after the memo change `0c801cc1` too |
| Preservation | `checks/preservation.py --base dfe923ca` | every section equal to PRESERVATION.json (only `candidate`/`command` differ); no C253–C278 record changed; no tracked binary output |
| Focused tests | `TMPDIR=… .venv/bin/python -B -m unittest discover -s tests -p "test_parametric_*.py"` | **108 tests, OK** (122 s). (A first attempt naming modules from the repository root failed to import two test modules' local helpers; that was my invocation, not the code.) |
| Session records | adapter logs, `stream.jsonl`, SESSION-RECORD.json, VERIFY.json of s1–s3 against ACCOUNT.md and SESSIONS.json | see "Session records" below |
| Repository history | `git log`, `git diff --stat ae5105fd 180748f4 -- ontokin tools tests examples` (empty) | see A1 |

## My notes from the views (step 1, summary; full notes in VIEW-NOTES.md)

- **judged.png.** Whole shell in all four views, four wheel references in place. A clay three-box
  form that reads as a car, but with a deck as long as the hood and a short raised cabin: it reads
  closer to a pickup / coupé utility than to a compact car with a short deck. A vertical shading line
  and a V-shaped lower edge on the front and rear faces (a centre-line crease, nose and tail pointed
  in plan). Wavy hood line near the nose and an up-turned lip at the nose and tail tips in the side
  view; a knee at the windshield base above the cowl. Arches are real openings, tire visible
  through them. Clay opaque; chrome hubs and black tires.
- **Highlight-line view.** Even bands on roof, deck, hood middle and sides. Disturbed / bunched
  bands at the windshield base and the nose and tail tips; bands break at the cowl and rear joint
  (declared panel joints) and at the arches (openings). An isolated curved line crosses the hood near
  the cowl in both three-quarter views (see A7).
- **Pairs.** Same camera within each pair (camera hashes equal; highlight pairs too). Correction:
  arch legs move outward; also the windshield and rear-window outlines shift slightly (see A3).
  Wheelbase: front axle and nose move forward together, rear unchanged, cabin stretched. Height:
  only the cabin's upper outline rises. Front and rear views unchanged in the correction and
  wheelbase pairs (0 changed pixels).
- **Unreal renders.** Whole shell imported upright; the same centre-line crease on front and rear
  faces; wheels dark against the black environment; no unexpected openings.

## My verdicts on the six rubric checks

| # | Check | My verdict | Reasons and evidence |
| --- | --- | --- | --- |
| 1 | Proportions and recognition | **fail** | Numerically right: E1 at 0.0 mm (my run), T3 0.0 mm (my wheel-node reading). In the views it reads as a car but not consistently as a compact passenger car: deck and hood are both 1,346 mm at the judged revision (rear body 0–1.346 m, front body 3.054–4.4 m), the cabin is short with a roof level over ~376 mm (stations 2.029–2.405 m). The model itself wrote "looks rather like a pickup" (session 1) and "more like a pickup or coupé than a compact car" (session 2) — verified in the event streams. The rubric's "short deck in the compact car's proportions" is not met. |
| 2 | Surface quality | **fail** | Undeclared steps/waves in smooth regions: the nose and tail outline steps and lips, the windshield-base knee, bunched highlight bands. VIEW-MEASURES (reproduced exactly) ties five of them to sections whose vertical across factor is forced to zero while the top line slopes (`windshield-low` chord −1.165 vs silhouette −0.083, etc.). E2 and T8 pass and cannot see this. |
| 3 | Boundaries and openings | **fail** | Arches are genuine openings (no triangles inside, free edges on named curves, B2 at three revisions; tire visible). B1 is exact at cowl and rear joint (declared panel joints). But a shading step and an undeclared ridge run down the centre line of the nose and the tail (14.5° by view_measures, reproduced; my own script agrees on the order of 15°). The sidecar declares the mirror joins smooth and the closing ends are only declared as boundaries, so this crease is neither declared nor named. |
| 4 | Model control | **pass** | Every action of the model was an adapter tool call (client built-in tools empty, MCP only); construction by three `instantiate` calls bound to `car.*`; a correction chosen from the preview (code SLEF quoted from the image); the two declared edits; store readings show the declared changes and preserve the rest (VERIFY.json: correction 3 nodes changed, wheelbase 8, height 1). The pairs share one framing and show the declared changes. (Record defects of the account are findings M2, M4, not a control failure.) |
| 5 | Geometry and delivery | **pass** | My fresh build from the committed accepted source is byte-identical to the recorded delivery; sidecar names revision and GLB; shape, bound (≤ 0.963 mm), structure, normals, Khronos/Three.js all pass on my build; SHELL-CHECKS.json records the same at the two edited revisions with repeatable deliveries. |
| 6 | Destination evidence | **fail (incomplete evidence, not a destination failure)** | Blender: import check passed for every view (0.0 m). Unreal: one import by C278's route with the pinned editor; extents 4.4 × 1.8 × 1.5 m, lowest 0.14 m; mirrored control fails (8 not found); 11/11 parts found by identity; material factors equal. **Web:** only the Khronos validator and the Three.js *loader* ran (`verify_three.mjs`); the shell was never loaded in the repository's offline viewer (`examples/visual/viewer.html`) and no visible differences from Blender were reported, which RH3's passing evidence ("checked in … the web viewer") and REQ-030's web line require, and which C277 did (MATERIAL-SET.json, "the web viewer's screenshot after Fit"). See M3. |

My verdicts agree with the Director's on checks 1 to 5. On check 6 I differ only on the web part.
The shell gate result does not change: with checks 1 to 3 failing, **the gate fails**, and the
failed kind the Director names, **shape control**, follows from the evidence: every view defect
traces to the host-written components (closing ends, cabin stations) and the section rule of
specification 4.6, none to the model's tool use, preservation, performance or delivery.

## Session records against the account

Checked tool by tool (adapter logs vs ACCOUNT.md tables): tool names, result bytes, durations and
accepted/refused outcomes match for all 37 + 40 + 14 calls. Start revisions, accepted revisions
(`d67586d1`, `4d419fcf`, `c522ddd7`, `60df9644`; `3f558941`, `c48a2aaa`; second client `5b7e402b`,
`d00c56f1`, `7279eb89`), the model and client versions, empty interventions, `stopped_by: null`,
session codes, and all quoted sentences of the model are as the account states. Refusals:
`OKL-E-UNIT` naming `5b7e402b`, `OKL-E-REVISION` naming `d00c56f1`, store unchanged after each
(VERIFY.json). No home path, email or account identifier in the committed records (grep).
Differences are findings M2 and M4 (a, d) and advisory A6.

## Requirements REQ-001 to REQ-041

| REQ | Verdict | Evidence / reason |
| --- | --- | --- |
| 001 | met (record) | task.json `execution_mode: local`, base `dfe923ca`; REQUIREMENTS.md reconciliation. Startup report itself not checked |
| 002 | met | REQUIREMENTS.md table; OWNER-DECISIONS.md asks none of the four |
| 003 | met so far | repair merged `ddfe6631` before session 1 (`301d5359`, 00:15:23Z; session 00:15:32Z); step 2 settled first; one working day |
| 004–008 | met (on record; separate repair review) | EDIT-COUNTS, IDENTITY-CASES, PROTOCOL-CASES, ROUTE-COMPARISON, review-repair/; not re-run by me |
| 009 | met | BODY-SECTION.md settlement; body-section regeneration byte-identical (REGENERATE.json) |
| 010 | met | tolerance table at `b524b1d2` before geometry; independent evaluation |
| 011 | met | E1/E2 at 0.0 at four dimension sets; control with C277 panel; the forced-level steps are not an overshoot (they are judged under 014 / check 2) |
| 012 | met | COMPATIBILITY.md; my byte-identity run at `180748f4` equals the base hashes for all six existing examples |
| 013 | met | B2 (my run), free edges on named curves, failing axle control (WHEEL-ARCH.json); views |
| 014 | **not met** | agree with the audit: the undeclared centre-line ridge at the closing ends; no check covers that place |
| 015 | met | `dependencies = []`, no Boolean, no Manifold/OpenCASCADE |
| 016 | met | dimensions.ok; derived values; my inspect of nine dimensions |
| 017 | met | PREPARED-PROJECT.md, REPORT host/model table |
| 018 | met | three `instantiate` calls; no source change outside tool calls (VERIFY.json) |
| 019 | met | no operation added; help within bound |
| 020 | met | existing Wheel/Tire; T3 0.0 (my reading) |
| 021 | met | EDITS.md before session 1; store readings; 15 mm difference disclosed |
| 022 | met | sessions 1 and 3, as the account says (verified in streams) |
| 023 | **not met as recorded** | the account omits five failed tool calls and their follow-ups (M2) and misstates the repository revision of sessions 2 and 3 (M4a). Met once corrected |
| 024 | met | NONCAR-CHECK.json; housing bytes equal base (my run) |
| 025 | met, with gaps (A5) | MEASURES.json; REPORT omits per-action tessellation units and per-edit round trips, and the bound's four refusals (M2) |
| 026 | met | fixed views from delivered GLB; highlight binding names revision, GLB, camera, pattern, renderer; control in HIGHLIGHT-CONTROL.json; stale tests |
| 027 | met | camera hashes equal within each pair, highlight pairs too |
| 028 | met | RUBRIC.md unchanged since `301d5359`; check-by-check verdicts |
| 029 | met in substance; record wrong (M1) | my fresh build and checks; the stated "at most 0.890 mm" is wrong |
| 030 | **not met** (web line) | Blender and Unreal lines met; the web viewer was not used and no visible differences reported (M3) |
| 031 | met | clay factors, opaque, no glazing/lamp/texture |
| 032 | met | editor SHA-256 = C278 pin; no physics case or value |
| 033 | open | this review; mandatory findings to be closed and re-reviewed |
| 034 | open | decision record awaits this review; its stated result follows from the evidence |
| 035 | met | identifiers listed; no ceiling change; identities by name, not index |
| 036 | not yet due | checkpoint driver pending in CHECKS.json |
| 037 | not yet due | integration/closing |
| 038 | partly met | #296 reconciled; refresh due at closing |
| 039 | met | no claim of advantage, support, exactness, completeness or stage 3 pass found |
| 040 | **not met as recorded** | failures list omits the five failed tool calls (M2); otherwise met (manifest, archive hash verified, regeneration). See A2 |
| 041 | met | PRESERVATION.json reproduced |

## Findings

### Mandatory (correct before integration, or the owner decides)

**M1. Wrong largest deviation bound.** `FIRST-SHELL-DECISION.md:40`, `REPORT.md:124` and
`REQUIREMENTS-AUDIT.md:46` say the deviation bound is "at most 0.890 mm". DEVIATION-BOUNDS.json (all
three revisions) and my own run give a largest bound of **0.963 mm** (`car.front_body`, 0.9629 mm;
0.890 mm is the cabin's at the judged revision). Correction: "at most 0.963 mm (front body) against
1.0 mm".

**M2. Failed tool calls missing from the account and the failure list.** Five calls returned
`is_error: true` (adapter logs; SESSIONS.json carries the flag) but ACCOUNT.md shows them with an
empty outcome and the prose says nothing of them; REPORT.md:278 says only "None failed or was
interrupted" for the sessions, and REPORT.md:204 says every result is within the 16,384-byte bound
without saying the bound refused four requests. REQ-023 asks for "every failure, refusal and
repeated call with what the model did next"; REQ-040 for every failure. The calls:
- session 1, call 12 (`ACCOUNT.md:82`): `inspect` of all objects' identity, `result_too_large`
  (35,117 B against 16,384); next, an `inspect` of `car` alone, which succeeded;
- session 2, calls 5 and 6 (`ACCOUNT.md:157–158`): `result_too_large` (26,135 B, then 34,607 B for
  `car` with identity and values); next, the same object inspect with `limit: 4`, which succeeded;
- session 3, call 4 (`ACCOUNT.md:225`): `OKA-E-REQUEST`, "fields requires distinct supported field
  groups"; next, `help` on `inspect`; call 6 (`ACCOUNT.md:227`): `result_too_large` (34,618 B);
  next, `inspect` of `car` with identity only, which succeeded.
Correction: mark each as refused in the tables with its code and what followed, add them to
REPORT's failure list (as tool-call refusals, sessions themselves did not fail) and to the measures
paragraph.

**M3. REQ-030's web line and check 6 are marked met without the web-viewer evidence.**
`REQUIREMENTS-AUDIT.md:47` (030 "met") and `FIRST-SHELL-DECISION.md:41` (check 6 "pass", "In the
web view, no error was reported"). Only `verify_three.mjs` ran (validator and loader, no image);
REPORT.md:173 itself says no visible difference was judged. REQ-030 requires the GLB to load "in the
repository's offline Three.js viewer" with "the differences from the Blender views that a reviewer
can see … reported"; C277 did this with `examples/visual/viewer.html`. Correction (cheap): load the
judged GLB in the offline viewer, keep a screenshot after Fit outside Git with its hash, report the
visible differences; or record REQ-030's web line as not met and check 6 as incomplete. Either way
the gate result is unchanged.

**M4. Factual errors in the records.**
- (a) `ACCOUNT.md:18` "Each session ran at `301d5359`" and `REPORT.md:94` "at `301d5359`": sessions 2
  and 3 record `repository_revision 7a807f9d` (SESSION-RECORD.json, SESSIONS.json). `7a807f9d`
  changes only `docs/workflow/tasks/C279/SESSION.md`, so the code is the same; say so.
- (b) `evidence/VISUAL-ASSESSMENT.md:46` "described its own preview twice in session 1": the
  event streams show it once in session 1 and once in session 2 (REPORT and DECISION have it right).
- (c) `evidence/VISUAL-ASSESSMENT.md:42` "the front body runs 3,070 to 4,400 mm" and `REPORT.md:144`
  "(1,346 mm against 1,330 mm)": at the judged revision (arch crown clearance 60 mm) the front body
  runs 3,054.05 to 4,400 mm, so hood and deck are both 1,346 mm. The 3,070/1,330 values belong to the
  45 mm clearance.
- (d) `evidence/SESSIONS.json` (lines 533, 1667, 2786), `edits_by_the_model`: for session 2 it lists
  session 1's edits too, and for session 3 it lists all earlier edits and the scripted second
  client's `second-client-1` as edits "by the model". Rename the field (e.g. `edits_in_store`) with a
  per-edit `by` (`model`, session number, or `second client`), or filter to the session's own edits.

### Advisory

- **A1. Code revision of the judged runs.** judged-1/RESULTS.json `revision`, VIEWS.json,
  SHELL-CHECKS.json and DEVIATION-BOUNDS.json name `ae5105fd`, but `checks/judge_delivery.py`,
  `checks/shell_checks.py` and the Unreal scripts were first committed in `04bfdbf8`/`09aefcc7`: the
  runs used uncommitted scope scripts. Product code (`ontokin`, `tools`, `tests`, `examples`) is
  unchanged from `ae5105fd` to `180748f4` (empty diff), the Unreal script's hash matches, and my
  rebuild reproduces every result, so nothing changes; state "ae5105fd plus the scope scripts later
  committed in 04bfdbf8/09aefcc7" or record the scripts' hashes.
- **A2. Manifest code revisions.** OUTPUTS.json has `code_revision: null` for four of nine runs
  (shell, unreal, noncar-2, body-section), while REPORT.md:225 says every output is listed with its
  code revision. Fill them or say "not recorded".
- **A3. Correction pair.** `VISUAL-ASSESSMENT.md:89` "The body's outline … otherwise unchanged": the
  difference image shows the windshield and rear-window outlines moving too, because the cowl and the
  rear joint are `axle ∓ (arch_radius + 120 mm)`: each moved 15 mm and the cabin is 30 mm shorter.
  It is a declared dependency, so name it rather than "nothing else changes".
- **A4. Check gaps.** No numerical check covers normal continuity across the centre plane at the
  closing ends, and E2/T8 cannot see forced-level steps; the decision already recommends both. I
  agree they belong in the correction scope's tolerance table before its geometry.
- **A5. Measures.** REPORT's measures give operations but not the tessellation units per action
  (MEASURES.json: 0.93 to 3.63 M per `instantiate`, 4.30 M for the wheelbase edit summed over four
  compilations) nor the limit they are compared with (per compilation), nor round trips per edit
  (session 2 holds both edits). REQ-025 asks for both.
- **A6. Session 2 at its ceiling.** It used exactly 40 of 40 tool calls (the launcher stops at the
  41st). "None was stopped by a limit" is true; add that the ceiling was reached.
- **A7. Hood line in the highlight view.** An isolated curved line crosses the hood near the cowl in
  both three-quarter highlight views; VISUAL-ASSESSMENT does not mention it. Name it (probably the
  band boundary over the forced-level `windshield-low`/cowl region) or explain it.
- **A8. REQ-012 evidence date.** BYTE-IDENTITY.json was taken at `a47d5e99`, before the memo change
  `0c801cc1`. My run at `180748f4` gives the same hashes; the record could cite a run at the final
  code.

## Overall verdict on the candidate as a record of the checkpoint

**Not accepted yet**, on mandatory findings M1 to M4. They are corrections of numbers, omissions and
one evidence step (M3), not of the decision: the Director's result — **the shell gate fails, the
failed kind is shape control** — follows from the evidence, and I reached the same failures of
checks 1, 2 and 3 independently from the views before reading the Director's assessment. The
delivery is sound and reproducible: my fresh build from the committed accepted source is
byte-identical and passes every numerical check. Once M1, M2 and M4 are corrected and M3 is either
done or recorded as not met, I expect to accept on re-review of the changed records.
