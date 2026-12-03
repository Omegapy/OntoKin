# C280: the first-shell decision

The decision record of REQ-035 (TASK-045). The Director's verdicts are dated 2026-12-02 (America/Denver); the
independent reviewer's verdicts follow in their own section. The rubric is [RUBRIC.md](RUBRIC.md), unchanged
since `a328780f`, the commit before the first session of this scope.

**Status of this record: final.** The reviewer's second reading of the changed records accepted them (section "The independent review"). Dated 2026-12-02 (America/Denver).

## Result

**The shell gate fails. The failed kind is shape control: the wheel arch openings do not keep their declared
minimum clearance (row B2).**

C279's three defects are gone. No interior section flattens a sloping outline (O1 and O2), the nose and the
tail meet the centre plane with the two halves' normals equal (G1, G2 and the closing span), and the views
read as a compact three-box saloon. The model built the shell from the prepared components through the
public tools, corrected it from a preview, made the two declared edits and met both refusals, with the
accepted design preserved. The fresh delivery passes every check but one, and all three destinations took it.

The one is B2. In session 1 the model judged the ring between tire and arch too large and set the crown
clearance from 45 to 30 mm, a value that the source admits and that the readiness gate never tried. At 30 mm
the arch's smallest clearance is **13.07 mm against the declared 20 mm**, at both arches and at every revision
after the correction ([evidence/SHELL-CHECKS.json](evidence/SHELL-CHECKS.json)). No image passes or fails
this row; it is numerical, and it fails.

## The defect that can be observed, and its cause

The arch opening is bounded by the loft's `arch` knot curve across five sections, placed on the circle of
radius `r = tire_radius + arch_crown_clearance` about the axle at ±72°, ±45° and 0°, and by the two **legs**:
the profile of the first and last of those sections, from the `arch` knot down to the floor. The legs stand at
a station `±0.951 r` from the axle and run straight down past the hub's height. There, their distance from
the axle is `0.951 r`, so the clearance to the tire of radius `R` is

    0.951 (R + c) − R  =  0.951 c − 15.5 mm      (R = 315.95 mm, the nominal tire radius)

where `c` is the crown clearance. This gives 27.33 mm at `c` = 45 mm and 13.07 mm at `c` = 30 mm, the values
that B2 measures at the constructed and the corrected revisions to 0.01 mm. The declared minimum of 20 mm
holds only for `c` ≥ 37.3 mm.

- **Whose construction it is.** The host's. The arch's stations and knots are C279's, unchanged in this scope
  ([SHELL-CORRECTION.md](SHELL-CORRECTION.md), "Nothing else of C279's shell changes"). C279's judged shell
  had a crown of 60 mm, where the legs give 41.6 mm, so the property was there and did not show.
- **What the source says.** `arch_minimum_clearance` is declared on `car` and used by no expression: the
  minimum is checked after the fact (B2), never constructed. Nothing refuses a crown clearance below 37.3 mm.
- **What the readiness gate tried.** The crown clearances of REQ-020, 45 and 60 mm. It never tried a value
  below 37.3 mm, which a model may choose.
- **What the model did.** A supported correction within the source's admitted values, with its reason from
  the preview ([ACCOUNT.md](ACCOUNT.md)). The model did not cause the defect; it exposed it.

## The constraint, and the choice it sets out (REQ-035)

This is the second failure of shape control, after C279's. REQ-035 asks for the concrete representational
constraint and the choice between a smaller shape, a limited change of the representation and an optional
backend.

**The constraint is in the prepared components' construction, not in the representation.** The restricted
loft can place the arch's first and last sections anywhere along the car, and a section's station is an
expression of the component's parameters, so the legs can be tied to the tire and to the declared minimum.
What the components lack is that relationship: the opening's clearance is constructed from the crown
clearance alone, while the minimum is only declared.

| Option | What it would mean here | Indicated by the evidence? |
| --- | --- | --- |
| A bounded correction of the components (recommended) | Place the arch's first and last sections by an expression of the tire radius and `arch_minimum_clearance`, so that the legs stand at least the minimum outside the tire for every admitted crown clearance; check B2 over crown clearances from the declared minimum (20 mm) up, not only at 45 and 60 mm, and the arch's top curve between its stations at the same values | Yes: the defect is one missing relationship of one construction, and the formula above predicts the measured values exactly |
| A smaller shape | Drop or simplify the arches (for example a fixed crown clearance that the model may not edit) | Not needed: it would remove a supported correction instead of making it safe |
| A limited change of the representation | For example an opening bounded by an exact arc, or a declared inequality that an edit must keep | Not indicated: the present representation can express the needed relationship. A declared inequality would add a general refusal path; it is not needed for this defect |
| An optional backend | A Boolean package or a CAD kernel | No: there is no closed-solid Boolean need (REQ-036) |

No further session runs to repeat the same attempts. What follows is the owner's selection, with its own
requirements: for example the bounded correction above and, if the owner wants the model's evidence again,
one or both of the two sessions left under the ceiling of eight.

## The six checks

