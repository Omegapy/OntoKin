# C275 independent review 1

This record serves REQ-023. It audits the report of the measured C253 agent trial
([REPORT.md](../../REPORT.md)) and its published evidence against the preserved raw records
of the run.

## Reviewer, candidate and context

| Item | Value |
| --- | --- |
| Reviewer | A subagent (Claude Opus 5.5, `claude-opus-5-5`) that the Director's Claude Code session in the Claude desktop application started for this review. It took no part in the launch, the monitoring, the analysis or the writing of the report. It is the same model as the trial's, so independence here is of the worker and its context, not of the model |
| Context received | The Director's assignment message (the task, the places, the eight checks and the rules); the project instruction files `CLAUDE.md` and `AGENTS.md`, which the application loads; the owner's private auto-memory index (two one-line entries, neither about C275; the memory files were not opened); a `git status` snapshot of the main checkout. Nothing of the Director's conversation |
| Inspected revision | `2732c263b1340ee66dae91660a29c9b6ef632dc7` on `work/c275-review`, clean tree |
| Executor | The review worktree's own `.venv`, run as `.venv/bin/python -I -B` from the worktree's top: CPython 3.12.13 on the owner's Mac (macOS, arm64). Scratch output and the reviewer's scripts under `<OntoKin-local>/c275/review-1/` |
| Date | 2026-11-30, from about 14:27Z to 14:42Z, after the run had ended (14:08:08Z) |
| Acceptance criteria | REQ-023 of TRD-20261129-22EAACD0, with REQ-011 to REQ-019, REQ-021 and REQ-024 as needed; [ANALYSIS-SPEC.md](../../ANALYSIS-SPEC.md) as fixed before the run |

Nothing called a model, used an API key or the network. Nothing was written into the run
directory, the archive, the executing checkout or the main checkout.

## Records read

- In the candidate: `REPORT.md`, `ANALYSIS-SPEC.md`, `LAUNCH-RECORD.md`,
  `REMAINING-REQUIREMENTS.md`, `EFFICIENCY-DECISION.md`, `EFFORT.md`, `README.md`;
  `evidence/run/{SLOTS,RUN-SUMMARY,TOKEN-PARTS}.json`, `evidence/ANNOTATIONS.json`,
  `evidence/RAW-INVENTORY.json`, `evidence/PRESERVATION.json`, `evidence/PUBLICATION-SCAN.json`,
  `evidence/launch/*`, `evidence/accounts/README.md`; `analysis/token_parts.py` (its byte
  division) and the headers of `analysis/tables.py` and `analysis/runread.py`; the diff of
  `docs/engineering/localized-repair-c274/TRIAL-ADMISSION.json`.
- The frozen setup: C274's `TRIAL-CONTRACT.md` (sections 4, 6, 8 to 11 and appendix A),
  `checks/attempt_record.py` (header), `checks/outcomes.py` (`_fixed`, `_digest`, `_tables`,
  `summarize`), `inputs/INPUTS.json`, `evidence/received-information/RECEIVED.json`; the
  roadmap's gate A1.
- The raw records, read only: `<OntoKin-local>/c275/measured/run-1/` (`results.json`,
  `run-state.json`, `labels.json`, `preflight.json`, all 36 `attempts/<id>/attempt.jsonl`,
  `judgment.json` and `bytes/`, the 36 `cli/<id>/given.json`), `run-1.console.log`,
  `run-1.watch.json`, `run-1.started-at.txt`, `<OntoKin-local>/c275/launch/bindings-before.json`
  and `bindings-after.json`, and `<OntoKin-local>/c275/archive/c275-run-1-raw-records.tar.gz`
  (read as a stream, never extracted).

## What was run

All Python ran as `.venv/bin/python -I -B`. `rN_*.py` are the reviewer's own scripts under
`<OntoKin-local>/c275/review-1/scripts/`; they import nothing of the scope.

