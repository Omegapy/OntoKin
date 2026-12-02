# C279: re-review of the checkpoint candidate after the corrections

- **Reviewer.** The same fresh-context subagent (`claude-opus-5-5`) that wrote REVIEW.md. My context
  is as stated there, plus the coordinator's message asking for this re-review.
- **Inspected commit.** `801c5019ec19ffc224abf6f742f534cc90956731` on `work/c279-first-shell`. I moved
  the review checkout to it with `git checkout --detach 801c5019`. It is clean, and I changed
  nothing in it.
- **Compared with.** `180748f4`, using `git diff 180748f4 801c5019`: 15 files, records and scope
  scripts only. There is no change under `ontokin/`, `tools/`, `tests/` or `examples/`.
- **Date.** 2026-12-01 (America/Denver).
- **Not covered.** The routine driver's result, which is still pending in `evidence/CHECKS.json`.

## What I checked

- **The response's copies of my files.** `evidence/review-checkpoint/REVIEW.md` and `VIEW-NOTES.md`
  are byte-identical to my files (`cmp`).
- **Every changed line** of ACCOUNT.md, REPORT.md, FIRST-SHELL-DECISION.md, REQUIREMENTS-AUDIT.md,
  VISUAL-ASSESSMENT.md, DESTINATIONS.json, OUTPUTS.json and SESSIONS.json. I also read the three
  changed scripts: `write_destinations.py`, `write_outputs.py` and `sessions/session_entry.py`.
- **SESSIONS.json, old against new.**
  - The only differences are the renamed field and the added `amendments` entry.
  - Each edit is equal to the old one apart from the new `by` field.
  - The attributions are right: session 1 made four edits, session 2 two, the scripted second client
    `second-client-1`, and session 3 four.
- **The new numbers in REPORT.md.**
  - Tessellation units match MEASURES.json: 0.93 to 3.63 million per `instantiate`, 4.30 million for
    the edit and 2.15 million for the export.
  - The largest count in any one compilation is 1,075,426, below the limit of 4,000,000 that the
    specification's section 5 applies to the scene.
  - The round trips (27 + 10 calls; calls 1 to 33 and 34 to 40) match the adapter logs.
- **The web viewer run, re-run in my own directory.** I ran C277's `view_material_set.mjs`, unchanged,
  with Node 22, the review checkout's own `tools/node_modules` and my own fresh build of the GLB (SHA-256 `1e936bc1…`).
  - Outputs: `web-review/shell-web.png` and `shell-web.json`.
  - The screenshot is **byte-identical** to the Director's `web-1/shell-web.png` (`e90563c7…`).
  - Load status "Three.js loaded", no page error.
- **Commit times of the run scripts.** `import_shell.py`, `run_import.py`, `judge_delivery.py` and
  `shell_checks.py` were added in `04bfdbf8` (18:23:25). The Unreal run started 8 s later. The
  OUTPUTS.json entries agree with this.
- **Tests and record checks.**
  - Session launcher tests: 5 OK.
  - `tools/chat_workflow.py check`: passed, 23 tasks.
  - Documentation verifier: no failures.

## Disposition of the findings

