# C281: the Director's response to the independent review

The answers to the findings of [REVIEW.md](REVIEW.md) (`09548d4c`), written on 2026-12-03 (America/Denver)
after the review was merged at `b8a79de7`. None of the findings is mandatory, and no answer changes a verdict
or the gate's result.

| Finding | Answer | Where |
| --- | --- | --- |
| A1 The nose slot shows at 2,600 mm | Accepted. The decision carries it as a known limit of C280's closing construction, which this scope kept unchanged, with the product's refusal below 0.2 mm, and names its removal as work for a later scope | [DECISION.md](../../DECISION.md), "Known limits that the result carries" |
| A2 RUBRIC.md copied after the sessions | Accepted. The decision states that the rubric in force is C280's file, fixed before C280's first session and unchanged, and that the byte-identical copy was added at `a205bc5e`, after this scope's sessions | DECISION.md, opening paragraph "The rubric" |
| A3 (a) The correction pair: "nothing else visible changes" | Accepted: the cowl and the rear joint move 15 mm with the arch radius, a declared dependency | [VISUAL-ASSESSMENT.md](../VISUAL-ASSESSMENT.md), addendum |
| A3 (b) The greenhouse's top edges called declared creases | Accepted: the `top-edge` and `shoulder` knots are `bounded`, not sharp; the source declares no sharp edge there. They are explained creases, not declared ones. The decision's check 2 row says so | VISUAL-ASSESSMENT.md, addendum; DECISION.md, check 2 |
| A3 (c) C280's legs said to "meet" the tire | Accepted: they stand 13.07 mm off; "meet" holds only for C280's construction at 20 mm (3.56 mm) | VISUAL-ASSESSMENT.md, addendum |
| A4 Unreal's streaks and specks not named in check 6 | Accepted: named in the assessment's addendum under check 6 and in the decision's check 6 row, cause not established, with the renders' hashes in OUTPUTS.json | VISUAL-ASSESSMENT.md, addendum; DECISION.md, check 6 |
| A5 The arch's squarer shape and its fore-aft asymmetry | Accepted as an observation: recorded in the decision as a styling property of this construction, not a defect | DECISION.md, "Known limits that the result carries" |
| A6 The judged shell is not the store's last accepted revision | Accepted: the decision names the judged revision `a992c4d9…`, why it is judged (declared in MODEL-SESSIONS.md before the sessions) and the two recoveries after it | DECISION.md, "Result" |

The original text of the author's assessment is left as the reviewer read it; the corrections are an addendum.