| Command | Outcome |
| --- | --- |
| `git status --short`, `git rev-parse HEAD`, `git branch --show-current` | clean; `2732c263…`; `work/c275-review` |
| `git diff --stat e4236225..HEAD`; `git diff e4236225..HEAD -- docs/engineering/localized-repair-c274/` | 76 files; outside C275's own paths only `TRIAL-ADMISSION.json` changes, by the one object `authorization.measuredRun` |
| `shasum -a 256` of `TRIAL-ADMISSION.json` at `e35ff509` and at HEAD; `git diff --stat e35ff509 HEAD --` the C253, C255, C272, C273 and C274 directories, `ontokin`, `pyproject.toml` | both `e59a81a4…`, the digest that `results.json` names; no change since the runner revision |
| `git log -- ANALYSIS-SPEC.md EFFICIENCY-DECISION.md` | one commit, `2081ccaf`, an ancestor of the runner revision `e35ff509` (tree `1f792a30`) that every `attempt-start` entry records; so the specification existed before the first attempt |
| `docs/engineering/localized-repair-c274/runner/qualify_trial.py schedule` | exit 0; 36 slots, 24 valid and 12 invalid |
| `r1_inventory.py` (run twice: at the start and at the end of the review) | the run tree (without `ontokin-rebuild-env`) and the five files beside it: 2,110 entries (2,108 files, 2 links), all paths, sizes and SHA-256 equal to `RAW-INVENTORY.json`; nothing only in the tree or only in the inventory. The archive: 9,098,826 bytes, SHA-256 `d523e572…` as recorded; its 2,110 members equal the inventory |
| a modification-time scan of the run directory | no file changed after `results.json` (14:08:07.994Z); the 36 judgments were written once each, between 14:07:49Z and 14:08:08Z |
| `r2_records.py`: my own reading of appendix A over all 36 records | every line canonical with exactly the five keys, `seq` from 1, times never going back, `prev` the SHA-256 of the previous line, one `attempt-start` and one `terminal`, only `finalization` after it, the `chain-head` naming the line before it; every `bytes/` file has its name as SHA-256, and every digest an entry names is present. The judgment's record head equals the SHA-256 of the last line in all 36. No `incident`, `limit`, `interruption` or `reconciliation` entry; every call `ok` with identity `claude-opus-5-5`; `rerunOf` null; usage complete; no call's input below the first call's |
| the same script: my own copy of `outcomes._fixed` and `_digest` over the 36 judgments on disk | `0830fd08…`, equal to `results.json` `lockedBeforeJoin.componentScoresSha256` |
| C274's `checks/attempt_record.load_record`, `chain` and `derivations` on all 36 | 36 of 36 pass; heads agree with the judgments |
| `r4_report_table.py`: REPORT.md section 5's 36 rows and `SLOTS.json` against my recomputation | 0 mismatches in route, case, repetition, cause, outcome, input, cached input, output, counted total, elapsed time, tool calls, submissions and repairs |
| `r5_parts.py`: my own byte division of `F0`, `F1` and `H1` (ANALYSIS-SPEC 3.2, 3.3), the pack located by INPUTS.json's digests, `given.json` checked against each first `requestSha256` | every per-attempt part equals `TOKEN-PARTS.json`; every route share and byte share in REPORT.md section 7 follows |
| `analysis/tables.py` and `analysis/token_parts.py` of the scope, run into `<OntoKin-local>/c275/review-1/out/rerun/` | exit 0, cross-checks passed; `SLOTS.json`, `RUN-SUMMARY.json` and `TOKEN-PARTS.json` equal the published files field for field |
| an annotation check: each `basis.refusalSeq`, quote, `explanationSha256` and rule terms of `ANNOTATIONS.json` against the record | all 12 rest on `refusal` entries; each quote equals the explanation exactly; digests and terms agree; the three `routeDiagnosticSeqs` name `build` results with `C273-REFUSAL` |
| a comparison of the two binding measurements | the only differing field is `measuredAtUtc` (13:53:23Z, 14:08:18Z) |
| a read-only `find` in the executing checkout | no file outside `.git` changed between 13:53:00Z and 14:08:10Z; `runner/__pycache__` dates from 03:42:58Z and is ignored (`.gitignore` line 398) |
| a check of the cache-read figures | in all 55 later calls the provider's cache read covers the first call's input to within 2 tokens |
| `grep` for host paths, email-address and credential patterns in the candidate | matches only in the scan's pattern definitions, the specification's list of patterns and test fixtures |
| `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py`, with this record added | exit 0, no failures |

Hand checks of token parts, from the raw `model-response` entries:

- **Slot 6** (Blender/Python, N1, rep. 1): input 6,072 + 6,859 = 12,931; cached 4,300 + 6,070 =
  10,370; output 349 + 300 = 649; total 13,580. `F0` 6,072, `F1` 787, `H0` 6,072, `H1` 0, `O`
  649. The tool responses before call 2 are 67 + 823 = 890 bytes and the earlier output 195
  bytes, so `F1` divides into 645.56 and 141.44, as published.
- **Slot 9** (Blender/Python, N1, rep. 2): one call, 6,072 + 410 = 6,482; `F1`, `H0`, `H1` zero.
- **Slot 34** (OntoKin, V1, rep. 6): input 7,292 + 10,664 + 18,237 = 36,193; cached 24,910;
  output 895; total 37,088. `F0` 7,292, `F1` 10,945, `H0` 14,584, `H1` 3,372, `O` 895.
- **Slot 1** (OntoKin, V1, rep. 1): 37,877 + 790 = 38,667, from the counters 7,395, 19,160 and
  38,667; `F1` 11,793, `H0` 14,584, `H1` 4,208.

