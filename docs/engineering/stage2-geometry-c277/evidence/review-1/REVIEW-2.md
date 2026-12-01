# C277 independent review 1, round 2: re-review of the fixes

The same reviewer and session as [REVIEW.md](REVIEW.md), continuing after the coordinator's
re-review request. The context is as REVIEW.md states, with two additions: that request, and the
Director's [RESPONSE.md](RESPONSE.md). I had not seen RESPONSE.md before this round.

## Verdict

**Accepted.** M1 and M2 are closed. The changed parts are correct as far as I could check them.
The dispositions of O1 to O8 are acceptable for the checkpoint. The Director's V1 is right, and
deferring it to the completion is acceptable. One new optional finding, P1, concerns a sentence
of the audit.

## Inspected

- **Candidate:** `96c6c3424cbe9672c59c7dae8039752b13f39f42` on `work/c277-stage2-geometry`. The
  fixes are in `6d63953f` and the records in `96c6c342`.
- **My checkout:** `work/c277-review` at `941edb09`, whose tree equals `96c6c342`'s (empty
  `git diff 96c6c342 941edb09`).
- **REVIEW.md:** the copy in the branch is identical to my `b173e6ab` (SHA-256 `6f474f0e…f3b0`).
- **What I read:** all of `git diff 6433a50c 96c6c342`. For CHECKS.json I read the new run at
  `6433a50c` and its classification, not every line.
- **Review time:** 2026-12-01, about 05:35Z to 05:55Z.
- **Limits kept:** no `check_local.py`; `c277-check` untouched; no push, merge, model session,
  download or installation.
- **Outputs:** `OntoKin-local/c277/review-1/round-2/`.

## Checks run

| # | Command | Result |
| --- | --- | --- |
| 1 | `.venv/bin/python -B -m unittest discover -s tests -p test_verify_parametric_glb.py -v` | 15 tests OK. The four `NormalChecker` controls fail as required; so does the free-edge control `FreeEdgeCurves` |
| 2 | `python3 -I tools/verify_parametric_glb.py FILE.glb --sidecar FILE.semantic.json`, on my round-1 build's three GLBs | Exit 0 for all three. Results below |
| 3 | The same CLI on my own control: one interior seam corner normal of the tire turned by 1° | Exit 1: "normals inside a smooth region differ by 0.627706 degrees" |
| 4 | `ONTOKIN_TOOLS=… build_specimens.py --output …/round-2/specimens` at `941edb09` | Exit 0. Results below |
| 5 | `test_specimens.py`, run with `unittest discover -s docs/engineering/stage2-geometry-c277/checks` | OK (1 test, with the new normal assertion) |
| 6 | `ProfileDetection` in `tests/test_authoring_parametric.py` | 2 tests OK |
| 7 | My variant-B reproduction and related cases against the fixed interface (`round-2/profile_detector.log`) | Results below |
| 8 | `interface.source_profile` against the parser's choice on every tracked `.ok` file that parses | 4,152 of 4,152 agree, the 7 parametric files included |
| 9 | `.venv/bin/python tools/check_authoring.py` | **Passed** in 838.3 s. Interface and adapter 88 OK; parametric 91 OK; render-framing 5 OK; C276's render file 13 OK, now counted in the verdict ("render: passed", with no separate note) |
| 10 | `verify_reorganization.py`; `tools/chat_workflow.py check`; `python -m ontokin.authoring docs --check docs/engineering/authoring-interface` | Exit 0 (29 sources); exit 0 (22 tasks); exit 0 |
| 11 | Records: SHA-256 of `driver-6433a50c/summary.json`, `logs/unit-tests.log`, `driver-6433a50c-vs-c276-caf2b649.json` and `specimens/run-6d63953f/specimen-checks.json`; the unit log's failures and skips | Every hash equals CHECKS.json and SPECIMEN-CHECKS.json. The unit log reads "Ran 5245 tests … FAILED (failures=1, skipped=3)": the known baseline test, and the three known skips |

Results of check 2:

- Every object passes the mesh checks. The free-edge rule is now that both ends of a free edge lie
  on one declared curve.
- `check_normals` finds no problem in any object, and `sidecar_compared` is true for each.
- The counts of sharp positions are tire 384, wheel 960, bezel 192, shell 128 and panel 0. These
  equal my round-1 script's counts, which used a different crease rule.

Results of check 4:

- Every GLB, sidecar and both preview PNGs are byte-identical to my round-1 build. That is
  expected, since no file of `ontokin/parametric/` changed.
- The independent checker passes, the deviation bound passes, and `normals` passes for every
  object.
- Repeated builds are identical, Khronos reports 0 errors, and the shared boundaries are
  identical. The control still fails.

Results of check 7:

- A comment block after the profile line, the round-1 variant B (a comment block before it) and a
  line comment before it: in each case `source_profile` returns construction-0.1. Project
  creation is accepted, and the reopened store keeps construction-0.1.
- A parametric source with a comment naming construction-0.1 before its profile line stays
  parametric.
- The unchanged wall cabinet stays construction-0.1, and the unchanged wheel and tire stay
  parametric.

## The mandatory findings

| Finding | Verdict | Evidence |
| --- | --- | --- |
| **M1** | **Closed** | Details below |
| **M2** | **Closed** | Details below |

**M1.**

