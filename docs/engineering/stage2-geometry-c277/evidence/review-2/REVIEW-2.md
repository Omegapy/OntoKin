# C277 independent review 2, round 2: re-review of the dispositions

The same reviewer and session as [REVIEW.md](REVIEW.md), continuing after the coordinator's
re-review request. The context is as REVIEW.md states, with two additions: that request, and the
Director's [RESPONSE.md](RESPONSE.md). I had not seen RESPONSE.md before this round.

## Verdict

**Accepted.** M1, M2 and M3 are closed:

- **M3** is fixed in the code and shown by my own build and by the web view.
- **M2** is fixed: the change record is now true.
- **M1** is recorded rather than fixed. I judge that an acceptable disposition under the
  requirements (below).

The dispositions of O1 to O10 are acceptable. Two new optional findings, P1 and P2, concern the
records. The routine driver at the code-final commit `71fab1c8` was still running during this
review. I note it as pending; its result belongs to REQ-036 and should be checked when it is
recorded. The lines of REQ-038 that only integration and closing can meet remain not yet
verifiable.

## Inspected

- **Candidate:** `69469cd9dd46c68679819ef4baf2928e4772f4b9` on `work/c277-stage2-geometry`.
  The code changes are in `71fab1c8`; the records follow in `9a376952` and `69469cd9`.
- **My checkout:** `work/c277-review` at `d9963c3c`. Its tree equals `69469cd9`'s
  (`git diff 69469cd9 d9963c3c` is empty), and the working tree was clean when the build started.
- **REVIEW.md in the branch** is identical to my `00f5514c`: both have SHA-256 `d714129f…32b7`.
- **What I read:** all of `git diff cd14b57c 69469cd9`.
  - In full: the code, the tests, RESPONSE, the interface and parametric specification changes,
    the REPORT changes, the ACCOUNT, MATERIAL-SET and STATIC-GATE changes.
  - The new entries only: CHECKS.json and the manifest's run-71fab1c8 entries.
- **Review time:** 2026-12-01, about 08:55Z to 09:20Z.
- **Outputs:** `/Volumes/P-SSD/Omegapy/OntoKin-local/c277/review-2/round-2/`.
- **Limits kept:** no `check_local.py`, no model session, no `claude` client. I did not touch
  `c277-check`, the main checkout, STATUS, CURRENT or the lease. No push, merge, download or
  installation.
- **Overlap with the driver:** my runs overlapped the Director's driver at `71fab1c8`, which
  showed `[unit-tests] running` at 09:04Z.

## Checks run

Paths under `R2/` are in the round-2 output directory.

| # | Command | Result |
| --- | --- | --- |
| 1 | `ONTOKIN_TOOLS=/Volumes/P-SSD/Omegapy/OntoKin/tools .venv/bin/python -B docs/engineering/stage2-geometry-c277/checks/build_specimens.py --output R2/specimens` | Exit 0 in 132 s. Repeated builds were identical, and the control fails as it should. All 12 outputs equal the manifest's `current` entries from `run-71fab1c8`. The wheel and tire and the panel are unchanged from round 1 (`50e0a246…`, `67b44aa1…`). The housing's GLB is now `aa7a2493…` |
| 2 | The housing's material sides in check 1's Three.js reading | Shell regions `housingshell_1` to `_3` are `side: 2` (double-sided); the bezel is `side: 0`. The housing still passes its bounds (≤ 0.702 mm), validity, normals (0 back-facing triangles), Khronos (0 issues) and its import check (0.0 m) |
| 3 | `view_material_set.mjs` on the new housing GLB (`R2/web-housing/`) | The display window now shows the shell's lit inner walls in the web view. In round 1 it showed the background through the object. The Blender large sheet's pixels equal round 1's; Blender already drew the interior |
| 4 | My raw MCP client (`client/round2_comment.py`, log `R2/client.log`): `instantiate` with an `outer_radius` value containing `//`, `/*`, `*/` and `/* … */`, then `24[mm] / 2` | The four comment values were refused before submission: `outcome: refused`, `reason: invalid_arguments`, `submitted: false`, accepted revision named, store unchanged. The division was accepted |
| 5 | `.venv/bin/python -B -m unittest discover -s tests -p P -v` for the four changed test files | `test_authoring_construction` 5 OK; `test_parametric_budget` 6 OK; `test_parametric_instrument_housing` 5 OK; `test_parametric_reuse` 4 OK |
| 6 | Control: the two new assertions run against the code of `cd14b57c` (a `git archive` copy in `R2/`, deleted afterwards) | `OpenSurfaceSides` fails and the construction test's comment case fails. Both tests discriminate the fix |
| 7 | `C277_MATERIAL_OUT=R2/material-set ONTOKIN_TOOLS=… … test_material_set.py` | OK. Every file equals MATERIAL-SET.json's new entries (`beda474e…`, `1be9e014…`, `c51c9213…`, web view `b424a83b…`) |
| 8 | `TMPDIR=<resolved> .venv/bin/python tools/check_authoring.py` (`R2/check_authoring.log`) | Passed in 867.6 s, exit 0. Interface and adapter 97 OK; parametric 105 OK (two more than round 1: `OpenSurfaceSides`, `RecipeKeys`); render-framing 5 OK; render-normals 2 OK; C276's render file 13 OK |
| 9 | `verify_reorganization.py`; `tools/chat_workflow.py check`; `python -m ontokin.authoring docs --check docs/engineering/authoring-interface` | Exit 0, no failures; "Workflow structure passed (22 tasks)"; card and help match the registry |
| 10 | Read only: `checks/driver-12a412b7` (unit log, comparison file) and `regenerate-9a376952/REGENERATE.json` | Unit run: 5,274 tests, 1 failure (`test_force_contract…byte_identical`) and 3 skips, which is main's known baseline. The comparison file's SHA-256 `856c9b73…` and REGENERATE.json's `eac1cede…` equal what CHECKS.json and OUTPUTS.json record. The round-1 overlap of my load with that driver produced no new failure |