## The REQ-023 checks

| Check | Result |
| --- | --- |
| 1. All 36 slots accounted for | **Holds.** The schedule, `results.json`, `labels.json`, `run-state.json` (all `finished`), the 36 attempt directories and the console log agree slot by slot; `notRun`, `abandonedBeforeStart` and `reconciliations` are empty |
| 2. Chains verify; files match the inventory | **Holds**, by two methods for the chains, and for both the live tree and the archive |
| 3. Counts and figures follow from the records | **Holds** for every count and figure I recomputed: T1 to T8, the medians (38,676; 38,809; 19,576; 19,552), the ratio 1.98, the paired differences (19,160.5, 14,081 to 19,373; 3.15 s, 1.87 to 4.70 s), the route totals (541,321; 295,037; 836,358), the cache reads, the parts and shares of section 7, the first-request, output and thinking figures, the response sizes, the times (283.4 s, 837.2 s, 7.5 s, 14 min 36 s) and the section 4 and 9 behaviour. The wording of two derived figures is open (M1, O2) |
| 4. Annotations rest on their entries; the examination is complete | **Holds.** No attempt is officially unsuccessful, so A1's list is empty; A2's list is exactly the 12 N1 passes by `author_refusal`. I read all 12 explanations: each says that the parameter is a length and that a kilogram is a unit of mass; none gives a wrong reason. I agree with every reading |
| 5. Measured and estimated token figures labelled correctly | **Fails** in two places: M1 and M2 |
| 6. No attempt rerun, replaced, removed or judged again | **Holds.** `rerunOf` null everywhere; 36 unique opaque identifiers; one judgment file per attempt, written once before `results.json`; the locked digest recomputed from the judgments on disk; no file of the run changed afterwards; the scope's scripts read judgments and do not judge |
| 7. Claims within REQ-021 | **Fails** in one place: M3. The summary in section 1 names every limit REQ-021 lists, beside the result |
| 8. Facts for the next action match the records | **Fails** in one place: M4. The facts of X2 to X5 match; no numeric threshold is invented |

## Findings

### Mandatory

**M1. `H0` is labelled "derived from measured inputs", not as an estimate, and estimates are
added without the label.** ANALYSIS-SPEC.md section 3.1, fixed before the run, classifies `H0`
as "estimate (difference between calls)", and `TOKEN-PARTS.json` `definitions.H0` says
"(N-1) x in_1 (estimate)". REPORT.md section 7 calls it "derived: (N − 1) times F0" and "(derived
from measured inputs)", and `TOKEN-PARTS.json` `pairedValidDifferences.kind` says the same. The
relabelling is not among the departures in section 13. Under REQ-017 a figure obtained from
differences between calls is an estimate, and estimates are never added without that label.
Three statements in section 7 then go without it: "the largest part is H0 … 37.7% … 55.6%";
"They are 188,106 of the 193,254 added tokens" (both numbers are estimates); and "Together with
the repeated first request (H0), they make about 72%" (a sum of two estimates). The figures
are right. Only their labels need to change. The label of `H0` can cite a corroboration: in all
55 later calls the provider's cache read covers the first request to within 2 tokens.

**M2. REMAINING-REQUIREMENTS.md calls an estimate measured.** Row T3 says of the reference packs:
"Their share of each route's tokens is measured (REPORT.md, section 7)". The shares, 13.9% and
20.9%, are estimates by bytes, as section 7 itself says. The row should say "estimated by bytes".

**M3. A cause is assigned to the interface and denied to the language, which the run cannot
separate.** REPORT.md section 14: "That cause is bounded and specific. It lies in what the
interface returns, not in the language." The run shows, by the byte estimate, that most of the
difference sits in OntoKin's tool responses: the `inspect` result with its source units, and
the `edit` result, most of whose unshortened bytes are the evaluated run state
(`result.run_state.last_valid_state` in attempt 1). Nothing in the run separates what the language contributes to those
responses, or elsewhere, from what the interface chooses to return. IR section 6, carried by
REQ-021, says that attributing a difference to the language needs a stronger design. The same
holds for ruling the language out. A wording such as "By the byte estimate, it lies mostly in
what the interface's tools return; this run does not separate the language's own contribution"
would stay within the record. The recommendation of X3 does not depend on the sentence.

**M4. X1's facts misstate the N1 threads' behaviour.** Section 14, row X1, gives as a measured
fact "nearly the same sequence of calls in each case's six repetitions". The records show two
patterns on N1 on each route. On Blender/Python, three threads called `edit_file`, `build` and
`refuse`, and three called `refuse` at once. On OntoKin, four called `inspect` and `refuse`, and
two called `refuse` at once. The statement holds for V1 and V2: 11 of 12 OntoKin threads and all
12 Blender threads followed one sequence. Section 9 gives the counts correctly. Row X1 should
state them too.

