# C275: response to independent review 1

[Review 1](REVIEW.md) inspected `2732c263` and required changes: four mandatory findings and
ten optional ones. None changed a figure, an official outcome or the recommended next action.
The Director resolved every mandatory finding and all ten optional findings in the commit that
carries this record. The changed passages go back to the reviewer for a second look.

Section numbers are those of [REPORT.md](../../REPORT.md).

| Finding | Resolution | Where |
| --- | --- | --- |
| M1: H0 labelled "derived" | H0 is labelled an estimate (a difference between calls), as ANALYSIS-SPEC section 3.1 fixed. The provider's cache reads corroborate it: in all 55 later calls they cover the first request to within 2 tokens, which the Director verified separately. The three statements now carry the estimate label. `pairedValidDifferences.kind` in TOKEN-PARTS.json says "estimate" | REPORT.md section 7 (definitions, parts table, three bullets); `analysis/token_parts.py`; `evidence/run/TOKEN-PARTS.json` regenerated |
| M2: pack shares called measured | Now "estimated by bytes" | REMAINING-REQUIREMENTS.md, row T3 |
| M3: the cause denied to the language | Replaced by: "By the byte estimate, it lies mostly in what the interface's tools return. This run does not separate the language's own contribution to those responses, or anywhere else, from what the interface chooses to return." | REPORT.md section 14 |
| M4: row X1's sequences | Row X1 now states one sequence in 11 of 12 OntoKin and in all 12 Blender valid threads, and the two N1 patterns on each route with their counts | REPORT.md section 14, row X1 |
| O1 | Row X1 carries section 2's first-submission qualification | REPORT.md section 14 |
| O2 | The 78% is called a ratio of medians, beside the share summed over the 12 pairs (77.4%) and the per-pair range (70.0% to 78.6%). `token_parts.py` now computes both and publishes them | REPORT.md sections 7 and 14; REMAINING-REQUIREMENTS.md; TOKEN-PARTS.json |
| O3 | The T6 source substitution is listed among the departures from ANALYSIS-SPEC, with why `n1.predicate.passed` is `false` without being a failure | REPORT.md section 13 |
| O4 | "known, avoidable" is replaced by "a measured overhead, which a revised interface may reduce" | REPORT.md section 14; REMAINING-REQUIREMENTS.md |
| O5 | The established item says the division into parts is partly an estimate | REPORT.md section 15 |
| O6 | The first bullet now reads "Every N1 success is credited to the model's own refusal, the official mechanism", and names the three builds that the unit-checking script refused | REPORT.md section 4 |
| O7 | Section 1 now points to ANNOTATIONS.json for the quotes | REPORT.md section 1 |
| O8 | "full A1" now reads "the roadmap's gate A1" | REPORT.md section 15 |
| O9 | The reading is corrected as in M4 | `evidence/accounts/README.md` |
| O10 | The slot table has a column with the launch command's wall time of each slot | REPORT.md section 5 |

**The reviewer's "could not check" items:**

- **The copy on the internal disk:** its verification from the copy itself is recorded in
  PRESERVATION.json. Its place is not published, by DEC-008.
- **The REQ-027 checks:** recorded in `evidence/CHECKS.json` when the routine driver ends.
- **The account-address scan:** recorded in PUBLICATION-SCAN.json and repeated before each
  evidence commit.
- **Everything else** on that list stays as the review states it.

## After review 2

[Review 2](REVIEW-2.md) inspected `fa97b5c9` and accepted it: every finding of review 1 is
resolved, and no changed passage is wrong or unsupported. It added three optional findings,
resolved in the commit that carries this section:

| Finding | Resolution | Where |
| --- | --- | --- |
| N1: "Both add recorded facts" after a list of three | Now "All three add recorded facts or name their source" | REPORT.md section 13 |
| N2: "The median per-pair differences of the parts are estimates" | Now names the tool-response parts only; the first request's difference is measured | REPORT.md section 7 |
| N3: no focused test of the new fields of `paired_part_differences` | `test_token_parts.PairedDifferenceTests` on two made-up pairs: the ratio of medians, the summed share and the per-pair range; the analysis tests are now 27 and pass | `analysis/test_token_parts.py` |
