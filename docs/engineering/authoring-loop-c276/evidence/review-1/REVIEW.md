# C276 independent review 1

Reviewer role as [ROLE.md](../../../../../ROLE.md) defines it. This record challenges the
candidate's acceptance claims; it does not merge, and it closes nothing by itself.

## Identity, candidate and context

- **Reviewer:** one subagent of the Claude desktop application (Claude Code), agent type
  `general-purpose`, started by the C276 Director. The environment names the model
  `claude-opus-5-5` (Opus 5.5). The application showed me no agent identifier.
- **Inspected candidate:** `398080a3371acb8893bef0f2e4f3bb3fee4d915e` on `work/c276-authoring-loop`,
  checked out in `../OntoKin-worktrees/c276-review` (branch `work/c276-review`, head `df787fdd`,
  which adds only `review-1/ASSIGNMENT.md` and `PROMPT.md`; `git diff 398080a3 df787fdd` shows no
  other change). Base main: `7f8459ed`. Interface code identity at the candidate:
  `sha256:7a727e85…187a`.
- **Requirements:** TRD-20261130-430113A4, revision 2, REQ-001 to REQ-047.
- **Context I actually received:** the Director's prompt (the text in [PROMPT.md](PROMPT.md)); the
  project instruction files CLAUDE.md and AGENTS.md, injected by the application; **the owner's
  private memory index** (MEMORY.md, three one-line entries: the Downloads stall, "proportionate
  merges", and a capability-first note that still calls PLAN-20261130-50B5C661 "not yet selected",
  which is stale against the repository); the main checkout's git status snapshot at session
  start; and the session's environment description. I received no conversation history of the
  Director and did not open the memory files behind the index. The review is fresh in
  conversation history but not free of private memory.
- **Date:** 2026-11-30, finished about 22:10Z. Review runs: `../OntoKin-local/c276/review-1/`.
- **What I did not do:** no model call, no `claude` client, no download or installation, no push,
  no merge, no other agent, and no write in the repository except this file.

## Summary

The loop works at the candidate as claimed: I ran it myself through the adapter with a scripted
client. Card, inspect, V1 (1,384 result bytes, 3,031 envelope bytes), a preview with the pinned
Blender, and a second edit all succeeded. N1 (`0.75[kg]`) and an edit against a replaced revision
were refused. Each refusal named the unchanged accepted revision, and the accepted source,
artifacts and outputs kept their bytes. A wrong executable (`/usr/bin/true`) and a 3 s render
limit failed and registered nothing. The focused subset passed at the candidate.

**One mandatory finding (M1):** a reconcile made after a later accepted edit does not return the
edit's own resulting revision (REQ-015). Requirements that are **not met**: REQ-015 (M1), REQ-042 and
REQ-043. Both are pending by their nature; REQ-042 stays open until M1 is closed and re-reviewed.
**Not verifiable** at the time of review: REQ-041 and REQ-047, because
`evidence/CHECKS.json` did not exist on `work/c276-authoring-loop` (head `df787fdd` at
22:04Z).

## What I ran, with results

All commands ran from the review worktree with `.venv/bin/python -B` (CPython 3.12.13, macOS 26.6.2 arm64).