### Optional

**O1.** Row X1 gives "first submission accepted in all 24 valid attempts" without the statement
that REQ-014's acceptance and ANALYSIS-SPEC T4 require wherever a first-submission figure
appears: the Blender thread builds and sees its unit check before it submits, while OntoKin's
first edit is its first checked candidate. This review does not count it under REQ-023, but
REQ-014 is not met while the row lacks the statement or a pointer to section 2.

**O2.** Section 7 says "Of that, tool responses first sent are 11,134 and tool responses sent
again are 3,832: together an estimated 78% of the difference". Row X3 and
REMAINING-REQUIREMENTS.md repeat the 78%. The two numbers are medians of the per-pair
differences of each part, not parts of the median difference. The seven part medians sum to
19,171.6, not 19,160.5, so 78% is a ratio of medians. Summed over the 12 pairs, the share is
77.4%, and pair by pair it runs from 70.0% to 78.6%. The conclusion stands; the wording should
say what was computed.

**O3.** Section 4's column "Accepted state unchanged" draws on `n1.protected` and check (c) of
the author-refusal predicate. ANALYSIS-SPEC T6 named `J.n1.predicate.passed`, which is `false`
in all 12 judgments, with the reason "mechanism 'author_refusal': evaluated by the refusal
predicate". The substitution is correct, and section 4 explains it, but section 13 does not
list it among the departures from the specification. Listing it there would also tell a reader
of `judgment.json` that this `false` is no failure.

**O4.** "Known, avoidable overhead" in section 14 and "known, avoidable cost" in
REMAINING-REQUIREMENTS.md: how much a revised interface avoids is what X3's measurement would
show. "A measured overhead that a revised interface may reduce" says only what is known.

**O5.** Section 15 lists "What the OntoKin route's interaction cost consists of" as established.
The totals are measured, but the division into parts is partly an estimate, by differences
between calls and by bytes. That item should say so.

**O6.** Section 4's first bullet opens "Every refusal came from the model itself". In slots 6, 28
and 31, the route's unit-checking script refused the thread's `build` before the thread
refused. The rest of the paragraph says so. "Every N1 success is credited to the model's own
refusal, the official mechanism" would be exact, and would match IR's A3, which names refusals
produced by Blender's script.

**O7.** Section 1 says "section 6 quotes and reads every explanation". The quotes are in
`ANNOTATIONS.json`, to which section 6 points.

**O8.** Section 15's "full A1" means the roadmap's gate A1, while the report uses A1 for IR's
annotation class. Writing "the roadmap's gate A1" removes the ambiguity.

**O9.** The accounts README's reading "nearly the same across the six repetitions of each case on
each route" has M4's inaccuracy, although it is marked as a reading. It could change with M4.

**O10.** The section 5 table leaves out the launch command's wall time of each slot, which
ANALYSIS-SPEC T1 places beside the elapsed time. It is in `SLOTS.json` (`slotSeconds`) and summed
in section 12.

## What I could not check, and why

- **The verified copy on the Mac internal disk.** Its place is deliberately not recorded
  (DEC-008), and it was not given to me. I verified the archive beside the run.
- **What was not written into the raw records.** These are the restoration of the client's
  settings file, the owner's allowance report, the other open sessions and EFFORT.md's times.
  The session's conduct during the run is also outside them. I could check only that no file of
  the executing checkout outside `.git` changed during the run.
- **The official checking path, run again.** I did not run `checks/outcomes.judge_attempt`. It
  rebuilds through the product and Blender, and it would be a judgment outside the run. I
  verified the judgments against the records and the locked digest instead.
- **The accounts.** I did not make the 36 accounts again with `runner/account.py`. I checked the
  README's facts against my own reading of the records.
- **Thinking in later requests.** I did not check the statement that the client clears earlier
  thinking from later requests. It comes from C274's capture, and the client's own wire requests
  are not part of the attempt records.
- **The email-address scan.** I did not read the account's address, so I could not repeat that
  part of the scan. My pattern search found no email address in the candidate apart from the
  fixtures and pattern definitions named above.
- **Byte estimates as a measure of tokens.** Whether tokens follow bytes is a stated limit of
  the estimate and cannot be checked from the records.
- **The scope's own checks.** The tests of REQ-027 and the workflow check were not run here
  (`CHECKS.json` does not exist yet); they are outside this review's assignment. Only the
  documentation verifier ran, for this record.

## Verdict

**Changes required.** The run, its preservation, its official results and every recomputed
figure hold against the raw records. Four mandatory findings remain. M1 and M2 are labels of
estimates. M3 is a causal sentence beyond what the run shows. M4 is one misstated fact of row
X1. None changes a figure, an official outcome or the recommended next action. After the
changes, the changed passages need a second look.
