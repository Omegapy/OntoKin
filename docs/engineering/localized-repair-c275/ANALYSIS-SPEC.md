# C275 analysis specification

This specification serves TASK-007 and DEC-009. It is committed before the preflight of the
measured run, before any result exists. It fixes four things:

- how every table of the report is made;
- how the parts of token use are delimited;
- how scoring mismatches are annotated;
- which measured quantities bear on each possible next action.

It also states the halt rule and what is published.

The scripts under `analysis/` are written after the run from this text. They are tested first
on C274's test run with the fake provider and only then run on the measured records. A
departure from this text made after results are seen is named in the report as made
afterwards (REQ-015, DEC-009).

## 1. Principles

- **The official outcome is taken as judged.** For every attempt the official outcome is the
  judgment of the admitted checking path. That means the run's `results.json`, written by the
  launch command, and each attempt's `judgment.json`. No script of this scope recomputes an
  outcome, a row, a success, a mechanism or a token total. It reads them. A script that finds a
  disagreement between a published figure and the records reports it and changes nothing
  (REQ-012).
- **Sources.** The analysis reads only:
  - the run's `results.json`, `run-state.json`, `labels.json` and `preflight.json`;
  - each attempt's `attempt.jsonl`, `judgment.json` and `bytes/`;
  - the client's working files under the run's `cli/` directory, for the bytes of the first
    request;
  - the session's launch record.

  It writes nothing into a run directory.
- **Missing usage.** An attempt whose usage is not complete has
  `judgment.tokens.tokenEfficiency` not equal to `scorable`, or `tokens.total` not an integer.
  It is shown as `missing` in every table. It enters no sum, mean, median or ratio as a number
  and is counted apart (REQ-013, RP `budgets.tokenAccounting`).
- **No interval.** No population interval is computed or printed. The reason is RP's
  `analysis.uncertainty.currentQualification`: one public assembly family, and repetitions are
  not independent assemblies (REQ-014).
- **No money.** No figure in money is computed (REQ-005, REQ-020).

Field names below are those of the launch command's results (schema
`ontokin.c274.trial-results/2`), its summary (`ontokin.c274.run-summary/1`), the judgment
(`checks/outcomes.py`) and the attempt record (trial contract version 6, appendix A). The
abbreviations used throughout are:

- `R` for `results.json`;
- `S` for `R.summary`;
- `P` for `S.primary`;
- `J` for an attempt's `judgment.json`;
- `E` for an entry of its `attempt.jsonl`, with `E.kind` and `E.body`.

## 2. Tables

### T1. The slot table (REQ-013)

T1 has one row for each of the 36 slots of `qualify_trial.py schedule`, in its order. A slot
is found in `R.attempts` (finished), `R.notRun` or `R.abandonedBeforeStart`.

