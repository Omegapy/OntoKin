# C279: audit of REQ-001 to REQ-041

The Director's audit of TASK-049, written on 2026-12-01 (America/Denver) at the candidate after
`09aefcc7`, against [TRD-20261201-B433CF40](../../../TRDs/trd_stage-3-first-body-shell-checkpoint_2026-12-01.md).

For each requirement it gives a verdict:

- **met**: each acceptance line that is due has its evidence;
- **not met**: a line is named as not met;
- **open**: the line falls due after this audit, in the review, the decision, the integration or
  the closing records.

An audit by the author finds what the author expects, so the independent reviewer reads it against
the files. Paths are relative to this directory unless they start at the repository root.

| REQ | Verdict | Evidence, or the line not met |
| --- | --- | --- |
| 001 Local mode after the owner's selection | met | `docs/workflow/tasks/C279/task.json` (`execution_mode: local`); SESSION.md; the owner's `/goal` selection under DEC-003 |
| 002 The four decisions used as resolved | met | OWNER-DECISIONS.md; no decision returned as a question. PRESERVATION.json: no record of C253 to C278 changed |
| 003 One bounded scope, four ordered steps, boxed | met so far | The repair was integrated (`ddfe6631`) before session 1 (`301d5359`). Step 2 was settled (BODY-SECTION.md) before assembly. The shell was judged before any detail. One working day used of three (`task.json` `time_tallies`). The decision closes the line (open) |
| 004 Edit and instantiate of the 103-part assembly under unchanged ceilings | met | evidence/EDIT-COUNTS.json: 77,760 and 78,022 operations under 100,000 and 30,000 ms. ROUTE-COMPARISON.json |
| 005 The gate keeps its protection; failure paths preserve | met | evidence/IDENTITY-CASES.json, PROTOCOL-CASES.json; IDENTITY-COMPARISON.md |
| 006 Reused identity data designed and verified | met | IDENTITY-COMPARISON.md; `tests/test_parametric_identity_comparison.py` |
| 007 The repair's own reviewed PR, integrated first | met | evidence/review-repair/; INTEGRATION.json (PR 307, `ddfe6631`, lease to `e499cdef`) |
| 008 A repair that needs a redesign is split | met | IDENTITY-COMPARISON.md: no cache redesign, store migration or route change; not split, with its reason |
| 009 The body section settles three subjects first | met | BODY-SECTION.md, settlement of 2026-12-01; `examples/authoring/body-section` |
| 010 Shape intent and mesh approximation judged apart; tolerances beforehand | met | `docs/workflow/tasks/C279/REQUIREMENTS.md` (table committed before the results); `tools/parametric_shape_check.py` evaluates without the product's tessellation; T2 on the independent bound |
| 011 The overshoot removed | met | Envelope rows at 2,600 and 2,700 mm and at 1,450 and 1,500 mm: BODY-SECTION-SHAPE.json, SHELL-CHECKS.json. Control: C277's panel departs by about 14 mm (`tests/test_parametric_shape_check.py`). Means: the bounded joint (COMPATIBILITY.md). Note: the bounded section rule causes the level steps that the views show. They are not an overshoot, and E2 holds |
| 012 Existing interpolation keeps its meaning; the option is versioned | met | BYTE-IDENTITY.json (six examples, the 103-part assembly among them); COMPATIBILITY.md; specification 4.6 committed before `a47d5e99`; `tools/parametric_deviation_bound.py` bounds bounded surfaces |
| 013 A real wheel arch follows the wheel | met | WHEEL-ARCH.json (with its failing control); SHELL-CHECKS.json B2 at three revisions; the views show the tires inside the arches |
| 014 Smooth transitions, sharp features, symmetry, boundaries checked | **not met in substance** | Every acceptance line's check passes (SHELL-CHECKS.json, BODY-SECTION-BOUNDARIES.json, with controls). But the requirement asks that smooth transitions be kept where intended, and the closing ends meet the centre plane at an undeclared ridge of about 14.5° (VIEW-MEASURES.json, VISUAL-ASSESSMENT.md). No check of the scope covers that place: the two halves do not share samples there, and the mirror boundary declared smooth lies elsewhere |
| 015 Native and restricted geometry; a limit leads to a recorded decision | met | `pyproject.toml` keeps `dependencies = []`; no Manifold, no OpenCASCADE, no Boolean. The steps and the ridge are consequences of a rule and a construction chosen in this scope, not a missing capability of the representation. No more detail was added |
| 016 Named dimensions with explicit relationships | met | `examples/authoring/compact-car-shell/dimensions.ok`; `tests/test_parametric_body_dimensions.py`; EDITS.md |
| 017 Minimal prepared project; what the host supplied is recorded | met | PREPARED-PROJECT.md; REPORT.md ("What the host supplied") |
| 018 The model assembles the shell through public tools | met | ACCOUNT.md, SESSIONS.json: three `instantiate` calls of the production adapter; no intervention |
| 019 The interface grows only by a needed operation | met | PREPARED-PROJECT.md: no operation added; `ontokin.author/0.2` kept; help texts within 1,024 bytes |
| 020 Wheel and tire components as dimensioned references | met | SHELL-CHECKS.json `wheels_T3` at three revisions (0.0 mm); the existing `Wheel` and `Tire`, unchanged |
| 021 Two observable edits with declared dependencies | met | EDITS.md (before session 1); ACCOUNT.md store readings; the pairs in VISUAL-ASSESSMENT.md. The 15 mm difference from EDITS.md's tables, caused by the model's correction, is disclosed |
| 022 A correction from the preview, an invalid edit and a stale refusal | met | ACCOUNT.md, sessions 1 and 3 |
| 023 The owner names the model; sessions are engineering evidence | met | OWNER-DECISIONS.md; ACCOUNT.md, which lists every failed tool call (five, added after review finding M2); the archive held in two places |
| 024 Non-car check on the instrument housing | met | evidence/NONCAR-CHECK.json at `04bfdbf8` |
| 025 Engineering measures | met | evidence/MEASURES.json; EDIT-COUNTS.json |
| 026 Fixed views and a real highlight-line view, bound | met | evidence/VIEWS.json; the highlight view and its control in HIGHLIGHT-CONTROL.json |
| 027 Pairs share their framing | met | VIEWS.json: each pair `fresh` / `kept` under one framing, the highlight pairs alike |
| 028 The rubric declared beforehand and applied | met | RUBRIC.md unchanged since `301d5359` (`git log`); evidence/VISUAL-ASSESSMENT.md records what is seen before the verdicts. The six verdicts are in FIRST-SHELL-DECISION.md (open) |
| 029 Fresh GLB and sidecar match and pass | met | SHELL-CHECKS.json, DEVIATION-BOUNDS.json (at most 0.963 mm, the front body), REGENERATE.json |
| 030 Destinations in order | met | evidence/DESTINATIONS.json: Blender; then the web (the validator with Three.js, and the shell loaded in the offline viewer `examples/visual/viewer.html` with its differences from Blender reported, added after review finding M3); then one Unreal import with the editor pin, extents, mirrored control, identity and material factors |
| 031 Existing opaque paint or neutral clay | met | Sidecar: clay 0.62/0.60/0.57, metallic 0, roughness 0.55; DESTINATIONS.json; no glazing, lamp or texture |
| 032 Unreal result carried forward; no physics | met | REPORT.md limits; PRESERVATION.json: no physical value added; the Unreal run includes no physics case and no capture |
| 033 Independent review of the exact candidate | met | evidence/review-checkpoint/REVIEW.md (`180748f4`, not accepted, M1 to M4), RESPONSE.md, REVIEW-2.md (`801c5019`, accepted); the CHECKS.json change is shown to the same reviewer |
| 034 One explicit first-shell result | met | FIRST-SHELL-DECISION.md: the shell gate fails, kind shape control, with both sets of six verdicts |
| 035 Invariants and ceilings hold; contracts versioned by compatibility | met | No ceiling changed (`git diff dfe923ca..HEAD -- ontokin`); COMPATIBILITY.md; the memo keeps every charge (`tests/test_parametric_tessellation_memo.py`); `.ok` authoritative |
| 036 The required checks run; main's failures classified | met | The routine driver with `--full` at `09aefcc7` failed only by main's known baseline (the same failure and three skips as the repair's run at `3b4503ed`; 26 added tests pass; every `--full` step passes): evidence/CHECKS.json, checkpoint section |
| 037 Integration under the lease; closing records | open | PHASE-011 |
| 038 Summaries refreshed; issue #296 reconciled | met for #296 (opening records); refresh open | INTEGRATION.json (opening); the closing refresh in PHASE-011 |
| 039 Results within their limits | met | REPORT.md limits; a search of the scope's records for claims of advantage, support, exactness, completeness or a passed stage 3 (below) |
| 040 Failures visible; evidence preserved; outputs outside the checkout | met | REPORT.md failures; OUTPUTS.json; PRESERVATION.json `tracked_binary_outputs: []`; the shell-checks amendment kept |
| 041 Deferred work not started; changes focused | met | PRESERVATION.json: every changed file maps to a requirement; no glazing, lamp, panel split, wheel detail, interior, motion or simulation |

## Changed shared code and its tests

| Code | Tests |
| --- | --- |
| `ontokin/parametric/service.py` (identity comparison) | `tests/test_parametric_identity_comparison.py`, `tests/test_authoring_mcp_cases_large_assembly.py` |
| `ontokin/parametric/curves.py`, `recipe.py`, `backend.py`, `catalog.py`, `delivery.py`, `__init__.py` (bounded joint, sidecar 0.3) | `tests/test_parametric_shape_control.py`, `tests/test_parametric_body_section.py` |
| `ontokin/parametric/entry.py` (tessellation memo) | `tests/test_parametric_tessellation_memo.py` |
| `ontokin/authoring/highlight.py`, `blender_studio.py`, `preview_settings.py`, `__main__.py`, `registry.py` | `checks/test_highlight_view.py` (host render checks); the registry's help-size tests in the existing suite |
| `tools/parametric_shape_check.py`, `tools/parametric_deviation_bound.py` | `tests/test_parametric_shape_check.py` |

## The search of the scope's records (REQ-039)

The search was `grep -rn -i -E` over `docs/engineering/stage3-first-shell-c279/*.md`,
`evidence/*.md` and `docs/workflow/tasks/C279/*.md`, for:

- "better", "advantage", "outperform";
- "supported destination", "supports";
- "exact geometry";
- "complete exterior";
- "stage 3 passed";
- car makers' names.

Every occurrence it found is a negation or a limit statement, such as "not a supported
destination", "no advantage", or "is exact under the declared conversion" said of the import's
extents. No car maker or model is named.