| # | What | Result |
| --- | --- | --- |
| 1 | `tools/check_authoring.py` (focused subset, with the pinned Blender) | **passed**: 70 interface/adapter tests in 297.5 s and 12 render checks in 247.7 s; 545.7 s in all, while my own runs shared the CPU. It printed both "replaces neither" lines. Output: `review-1/focused/output.txt` |
| 2 | Scripted loop (`review-1/review_loop.py`, `StdioClient`, no model). Store made with `python -m ontokin.authoring create … --bundle docs/engineering/semantic-export-c210/evidence/proof/before.program.bundle.json` (SHA-256 `20673923…`, equal to C253's `bundle_065`); adapter `serve --store … --project rack --outputs … --blender <pinned 5.2.5>` | all steps below as expected except M1. Log: `review-1/run-a/calls.jsonl`; console: `review-1/run-a.stdout.txt` |
| 2a | initialize, tools/list, card, help, state, inspect of `first.fingers["middle"].length`, inspect of objects (limit 5), discover | protocol `2025-11-25`; 11 tools; card result 2,475 bytes; discover carries `interface_state` (experimental, supported, limits, known failures) |
| 2b | edit V1 (0.65 m to 0.75 m) against r0 `8f9d9765…` | **accepted**, r1 `c77d102a…`. Result **1,384 bytes**, envelope 3,031 bytes. Every REQ-011 field is present and one changed part is listed. The stored source differs from r0 in that one line only. Same revision and GLB as the scope's agent/0.2 measure (`05ebe856…`, 185,236 bytes) |
| 2c | preview of r1 | contact sheet of four labelled views delivered as image content (1024×768, 328,556 bytes), large sheet behind its handle; framing `new`; import check passed (0.0 m) |
| 2d | second edit to 0.70 m against r1 | **accepted**, r2 `56033f4d…`; one source line changed. GLB node comparison of r1 and r2: only `first.fingers["middle"].blade` of 18 nodes differs |
| 2e | **N1**: `0.75[kg]` against r2 | **refused**, `invalid_candidate`, names r2. Diagnostic `OKL-E-UNIT` "Expected Length, received Mass." with repair text and `{actual: Mass, expected: Length}`. Store read read-only before and after: accepted revision, accepted payload, every artifact row and every output file unchanged; one never-accepted candidate source row was added (`accepted_once = 0`) |
| 2f | **stale**: 0.80 m against r1 (replaced by r2) | **refused**, `stale_revision` (`OKL-E-REVISION`), names r2 as current; accepted revision, payload and artifacts unchanged; no source row added |
| 2g | 0.80 m against the named r2 | **accepted**, r3 `8aa3e950…` (shows the named revision is usable) |
| 2h | same request again (same `request_id`); a different edit under that `request_id`; reconcile of an unknown id | same recorded result, applied once; `request_id_reused`, not submitted; `not_found` with the accepted revision |
| 2i | reconcile of `rv1-edit-1` after r2 and r3 were accepted | `outcome: accepted`, `accepted_revision` r3; the edit's own revision r1 appears only as `handles.glb.revision` (state `stale`); `next` says to preview "the result". **See M1** |
| 2j | preview of r1 again, then state, then preview of r3 | r1 returned `stale` (reused, image still marked with its revision); r3 rendered with framing `kept` and the same `camera_sha256` (`21c0b021…`); the middle finger grows by about 6 px in the compact front view (0.05 m) |
| 2k | artifact glb, `resources/read` of its URI, artifact glb of r1, semantic sidecar | handle has revision, SHA-256, media type, bytes, state; resource bytes = path bytes = handle hash (185,272 bytes); r1 handle `stale`; sidecar handle `ready` |
| 2l | schema cases: missing `expected_revision`, extra `script`, `limit: "5"`, preview with `script` | each `invalid_arguments` naming the argument and what is expected, with the accepted revision and `next` |
| 2m | preview and artifact of N1's candidate revision | refused, `not_found`; the service says a never-accepted candidate cannot be exported |
| 2n | **failed render 1**: second adapter with `--blender /usr/bin/true` | `renderer_unavailable` "SHA-256 differs from the pinned Blender 5.2.5; nothing was rendered"; `latest_preview` names r3 with its own state and "not the result of this request"; store and outputs identical before and after |
| 2o | **failed render 2**: adapter with the pinned Blender and `--render-timeout 3`, `fresh_framing: true` | `render_failed`, reason `timeout`, after 3.1 s; store and every output file identical before and after; `state` still names r3's earlier preview with its own state |
| 3 | Cancel probe (`review-1/probes.md`, item 1) | a cancelled *cached* preview leaves the previewer's cancel flag set; the next, uncancelled preview fails at once as "cancelled before it started" (see O3) |
| 4 | Diagnostics probe (`review-1/diag-probe/`) | three candidates with several errors each; the service reports exactly one diagnostic for each (see O4) |
| 5 | PNG `tEXt` chunk of the r3 sheet; GLB hash; store artifact rows | binding names revision, GLB SHA-256, camera, renderer `5.2.5 LTS` with executable hash, settings hash, material realization, pose; the GLB file and the store's artifact row for r3 both hash to `2df6ba92…` |
| 6 | Cross-run determinism | my r1 compact and large sheets are **byte-identical** to the Director's `checks/render-1/rack-after-*.png` (`155ed3dd…`, `317ab38a…`), rendered at `c107d440` |
| 7 | Entry document commands as written (`create`, `smoke`, `card`) and `python -m ontokin.authoring docs docs/engineering/authoring-interface --check` | all exit 0; smoke prints `2025-11-25`, eleven tools, 18 parts |
| 8 | `verify_reorganization.py`; `tools/chat_workflow.py check` | passed (29 sources, no failures); passed (20 tasks) |
| 9 | `unittest tests.test_local_checks tests.test_check_authoring`; `measure/` and `sessions/` tests (the launcher tests use a scripted stand-in, no model) | 42 OK; 5 OK; 6 OK |
| 10 | SHA-256 of the 5.2.5 executable, the 4.3.2 executable and the downloaded image; `bpy` in `.venv` | `80e4b0ef…` (= pin); `308713d5…` (= C273's record); `3703b832…` (= published); no `bpy` |
| 11 | Preservation diffs against `7f8459ed` | no change under `ontokin/*.py`, `docs/language-design`, `docs/product`, C221, C252, C210 or the 21 directories `-c253` to `-c275`; `.gitattributes` and `.gitignore` unchanged; GOAL's section from "Invariants, budgets and completion" to the end has identical bytes; `pyproject.toml` keeps `dependencies = []`; no file in `../OntoKin-local/c275` newer than the scope |

I viewed these images with my image tool: my rendered sheets of r1 and r3; session 1's first sheet
(`0e95f2ef….png`, code VR7T: the 0.9 m middle finger reaching about halfway to the second rack in
the front view, which matches the model's description); and session 3's cabinet sheet
(`babc86f7….png`, code MT2B), plus a crop of its large three-quarter view (see O8).

## Findings

### MANDATORY

**M1. A reconciled edit does not name its own resulting revision (REQ-015, line 2; also REQ-011,
"relevant revision identities").** `_edit_result` sets `accepted_revision` to the project's
accepted revision at the time of the answer, and the specification defines it so ("the project's
accepted revision after the call"). No field carries the revision that the edit produced.
`reconcile`, and `cancel`'s target, return "the same form". When another edit is accepted before
the reconciliation, the result reads `outcome: accepted`, `accepted_revision: <the later
revision>`, `next: "Call preview to look at the result…"`. I observed this in step 2i: the
reconcile of `rv1-edit-1` named r3, although the edit produced r1. r1 appeared only inside
`handles.glb.revision`. Timeouts and lost responses, which reconciliation exists for, are exactly
the cases where another client can act before the reconcile. The executed cases only reconcile
immediately, so they do not show this. **Required:** name the edit's resulting revision
explicitly in accepted edit, reconcile and cancel results, update the specification's result
table, and add a test that reconciles after a later accepted edit. The change is small. Re-review
only the changed result, the specification lines and the test, and rerun the focused subset.

### OPTIONAL

- **O1 (REQ-005, REQ-043).** At the candidate, STATUS still says "GOAL.md's wording awaits the
  owner's approval" and that the next step is the GOAL draft and the interface, and CURRENT's
  `suggested_task` still names PHASE-003 to PHASE-006. These are stale, because approval and
  delivery are recorded on the branch. Correct them in the closing update before main shows them
  as current.
- **O2 (REQ-027, REQ-007, REQ-031).** The model sessions ran at interface code `21f82e34…`, the
  identity of `c107d440` to `6b76766d`. The candidate is `7a727e85…`, because `7b7a14be` added the
  standing text to the card and `interface_state` to discover after the sessions (card result 1,859
  bytes then, 2,475 bytes now). The account and SESSIONS.json do not name the revision or the
  code identity that the sessions used. Record it, and state that the edit, preview and refusal
  paths are unchanged since then; `git diff` shows they are.
- **O3 (REQ-019, REQ-025).** The previewer's `_cancelled` flag is set even when no Blender process
  is running, for example when a cached preview or the GLB wait is cancelled. It is cleared only by
  the next render, so the next, uncancelled preview fails as "cancelled before it started" (probe
  3). Nothing is registered and nothing changes, but a request is refused that nobody cancelled.
  Clear the flag at the start of each preview, or bind cancellation to the request.
- **O4 (REQ-011, line 3).** The test of the diagnostics handle injects eight copies of one
  diagnostic at the transport, and the handle then returns the service's record, which has one
  (the test asserts `total == 1` against the result's `total == 8`). No real candidate that I tried
  gives more than one diagnostic (probe 4), so shortening never happens in practice. The handle
  path is coded correctly, but it is untested against a recorded list of more than three. Say so
  in the report instead of presenting it as exercised "with a candidate that produces many
  diagnostics".
- **O5 (REQ-019, line 4).** JSON-RPC-level errors (parse error, method not found, unknown tool,
  message over the bound, unsupported per-request version) carry no `next` action. Tool-level
  errors all do.
- **O6 (REQ-017, REQ-032, REQ-018).** Recorded sizes predate `7b7a14be`. MEASURES.md gives the card
  as 1,482 bytes; at the candidate it is 2,092 bytes. The REPORT and PRESERVATION.json give
  `ontokin/authoring/` as 11 files and 2,007 lines; it is 2,021 lines. MEASURES' final runs are at
  `30bb8d9c`, not at the candidate. Update the figures, or name the revision they belong to.
- **O7 (REQ-047, REQ-041).** The interrupted driver run at `b4c93eb3` (unit step interrupted
  after 613.5 s, `checks/driver-b4c93eb3`) must appear in CHECKS.json or the report with its cause.
  The same applies to the driver run at the candidate, whose unit step failed (5,157 run, 3
  skipped, 1 failure: `test_force_contract…test_original_corpus_and_author_remain_byte_identical`),
  with its baseline classification.
- **O8 (REQ-021, REQ-023).** The three-quarter view is framed too tightly for a compact object.
  On session 3's cabinet, with framing `new`, the door's lower corner reaches the last pixel row,
  and the white top runs under the label, which it partly hides. `ortho_scale` = 1.15 × the
  bounding diagonal fits the width, but the 4:3 frame shows only 0.86 × the diagonal vertically.
  Kept framing makes clipping worse when an object grows. Fit the vertical extent and leave room
  for the label.
- **O9 (REQ-026).** The import check compares mesh-local vertex positions; node transforms
  (placement) are checked only by eye. The normal check takes, at each corner, the smallest angle
  to any GLB normal at the same position, which is lenient at box corners. The render refuses on
  the main executable's hash only, so the bundled importer and Python are recorded in
  BLENDER-DEPENDENCY.json but not verified per render. Name these limits in the report.
- **O10 (REQ-025).** `--render-timeout` overrides the settings' declared 180 s without entering the
  settings hash or the binding. The adapter waits `render_timeout + 15` s for a preview, while the
  GLB wait (up to 150 s) and the render (up to 180 s) can take longer in sum. A preview can then
  report an adapter timeout while Blender keeps running, and its image can be registered later.
  The image would carry a correct binding, so nothing false is shown.
- **O11 (REQ-027, line 3).** The model gave its reason for the second edit only in the final
  report, not before the edit as instructed. The account says so honestly. The reason does refer
  to the image, and I confirmed the description against the sheet. Keep the README wording ("from
  what it saw") within that.
- **O12 (tests).** `test_semantic_sidecar_is_reachable_by_handle` defaults the checked revision to
  the expected value (`.get(..., project.accepted())`), so it cannot fail on a missing field. The
  production entry point also exposes the fault-injection flags `--fault-plan` and
  `--render-fault`. Clients cannot reach them, but a host could. Consider a guard.

## Verdict for each requirement

| Req. | Verdict | Reason and evidence I checked |
| --- | --- | --- |
| REQ-001 | met | task.json: `execution_mode` local, `recommendation_base` 7f8459ed, `decisions_after_base`; base observed with ls-remote at 19:46Z, declaration commit 19:50Z. The startup report and the owner's selection were in the Director's conversation, which I cannot see |
| REQ-002 | met | DECISION.md read in full: who decided what, with dates; current priority; what changes in C252; one disposition per deferred domain. `7efb8afc` (the record) is an ancestor of `af6c9033`, the first commit that changes `ontokin/` or `pyproject.toml` |
| REQ-003 | met | four decisions with boundaries; stages 0 to 5 with gates; the geometry/physics dependency; both reassessments with RH's consequence; pause, resume condition and conditions on the next study; RH's reading of C275 only; the efficiency decision; thresholds as proposals |
| REQ-004 | met | GOAL's diff read; invariants section byte-identical (hash checked); "Comparative advantage: unproven" kept; links to the decision beside C252 and C210; the C252 roadmap marked as history. GOAL.md unchanged since the draft `08797b5e` (same SHA-256) that OWNER-DECISIONS.md says was approved; the owner's answer itself is not observable to me |
| REQ-005 | met (while open) | CURRENT: active C276, `local`, checkpoint; X3 interface engineering selected and the formal remeasurement deferred with the resume condition; STATUS keeps C275 and its failures; workflow check passes. Closing line not yet due. O1 |
| REQ-006 | met | one link to the decision and one to `docs/user-guide/authoring-interface.md` in each file, nothing restated; documentation verifier passes |
| REQ-007 | met | README opening read; it claims only what the sessions and the measures show, with links; "experimental", "research prototype", no advantage; later stages "planned and not started". O2, O11 |
| REQ-008 | met | DECISION.md section on R03 to R08 and PRD 5.2; no byte change in C221, C252 or the two product documents |
| REQ-009 | met | 21 directories `-c253` to `-c275` unchanged (diff empty); C275's outside place has no newer file; admission binding stated in DECISION.md and REPORT.md; no trial run |
| REQ-010 | met | own identifier `ontokin.author/0.1`; no change in `ontokin/*.py` (CLI default stays 0.1); C272 qualification at the candidate in the Director's outputs: V1, V2, N1 passed, 24 of 24 controls (`checks/c272-398080a3`, not rerun by me); card and discovery report state, behavior, limits and known failures (observed). Formal records pending in CHECKS.json |
| REQ-011 | met | fields observed in my V1 result; no unchanged part and no bytes; paging test passes at the candidate; no cut results (`result_too_large` instead). O4 |
| REQ-012 | met | test passes; my measure 1,384 / 3,031 bytes; MEASURES records 1,402 / 3,067 for the same call; target called an engineering target |
| REQ-013 | met | 100-part fixture committed; scoping tests pass (1,397 and 1,058 bytes in my run). The two results differ also in the GLB handle's state, because the 100-part export fails at the ceiling. This is disclosed and normalized in the test |
| REQ-014 | met | executed myself (2e to 2g): both refusals name the accepted revision, store unchanged, and the next edit against the named revision is accepted |
| REQ-015 | **not met** | lines 1, 3 and 4 shown by the executed cases at the candidate (timeout, lost response, cancel; same-identity repeat applied once in my 2h). Line 2 fails when another edit has been accepted before the reconcile: **M1** |
| REQ-016 | met | handle fields, resource read identical to path bytes, stale handle observed by me; `not_ready` and historical chunked retrieval by tests passing at the candidate |
| REQ-017 | met | registry is the only source; `docs --check` passes; one state per entry; R05 not claimed; sizes recorded but stale (O6) |
| REQ-018 | met | adapter started with only PATH and PYTHONPATH; no `C274_*` variables, trial import, socket or third-party package (search of `ontokin/authoring/`); `dependencies = []`; entry document commands run as written; 238 + 101 lines |
| REQ-019 | met | 13 protocol cases rerun at the candidate (in the focused subset); schema refusals observed by me. O3, O5 |
| REQ-020 | met | hashes verified (5.2.5 pin, 4.3.2 unchanged, image equals the published checksum); a wrong executable refused (2n); no `bpy`. The approval before the download is recorded (image file created 19:52:38Z), but the owner's answer is not observable to me |
| REQ-021 | met | committed script and settings; four labelled views seen; byte-identical across runs (item 6); request limited to `revision` and `fresh_framing` (2l). O8 |
| REQ-022 | met | image content delivered to my client; declared 1024×768 and 524,288 bytes; session streams hold image items, and codes VR7T and MT2B appear only in the images and the final reports; the large sheet is behind its handle |
| REQ-023 | met | kept camera (same `camera_sha256`) and a visible length change in my r1/r3 sheets; FRAMING-CONTROL.json; `fresh` on request (test) |
| REQ-024 | met | five bindings in the result and the PNG chunk; GLB hash recomputed and equal to the store's row; earlier preview returned `stale`; a candidate cannot be rendered (2m) |
| REQ-025 | met | wrong executable and time limit executed by me with nothing changed; missing executable, script abort and cancelled render pass at the candidate (render checks). A cancelled call receives no response, as MCP requires. O3, O10 |
| REQ-026 | met | studio script read: no modifier, merge or normal recalculation; import check passes on the rack (0.0 m); the strict-normal failure kept in STATUS and the report. O9 |
| REQ-027 | met | SESSIONS.json, the raw SESSION-RECORD and stream: order of calls, only the 11 adapter tools, no interventions, model `claude-opus-5-5`; reason in the model's words refers to the image; stored-source comparison one line per edit. For session 1's first edit, unrelated parts are shown by source comparison only (the base GLB was not exported); my own GLB comparison (2d) shows one node changed. O2, O11 |
| REQ-028 | met | session 2: both refused, next steps recorded, stored state unchanged (VERIFY data); how each arose stated (instructions, scripted second client) |
| REQ-029 | met | `examples/authoring/second-object` committed after the interface's tests (draft 13:46 local); session 3 inspect, edit, preview with the same card; no object-specific branch in `ontokin/authoring/` (search) |
| REQ-030 | met | MODEL-SESSIONS.md committed at `cdb1436f` 20:50:41Z, session 1 started 20:50:52Z; the model is named per session by the client; scripted runs not counted |
| REQ-031 | met | ACCOUNT.md read: instructions verbatim, per-call bytes, envelope and duration, edit-to-preview times, failure table, limitation statement; no address, account identifier or home path in the changed files |
| REQ-032 | met | MEASURES.md/json: both routes, same fixture, commands, new measures marked, tessellation not applicable, no advantage drawn. O6 |
| REQ-033 | met | no generated GLB, image or record tracked; manifest lists outputs; regeneration at the candidate in a clean tree reports all byte-identical (`regenerate/check-398080a3`, record pending in CHECKS.json); archive hash `eb57879c…` verified on the clone's volume. The second copy on the internal disk is not verifiable by me: only a label is recorded, and I did not search the owner's home directory |
| REQ-034 | met | driver code and LOCAL-SETUP read; the driver run at the candidate shows `TMPDIR: resolved` and only the known force-contract failure; focused driver tests pass. Record pending in CHECKS.json |
| REQ-035 | met | NODE.json; `node@22` reports v22.23.5; doctor not rerun by me |
| REQ-036 | met | command and its "replaces neither" text observed; my duration 545.7 s under load; the driver's unit step took 1,565 s at the candidate. Duration record pending in CHECKS.json |
| REQ-037 | met | 15 removed lines all present verbatim in the history file; the 2 other removed lines are edited, not moved; `646356b8` holds exactly the two files |
| REQ-038 | met | specification with worked examples executed through the adapter (test); visible outputs named in the report. Integration record not yet due |
| REQ-039 | met | only `ontokin.author/0.1` and the adapter are new; the rack is served by construction-0.1, the program store and GLB/0.2 with the sidecar; reachable and unreachable routes listed |
| REQ-040 | met | same revision and GLB as agent/0.2 for V1 (test, and my r1 equals MEASURES' hashes); lower budget refused with `OKL-E-RESOURCE` and no effect; larger budgets refused by schema |
| REQ-041 | not verifiable | CHECKS.json not written at review time. Raw outputs seen: driver at the candidate (unit step: 1 known failure, 3 skips "Retained exact Node/readback dependencies are unavailable"; source, agent, construction, surface, impulse and documents passed), C272 passed, regeneration identical. The comparison with main's run by test ID was not seen |
| REQ-042 | **not met** | this review is the first part; M1 must be closed and the changed parts re-reviewed |
| REQ-043 | **not met** | integration not yet done (pending by plan) |
| REQ-044 | met | REPORT "Limits, in one place"; I found no claim that X3 was measured, that tokens fell, of an advantage or of a later stage. The README's "about 1.4 KB instead of 30 KB" is a byte statement |
| REQ-045 | met | time box of 3 working days recorded, 1 used; no new workflow system or gate found |
| REQ-046 | met | no language, `ontokin/*.py` or language-design change; no Unreal, Manifold or OpenCASCADE; STATUS names stages 2 to 5 and 1U as not started |
| REQ-047 | not verifiable | the REPORT's failure table is thorough for development, but the check runs (O7) await CHECKS.json; no expectation or historical record changed (diffs checked) |

## What I could not check, and why

- The Director's conversation: the startup report, the owner's answers (selection, GOAL wording,
  download, model authorization, Node preparation). Only their records are in the repository.
- The second copy of the raw session records on the Mac internal disk: the repository records a
  label only, and reading the owner's home directory is outside my allowed reads.
- REQ-041 and REQ-047 as records, and the classification against main's run: CHECKS.json did not
  exist when I finished. I did not rerun the routine driver (about 26 minutes for its unit step) or
  C272's qualification. I read their outputs under `../OntoKin-local/c276/checks/`.
- The `visual-verification` doctor with Node 22, and `.venv` of the main checkout: not rerun,
  because the main checkout is protected.
- Model behavior itself: I made no model call. My claims about the sessions rest on their raw
  records, which I read under `../OntoKin-local/c276/sessions/`.
- The protocol cases for timeout, lost response and cancellation: I did not repeat them by hand.
  They passed at the candidate inside the focused subset.