| # | Check | Director's verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Proportions and recognition | **pass** | The views read as an original compact passenger car, a three-box saloon, with a short deck below the roof and four wheels in real arches (evidence/VISUAL-ASSESSMENT.md). E1 and T3 pass at the four revisions |
| 2 | Surface quality | **pass** | No undeclared wave or step in a smooth region; highlight bands continuous and broken only at declared creases, boundaries and openings. E2, O1, O2, T8 and T9 pass. The line across the hood near the cowl is a reflection of the cabin in the hood, established by the review; the double line behind `front-arch-0` is the declared transition into the level hood (evidence/VISUAL-ASSESSMENT.md, addendum) |
| 3 | Boundaries and openings | **fail** | B1, S1, G1, G2, the closing span and the free-boundary check pass, and the views show no gap, overlap or slot. **B2 fails**: 13.07 mm against 20 mm at both arches, at the corrected, wheelbase and height revisions |
| 4 | Model control | **pass** | Every action a public tool call; the store reads show the declared changes and preserve the rest; the three pairs share one framing (ACCOUNT.md, VIEWS.json). The wheelbase written as `2.7[m]` is a recorded finding with the declared value |
| 5 | Geometry and delivery | **fail** | Fresh and repeatable deliveries at four revisions, equal to the session store's; the sidecar names the GLB and the revision under 0.4; structure, normals, the bound (at most 0.923 mm), Khronos with Three.js, units and identity pass. The shape evaluation, part of this check, fails at B2 |
| 6 | Destination evidence | **pass** | Blender's import check; the offline web viewer with no page error and the validator apart; one Unreal import with extents, the mirrored control, identities and material factors (evidence/DESTINATIONS.json) |

## What the result does not say

- It does not pass stage 3, and it does not complete the full static exterior or the reassessment of
  comparison readiness; none of these is reached.
- It does not say that the section joint fails: every row that judges it passes at the eight configurations
  and at the four revisions of the sessions.
- It does not say that the model made an error: its value was admitted by the source.
- No detailing starts.

## The box

One working day used of two (target) and three (cap), 2026-12-02; two with C279's one (`task.json`,
`time_tallies`). The session ceiling stands at six of eight. Neither allowance is exhausted, and neither is
extended.

## The independent review

A fresh-context Claude Code subagent (`claude-opus-5-5`), which wrote no file of the candidate, reviewed
`d0493d51` in its own detached worktree and environment: [evidence/review-checkpoint/](evidence/review-checkpoint/).

- **Order.** Its notes on the views, VIEW-NOTES.md (`69cc9a98`), were committed alone before it opened the
  author's assessment; its review record, REVIEW.md (`77b5126d`), followed. Both were merged at `793546fe`.
- **Rebuild.** It exported the judged source from a copy of the sessions' store (byte-identical to
  `evidence/judged-bundle.json`), rebuilt the judged revision twice and the corrected revision once through the
  public interface, and got the recorded GLB and sidecar bytes; its renders of the judged bundle equal the recorded
  images byte for byte.
- **Checks.** It ran the shape check (53 of 55 rows pass, 30 exclusions; B2 fails at both arches,
  13.068 mm), the GLB checker, the deviation bound (0.9227 mm) and Khronos with Three.js (0 errors,
  0 warnings) itself. No number differs from the records.
- **Cause.** It derived B2's failure independently: `sin 72° · (R + c) − R` on the arch's legs at hub height,
  the minimum holding only for `c` ≥ 37.3 mm, with no source relationship to `arch_minimum_clearance`; it
  can be fixed within the present representation.

| # | Check | Reviewer's verdict |
| --- | --- | --- |
| 1 | Proportions and recognition | pass |
| 2 | Surface quality | pass |
| 3 | Boundaries and openings | fail (B2) |
| 4 | Model control | pass |
| 5 | Geometry and delivery | fail: the shape evaluation, which the rubric counts here, fails at B2; the delivery itself passes |
| 6 | Destination evidence | pass |

Its result under the rubric: **the shell gate fails, kind shape control**, the second such failure, so
REQ-035's report of the constraint applies. It agrees with the Director's six verdicts and with the gate's
failure. Its one mandatory finding, M1 ("record the gate as failed … without changing a row, tolerance or
the judged revision"), is closed by this record. Its eleven advisory findings are answered in
[RESPONSE.md](evidence/review-checkpoint/RESPONSE.md); three corrected the author's reading of the views
(the ring's width at the legs, the double line behind `front-arch-0`, the hood line's cause) and changed no
verdict. On requirements it finds REQ-014 and REQ-019 not met; the audit takes both.

**The second reading.** The same reviewer read the changed records ([REVIEW-2.md](evidence/review-checkpoint/REVIEW-2.md),
`41d384c9`, merged at `254c8d35`) and **accepts** them: M1 closed, every verdict and the gate's failure
unchanged. Its six new findings were advisory and corrected records only, none a verdict: the regeneration's
highlight image is byte-identical (a prefix in the script's comparison, N1), the task record's note on the
review's path (N2), the rebuild count above (N3), a table cell of the audit (N4), the cabin's bound at the
judged revision, 0.735 mm (N5), and this status (N6).
