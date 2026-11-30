# C275 requirements audit

This audit serves TASK-027. **It is a self-review by the Director**, who launched the run and
wrote the report. It does not satisfy REQ-023, the independent review, which is in
[evidence/review-1/](evidence/review-1/REVIEW.md).

- **Audited revision:** the candidate on `work/c275-measured-agent-trial`, against the base
  `e4236225d383408f14af79cee5e2f9b7a0f95b9e`.
- **Requirements:** those of TRD-20261129-22EAACD0, revision 2.
- **States:** *met*, *partly met* or *open*. A partly met requirement is not rounded up.

## The requirements

| Req. | State | Evidence for each acceptance line |
| --- | --- | --- |
| REQ-001 | met | (1) No C275 record, branch or worktree existed before the owner's instruction; the startup report says so, and the plan's approval was not that instruction ([REQUIREMENTS.md](../../workflow/tasks/C275/REQUIREMENTS.md)). (2) The startup report named the branch, both heads, the tracked and untracked changes, the worktrees, the work branches and the lease before the first change ([SESSION.md](../../workflow/tasks/C275/SESSION.md)). (3) `task.json` names mode `local`, base `e4236225` as IR's revision, and the TRD by ID, revision and SHA-256. |
| REQ-002 | met | (1) No bound path differs from `74d541e2`; the code digest is `6a6d362d…9fbe9eb` at the candidate; RUN-PLAN.json is `f0338df8…` and the amendment `9bca9b25…`, both measured. (2) PROTOCOL.md, SCORING.md and corpus.json of C253, TRIAL-CONTRACT.md of C274 and the `evidence/` directories of C272 to C274 equal the base byte for byte. (3) No tolerance, endpoint, expected value, limit, order, scoring term or expectation changed. (4) TRIAL-ADMISSION.json changed in `authorization.measuredRun` only (commit `e35ff509`); every added file is outside the bound paths. (5) No correction under REQ-010 occurred. |
| REQ-003 | met | (1) `preflight.json`: all 14 checks passed with `--provider cli`, the access boundary among them ([PREFLIGHT.json](evidence/launch/PREFLIGHT.json)). (2) After the last attempt the bindings equal the admitted ones, with the same head and clean tree; the field-by-field comparison with the measurement before is empty ([BINDINGS-AFTER.json](evidence/launch/BINDINGS-AFTER.json)). (3) Nothing changed the checkout, its environment or the client between the two measurements ([LAUNCH-RECORD.md](LAUNCH-RECORD.md)); the ignored bytecode written ten hours earlier is reported ([REPORT.md](REPORT.md), section 13). (4) No difference was found, so no attempt is flagged. |
| REQ-004 | met | (1) `authorization.measuredRun` holds the date, the method `cli` and `ceiling.countedTokens` 19,958,400, as the owner gave it. (2) It was recorded by commit `e35ff509` before the launch; that commit changes nothing else and no bound path. (3) The admission record, the launch record and the report call the ceiling the maximum authorized exposure, and say it is no prediction, price or guarantee. (4) No API key was read or used; the adapter's only real-model calls were the 36 attempts. (5) The authorization came from the owner's answer, not from the plan's approval. |
| REQ-005 | met | (1) B1 to B4 carry IR's meanings in [LAUNCH-RECORD.md](LAUNCH-RECORD.md) and in REPORT.md, section 10. (2) No figure in money; no planning figure is presented as consumption. (3) The measured 836,358 counted tokens are set beside B1 to B3 (REPORT.md, section 10). |
| REQ-006 | met | (1) The allowance as the owner reported it ("Plenty left"), by what means and when; the session read no figure. (2) The owner was told that other heavy sessions compete. (3) During the run the session only waited and read; no subagent and no other model work. (4) The actual times are in REPORT.md, section 12, apart from the sum of the limits. |
| REQ-007 | met | (1) [EFFICIENCY-DECISION.md](EFFICIENCY-DECISION.md) quotes the decision character for character, and names the owner, the date and U02; its commit `2081ccaf` (03:43:23Z) is earlier than the preflight (13:53:40Z). (2) It states the starting proposal, the rule to be frozen and the project-choice status. (3) It states what does not change. (4) No record draws an investment conclusion from the ratios. |
| REQ-008 | met | (1) 36 slots in RP's order, 24 valid and 12 N1, 18 per route, one model configuration ([SLOTS.json](evidence/run/SLOTS.json); its order equals `qualify_trial.py schedule`). (2) The output directory was new and outside every checkout. (3) No person or agent took part in a thread, and no human correction was made. (4) No frozen case was given to a real model before the run; no input was tuned. |
| REQ-009 | met | No interruption occurred: no `reconcile`, `continue` or rerun; `reconciliations` and `abandonedBeforeStart` are empty; the wrapper did not halt. The acceptance lines on interruptions have no instance; the record of TASK-014 says so. |
| REQ-010 | met | The launch was not refused. No correction was needed or made; no attempt started under a failing check. |
| REQ-011 | met | (1) The run directory is kept as written; 36 of 36 chains verify; [RAW-INVENTORY.json](evidence/RAW-INVENTORY.json) gives path, size and SHA-256 of every file, the rebuild environment excepted and named. (2) A second durable form exists: the archive, verified against the inventory, and its copy on the Mac internal disk, verified from the copy ([PRESERVATION.json](evidence/PRESERVATION.json)). (3) The official tables and per-attempt data are published in `evidence/run/`. (4) [PUBLICATION-SCAN.json](evidence/PUBLICATION-SCAN.json): 75 files, no match, with the account's address read at run time. |
| REQ-012 | met | (1) The official results are the launch command's `results.json`; its SHA-256 and the locked component-score digest are recorded in RUN-SUMMARY.json. (2) No score was edited, re-judged or removed. (3) No evaluator fault occurred, and the analysis is `valid`. (4) The state is named: `qualification_pass_or_faults_identified`. |
| REQ-013 | met | (1) The slot table has 36 rows with every named column (REPORT.md, section 5; SLOTS.json). (2) Counts by route, with N1 apart (T2). (3) No provider failure occurred; the sensitivity summary stands beside the primary one. (4) No usage figure is missing; the scripts' tests show missing figures stay missing. (5) No slot failed to run, and none was abandoned (T11). |
| REQ-014 | met | (1) The first result stated is final success on V1 and V2 per route (REPORT.md, section 1). (2) The first-submission qualification appears with every first-submission figure. (3) The paired table and all six outcomes per case and route (section 3). (4) No population interval, with the reason. |
| REQ-015 | met | (1) No attempt is officially unsuccessful; the A1 examination list is empty and says so. (2) All 12 N1 passes by the agent's own refusal have their explanations quoted and examined for A2 ([ANNOTATIONS.json](evidence/ANNOTATIONS.json)). (3) Readings are marked; official and annotated counts are side by side (section 6). (4) No class was added after the results. |
| REQ-016 | met | (1) The N1 table has its own denominator and gives the mechanism and the accepted-state checks for each of the 12 (section 4). (2) The four mechanisms are counted apart; none came from the runner alone. (3) No refusal on V1 or V2. The column of route diagnostics met before a refusal was added after the results and is named so. |
| REQ-017 | met | (1) Parts by route as totals and shares, with the largest named ([TOKEN-PARTS.json](evidence/run/TOKEN-PARTS.json); REPORT.md, section 7). (2) The delimitation is stated, and the parts do not overlap except the labelled repairs cut. (3) Measured and estimated figures are labelled everywhere. (4) Whether OntoKin's tool responses and their repetition dominate is stated, as the basis of X3. (5) The first request, response sizes and output are set beside WORKLOAD.md and the output limit. (6) No counting call was made. (7) For every attempt the parts add up to its official total. |
| REQ-018 | met | (1) Median joint-success ratio, paired differences in tokens and time, and no pair left out (section 8). (2) The same passage says the figures describe three cases of one family and decide nothing about investment. |
| REQ-019 | met | (1) 36 accounts in `ontokin.c274.usage-account/1`, one for each started attempt, made from the record alone by the unchanged `account.py --json`. (2) The summary uses the same headings for both routes ([accounts](evidence/accounts/README.md)). (3) Facts and readings are kept apart, and readings are marked. (4) Inputs, limits and runner were the same for the last attempt as for the first: the measurements before and after the run are equal. |
| REQ-020 | met | (1) The report cites C273's and C274's effort records for each route and the shared parts, and adds this scope's effort ([EFFORT.md](EFFORT.md)); the application reports no cumulative model usage for the session. (2) No money; no division over assumed tasks. |
| REQ-021 | met | (1) The summary names the limits beside the result (section 1). (2) No record states or implies an advantage, an effect of syntax apart from the workflow, other assemblies, or readiness beyond this family, host and model (section 15). (3) Success is equal, and the report says the broader value stays unresolved. Tokens differ, and the report says the difference belongs to the complete workflows. |
| REQ-022 | met | (1) The table of refused launches, halts, interruptions and superseded runs states that none occurred, with the records (section 13). (2) No defect of the runner, checks or inputs was found. The recorded items are named: the preservation command, the bytecode and the departures. |
| REQ-023 | met | (1) [REVIEW.md](evidence/review-1/REVIEW.md) names the reviewer (a separate subagent with fresh context; the owner's private memory index and the project instruction files were in its context), the inspected revision `2732c263`, the records it read and every command it ran. (2) It checked all eight items from the raw records, by its own scripts: all hold except four labels and statements (M1 to M4). (3) Every mandatory finding was resolved ([RESPONSE.md](evidence/review-1/RESPONSE.md)). Review 2 accepted `fa97b5c9`, and a confirmation accepted `57c4efa8`; the report that is integrated is the reviewed one. (4) The review started at about 14:27Z, after the run had ended at 14:08Z. (5) Its assignment ([ASSIGNMENT.md](evidence/review-1/ASSIGNMENT.md)) follows the worker template and gave no conclusion to confirm. (6) It states what it could not check. |
| REQ-024 | met, pending the owner's selection | (1) The report names X3 and gives, for each of X1 to X5, the measured facts and the reason (section 14). (2) The X3 recommendation carries IR's description and the separately admitted measurement. (3) No guardrail violation and no evaluator fault, so neither bound applies. (4) No threshold is invented. (5) CURRENT's suggested task is set at closing (TASK-031). |
| REQ-025 | met | (1) [REMAINING-REQUIREMENTS.md](REMAINING-REQUIREMENTS.md) states every named entry, with K1 to K5 as proposals, beside C274's unchanged list. (2) It gives each entry of C274's list its state, records U02 as decided, and keeps the complete rule as still to be frozen. (3) Nothing of the later study was built or run. |
| REQ-026 | met | The branch holds no change for memory M3 or M4, the C260 groups, receivers, the language, physics or the known failing test. Nothing changed under `ontokin/`, `tools/`, `tests/`, `examples/` or `pyproject.toml`. No defect needed handing on. |
| REQ-027 | met | (1) The documentation verifier and the workflow check pass at the candidate; every added tool has focused tests (launch 20, analysis 27); the routine driver ran in a clean detached worktree at `2732c263` and failed only by main's known baseline, with the same failing ID, failure block, skips and test count as main's run `3b723bd4` ([CHECKS.json](evidence/CHECKS.json)). (2) No check ran in the executing checkout between the two measurements. (3) CHECKS.json names the commands, executor, interpreter, outcomes and what was not run. |
| REQ-028 | open | Integration and closing follow the independent review (PHASE-007). |
| REQ-029 | met | (1) PLAN.md gives an estimate for each phase. The times are below, and none exceeded its estimate materially. (2) No requirement was read as asking for a second run, a new framework, a renewed review of C272 to C274 or a change of the admitted setup. |

## Every changed file

| Files | Serves |
| --- | --- |
| `TRDs/trd_c253-measured-agent-trial-…_2026-11-29.md` | DEC-004: the approved requirements, byte-identical to the owner's copy |
| `docs/engineering/localized-repair-c274/TRIAL-ADMISSION.json` | REQ-004: `authorization.measuredRun` only |
| `docs/workflow/tasks/C275/` (REQUIREMENTS, PLAN, task.json, SESSION) | REQ-001, PROTOCOL section 3: the task record and checkpoint |
| `README.md`, `EFFORT.md` | REQ-020, REQ-029: the scope's index and effort |
| `EFFICIENCY-DECISION.md` | REQ-007 |
| `ANALYSIS-SPEC.md` | DEC-009, REQ-013 to REQ-018, REQ-024 |
| `launch/` (2 scripts, 2 test files) | REQ-003, REQ-009, DEC-007 |
| `LAUNCH-RECORD.md` | REQ-004 to REQ-006, REQ-008 to REQ-010, REQ-022 |
| `analysis/preserve.py`, `test_preserve.py` | REQ-011 |
| `analysis/runread.py`, `tables.py`, `token_parts.py`, `accounts.py` and their tests | REQ-013 to REQ-019 |
| `analysis/scan.py`, `test_scan.py` | REQ-011 |
| `evidence/launch/` | REQ-003, REQ-008 |
| `evidence/RAW-INVENTORY.json`, `evidence/PRESERVATION.json` | REQ-011 |
| `evidence/run/` | REQ-012 to REQ-014, REQ-016 to REQ-018 |
| `evidence/accounts/` | REQ-019 |
| `evidence/ANNOTATIONS.json` | REQ-015 |
| `evidence/PUBLICATION-SCAN.json` | REQ-011 |
| `REPORT.md` | REQ-004 to REQ-007, REQ-012 to REQ-024, REQ-026 |
| `REMAINING-REQUIREMENTS.md` | REQ-024, REQ-025 |
| `REQUIREMENTS-AUDIT.md`, `evidence/CHECKS.json` | REQ-027, REQ-029 |

## Time of each phase against its estimate

The times are measured from the session's printed timestamps ([EFFORT.md](EFFORT.md)). The
waiting for the owner is not counted.

| Phase | Estimate (DEC-014) | Measured |
| --- | --- | --- |
| PHASE-001 | about 25 min | about 12 min |
| PHASE-002 | 60 to 90 min, plus the owner's answers | about 10 min before the question, and 2 min after the answers; the owner's answers took about 10 h |
| PHASE-003 | unattended; the attempt limits sum to 6 h | the run took 14 min 36 s; the measurements under 1 min each |
| PHASE-004 | 30 to 45 min | about 4 min |
| PHASE-005 | 2.5 to 3.5 h | about 13 min |
| PHASE-006 | 90 to 120 min | 14:24Z to about 14:50Z, about 26 min: the routine driver's 22 min 19 s of machine time in parallel with this audit, review 1 (about 14 min), the fixes, review 2 and the confirmation |
| PHASE-007 | 25 to 35 min | in INTEGRATION.json |

No phase exceeded its estimate.
