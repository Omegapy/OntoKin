# C283 result review, third reading: the decision (TASK-041, TASK-042; REQ-029, REQ-027, REQ-015)

| Item | Value |
| --- | --- |
| Reviewer | the same fresh-context Claude Code subagent as [REVIEW.md](REVIEW.md) and [REVIEW-2.md](REVIEW-2.md), model `claude-opus-5-5`; it wrote no file of the candidate |
| Inspected commit | `f76fdd63db734eb4f74f4b1f061acb5d6839141d` (the decision, directly on the second reading's `28778237`), fast-forwarded into `work/c283-result-review` |
| Worktree | `OntoKin-worktrees/c283-readiness-review`, the worktree's `.venv` (Python 3.12.13), `TMPDIR` resolved |
| Date | 2026-12-05; times in REVIEW-3-RESULTS.json |
| Outputs | none added under `OntoKin-local/c283/`. This reading's scratch outputs stayed outside it, so OUTPUTS.json's listing of `review/` stays exact |

## What was read

- [DECISION.md](../../DECISION.md), whole, against the evidence and against REQ-029's four acceptance lines in the
  TRD.
- The diff `28778237..f76fdd63`:
  - REPORT.md's opening paragraph;
  - REQUIREMENTS-AUDIT.md, "At the decision";
  - RESPONSE.md, "After the second reading";
  - `checks/result_table.py` and `checks/freeze_record.py`;
  - FREEZE-CHECK.json, OUTPUTS.json, RESULTS.md and RESULTS.json;
  - EFFORT.json and EFFORT.md (entry 21);
  - `docs/workflow/tasks/C283/task.json`.

## What was rerun and checked

| Check | Result |
| --- | --- |
| `checks/result_table.py`, before this reading's files were added | RESULTS.md and evidence/RESULTS.json are **byte-identical** to the committed files (`shasum -c` OK); `git status` was clean afterwards |
| `checks/freeze_record.py --check` with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=4242` | Exit 0 both times. Each output is **byte-identical** to evidence/FREEZE-CHECK.json (`cmp`), so the order is now stable. The recorded `now` hashes of `freeze_record.py` (`039551c1…`) and `result_table.py` (`35f195cd…`) equal the files |
| The two changes to the writers | `result_table.py`: one note's field name, now `unreal.glazing_and_lamps.observed`, which is DESTINATIONS.json's field. `freeze_record.py`: `sorted(...)` over the added files. Neither touches a reading or an outcome |
| OUTPUTS.json (written at `28778237`), spot-checked | 20 entries (12 in `review/`, 8 random across runs) and the first and last entries of `checks`, `regenerate`, `c282-at-candidate` and the top level: path, bytes and SHA-256 all equal. Every file under `review/` was recomputed: 293 files, 1,882,874,168 bytes, `listing_sha256` `93f0b6f5…7f01` equal. The `checks` run was recomputed: 22,472 files, `listing_sha256` equal |
| `ontokin/` and `pyproject.toml` from the freeze (`97741598`) to `f76fdd63` | no change |
| SESSIONS.json | all five sessions carry served `sha256:f3172cca…1f86` and code `sha256:4ff2b7fd…b75a`, as DECISION.md says |
| EXERCISES.json against DECISION.md's table of edits | revisions `74af3150 → 40520d95 → 1c0a16f7 → 6597917a → 29db844c → 51957683`; refusals `OKL-E-UNIT` (session 4, call 4) and `OKL-E-REVISION` (call 11); structural successes [1, 2, 4]; all equal |
| C282's repairs | DECISION.md's C282 table matches C282's DECISION.md, "Repairs for one object or task", row for row. This scope's prepared-object changes in `examples/` are the two commits for the floor closure (`daf26564`) and the 13 by 13 enclosure (`dcac7c7d`), as listed |
| The links DECISION.md adds | the TRD anchor "RH6 on what follows a pass (section 5)" and DR's "The pause of formal comparison" exist. The documentation verifier reports 29 sources, no failure. `tools/chat_workflow.py check` passes (27 tasks) |
| Margins and the box | 98,868 against 100,000 (1.13 %); 193,140 against 200,000 (3.43 %); two working days used (2026-12-04 and 2026-12-05, REQUIREMENTS-AUDIT REQ-002); five of six sessions |
| EFFORT entry 21 | 20:31:44Z to 21:09:51Z is 38.1 minutes; validation 440 + 38 = 478; total 542. My times are quoted correctly |

## DECISION.md against REQ-029's acceptance lines

1. **Verdicts with their evidence, by the Director and by the reviewer separately, for each of the eight areas and each
   of the four parts:** met. The reviewer's column copies my verdicts correctly (all pass; all held). The gate's two
   conditions are stated: every area passes, and the review accepts (REVIEW-2-RESULTS.json). Comparison readiness is
   stated as reached only on the gate and all four parts.
2. **Every repair of C282 and this scope for one object or check, with its cause, and the outcome with the reasons
   against the other two:** met.
   - The tables are complete against the evidence I could check.
   - The weighing of the third outcome is honest. It counts the seven prepared-object repairs across both scopes,
     including this scope's two. It says that these two are the bounded repairs D282 proposed in advance, and that
     none followed the freeze. It names what would make the third outcome right for a later result.
   - One phrase is narrower than the record it rests on: "did not require it in the judged run". The paragraph around
     it states the preparation's repairs, so it does not mislead.
3. **The recommendation as a proposal, naming RH6's section 5 and DR's conditions on the next study:** met, with
   both links resolving.
4. **What follows is the owner's selection:** met. STATUS and CURRENT are left to the closing records, as the line
   allows.

## The findings

| ID | Severity | Status | Reading |
| --- | --- | --- | --- |
| P1 to P7 | mandatory (P1, P2); advisory | closed (REVIEW-2.md) | Unchanged by this commit. DECISION.md restates them correctly |
| P8 | advisory | recorded for later | Still applies. The sorting change to `freeze_record.py` was made after the second reading under the same two decisions, and its own DECIDED table justifies it. I compared it by hand: it is only an ordering fix. Recorded in RESPONSE.md and DECISION.md |
| P9 | advisory | recorded for later | Unchanged; DECISION.md states it |
| **P10** | advisory | open | **DECISION.md, "The eight areas", Evidence row:** "[evidence/OUTPUTS.json] matches its 1,643 files" describes the manifest I checked at `f4281af7` (1,643 listed entries, not files). The committed OUTPUTS.json was rewritten at `28778237` and lists 1,792 entries over 26,726 files, three runs summarized by a listing hash. Correct to: "evidence/OUTPUTS.json: the reviewer matched its 1,643 listed entries at `f4281af7`; written again at `28778237`, it lists 1,792 entries over 26,726 files, and the reviewer reproduced the `review/` and `checks/` listings" |
| **P11** | advisory | open | **DECISION.md, "The eight areas", Geometry row:** the clause "and CB at the nine whole revisions" cites only evidence/CONTROLS.json, which holds the judged revision's controls. CB at the nine whole revisions is in evidence/RESULT-CHECKS.json `revisions[*].closing.controls.CB`. Add that citation |
| **P12** | advisory | open | **DECISION.md, "The criteria, the scripts and the interface after the sessions", and "The outcome", item 2:** the text says each frozen judge "reported a failure where its own measure passed". Run 1 of the result judge (RESULT-CHECKS-RUN-1.json) failed ID at revisions 15 to 21, but it left the six enclosure revisions **inconclusive**, not failed. Say "a failure or an inconclusive result, never a pass". The fail-safe conclusion stands |

**New findings:** P10, P11 and P12, all advisory. None changes a verdict, and none concerns the geometry, the
delivered files or the model's work. I found nothing else in the decision that the evidence does not support.

## Verdicts

The eight areas: all **pass**. The four parts of the resume condition: all **held**. These are unchanged from REVIEW.md
and REVIEW-2.md; this commit changes records and two writers, not evidence.

**Open mandatory findings:** none.

**accepts: true.** The decision and the records it rests on state the rebuilt and rerun result faithfully, and
DECISION.md meets REQ-029's acceptance lines. P10 to P12 are advisory precision corrections that the Director may
make before the integration; they do not condition acceptance. As before, "accepts" concerns the records'
faithfulness. Whether the gate passes is the decision's.