| Finding | Disposition | Reason |
| --- | --- | --- |
| M1: deviation bound | **closed** | All three places now say 0.963 mm (front body), which matches DEVIATION-BOUNDS.json and my run. |
| M2: failed tool calls | **closed** | ACCOUNT.md marks each of the five calls in its tables. It lists them with their codes and sizes and what the model did next. That matches the streams: each time the model narrowed or corrected the request, or read the help, and a later request succeeded. REPORT's failure list and the audit's REQ-023 row name them. A small residue remains (advisory R1). |
| M3: web viewer | **closed** | The judged GLB was loaded in `examples/visual/viewer.html` and a screenshot kept with its hash. I reproduced it byte for byte. The differences seen are recorded in DESTINATIONS.json, VISUAL-ASSESSMENT.md and REPORT.md. `write_destinations.py` now requires the viewer run for a web pass. REQ-030's web line is now met. |
| M4 (a): session revisions | **closed** | ACCOUNT.md, REPORT.md and OUTPUTS.json name `301d5359` for session 1 and `7a807f9d` for sessions 2 and 3. They say that `7a807f9d` changes records only. |
| M4 (b): "twice in session 1" | **closed** | Now reads "once in session 1 and once in session 2". |
| M4 (c): 45 mm stations | **closed** | The front body now runs from 3,054 mm, and hood and deck are 1,346 mm each, in VISUAL-ASSESSMENT.md and REPORT.md. |
| M4 (d): `edits_by_the_model` | **closed for the record** | Renamed `edits_in_store` with a correct `by` on every edit, and an amendment notes it. A new defect in the script that produces it is advisory N1. |
| A1: code revisions | closed | REPORT has a section "Code revisions of the runs", and OUTPUTS.json says what was uncommitted. |
| A2: null revisions | closed | Every run names a revision. The body-section trials say "not recorded per run" and give the range. |
| A3: correction pair | closed | The cowl and rear joint moving 15 mm each, and the cabin 30 mm shorter, are now named. |
| A4: check gaps | no change, accepted | They are already in the decision's recommendation. |
| A5: measures | closed | Tessellation units per action are given against the per-compilation limit, with round trips per action. |
| A6: session 2 at its ceiling | closed | Now stated. |
| A7: line on the hood | closed | Named, with its cause stated as not established. |
| A8: byte identity at final code | closed | REPORT cites my run at `180748f4`. |

### New or residual (advisory, none mandatory)

- **R1: measures paragraph.** `REPORT.md:210` still says "Every tool result is within the 16,384-byte
  bound" with no word that the bound refused four requests. The failure list at line 303 now names
  them. Add "(four requests that would have exceeded it were refused; see Failures)" to line 210.
- **N1: `sessions/session_entry.py` does not reproduce the committed attribution through its
  documented command.**
  - `attribute()` needs the map `earlier` of the request IDs made in earlier sessions. `main()`
    calls `entry(path, phase)` without it.
  - Running the docstring's command on `s2-edits`, I got all six edits marked "the model, session
    2", including session 1's four.
  - The committed SESSIONS.json is correct, so it was evidently built by another call. The amendment
    nonetheless says the attribution is "computed by sessions/session_entry.py".
  - Fix: let `main()` take the earlier session directories, or derive `earlier` from their
    VERIFY.json. Or record the exact call used. The script has no focused test.
  - This does not make any committed record wrong, so I do not hold integration on it.

## My verdict on check 6 (destination evidence)

**Pass.**
- **Blender:** the import check passed for every view.
- **Web:** the validator and Three.js loader report 0 errors. The shell also loads in the
  repository's offline viewer with no page error, and I reproduced the screenshot byte for byte.
- **What I see in that screenshot:**
  - the whole shell with its wheels in the arches;
  - the clay nearly white under the viewer's lights;
  - the same centre line on the front face as in Blender and Unreal;
  - an orange selection box around one part;
  - no difference of geometry or orientation from the Blender views.
- **Unreal:** as recorded before. It used the pinned editor; the extents are exact under the declared
  conversion; the mirrored control fails as it should; every part is found by identity; and the
  material factors are equal to the source's.

This is one view in one viewer, an observation on one host and not a destination qualification. The
records say so.

My six rubric verdicts are now the same as the Director's:
1. fail
2. fail
3. fail
4. pass
5. pass
6. pass

## Overall verdict on `801c5019`

**Accept.**
- All four mandatory findings are closed, and every advisory finding is closed or answered.
- The corrections introduce no wrong number or claim that I could find.
- The decision follows from the evidence: **the shell gate fails, and the failed kind is shape
  control.**
- R1 and N1 are small advisory follow-ups that can go in the closing commit.

This acceptance covers the records as of `801c5019`. The pending routine-driver result is a separate
records-only change to `evidence/CHECKS.json`, and I will review it when pointed to it. REQ-036
stays open until then.