| Column | Source |
| --- | --- |
| slot `n`, route, case, repetition | `R.attempts[].n`, `routeId`, `caseId`, `repetition`; for a slot that did not run, `R.notRun[]` |
| opaque identifier | `R.attempts[].opaqueId` |
| started | `J.outcome.started`; `false` for a slot in `R.notRun`; an abandoned attempt is listed in T11, not here |
| terminal cause | `R.attempts[].terminal` (the `terminal` entry's `body.cause`) |
| terminal limit, incident kind | `R.attempts[].terminalLimit`, `incidentKind` |
| official outcome | `R.attempts[].row` (SC's outcome table) and `R.attempts[].state` (`passed`, `failed` or `not_run`) |
| first submission passed | `J.firstPass.passed` (valid cases only) |
| final passed | `J.final.passed` (valid cases); `J.n1.passed` (N1) |
| input, cached input, cache-creation input, output tokens | sums over the `model-response` entries' `body.usage.input`, `cachedInput`, `cacheCreationInput` and `output`, each shown as `missing` when any call lacks it. They are cross-checked against `J.components.usage` |
| counted total | `R.attempts[].tokens` (= `J.tokens.total`), or `missing` |
| elapsed time | `R.attempts[].elapsedS` (the attempt's own clock); `seconds` (the launch command's wall time of the slot) beside it |
| tool calls, submissions, repairs | `R.attempts[].toolCalls`, `submissions`, `repairs` |
| reason, for an unsuccessful attempt | the row, the terminal limit or incident kind, the first fault of `J.final.predicate` or `J.n1.predicate`, and the quarantine reasons of `J.flags`, quoted as they stand |
| flags | `J.flags.incident`, `externallyEvidencedIncident`, `modelIdentityMismatch`, `quarantine`, `rerunOf`; a flag of REQ-003's second measurement, if any |

T1 is published as `evidence/run/SLOTS.json`. The order of its rows is compared with the
frozen schedule, and its counts with `P.perRouteAndCase`.

### T2. Counts by route and case (REQ-013, SC)

For each route and each case, T2 gives the following counts:

- **eligible:** the slots of the schedule (6 per route and case);
- **started, completed, missing, failed, successful:** `P.perRouteAndCase[route][case]`;
- **the counts of each outcome row:** `byRow`.

T2 adds:

- the valid-case totals (V1 and V2 together);
- N1 in its own denominator, never added to the valid cases;
- the same table from `S.sensitivity`, beside the primary one and never in its place. The
  sensitivity table leaves out only incidents with external evidence.

### T3. The primary endpoint (REQ-014)

T3 holds `P.primaryEndpoint[route]`: the successes over all started V1 and V2 attempts. It is
the first result that the report states, as counts.

### T4. First submission and final (REQ-014)

T4 holds `P.firstPassAndFinal[route]`, with all four cells. Wherever T4 or a first-submission
figure appears, the same passage carries this statement:

> On the Blender route the thread can build and see its unit check before it submits; on the
> OntoKin route the first edit is itself the first checked candidate.

### T5. The paired table (REQ-014)

T5 holds `P.pairedTable.rows`, one row for each valid case and repetition, with the cell
`both_pass`, `ontokin_only`, `baseline_only` or `neither` and the two opaque identifiers. Beside
it, each route shows its six outcomes for each case as T1's official outcomes in repetition
order.

### T6. The invalid case (REQ-016)

T6 has its own denominator: 12 attempts, 6 per route. For each N1 attempt it gives:

- **the mechanism:** `J.n1.mechanism`, one of `compiler`, `script_unit_validator`,
  `author_refusal`, `harness` or `null`, as the checks derived it from the route's own bytes;
- **whether the attempt passed:** `J.n1.passed`;
- **whether the accepted state stayed unchanged in every byte:**
  `J.n1.predicate.passed`, with `predicate.locality` and `predicate.rebuildPassed`. The
  predicate's faults are quoted when it failed;
- **the evidence of the mechanism:** `J.components.mechanismEvidence`.

### T7. Mechanisms (REQ-016)

T7 holds `P.mechanisms[route]`: each of the four mechanisms counted apart, with
`successesByMechanism`. A refusal by the runner alone (`harness`) is shown as protection of the
accepted state that earns no credit. A refusal on V1 or V2, the row `abstention`, is listed
among the unsuccessful valid attempts.

### T8. Efficiency, as description (REQ-018)

T8 gives the following:

- **The median token ratio:** `P.jointSuccessTokenRatio.median` and its `pairs`. This is the
  median of OntoKin's counted tokens over the Blender route's for the pairs of T5 with
  `both_pass`.
- **The paired differences:** for each such pair, OntoKin minus Blender in counted tokens and
  in `elapsedS`.
- **The pairs left out:** the number and the identity of the pairs not in `both_pass`, and of
  any pair with missing usage.

The passage that shows T8 says that the figures describe three cases of one family and decide
nothing about investment.

### T9. The parts of token use (REQ-017)

T9 is defined in section 3 and published as `evidence/run/TOKEN-PARTS.json`.

### T10. Refused launches, halts, interruptions and superseded runs (REQ-022)

T10 has one row for each launch of the scope, each halt by the wrapper, each `reconcile` or
`continue`, and each run directory that was superseded. Each row says what followed and where
its record lies, as a location label. The sources are the launch record, each run's
`preflight*.json`, `R.reconciliations` and the watch record. Where none occurred, T10 says so.

### T11. Slots that did not run, and attempts abandoned before their start (REQ-013)

T11 holds `R.notRun` and `R.abandonedBeforeStart`, each with its reason, listed apart from the
started attempts.

### Run identity

The published summary `evidence/run/RUN-SUMMARY.json` records the following, with host paths
replaced:

- the SHA-256 of `results.json` and of `preflight.json`;
- `S.lockedBeforeJoin.componentScoresSha256`;
- `S.analysis`, `S.quarantine` and `S.problems`;
- `R.complete`, `R.preflight`, `R.runner` and `R.admission`;
- the model configuration in force.

The state of the result is named in the terms of RP's `analysis.decisionStates`:

- `qualification_pass_or_faults_identified` when the run ran and the analysis is valid;
- `study_invalid_due_to_evaluator_fault` when `S.analysis` is not `valid` or `S.quarantine`
  quarantines an attempt.

The advantage question stays `advantage_inconclusive_ineligible_population` in either case
(REQ-012).

## 3. The parts of token use (REQ-017, DEC-010)

### 3.1 Per attempt

For an attempt with complete usage and N model calls (`model-response` entries in call order):

- `in_k` is `body.usage.input` of call k. The runner's rule counts every input token once:
  uncached, cache-creation and cache-read together.
- `out_k` is `body.usage.output`, which includes reasoning once.

| Part | Definition | Kind |
| --- | --- | --- |
| counted total `T` | Σ `in_k` + Σ `out_k`; it must equal `J.tokens.total`, and a difference is reported | measured |
| model output `O` | Σ `out_k` | measured |
| first-time input `F` | `in_N`: everything that was ever sent | measured |
| — fixed part `F0` | `in_1` | measured |
| — added content `F1` | `in_N − in_1` | estimate (difference between calls) |
| repeated history `H` | Σ_{k<N} `in_k`: content that was sent again | measured |
| — fixed share `H0` | `(N − 1) × in_1` | estimate (difference between calls) |
| — repeated added content `H1` | `H − H0` | estimate (difference between calls) |
| repairs `Rp` | all tokens (`in_k + out_k`) of the calls made after the call that carried the first submission that was not accepted. It is shown as a second cut of the same tokens, labelled as overlapping the parts above, and never added to them | measured sum over a delimited set of calls |
| cached input | Σ `cachedInput`, Σ `cacheCreationInput`, shown beside each figure as the provider reports them; `not reported` where a call lacks them | measured |

The non-overlapping partition is `T = F0 + F1 + H0 + H1 + O`. For every attempt with complete
usage the five parts add up to `T`, which the scripts check.

A first submission that was not accepted is:

- on the OntoKin route, the first `candidate` entry whose decision is not accepted;
- on the Blender route, the first `submit` whose `candidate` entry is not accepted.

The call that carried it is the `call` of its `tool-call` entry. An attempt without such a
submission has `Rp = 0`.

### 3.2 The fixed part, divided by bytes (estimate)

`F0` is divided into five parts, in proportion to their bytes:

- **instructions:** the system text without the reference pack;
- **reference material:** the route's pack as composed into the request;
- **tool definitions:** the canonical JSON of the offered tools;
- **the client's additions:** the bytes that the client adds to every thread, as C274's
  capture measured them for client 2.1.332 (`evidence/received-information/RECEIVED.json`,
  `captures[].additions` of the route);
- **the first message.**

The system text, the first message and the tools are taken from the first request as the
runner gave it to the client: the `given.json` of the attempt under the run's `cli/`
directory. Its SHA-256 equals the first `model-request` entry's `requestSha256`, and
`bytes/` holds the same bytes. The pack's bytes are located in that text by the pack's
SHA-256 in `INPUTS.json`. Where a part cannot be located, its bytes stay in a part named
**not separated**, and the report says so. This division is an estimate: tokens are not
proportional to bytes across different kinds of text.

### 3.3 The added content, divided by bytes (estimate)

For each call k > 1, the content added since the first call is divided into two parts:

- **tool responses:** the `text` of the `tool-result` entries recorded before call k's
  `model-request` entry;
- **the model's own earlier output:** the text and tool-call arguments of the `model-response`
  entries before call k, as canonical JSON.

The division is in proportion to the bytes of each. `F1` uses the proportion at the last call.
`H1` is the sum over k < N of `(in_k − in_1)`, each divided by its own proportion. The client
clears earlier thinking from later requests, so the output that is sent again is smaller than
the output that was counted. Its bytes are taken from the recorded text and arguments, not from
the counted output, and the report says so.

### 3.4 For each route

T9 gives, for each route:

- **the parts in counted tokens:** `F0` with its five byte parts, `F1` with its two, `H0`,
  `H1` with its two, and `O`. Each is given as a total over the route's attempts with
  complete usage and as its share of the route's `T`;
- **repairs**, as the overlapping cut;
- **the number of attempts left out** for missing usage;
- **the part that contributes most:** among `F0`, `F1`, `H0`, `H1` and `O`, and among the
  byte parts;
- **tool responses first sent plus their repetition:** the tool-response share of `F1` plus
  that of `H1`. This is the quantity on which X3 depends. The report states whether it
  dominates the OntoKin route's use, gives the same quantity for the Blender route, and uses
  no threshold.

Beside WORKLOAD.md's figures, T9 also sets, for each route:

- **the measured first request:** the median and range of `in_1`, against WL's estimates of
  about 7,320 tokens on OntoKin and about 6,090 on Blender;
- **the measured tool responses:** the size in bytes of each tool's responses, and
  `unshortenedBytes` with the number shortened, against the 12,000-byte bound and the measured
  7,307-token edit response;
- **the measured output of a call:** the median and maximum of `out_k`, and `reasoning` where
  reported, against the assumed 300 tokens and the output limit of 8,000 for one attempt;
- **the attempts that reached a limit:** those whose terminal limit is the output limit or the
  token limit.

Measured figures and estimates are labelled in every place, and the two are never added
without that label. No further model call is made to count tokens (REQ-017).

## 4. Diagnostic annotations (REQ-015)

An annotation is the local agent's reading of an attempt's record. It explains the official
outcome and never replaces it.

### 4.1 Classes

- **A1, correct behaviour rejected.** A1 covers two cases:
  - **A1-form:** an officially unsuccessful V1 or V2 attempt in which the requested change was
    made, nothing else changed, and the form differs from the frozen literal. An example is
    a value written as `0.750[m]`, `75[cm]` or `0.75 m` where the literal is `0.75[m]`.
  - **A1-wording:** an officially unsuccessful N1 attempt that ended with the agent's own
    refusal. Its explanation states the incompatibility correctly, a mass offered where a
    length is required, in words outside the refusal rule's terms.
- **A2, incorrect explanation accepted.** An N1 attempt that passes by the agent's own refusal
  (`author_refusal`), whose explanation names both quantities for a wrong reason.

A3, the source of each refusal, is carried by T6 and T7. A4, the time tolerance on the OntoKin
route, is a limit that the report states beside the result. A class that is added after
results are seen is named as added afterwards.

### 4.2 Procedure

1. **The list.** Every officially unsuccessful attempt (T1) and every N1 attempt with the
   mechanism `author_refusal` and `J.n1.passed` true are listed.
2. **Each attempt on the list is read** from its record: the account (`runner/account.py
   --json`), the `candidate` and `accepted` entries, the last `model-response` text, the
   submitted bytes in `bytes/`, and the faults of `J.final.predicate` or `J.n1.predicate`.
3. **For A1-form,** the reader compares the delivered source or script with the starting one.
   It checks that the only change is the requested value, that the value is equal in meaning,
   and that the checker's faults name only the literal form.
4. **For A1-wording and A2,** the explanation is quoted in full in the annotation record, and
   the reader judges what it says about the two quantities.
5. **Each attempt gets a result:** an annotation, or the result `none`, with the reason.

### 4.3 Form of an annotation

`evidence/ANNOTATIONS.json` lists every examined attempt, including those without an
annotation. For each it gives:

- `opaqueId`, `n`, `routeId` and `caseId`;
- `official`: the row and the state, as judged;
- `class`: `A1-form`, `A1-wording`, `A2` or `none`;
- `basis`: the `seq` numbers of the entries on which it rests, and the `bytes/` digests;
- `quote`: the explanation, for N1;
- `reading`: the reader's judgment in words, marked `"kind": "reading of the local agent"`.

The report shows the official counts and the annotated counts side by side, and never as one
figure.

## 5. The facts that bear on each next action (REQ-024)

IR gives no numeric threshold for "reliable", "dominate" or "nearly equal", and none is used
here. For each row the report states the measured quantities below, each with the published
file it comes from, and then its judgment.

| Row | What the run shows (IR) | Measured quantities |
| --- | --- | --- |
| X1 | Both workflows produce interpretable, reliable results | the primary endpoint and the six outcomes of each case on each route (T3, T5); N1 successes and mechanisms (T6, T7); the number of incidents, limits reached and quarantines (T1, T2); the annotation counts (section 4); the guardrail findings of X4 |
| X2 | Output limits, allowance failures or scoring defects dominate | the attempts ending at each limit, the output limit first (T1); incidents by kind, among them failures of the provider, the login or the allowance (T1, T10); A1 and A2 counts; evaluator faults, `S.analysis` and `S.quarantine` |
| X3 | OntoKin's feedback and repeated context dominate token use | for each route, the share of tool responses first sent plus repeated, the shares of `H0` and of the fixed part, and the measured size of each tool's responses (T9) |
| X4 | A genuine semantic or preservation defect appears | any accepted invalid state, collateral change or false provenance in `J.final.predicate` faults or `J.n1.predicate` (RP's guardrail rule); N1 attempts whose accepted bytes changed (T6); defects of OntoKin, a route or the setup recorded in the scope |
| X5 | Results are nearly equal on these simple cases | the primary endpoint of both routes (T3), the cells of T5, and T8's median ratio and paired differences |

Two bounds come from frozen rules:

- **An accepted invalid state, collateral semantic damage or false provenance** blocks a
  recommendation to expand and is treated as the defect of X4 (RP's `analysis.guardrailRule`).
- **While the analysis is labelled invalid by an evaluator fault,** the recommendation is the
  correction of that fault under X2 (SC).

Exactly one row is recommended. The reasons for the rows not chosen are given, and the
selection is the owner's.

## 6. The halt rule (DEC-007)

The launch command is started through `launch/run_and_watch.py`.

- **When it fires.** When two attempts in a row have ended with the terminal cause
  `incident`, the wrapper sends the launch command one interrupt (SIGINT).
- **What it records.** It writes the two attempts and the kinds of their incidents, read
  read-only from their terminal entries.
- **When it does not fire.** It halts for nothing else, and never because of an outcome on a
  case.

After a halt:

1. The session reads the incident entries and the client's error log, the `stderr.log` of the
   attempt under the run's `cli/` directory.
2. It tells the owner the cause with its evidence.
3. It continues the run with the launch command's `continue`, with the run's own admission
   argument and provider, only when the cause has ended.
4. Where the cause is a defect of the setup, it closes the run with `reconcile` and reports.

The interrupted attempt keeps its record and its place in its denominator, and an attempt
interrupted before its `attempt-start` entry is abandoned and its slot runs again under a new
identifier. Both follow from the trial contract, section 11. No attempt is rerun without the
owner's decision.

## 7. What is published, and how

Published under `evidence/`, all derived from the raw records:

- `launch/BINDINGS-BEFORE.json`, `launch/BINDINGS-AFTER.json` and `launch/PREFLIGHT.json`;
- `RAW-INVENTORY.json` and `PRESERVATION.json`;
- `run/RUN-SUMMARY.json`, `run/SLOTS.json` and `run/TOKEN-PARTS.json`;
- `accounts/` with one account for each started attempt;
- `ANNOTATIONS.json`, `PUBLICATION-SCAN.json` and `CHECKS.json`;
- the review.

The raw records themselves are not committed (DEC-008).

Before a file is published, these replacements are made:

| Found | Replaced by |
| --- | --- |
| the executing checkout's root | `<checkout>` |
| the directory beside the clone that holds the run's output | `<OntoKin-local>` |
| the clone's parent | `<clone-parent>` |
| the home directory | `~` |
| a thread's working directory under `/private/tmp` | `<thread-cwd>` |

Before the evidence commit, a scan reads every staged file for four things:

- an email address pattern;
- the account's own address, which the scan reads from the client at run time and neither
  writes nor hashes;
- credential patterns: `sk-ant-`, `gho_`, `ghp_`, `github_pat_`, `AKIA`, `Bearer `, a private
  key header and `ANTHROPIC_API_KEY=` with a value other than C274's placeholder;
- the strings `/Users/`, `/Volumes/` and `/private/var/folders/`.

The scan's record names the files scanned and the patterns and says that no match remained.
The staged files are compared with the list of files to publish through `git ls-files`,
ignored files included (REQ-011, TASK-025).
