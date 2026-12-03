# C281: the first-shell decision after the arch correction

The decision record of REQ-017 (TASK-020). The Director's verdicts are dated 2026-12-03 (America/Denver). The
independent reviewer's verdicts follow in their own section.

**The rubric.** The rubric in force is C280's [RUBRIC.md](../stage3-shell-correction-c280/RUBRIC.md), fixed
before C280's first session and unchanged since 2026-12-02. This scope's [RUBRIC.md](RUBRIC.md) is a copy of
it, byte for byte. It was added at `a205bc5e`, after this scope's sessions, so its own sentence about being
committed before the first session is true of C280's file, not of the copy. No row, criterion or tolerance
was chosen after a result (review finding A2).

**Status of this record: final.** The reviewer's second reading of the changed records accepted them (section "The independent
review"). Dated 2026-12-03 (America/Denver).

## Result

**The shell gate passes.**

All six checks of the rubric pass, by the Director and by the independent reviewer separately. The reviewer
accepts the candidate, with no mandatory finding.

C280's gate failed at row B2 because the arch's legs stood at ±0.951 of the arch radius whatever the tire and
the declared minimum. This scope places them at `max(sin 72° r, R + m)` and moves the second and fourth
sections to 37° on 1.08 r ([ARCH-CONSTRUCTION.md](ARCH-CONSTRUCTION.md)). The construction keeps at least the
minimum `m` for every crown clearance from `m` up. Only the prepared components changed, in the new starting
project `examples/authoring/arch-corrected-shell/`.

- **Readiness.** Before any session, readiness checked 18 configurations: C280's four dimension sets at 20,
  30, 45 and 60 mm, and a second tire at 20 and 80 mm. Every row passed at each. B2 agreed with its prediction
  to 0.0003 mm, and the control with C280's legs failed at 30 mm, as it should
  ([READINESS.md](READINESS.md)).
- **The sessions.** In two sessions the model built the shell through the public tools and corrected it from
  a preview: the crown clearance from 45 to 60 mm, its own choice. It then made the two declared edits and met
  both refusals, with the accepted design kept ([ACCOUNT.md](ACCOUNT.md)).
- **The judged shell.** It passes every row. B2 measures **41.5997 mm against the declared 20 mm** at both
  arches, equal to the prediction ([evidence/SHELL-CHECKS.json](evidence/SHELL-CHECKS.json)).
- **The reviewer's own tests.** It tested the construction at five configurations that readiness did not try,
  among them the admitted maximum of 85 mm and the boundary near 37 mm. B2 agreed with the prediction to
  0.00044 mm ([evidence/review/REVIEW.md](evidence/review/REVIEW.md)).

**The judged revision (review finding A6).** The gate judges `sha256:a992c4d9…`: the revision accepted at the
end of session 2's height edit. It holds the model's construction, its correction from the preview and both
declared edits. [MODEL-SESSIONS.md](MODEL-SESSIONS.md) declared it before the sessions. The two recoveries
after the refusals come after it on the same line, so the store's last accepted revision is `724e5bd9…` and
not the judged shell:

- `d467c8f3…`, the ground clearance of 150 mm;
- `724e5bd9…`, the body width of 1,820 mm.

Both recoveries are delivered and pass every row.

## The six checks

| # | Check | Director's verdict | Reviewer's verdict | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Proportions and recognition | **pass** | **pass** | The views read as an original compact three-box saloon with four wheels in real arches. E1 and T3 pass |
| 2 | Surface quality | **pass** | **pass** | No undeclared wave or step. The highlight bands break only at the cowl, the rear joint, the arch openings and the greenhouse's top edges, and the last are tight smooth transitions, not sharp edges (addendum, A3 b). There is no break at the arch's new knots, which are tangent-continuous. E2, O1, O2, T8 and T9 pass |
| 3 | Boundaries and openings | **pass** | **pass** | B1, B2 (41.5997 mm against 20 mm), S1, G1, G2, the closing span and the free-boundary check pass. The mesh probe reads 41.6059 mm. The closing slot does not show on the judged shell. It shows at 2,600 mm (below) |
| 4 | Model control | **pass** | **pass** | Every action is a public tool call. The store reads match the declared edits ([EDITS.md](EDITS.md)). The pairs share one framing |
| 5 | Geometry and delivery | **pass** | **pass** | Fresh, repeatable deliveries of all eight accepted revisions match the store. Structure, normals, the bound (at most 0.9268 mm), Khronos with Three.js, units, identity, budget and every shape row pass. The reviewer rebuilt all eight byte for byte, and its re-render of the judged and corrected views equals the bound images |
| 6 | Destination evidence | **pass** | **pass** | Blender's import check, the offline web viewer, and one Unreal import with extents, the mirrored control, identities and factors ([evidence/DESTINATIONS.json](evidence/DESTINATIONS.json)). Unreal's renders show streaks and specks that Blender and the viewer do not. Their cause is not established, and they do not bear on the geometry (addendum, A4) |

