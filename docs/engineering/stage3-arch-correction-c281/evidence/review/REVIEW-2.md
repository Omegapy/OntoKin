# C281 independent review: the second reading

The reviewer's second reading of REQ-016 (TASK-019), written on 2026-12-03 (America/Denver), by the same
fresh-context Claude Code subagent (`claude-opus-5-5`) that wrote [VIEW-NOTES.md](VIEW-NOTES.md) (`310df457`)
and [REVIEW.md](REVIEW.md) (`09548d4c`). It reads only what changed after the review:
`git diff 09548d4c d4891602` (the merge `b8a79de7` and the answers `d4891602`), five files:

- `DECISION.md` (new);
- `evidence/review/RESPONSE.md` (new);
- `evidence/VISUAL-ASSESSMENT.md` (an addendum; the diff adds lines after the last line only, so the text
  the reviewer read is unchanged);
- `REPORT.md` (the link to DECISION.md; no other change);
- `docs/workflow/tasks/C281/task.json` (TASK-018 done, TASK-019 and TASK-020 in progress, `next_action`).

## Result

**Accepted.** Every finding of REVIEW.md is closed as RESPONSE.md says. DECISION.md states the reviewer's
verdicts and review correctly in substance; two of its sentences say slightly more than the reviewer checked
(N1, N2 below, both advisory). No mandatory finding is open, and no answer changes a verdict. The reviewer's
result stands: six passes, the shell gate passes.

## The findings

| Finding | Closed? | What the reviewer checked |
| --- | --- | --- |
| A1 The nose slot shows at 2,600 mm | **closed** | DECISION.md, "Known limits", carries it as a limit of C280's closing construction, with the refusal below 0.2 mm (`OKL-E-PARAMETRIC-PROFILE`) and its removal named as later work. Its statement that C280's own 2,600 mm views show the line, which REVIEW.md attributed to the author, the reviewer has now measured: in `OntoKin-local/c280/judged/views-1/`, column 1235 of the three-quarter panel is 4.46 grey levels darker than its neighbours at C280's `constructed` and 4.47 at `corrected` (2,600 mm), and nothing stands out at `wheelbase` or `height` (2,700 mm; largest -0.40 at column 1221, noise). The statement is backed |
| A2 RUBRIC.md copied after the sessions | **closed** | DECISION.md, "The rubric", says the rubric in force is C280's file, unchanged since 2026-12-02 (its last commit `a328780f`, 2026-12-02 19:50), and that the copy was added at `a205bc5e`, after this scope's sessions |
| A3 (a) correction pair | **closed** | Addendum: the cowl and rear joint move 15 mm with the arch radius, faint at the windshield's base and the rear window |
| A3 (b) greenhouse top edges | **closed** | Addendum and DECISION.md check 2: `bounded` knots (the source's knot kind, as the reviewer read it), no declared sharp edge, smooth normals; explained, not declared |
| A3 (c) C280's legs | **closed** | Addendum: 13.07 mm off at C280's judged shell; "meet" only for C280's construction at 20 mm (3.56 mm) |
| A4 Unreal's marks | **closed** | Addendum under check 6 and DECISION.md check 6: rear streaks and side specks named, cause not established, no bearing on the geometry, hashes in OUTPUTS.json |
| A5 The arch's shape | **closed** | DECISION.md, "Known limits": squarer than a circle, shoulders up to 15 mm wider than the crown's band at 60 mm (the reviewer's 75.17 against 60 mm), leg corners 50.0 and 44.5 degrees; a styling property, not a defect |
| A6 The judged revision | **closed** | DECISION.md, "Result": judged `a992c4d9…`, declared in MODEL-SESSIONS.md before the sessions; the recoveries `d467c8f3…` and `724e5bd9…` after it, the latter the store's last accepted revision; both pass every row |

## DECISION.md against the review

Checked and correct: the reviewer's six passes and the outcome; no mandatory finding; the order (VIEW-NOTES
`310df457` alone, before the assessment, READINESS.md and REPORT.md; REVIEW `09548d4c`; merged at
`b8a79de7`); the inspected commit `25e8031d`; the rebuild of all eight accepted revisions and of C280's judged
bundle byte for byte; the linear line; the shape check (55 rows, 30 exclusions), the deviation bound
0.9227 mm, Khronos with Three.js (0 errors, 0 warnings); the five configurations, the 85 mm maximum and the
boundary near 37 mm, agreement to 0.00044 mm; the re-render of the judged and corrected views equal to the
bound images; the requirement verdicts (REQ-001 to REQ-015, REQ-018 and REQ-020 met; REQ-016, REQ-017 and
REQ-019 open); B2 41.5997 mm; readiness's 0.0003 mm; the bound at most 0.9268 mm over all revisions; the box
and the ledger (eight of eight, none remaining). "What the result does not say" keeps the limits of
REQ-020. The status line "awaiting the reviewer's second reading" and "The second reading. Pending." are to
be updated with this record.

## New findings

**N1 (advisory).** File: `DECISION.md`, "The independent review", bullet "Rebuild". Defect: "the judged
revision's source equals `evidence/judged-bundle.json`". The reviewer established equality of the parsed JSON
(the file is the store's source re-serialised with `indent=1`), not of bytes. To close: "equals ... as parsed
JSON".

**N2 (advisory).** File: `DECISION.md`, "The independent review", bullet "Checks", item "preservation".
Defect: "nothing under `ontokin/`, `tools/` or `tests/` changed, nor any kept record". The reviewer checked
`ontokin/`, `tools/`, `tests/`, C279's and C280's record directories, `docs/workflow/tasks/C279` and `C280`,
and `examples/authoring/corrected-shell*`, not every kept record; the wider claim rests on the author's
PRESERVATION.json. To close: name what the reviewer checked, or attribute the rest to PRESERVATION.json.

Neither changes a verdict or the result.
