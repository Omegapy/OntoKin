# C279: response to the checkpoint review

The Director's response to [REVIEW.md](REVIEW.md), the independent review of `180748f4`, written on
2026-12-01 (America/Denver). Every finding was checked against the evidence before it was changed.

## Mandatory findings

| Finding | Checked | Change |
| --- | --- | --- |
| M1: the deviation bound is 0.963 mm, not 0.890 mm | Confirmed. DEVIATION-BOUNDS.json gives 0.963 mm for the front body at all three revisions. The 0.890 mm was the judged cabin's | FIRST-SHELL-DECISION.md, REPORT.md and REQUIREMENTS-AUDIT.md now give 0.963 mm (the front body) |
| M2: five failed tool calls left out | Confirmed in the adapter logs (`is_error: true`) and in the streams: four `result_too_large` (35,117, 26,135, 34,607 and 34,618 bytes) and one `OKA-E-REQUEST` | ACCOUNT.md marks each call in its table and lists all five, with what the model did next. REPORT.md lists them under failures. The audit's REQ-023 row names them |
| M3: the web line without the offline viewer | Confirmed. Only the validator and the loader had run | The judged GLB was loaded in `examples/visual/viewer.html` with C277's `view_material_set.mjs`, unchanged, in headless Chromium (`OntoKin-local/c279/web-1`): it loaded with no page error. The differences that the Director saw are in DESTINATIONS.json (web), VISUAL-ASSESSMENT.md and REPORT.md. `checks/write_destinations.py` now records the viewer run, and the web verdict requires it |
| M4 (a): sessions 2 and 3 ran at `7a807f9d` | Confirmed in SESSION-RECORD.json. `7a807f9d` changes only SESSION.md | ACCOUNT.md, REPORT.md and OUTPUTS.json now name both revisions |
| M4 (b): "twice in session 1" | Confirmed: once in session 1 and once in session 2 | VISUAL-ASSESSMENT.md corrected |
| M4 (c): the 45 mm stations | Confirmed: at the judged revision the cowl is at 3,054 mm, so the hood and the deck are 1,346 mm each | VISUAL-ASSESSMENT.md and REPORT.md corrected |
| M4 (d): `edits_by_the_model` lists others' edits | Confirmed | `sessions/session_entry.py` now writes `edits_in_store`, with `by` for each edit (the model in session N, or the scripted second client). SESSIONS.json was rewritten from the raw records. Every other field was checked equal, and the amendment is recorded in the file |

## Advisory findings

| Finding | Change |
| --- | --- |
| A1: code revision of the judged runs | REPORT.md ("Code revisions of the runs") and OUTPUTS.json say the runs used the scope's scripts before their commit, and that the product code is unchanged to the candidate |
| A2: null code revisions in OUTPUTS.json | Every run now names its revision. The body-section trials are recorded as "not recorded per run", with the range |
| A3: the correction pair | VISUAL-ASSESSMENT.md names the declared 15 mm movement of the cowl and the rear joint, and the 30 mm shorter cabin |
| A4: check gaps | Already in FIRST-SHELL-DECISION.md's recommendation. No change |
| A5: tessellation units and round trips | REPORT.md gives the units per action, summed over compilations and against the per-compilation limit, and the round trips of the construction, the correction and each edit |
| A6: session 2 at its ceiling | ACCOUNT.md and REPORT.md say that session 2 used exactly 40 of 40 calls |
| A7: a line on the hood | VISUAL-ASSESSMENT.md names it. Its cause is not established |
| A8: byte identity at the final code | REPORT.md cites the reviewer's run at `180748f4`, which gives the same hashes |

## Check 6

The reviewer's verdict on check 6 was "fail, on incomplete evidence only", because the web viewer
had not been run. The viewer has now been run. Its result and the differences seen are recorded for
the re-review.

## Re-review

The same reviewer accepted `801c5019` in [REVIEW-2.md](REVIEW-2.md). All four mandatory findings
are closed, and its six rubric verdicts now match the Director's: fail, fail, fail, pass, pass,
pass. It left two advisory follow-ups, both handled in the next commit:

- **R1.** REPORT.md's measures now say that every delivered tool result is within the bound, and
  that four requests whose results would have exceeded it were refused.
- **N1.** `sessions/session_entry.py` takes the earlier sessions' directories, so its documented
  command reproduces the committed attribution. `sessions/test_session_entry.py` checks that
  against SESSIONS.json.

## Third review

The same reviewer accepted `71ba30f7` for integration in [REVIEW-3.md](REVIEW-3.md). It found the
driver's classification correct test by test, and REQ-036 met. Its one advisory finding, D1, about
two sentences of FIRST-SHELL-DECISION.md that overstated its independence, is applied in the
reviewer's own suggested wording.
