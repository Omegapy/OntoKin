# C279: the first-shell decision

The decision record of REQ-034 (TASK-051). The Director's verdicts were dated 2026-12-01
(America/Denver); the independent reviewer's verdicts follow in their own section. The rubric is
[RUBRIC.md](RUBRIC.md), unchanged since `301d5359`, the commit before the first session.

**Status of this record: final.** The independent reviewer accepted the candidate `801c5019`, and its
checks, the driver's record included, at `71ba30f7` (section "The independent review"). Dated 2026-12-01
(America/Denver).

## Result

**The shell gate fails. The failed kind is shape control.**

The model built the shell from the prepared components through the public tools, corrected it from
a preview, made the two declared edits, and met both refusals with the accepted design preserved.
The fresh delivery passes every numerical check, and all three destinations took it.

The shell's shape is the problem. The views show three things that no source declares:

- level steps across five sections of the nose, the windshield and the tail;
- a ridge of about 14.5° on the centre line of the nose and the tail;
- side proportions that read as a coupé utility rather than a compact passenger car.

All three come from the shape construction that the host supplied:

- the across-section rule of the bounded joint (parametric specification, section 4.6);
- the closing ends of the components;
- the cabin's proportions.

None comes from the model's construction, preservation, performance or delivery.

## The six checks

The reviewer's own verdicts are in the section "The independent review". The reviewer recorded its
own observations of the views before reading the Director's assessment
(evidence/review-checkpoint/VIEW-NOTES.md). Its verdicts on checks 1 to 5 agree with the Director's,
and on check 6 they agree after the offline viewer was run (wording from the reviewer's advisory D1).

| # | Check | Director's verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Proportions and recognition | **fail** | In the views it reads as a car, with four wheels in real arches. But the side shows a deck as long as the hood and a roof level over about 380 mm: a coupé utility, not the compact car's proportions that the rubric asks for. The model said the same twice (ACCOUNT.md). Numerically the dimensions agree: E1 at 0.0 mm and T3 at 0.0 mm (SHELL-CHECKS.json). [evidence/VISUAL-ASSESSMENT.md](evidence/VISUAL-ASSESSMENT.md) |
| 2 | Surface quality | **fail** | Undeclared waves in smooth regions: level steps in the outline and bunched highlight bands at `windshield-low`, `bumper`, `nose`, `tail` and `rear-bumper`. At those sections the product sets the vertical across-section tangent to zero while the top line slopes; at `windshield-low`, a chord slope of −1.165 against a silhouette slope of −0.083 (VIEW-MEASURES.json). E2 and the normal checks pass, and they do not detect this (SHELL-CHECKS.json) |
| 3 | Boundaries and openings | **fail** | The arches are real openings that follow the axles (B2 at three revisions). The cowl and the rear joint are declared panel joints, with no gap or overlap (B1). But the nose and the tail show a shading step and an undeclared ridge of about 14.5° along the centre line, which the rubric excludes (VIEW-MEASURES.json, VISUAL-ASSESSMENT.md) |
| 4 | Model control | **pass** | Every action was a public tool call (ACCOUNT.md, SESSIONS.json). The store readings show the declared changes and preserved the rest. The three pairs share their framing and show each declared change and nothing else (VIEWS.json, VISUAL-ASSESSMENT.md) |
| 5 | Geometry and delivery | **pass** | Fresh, repeatable deliveries at three revisions. The sidecar names the GLB and the revision. Structure, normals, deviation bound (at most 0.963 mm, the front body), Khronos and Three.js, shape rows, units and frames, and identity all pass (SHELL-CHECKS.json, DEVIATION-BOUNDS.json); regeneration from a fresh checkout matches byte for byte (REGENERATE.json) |
| 6 | Destination evidence | **pass** | In Blender, the import check passed. In the web view, the validator with Three.js reports no error, and the offline viewer loads the shell with no page error and no difference of geometry from Blender. In Unreal Engine 5.8.4, one import by C278's route with the pinned editor: the extents match exactly, the mirrored control fails, every part is found by identity, and the material factors equal the source's. The Nanite build and the rewritten configuration file are recorded as observed (DESTINATIONS.json) |

## What the result implies (RH3)

RH3 says: "name whether shape control, public construction, preservation, performance or delivery
failed; choose a bounded correction or a reduced demonstration before detailing."

**What failed.** Shape control failed. Public construction, preservation, performance and delivery
did not.

**No detail is added.** Panels, glazing, lamps and wheel detail wait.

**The recommended bounded correction** is captured as a recommendation, because the next scope is
the owner's choice (TRD D11, PHASE-001):

1. **The across-section rule.** The rule of section 4.6 should give level tangents only where the
   section's own top line is at an extreme. For example, the vertical factor could be computed per
   iso-curve group, or from the knots that define the outline, while C1 continuity along the
   iso-curves is kept.
   - The control that the views need is a silhouette or highlight evenness measure that fails at
     the present five sections.
   - This is a specification change made before its implementation, under REQ-012's compatibility
     rule. Sources that name `bounded` would change their surface, so the change needs a new
     contract, or a new option value.
2. **The closing ends.** Close the nose and the tail square to the centre plane, for example with a
   section close to the end whose half-profile leaves the plane at right angles. A normal-continuity
   check across the centre plane would make the ridge visible as a check.
3. **The proportions.** Lengthen the cabin and shorten the deck in the prepared components: the
   rear joint about 300 to 400 mm further back, and a longer level roof. The model's sessions are
   then run again within the owner's ceiling of eight (three used).

**What stays valid.** The repair, the interface, the sessions' protocol, the measures, the delivery
and destination route, and the evidence tooling. A correction scope would reuse them.

## What the result does not say

A pass would not have been the pass of stage 3, and this failure is not a failure of stage 3 as a
whole. It is the result of this first checkpoint, under its box. The full static exterior and the
reassessment of comparison readiness are not reached.

## The box

One working day of three was used (2026-12-01). The box is not exhausted.

## The independent review

The reviewer was a separate subagent with fresh context (`claude-opus-5-5`), which wrote no file of
the candidate. Its first review, of `180748f4`, is in
[evidence/review-checkpoint/REVIEW.md](evidence/review-checkpoint/REVIEW.md). It rebuilt the GLB from
the accepted source, byte-identical to the record, ran the checks itself, and compared the session
records with the account. It did not accept the candidate, on four mandatory corrections of the
records:

- M1: the deviation bound;
- M2: five failed tool calls left out;
- M3: the offline web viewer not run;
- M4: factual errors.

None of them changed the result. After the corrections in `801c5019`
([RESPONSE.md](evidence/review-checkpoint/RESPONSE.md)), the same reviewer accepted the candidate
([REVIEW-2.md](evidence/review-checkpoint/REVIEW-2.md)). It then
accepted the record of the routine driver and the final decision at `71ba30f7` for integration
([REVIEW-3.md](evidence/review-checkpoint/REVIEW-3.md)).

| # | Check | Reviewer's verdict |
| --- | --- | --- |
| 1 | Proportions and recognition | fail |
| 2 | Surface quality | fail |
| 3 | Boundaries and openings | fail |
| 4 | Model control | pass |
| 5 | Geometry and delivery | pass |
| 6 | Destination evidence | pass, after the offline viewer was run. On `180748f4` it was "fail, on incomplete evidence only" |

**The gate passes only when all six checks pass and the review accepts (REQ-034). Three checks fail,
so the shell gate fails. The failed kind is shape control.**