No visual judgment above passes a numerical row, and no image passes one.

## Known limits that the result carries

- **The closing slot at 2,600 mm (A1).** At the 2,600 mm revisions, under the judged views' camera, the nose
  shows a faint vertical line: the declared 0.25 mm slot of C280's closing construction. The author tested
  it with controlled renders ([evidence/SLOT-VISIBILITY.json](evidence/SLOT-VISIBILITY.json)), and the
  reviewer tested it with a sweep of the gap on the model's own source. On the judged shell it does not show,
  so the rubric's criterion holds there, but only because of where the nose stands under the camera.
  - The gap cannot be narrowed: below 0.2 mm the product refuses the profile (`OKL-E-PARAMETRIC-PROFILE`,
    minimum knot spacing).
  - It is a known limit of C280's closing construction, which this scope kept unchanged (REQ-004). C280's own
    2,600 mm views show it too.
  - Removing it is work for a later scope, not this one.
- **The arch's shape (A5).** The corrected arch reads squarer than a circle.
  - Its legs are vertical, its top is flatter, and its shoulders are up to 15 mm wider than the crown's band
    at 60 mm.
  - It is slightly asymmetric fore and aft: the leg corners stand at 50.0° and 44.5°, from the joint with the
    cowl and the bumper.
  - It is tangent-continuous and passes every row. It is a styling property of this construction, not a
    defect.
- **The admitted range.** The construction keeps `m` by derivation for the legs. For the top curve between
  the stations it rests on a model and on the configurations measured by readiness (18) and by the reviewer
  (5). Crown clearances are admitted from 20 to 85 mm at this tire, bounded above by C280's fixed styling
  heights (`2R + c < 720 mm`).

## What the result does not say

- It does not pass stage 3, and it does not complete the full static exterior or the reassessment of
  comparison readiness.
- It holds for one shell, one model, one host and the tires tried. Unreal or another destination is not
  shown to be supported, and nothing is compared with another workflow.
- No detailing, interior, physics or motion work starts.

## The box and the ledger

- **The box.** One working day used, 2026-12-03, of one (target) and two (cap) (`task.json`,
  `time_tallies`).
- **The ledger.** C281 used two model sessions, the last two of the ceiling of eight authorized on
  2026-12-01. **None remain.** Any further model session needs the owner's decision on a new ceiling.

## The independent review

A fresh-context Claude Code subagent (`claude-opus-5-5`) reviewed `25e8031d` in its own detached worktree
and environment, and wrote no file of the candidate. Its record is in [evidence/review/](evidence/review/).

- **Order.** It committed its notes on the views, [VIEW-NOTES.md](evidence/review/VIEW-NOTES.md)
  (`310df457`), alone, before it opened the author's assessment, READINESS.md or REPORT.md. Its review record,
  [REVIEW.md](evidence/review/REVIEW.md) (`09548d4c`), followed. Both were merged at `b8a79de7`.
- **Rebuild.** It rebuilt all eight accepted revisions through the public interface and got the recorded
  revisions, GLBs and sidecars byte for byte. It also rebuilt C280's judged bundle and got C280's recorded
  GLB and sidecar. In a copy of the store, the judged revision's source equals `evidence/judged-bundle.json` as parsed JSON,
  and the revision line is linear.
- **Checks.** It ran the following itself:
  - the shape check: 55 rows pass, with 30 exclusions;
  - the GLB checker;
  - the deviation bound: 0.9227 mm;
  - Khronos with Three.js: 0 errors and 0 warnings;
  - preservation: nothing changed under `ontokin/`, `tools/` or `tests/`, in C279's and C280's record and task
    directories, or in `examples/authoring/corrected-shell*`. The rest of the preservation record rests on the
    author's [PRESERVATION.json](evidence/PRESERVATION.json).

  No number differs from the records.
- **Verdicts.** Six passes; the gate passes. On requirements it finds none unmet: REQ-001 to REQ-015, REQ-018
  and REQ-020 are met, and REQ-016, REQ-017 and REQ-019 are open until the second reading, this record and the
  integration.
- **Findings.** Six, none mandatory. They are answered in
  [RESPONSE.md](evidence/review/RESPONSE.md):
  - A2, A6 and the limits above, in this record;
  - A3 and A4, in an addendum to the author's assessment;
  - A5, as a limit above.

  No answer changes a verdict.

**The second reading.** The same reviewer read the changed records ([REVIEW-2.md](evidence/review/REVIEW-2.md),
`b12a0432`, merged at `73a47e4d`) and **accepts** them: A1 to A6 closed, every verdict and the gate's pass
unchanged. It checked two claims against the evidence: C280's own 2,600 mm views show the same nose line
(4.46 and 4.47 grey levels at one column, nothing beyond noise at 2,700 mm), and C280's rubric was last
changed at `a328780f`. Its two new findings were advisory wording in this section and are closed here: the
judged source equals the bundle as parsed JSON (N1), and the preservation it checked itself is named, the
rest attributed to PRESERVATION.json (N2).
