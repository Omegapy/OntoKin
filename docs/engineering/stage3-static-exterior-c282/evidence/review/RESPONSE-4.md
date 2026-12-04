# C282: the Director's response to the review's fourth reading

Written on 2026-12-04 (America/Denver), after [REVIEW-4.md](REVIEW-4.md) (`87bd2013`) was merged into
`work/c282-static-exterior` at `588071ad`. The fourth reading closed R4, A12 and A13 and accepts: no mandatory
finding is open. It found the advisories A14 to A17.

| ID | Answer |
| --- | --- |
| A14 | Fixed by the reviewer in its own record: REVIEW-3.md line 75 quotes the link as code text (`23ef54ff`, merged here). The documentation verifier passes with no failure |
| A15 | Accepted. The result table now treats a superseded check as passing only when the check named in `superseded_by` exists in CHECKS.json and passed |
| A16 | Accepted. The audit's REQ-033 and REQ-038 lines say what was written after the audit, each marked *Later* |
| A17 | Accepted. DECISION.md now says that two areas fail (Exterior completeness and Geometry), that the non-car task fails, and that the review passes and accepts. Its Review row gives the four readings |

None of these changes a verdict or the decision. The reviewer is not asked to read again: each answer is an
advisory's, and the reviewer's acceptance stands.
