# Response to the first independent review of MEMORY-M2-20261128

The review of `e0a982f1` ([REVIEW.md](REVIEW.md), the reviewer's text unchanged) required changes:
four mandatory findings and twelve optional observations. This records what the Director changed
for each and where.

## Mandatory findings

| Finding | Resolution | Commit |
| --- | --- | --- |
| M-1: default ranked recall warns only about staleness carried by `status`; a current record with an earlier-context review and a predecessor left `current` after its successor named it come back unwarned | Both states are now left out by default and counted (`excluded_by_review`, `excluded_with_successor`), and carry `review_historical_only`, `review_not_applicable` or `successor_exists` when history is included or the ID is named. Tests `ReviewOneFindingTests.test_review_verdicts_of_an_earlier_context_are_excluded_and_marked` and `test_a_record_with_a_successor_is_excluded_and_marked_whatever_its_status`, from the reviewer's CE-1 to CE-3. Neither state occurs in the real catalogs, and the measured results did not change. `check` and the audit still accept a predecessor left `current`; the ranked lookup now never presents it as current | `eb35a9dc`; policy `3b723bd4` |
| M-2: a compact reference drops `scope` and `review` while its output says it keeps scope | The compact record now keeps `scope`, `claim_class` and `review`, and the output text, the docstring and the policy name exactly what it keeps. Test `test_compact_reference_keeps_scope_claim_class_and_review` | `eb35a9dc`; policy `3b723bd4` |
| M-3: the policy says the working-tree reader refuses a mixed pair, which holds only when the halves contradict each other | Policy step 3 of the recovery now says so and that otherwise only the dirty state and the expected digests show the half-applied update; UPDATE-EXERCISES.md and ACCEPTANCE.md say the same | `3b723bd4` and the records commit of this response |
| M-4: CHECKS.json and ACCEPTANCE.md describe `4bfd28ab`, and ACCEPTANCE.md says that `memory.json` is unchanged | The checks were run again on the final candidate: the routine driver at the code-final revision `3b723bd4`, and the focused checks and the documentation verifier at the candidate itself; CHECKS.json and ACCEPTANCE.md name those revisions and correct both statements | the checks commit after this response |

## Optional observations

| Observation | Disposition |
| --- | --- |
| O-1: `context_only` support gives `reviewed_current` without a warning | `support_context_only` warning added (`eb35a9dc`) |
| O-2: capability statuses carry no note | Every capability now carries a note on what its status means (`eb35a9dc`) |
| O-3: checkpoint pointers stale at the candidate | CURRENT, SESSION.md, task.json and PLAN.md updated in the records commit of this response |
| O-4: `memory-local-state-in-checkpoint` needs review after M2's PROTOCOL change | Re-reviewed: its review rests on PROTOCOL section 3, unchanged; the input binding now pins the current version (`b1466959`) |
| O-5: the audit schema gained fields without a stated rule | The policy states that additive fields keep the version and names the three (`3b723bd4`) |
| O-6: the limits check predates two catalog changes; the budget counts compact JSON | LIMITS-CHECK.json measured again at `3b723bd4` (42 entries, five largest 19,702), the old check kept as earlier; the policy says that the printed output is larger (`f4a88cf6`, `3b723bd4`) |
| O-7: "digit, hyphen, underscore or dot"; the final-y rule | IDs cannot contain dots, so the policy now says "digit, hyphen or underscore" and names the final-y rule. The observation's other part does not hold: `TOKEN` joins parts by `.`, `_`, `/` and `-`, so `mem_one` stays one token and an underscore ID counts as named inside a longer query, as the helper confirms (`3b723bd4`) |
| O-8: the third misleading rule cannot fail in the ranked mode | Said in RETRIEVAL.md, with the M-1 states that no rule would have caught |
| O-9: MEM-AC-14 used one working tree | Said in UPDATE-EXERCISES.md |
| O-10: the session skill names `python3` | It now names `.venv/bin/python` for local sessions (`3b723bd4`) |
| O-11: the assignment did not record the reviewer's launch | Recorded in ASSIGNMENT.md, section "Launch and independence, as observed" |
| O-12: `--limit 0` is accepted in the literal mode | Refused like any other ranked-only option; test `test_zero_valued_ranked_options_are_refused_in_the_literal_mode` (`eb35a9dc`) |

The ranked lookup changed after the ranking was frozen. The held-back entries had already been
opened, so the measurement after these changes, at `f4a88cf6`, does not present them as unseen;
its results equal those at `d7d12f47` in every class ([RETRIEVAL.md](../RETRIEVAL.md)).

## The re-review

The re-review of `c593ce4f` ([REVIEW-2.md](REVIEW-2.md)) accepted the candidate with no mandatory
finding and confirmed the Director's correction of O-7. Its seven optional observations:

| Observation | Disposition |
| --- | --- |
| R2-O1: the comment above `DEFAULT_BUDGET` says 41 entries; there are 42 | Left for the next change of the module: correcting a comment in `tools/` would make the routine driver's run no longer apply by identity, and a new 23-minute run for a comment is out of proportion (REQ-052). Named in the closing report |
| R2-O2: ACCEPTANCE.md omits `09b37fd1` among the catalog changes | Added in the records commit after the re-review |
| R2-O3: "every row equals" at `3bec31dc` holds for the scored fields, not for output sizes | RETRIEVAL.md now says so, with the reasons for the size differences |
| R2-O4: next actions still name the checks record | CURRENT, task.json and SESSION.md now name integration |
| R2-O5: a compact reference saves little | A trade-off of keeping scope, claim class and review, named in the closing report |
| R2-O6: the output's `lifecycle` block does not name the two new exclusions | Left with R2-O1, for the same reason; the counts and the policy name them. Named in the closing report |
| R2-O7: CHECKS.json's `candidate` label | CHECKS.json gains a `labels` field that says which revision each part names |

The commit that records these changes changes records only; it is the one integrated.
