# C283 readiness review: second reading (TASK-023, REQ-018)

This is the same reviewer's second reading (a fresh-context Claude Code subagent, Opus 5.5, `claude-opus-5-5`), after
the author's answer [RESPONSE.md](RESPONSE.md). The first reading is [REVIEW.md](REVIEW.md) (`1578295b`; view notes
`62e9d0c7`). The machine-readable form is [REVIEW-2-RESULTS.json](REVIEW-2-RESULTS.json).

| | |
| --- | --- |
| Inspected commit | `5392177a68a3874b248575f338baa6426e85ed21` (`work/c283-geometry-repair`; the first reading's two commits merged unchanged in `ad011572`) |
| Worktree and branch | `OntoKin-worktrees/c283-readiness-review`, `work/c283-readiness-review`, fast-forwarded to the inspected commit; its own `.venv` |
| Read | RESPONSE.md; the diff `a14fc9b7..5392177a` of OWNER-DECISIONS.md, CRITERIA.md, READINESS.md, COVERAGE.json, COVERAGE.md, `checks/readiness_sequence.py`, `checks/coverage.py`, `checks/controls.py`, the new `checks/mesh_memory.py`, `evidence/READINESS-MESH-MEMORY.json` and `evidence/READINESS-SEQUENCE.json` |
| Not read in depth | `f2209a01` (the result checks, destination readers, freeze and session writers, before the freeze). It serves the result evaluation, not readiness; its tests run among the 71 below |

**Verdict: accepted.** Both mandatory findings are closed: M1 by the owner's recorded decision and a correction of the
record, and M2 by a change. The six results stay as the first reading gave them. Every advisory finding has been
answered, and the second reading has no new mandatory finding.

## Dispositions

| Finding | Disposition | What I checked |
| --- | --- | --- |
| M1 | **closed by decision** (and record correction) | OWNER-DECISIONS.md records the owner's answer ("Detail views (Recommended)", about 16:40Z on 2026-12-05) to a question that states both sides: DEC-008's whole-car views, REQ-010's blocking rule, and the inconclusive states. CRITERIA.md section 8 cites the decision. Its only change is that citation: no camera, region, measure or threshold changed. READINESS.md now says "no judged view inconclusive" and lists every whole-car state. I recounted them from READINESS-SEQUENCE.json and they match: 66 whole-car views, 26 inconclusive (both three-quarter views at all 11, `fresh-front` at `ex1`, `ex2`, `high`, `kept-front` at `low`), 40 passed, none failed; all 33 judged views passed. I cannot see the owner's message itself; I take the decision as recorded. |
| M2 | **closed** | `readiness_sequence.py` now keeps `mesh_memory_bytes` and `memory_limit` in every RS row. The re-assembled READINESS-SEQUENCE.json differs from the first reading's only in those 22 values (16,071,552 of 268,435,456 at each configuration), its code-revision fields and the new `raw_results_sha256`. I re-ran `checks/mesh_memory.py --run-dir OntoKin-local/c283/readiness-2` with its record outside Git. Its output equals the committed READINESS-MESH-MEMORY.json in every field but `code_revision`: the 14 partial revisions run from 1,762,152 to 16,071,552 bytes, each is the GLB the record judged, all are within limits, and the record's digest of the sequence file matches. READINESS.md's new row (16,071,552 bytes, margin 252,363,904) is right. |
| A1 | closed | `ex1`, `ex2` now "(2,700 mm)". |
| A2 | closed | A dated correction under the measure's decision gives `high` +6.17 against 6.18 and `low` +0.57 against 1.0, which match my reproduction of the first measure. The earlier answer is left as it was. |
| A3 | closed | Stated in READINESS.md ("Known limits of the measure"): candidate B's rear view went from 1.24 against 1.12 to 0.98 against 1.0. |
| A4 | closed | Same paragraph: −8.6 and −7.5, from 6 and 4 path rows; this matches my per-row reading. |
| A5 | closed | Two rows: 2,612 bytes for a building action (margin 13,772) and 9,643 bytes for an inspection (margin 6,741), each against 16,384. Arithmetic checked. |
| A6 | closed | The arch remark names B2; the highlight remark states what the scale can and cannot show. |
| A7 | closed | The matrix changed only in the `check` text of the 11 `cfg/*/CB-control` entries; `coverage.py --check` passes; COVERAGE.md and the docstring of `controls.py` agree. |
| A8 | closed | `raw_results_sha256` `584f747d…160c` equals my digest of the kept file. The two views records are unchanged (`139746fe…`, `07194815…`), so the re-assembly kept the first measure's record. |
| A9 | closed | The unverifiable phase timings were removed; the wall time stays. |

## Re-run in this reading

All with this worktree's `.venv/bin/python -B` and the resolved temporary directory; outputs outside Git
(`OntoKin-local/c283/readiness-review/reading-2/`).

| Run | Result |
| --- | --- |
| `unittest discover -s S/checks` | 71 tests, OK |
| `unittest discover -s S/sessions` | 14 tests, OK, 2 skipped (no session records yet) |
| `coverage.py --check` | COVERAGE.json is the build's |
| `coverage.py --evaluate readiness --output` | byte-identical to COVERAGE-READINESS.json (unchanged): 524 entries, 491 passed, 33 not applicable, result passed |
| `checks/mesh_memory.py --run-dir …/readiness-2` (record outside Git) | passed; equal to the committed record except `code_revision` |
| READINESS.md's new figures against the evidence | whole-car states and counts, mesh memory values and margins, tool-result margins, the A2 and A3 figures: all match |
| digests of `raw.pickle` and the two views records | as recorded |
| the documentation verifier | no failures |
| scan of the scope's committed files | no machine path, credential, account name or email address in a record; scripts' guards only |

The product, `tools/` and `examples/` did not change in `a14fc9b7..5392177a`. The first reading's re-runs of CB, CV,
T2 and the controls therefore still apply, and I did not repeat them.

## Advisory notes of this reading

- **N1.** The partial revisions' mesh memory lives in READINESS-MESH-MEMORY.json, which no matrix entry reads, while
  READINESS-SEQUENCE.json's partial RS rows still lack the key. The coverage evaluation would not notice if the file
  went missing. A fresh run of the sequence would write the values into the rows itself (the code now keeps them), so
  this concerns only run 2's record.
- **N2.** The second evaluation will read the result checks of `f2209a01`, which this reading did not review. That
  commit belongs to the integration review.

## Acceptance

**Accepted.** The readiness record now states REQ-017's six results faithfully. M1 is closed by the owner's recorded
decision, M2 by a change, and no mandatory finding is open. Under REQ-018 the first model session may start once the
other preconditions of the plan hold (the freeze of REQ-019).