## The findings of round 1

| Finding | Disposition | Judgement |
| --- | --- | --- |
| M1 | Recorded, not changed | **Closed; see below.** |
| M2 | Rewritten change entry | **Closed.** The entry lists `instantiate` with the topic `construction`, the topic `materials`, the normal check's new failure and stale images, the profile reading, the `number` type, and the known failures. It says why 0.2 stays (REQ-033) and that it replaces the earlier wording. That covers every file of `git diff --stat 504d2ff0 69469cd9 -- ontokin/authoring`: `blender_studio.py`, `interface.py`, `preview_settings.py`, `registry.py` and `schema.py`. |
| M3 | Fixed in `backend.py` | **Closed.** Every region of a declared open surface, caps included, is now double-sided by declared kind, as section 8 states. Checks 1 to 3 and 6 show it. Only the housing's outputs changed: the panel was already double-sided, and the closed solids stay single-sided. The specification records the change with its date. |
| O1 | Sentence corrected | Closed. It now agrees with OPTIMIZATION.json. |
| O2 | Added | Closed in substance: SESSIONS.json has it under session 4. In the ACCOUNT it landed in the wrong place (P1). |
| O3 | Accepted as is | Accepted. |
| O4 | `glb_bytes` asserted; deadline and cancel left to my executed checks | Accepted. The assertion is in place. My executed cancel and deadline cases are recorded in REVIEW.md and `review-2/diagnostics.json`. |
| O5 | Disclosed in the specification; help on later edits | Accepted. "The registry states the rule" is a fair reading of DEC-012. The construction help now says which values stay editable afterwards. |
| O6 | Run again | Closed. Check 7 matches the new record, and `earlier_run` keeps the old binding. |
| O7 | Driver at `12a412b7` added | Closed for `12a412b7`: known baseline only, the historical routes unchanged, check 10. The run at `71fab1c8` is pending. |
| O8 | Kept | Accepted. The reason, not publishing a home path, is consistent with REQ-024 line 3. |
| O9 | Refused before submission | Closed (checks 4 to 6). |
| O10 | A test | Closed (check 5). |

### M1: is recording an acceptable disposition?

Yes, under this document's requirements.

- **No requirement asks for it.** No requirement asks that the static assembly be editable.
  REQ-027 gates its export, which is met.
- **The handover condition holds as written.** REQ-038 asks that a model "construct/instantiate
  and revise supported components". The specimens show this, as do my own `instantiate` and edit
  through the adapter.
- **Fixing it would carry risk.** The failure lies in the agent service's identity gate
  (`agent._identity_gate`), which is shared machinery. Changing it would put at risk the
  historical routes' answers, which REQ-007 and REQ-019 line 4 require to stay as at the base.
- **What the requirements did ask is now done.** They asked for disclosure (REQ-006 line 5,
  REQ-039, REQ-040), and the failure is now in all of these:
  - the registry, and from it the card and discovery;
  - the interface specification's known failures and its change entry;
  - the parametric specification, section 11;
  - the REPORT's limits;
  - the REPORT's first finding for stage 3, which says that stage 3 needs it addressed before a
    model can edit its exterior;
  - STATIC-GATE.json (`editing`).
- **The cause matches mine.** The stated cause, the identity gate's second inspection with a JSON
  size measure of every record, agrees with where my probe found the ceiling exhausted.

What remains is the question of REQ-004 line 5, which my M1 asked to be recorded. The REPORT now
makes resolving the failure a precondition of stage 3's editing. The requirements audit, however,
still says for REQ-004 (5) that no reassessment was triggered and does not mention M1 (P2).

## New findings

Both optional.

- **P1.** In ACCOUNT.md the note on session 4's refused `inspect` was appended to the end of the
  file. It sits without a line break after the last bullet of "What these sessions show, within
  their limits", and keeps the raw key `model_refused_inspection`. It reads as part of that
  bullet, not under session 4's "What it shows and what the model did next". SESSIONS.json has
  it correctly. Move it into session 4's list.
- **P2.** The requirements audit was not updated in this round. For REQ-004 (5), REQ-006 (5) and
  REQ-039 it should name M1 and its disposition: recorded, carried to stage 3 as a precondition
  of editing at assembly scale, and not a reassessment of the representation, with the reason.
  The closing report of REQ-038 should carry the same statement.

## Requirements

The verdicts of REVIEW.md stand with these changes:

| Requirement | Now |
| --- | --- |
| REQ-006 | **met.** (2) and (5): M3 and M1 are resolved |
| REQ-033 | **met.** The change record is true (M2) |
| REQ-034 | **met.** (3): M3 is resolved |
| REQ-039 | **met.** The limits now include M1 |
| REQ-004, REQ-040 | **met**; P2 for the audit's wording |
| REQ-007, REQ-036 | met for `12a412b7`. The run at the code-final `71fab1c8` is **pending** |
| REQ-037 | **met** for this candidate by this review |
| REQ-038 | **not yet verifiable** (integration and closing) |

## Not checked, and why

- **The routine driver at `71fab1c8`.** It was in progress, and the assignment excludes running it.
- **A fresh clone's regeneration.** My build ran in my clean worktree; the Director's
  `regenerate-9a376952` record exists with the recorded hash.
- **Model sessions.** None were run, and none were changed in this round.
- **The internal-disk copy of the archive.** It is outside my allowed reads, as in round 1.