- `check_normals` decodes NORMAL and POSITION itself, using only the standard library. Its
  checks are:
  - T8 inside smooth regions, and T9 at declared creases (`sharp_edge` curves, and shared
    boundaries with join "sharp" or on a cap);
  - corner normals on the winding side;
  - the sharp-edge curves equal to the sidecar's inner sharp knots.
- Its figures on my GLBs equal my round-1 decoded-GLB check value for value: smooth at most
  1.2074e-6°, sharp at least 38.6598°. Its controls fail, and so does my own control through the
  CLI.
- `build_specimens.py` records it under `normals` and keeps the product's figures under
  `product_self_check`. `test_specimens.py` asserts it.
- SPECIMEN-CHECKS' `reading` now calls the earlier figures a self-report and points to
  `normals_review_1`, whose values I reproduced. The audit's REQ-011(3) states the same.

**M2.**

- `source_profile` lexes the source with the 0.2 lexer and reserved set, and reads the declared
  version and `declared_profile`, as `parse_source_unit` does. The regex is gone.
- The case that failed in round 1 now creates and reopens as construction-0.1 (check 7).
- The detector agrees with the parser on every tracked source that parses (check 8).
- `ProfileDetection` covers a block comment, a line comment, creation and reopening.

## The changed parts

- **`tools/verify_parametric_glb.py`.** Correct as I read it. The cap rule (`":cap-"` in the
  region name) relies on the specification's naming of caps (§4.5); it gives the same sharp
  positions as my round-1 rule, `join != "smooth"`. The free-edge rule requires one common curve
  for both ends, and corners belong to two curves, so the opening loops still pass, as check 2
  shows.
- **`ontokin/authoring/interface.py`.** A source that the lexer refuses keeps the default
  binding, whose service then reports the error. That is acceptable, because such a source is
  invalid under either binding.
- **`tools/check_authoring.py` and `tests/test_check_authoring.py`.** C276's render step counts
  again, and the changed test shows that a failing render step fails the subset. The test that
  changed was added by this scope at `6433a50c`; it was no established test.
- **The registry and the regenerated card.** The card marks the profile experimental and lists
  the overshoot. The docs check passes.
- **The specification (§11, with a dated entry), EXIT-DECISION's correction and REPORT's new
  findings section.** The figures agree with my round-1 evaluation: a surface maximum of 494.0 mm
  against 480 mm. My sampling near z = 0.45 m gave 485.6 mm, against their 485.3 mm at the
  section itself.
- **CHECKS.json, the driver run at `6433a50c` with `--full --force-agent`:**
  - The only failure and skips are main's known baseline. Every added step passed.
  - The historical routes give the same answers, with only identity fields changed.
  - I verified the hashes and the unit log.
  - Since `6433a50c`, only `ontokin/authoring/`, `tools/` and tests changed, none of them under
    the implementation identity. That run's legacy result therefore carries over. The run at the
    re-reviewed candidate is still pending in CHECKS.json and is not judged here.

## The optional findings and V1

| Finding | Disposition | My judgment |
| --- | --- | --- |
| O1 | Done | Accepted (check 9; the changed test) |
| O2 | Done | Accepted. The figures are correct, and the decision is unchanged, which is right |
| O3, O5 | Stated in REPORT; changed at completion | Accepted. REQ-008 line 2 holds, and REQ-012 line 4 concerns dimensions, not placement |
| O4 | Stated in the audit (REQ-008 L5) | Accepted |
| O6 | Done | Accepted |
| O7 | Completion | Accepted. My checks 9 and 10 of round 1 cover REQ-016 and REQ-031 at the checkpoint |
| O8 | Free edges done; the refusal's parameter at completion | Accepted, but see P1 |
| **V1** (the Director's own) | Recorded; corrected at completion | **Correct, and the deferral is accepted.** Details below |

V1 in detail:

- In `examples/authoring/instrument-housing/main.ok` every knot of `window-rear` and
  `window-front` equals the `back` knot plus (`belly`, `belly`). The middle is therefore
  translated 6 mm diagonally, not swollen outward.
- In my round-1 previews this shows in the front view as diagonal steps at the top-left and
  bottom-right corners. The rear view shows the mirror image, and the side view shows a bottom
  edge bent upward.
- **My round-1 record misread this:** "The 6 mm belly shows in the side view" described the
  diagonal offset, not a belly. I correct that here; REVIEW.md stays as written.
- No due acceptance line depends on the belly. The housing is still a curved enclosure with a
  real opening, built from the same operations.

## New finding

- **P1 (optional) — REQUIREMENTS-AUDIT, REQ-015(3).** The audit still says that the ring
  refusals come "with the parameter named". They do not. A zero-thickness ring is refused with
  "The profile of 'ring' comes within 0.0 m of itself…" and the details `separation_m`,
  `threshold_m` and `object`, but with no source parameter. RESPONSE.md (O8) itself defers naming
  the parameter to the completion. The line is not applicable at the checkpoint, because no
  closed thin solid is declared. Correct the sentence when the audit is next revised.

## Not checked

- The routine driver at `96c6c342`, which the Director is running (pending in CHECKS.json).
- That the M2 tests fail on the old code. I did not re-run them on `6433a50c`; my round-1
  variant B already showed the old failure.
- The other limits are those of REVIEW.md.
