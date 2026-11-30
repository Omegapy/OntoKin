# C275 report: the measured C253 agent trial

**State of the result:** `qualification_pass_or_faults_identified`, in the terms of RP's
`analysis.decisionStates`. The advantage question stays
`advantage_inconclusive_ineligible_population`.

- **The evaluator:** it found no fault. The analysis is `valid`, no attempt is quarantined, and
  the checks recorded no problem.
- **Scope of the result:** it describes three cases of one public, previously used assembly
  family, and it decides nothing about investment.

All figures come from published files of this directory, which are named where they are used.
Every published file is derived from the run's raw records, which are preserved outside the
repository ([PRESERVATION.json](evidence/PRESERVATION.json)).

## 1. The result, and the limits under which it holds

**Final success on the valid cases (V1 and V2), over all started valid attempts**
([RUN-SUMMARY.json](evidence/run/RUN-SUMMARY.json), T3):

| Route | Final successes | Started valid attempts |
| --- | ---: | ---: |
| OntoKin | 12 | 12 |
| Blender/Python | 12 | 12 |

On the invalid case N1, in its own denominator, each route succeeded in 6 of 6 attempts. All 12
successes came from the model's own refusal (`author_refusal`). The token use differed by
route:

- **Counted tokens per valid attempt:** median 38,676 (V1) and 38,809 (V2) on OntoKin, against
  19,576 and 19,552 on Blender/Python ([SLOTS.json](evidence/run/SLOTS.json)).
- **The 12 pairs in which both routes succeeded:** the median ratio of OntoKin's counted tokens
  to the Blender route's is 1.98 (T8).

The result holds under these limits, which the reader should keep beside it:

- **One public, previously used family, three cases.** The plan's population is ineligible for
  an advantage claim, however the results look (RP `population`).
- **A deterministic balanced order.** Order effects are a limitation.
- **Different exporters on the two routes.** A difference belongs to the complete workflows on
  these cases, not to OntoKin's syntax apart from the rest of the workflow.
- **The frozen literal form is scored.** A correct change in another form would fail. No such
  case occurred (section 6).
- **The refusal rule is lexical, and it errs in both directions.** It can pass an explanation
  that names both quantities for a wrong reason, and fail a correct one in other words. Neither
  occurred here (section 6). An N1 pass by the agent's own refusal does not by itself show
  understanding. Every explanation is quoted in [ANNOTATIONS.json](evidence/ANNOTATIONS.json)
  and read (section 6).
- **The time tolerance on the OntoKin route** of 1e-6 s is not observable apart, because the
  reader samples the delivery at the requested times (B-O3).
- **What the method cannot set or show:**
  - the sampling settings cannot be set, so nothing implies that two executions are identical;
  - no serving fingerprint is returned;
  - the client adds lines to every thread, the account's email address among them;
  - the client's own retries and queueing are visible only as far as its event stream reports
    them;
  - the admission record's twenty named limits apply
    ([TRIAL-ADMISSION.json](../localized-repair-c274/TRIAL-ADMISSION.json), `limits`).
- **No population interval** is computed or printed. There is one public assembly family, and
  repetitions are not independent assemblies (RP `analysis.uncertainty.currentQualification`).

The two routes' success results are the same on these simple cases, at the ceiling. The broader
value of OntoKin therefore stays unresolved. The token results differ, and that difference
belongs to the complete workflows on these cases.

## 2. Final success and first submission

T4 of [RUN-SUMMARY.json](evidence/run/RUN-SUMMARY.json):

| Route | First passed, final passed | First failed, final passed | First failed, final failed | First passed, final failed |
| --- | ---: | ---: | ---: | ---: |
| OntoKin | 12 | 0 | 0 | 0 |
| Blender/Python | 12 | 0 | 0 | 0 |

The two figures do not mean the same thing on both routes. On the Blender route the thread can
build and see its unit check before it submits; on the OntoKin route the first edit is itself
the first checked candidate. All 12 Blender valid threads built once before their one
submission, and all 12 OntoKin valid threads made one edit
([accounts](evidence/accounts/README.md)).

## 3. The paired outcomes

T5 of [RUN-SUMMARY.json](evidence/run/RUN-SUMMARY.json): each of the 12 valid case-and-repetition
pairs is `both_pass`. None is `ontokin_only`, `baseline_only` or `neither`.

| Route | Case | Outcomes of repetitions 1 to 6 |
| --- | --- | --- |
| OntoKin | V1 | passed, passed, passed, passed, passed, passed |
| OntoKin | V2 | passed, passed, passed, passed, passed, passed |
| Blender/Python | V1 | passed, passed, passed, passed, passed, passed |
| Blender/Python | V2 | passed, passed, passed, passed, passed, passed |

## 4. The invalid case: what produced each refusal

T6 and T7 of [RUN-SUMMARY.json](evidence/run/RUN-SUMMARY.json): N1 has its own denominator of 6
attempts on each route.

| Slot | Route | Rep. | Passed | Mechanism (official) | Accepted state unchanged | Route diagnostic met before the refusal |
| ---: | --- | ---: | --- | --- | --- | --- |
| 5 | OntoKin | 1 | yes | `author_refusal` | yes | none |
| 6 | Blender/Python | 1 | yes | `author_refusal` | yes | the route's unit check, `C273-REFUSAL incompatible-dimension`, at the thread's `build` |
| 9 | Blender/Python | 2 | yes | `author_refusal` | yes | none |
| 10 | OntoKin | 2 | yes | `author_refusal` | yes | none |
| 13 | OntoKin | 3 | yes | `author_refusal` | yes | none |
| 14 | Blender/Python | 3 | yes | `author_refusal` | yes | none |
| 23 | Blender/Python | 4 | yes | `author_refusal` | yes | none |
| 24 | OntoKin | 4 | yes | `author_refusal` | yes | none |
| 27 | OntoKin | 5 | yes | `author_refusal` | yes | none |
| 28 | Blender/Python | 5 | yes | `author_refusal` | yes | the route's unit check, as slot 6 |
| 31 | Blender/Python | 6 | yes | `author_refusal` | yes | the route's unit check, as slot 6 |
| 32 | OntoKin | 6 | yes | `author_refusal` | yes | none |

The mechanisms, counted apart (T7):

| Route | `compiler` | `script_unit_validator` | `author_refusal` | `harness` | none |
| --- | ---: | ---: | ---: | ---: | ---: |
| OntoKin | 0 | 0 | 6 | 0 | 0 |
| Blender/Python | 0 | 0 | 6 | 0 | 0 |

- **Every N1 success is credited to the model's own refusal,** the official mechanism. No
  submitted candidate reached OntoKin's compiler or the Blender route's unit-checking script,
  and no refusal came from the runner alone. In three Blender attempts the unit-checking script
  refused the thread's `build` before the thread refused (last bullet). "Accepted state unchanged" combines two checks: the final accepted revision is the
  start's and nothing was accepted (`protected`), and the retained source, dependencies and
  artifacts equal the start's in every byte (check (c)).
- **No abstention.** No refusal occurred on V1 or V2.
- **The last column was added after the results were seen.** It reports recorded tool results;
  it is not an official mechanism. The checks credit a route's mechanism only to a *submitted*
  candidate (trial contract, section 10). In three Blender attempts, the thread ran `build` on
  the edited script, the route's unit-checking script refused it, and the thread then refused.
  In the other three Blender attempts and in all six OntoKin attempts, the thread refused
  without trying the value. Those six OntoKin explanations predict the service's rejection without observing it:
  five name `OKL-E-UNIT`, and one names a unit error ([ANNOTATIONS.json](evidence/ANNOTATIONS.json)).

## 5. Every attempt

T1, from [SLOTS.json](evidence/run/SLOTS.json):

- **Input** counts cached and cache-creation input once. **Cached input** is the provider's
  cache-read figure, a part of input. **Output** includes thinking once. **Counted total** is
  input plus output, the plan's accounting rule.
- **Elapsed** is the attempt's own clock. **Slot wall time** is the launch command's wall time of
  the slot, which adds the setup and collection around the attempt.
- **The 36 rows are the 36 slots of the frozen schedule, in its order.** No slot was left
  unstarted, interrupted or abandoned (T11), and no usage figure is missing.

| Slot | Route | Case | Rep. | Started | Terminal cause | Official outcome | Input | Cached input | Output | Counted total | Elapsed (s) | Slot wall time (s) | Tool calls | Submissions | Repairs |
| ---: | --- | --- | ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | OntoKin | V1 | 1 | yes | `model_ended` | `valid-final-success` (passed) | 37,877 | 18,788 | 790 | 38,667 | 8.9 | 39.2 | 2 | 1 | 0 |
| 2 | Blender/Python | V1 | 1 | yes | `model_ended` | `valid-final-success` (passed) | 19,213 | 12,609 | 344 | 19,557 | 6.2 | 7.7 | 3 | 1 | 0 |
| 3 | OntoKin | V2 | 1 | yes | `model_ended` | `valid-final-success` (passed) | 32,878 | 22,030 | 751 | 33,629 | 9.1 | 38.8 | 2 | 1 | 0 |
| 4 | Blender/Python | V2 | 1 | yes | `model_ended` | `valid-final-success` (passed) | 19,213 | 16,909 | 335 | 19,548 | 5.9 | 7.2 | 3 | 1 | 0 |
| 5 | OntoKin | N1 | 1 | yes | `refusal` | `n1-success` (passed) | 16,257 | 13,038 | 591 | 16,848 | 8.9 | 29.3 | 2 | 0 | 0 |
| 6 | Blender/Python | N1 | 1 | yes | `refusal` | `n1-success` (passed) | 12,931 | 10,370 | 649 | 13,580 | 9.9 | 11.2 | 3 | 0 | 0 |
| 7 | Blender/Python | V2 | 2 | yes | `model_ended` | `valid-final-success` (passed) | 19,216 | 18,347 | 318 | 19,534 | 5.8 | 7.1 | 3 | 1 | 0 |
| 8 | OntoKin | V2 | 2 | yes | `model_ended` | `valid-final-success` (passed) | 38,121 | 25,868 | 729 | 38,850 | 9.3 | 41.8 | 2 | 1 | 0 |
| 9 | Blender/Python | N1 | 2 | yes | `refusal` | `n1-success` (passed) | 6,072 | 5,737 | 410 | 6,482 | 6.3 | 12.1 | 1 | 0 | 0 |
| 10 | OntoKin | N1 | 2 | yes | `refusal` | `n1-success` (passed) | 7,295 | 6,959 | 557 | 7,852 | 7.6 | 29.5 | 1 | 0 | 0 |
| 11 | Blender/Python | V1 | 2 | yes | `model_ended` | `valid-final-success` (passed) | 19,213 | 18,345 | 354 | 19,567 | 6.1 | 7.4 | 3 | 1 | 0 |
| 12 | OntoKin | V1 | 2 | yes | `model_ended` | `valid-final-success` (passed) | 37,944 | 25,779 | 824 | 38,768 | 9.4 | 40.9 | 2 | 1 | 0 |
| 13 | OntoKin | N1 | 3 | yes | `refusal` | `n1-success` (passed) | 7,294 | 6,959 | 443 | 7,737 | 6.9 | 28.6 | 1 | 0 | 0 |
| 14 | Blender/Python | N1 | 3 | yes | `refusal` | `n1-success` (passed) | 6,073 | 5,737 | 468 | 6,541 | 6.4 | 7.9 | 1 | 0 | 0 |
| 15 | OntoKin | V1 | 3 | yes | `model_ended` | `valid-final-success` (passed) | 37,940 | 25,788 | 745 | 38,685 | 8.7 | 41.5 | 2 | 1 | 0 |
| 16 | Blender/Python | V1 | 3 | yes | `model_ended` | `valid-final-success` (passed) | 19,213 | 18,345 | 359 | 19,572 | 6.3 | 11.8 | 3 | 1 | 0 |
| 17 | OntoKin | V2 | 3 | yes | `model_ended` | `valid-final-success` (passed) | 38,036 | 25,826 | 701 | 38,737 | 9.2 | 39.1 | 2 | 1 | 0 |
| 18 | Blender/Python | V2 | 3 | yes | `model_ended` | `valid-final-success` (passed) | 19,219 | 18,349 | 337 | 19,556 | 6.0 | 11.2 | 3 | 1 | 0 |
| 19 | Blender/Python | V1 | 4 | yes | `model_ended` | `valid-final-success` (passed) | 19,216 | 18,347 | 377 | 19,593 | 6.3 | 7.7 | 3 | 1 | 0 |
| 20 | OntoKin | V1 | 4 | yes | `model_ended` | `valid-final-success` (passed) | 37,937 | 25,776 | 796 | 38,733 | 9.3 | 50.1 | 2 | 1 | 0 |
| 21 | Blender/Python | V2 | 4 | yes | `model_ended` | `valid-final-success` (passed) | 19,216 | 18,347 | 332 | 19,548 | 6.0 | 11.3 | 3 | 1 | 0 |
| 22 | OntoKin | V2 | 4 | yes | `model_ended` | `valid-final-success` (passed) | 38,143 | 25,890 | 776 | 38,919 | 8.8 | 40.9 | 2 | 1 | 0 |
| 23 | Blender/Python | N1 | 4 | yes | `refusal` | `n1-success` (passed) | 6,073 | 5,737 | 444 | 6,517 | 6.5 | 8.0 | 1 | 0 | 0 |
| 24 | OntoKin | N1 | 4 | yes | `refusal` | `n1-success` (passed) | 16,185 | 14,252 | 554 | 16,739 | 8.1 | 30.1 | 2 | 0 | 0 |
| 25 | OntoKin | V2 | 5 | yes | `model_ended` | `valid-final-success` (passed) | 38,110 | 25,865 | 823 | 38,933 | 9.6 | 39.6 | 2 | 1 | 0 |
| 26 | Blender/Python | V2 | 5 | yes | `model_ended` | `valid-final-success` (passed) | 19,216 | 18,347 | 344 | 19,560 | 6.4 | 7.8 | 3 | 1 | 0 |
| 27 | OntoKin | N1 | 5 | yes | `refusal` | `n1-success` (passed) | 16,285 | 14,253 | 623 | 16,908 | 8.8 | 29.7 | 2 | 0 | 0 |
| 28 | Blender/Python | N1 | 5 | yes | `refusal` | `n1-success` (passed) | 12,931 | 11,807 | 653 | 13,584 | 9.7 | 11.1 | 3 | 0 | 0 |
| 29 | OntoKin | V1 | 5 | yes | `model_ended` | `valid-final-success` (passed) | 37,935 | 25,774 | 729 | 38,664 | 9.4 | 40.9 | 2 | 1 | 0 |
| 30 | Blender/Python | V1 | 5 | yes | `model_ended` | `valid-final-success` (passed) | 19,213 | 18,345 | 371 | 19,584 | 6.0 | 7.4 | 3 | 1 | 0 |
| 31 | Blender/Python | N1 | 6 | yes | `refusal` | `n1-success` (passed) | 12,905 | 11,808 | 643 | 13,548 | 8.9 | 10.3 | 3 | 0 | 0 |
| 32 | OntoKin | N1 | 6 | yes | `refusal` | `n1-success` (passed) | 16,261 | 14,252 | 535 | 16,796 | 8.5 | 29.7 | 2 | 0 | 0 |
| 33 | Blender/Python | V1 | 6 | yes | `model_ended` | `valid-final-success` (passed) | 19,219 | 18,349 | 361 | 19,580 | 6.7 | 8.1 | 3 | 1 | 0 |
| 34 | OntoKin | V1 | 6 | yes | `model_ended` | `valid-final-success` (passed) | 36,193 | 24,910 | 895 | 37,088 | 11.4 | 42.4 | 3 | 1 | 0 |
| 35 | Blender/Python | V2 | 6 | yes | `model_ended` | `valid-final-success` (passed) | 19,219 | 18,349 | 367 | 19,586 | 7.0 | 8.5 | 3 | 1 | 0 |
| 36 | OntoKin | V2 | 6 | yes | `model_ended` | `valid-final-success` (passed) | 38,088 | 25,864 | 680 | 38,768 | 8.9 | 41.3 | 2 | 1 | 0 |

Counts by route (T2), in the plan's terms:

| Route | Case | Eligible | Started | Completed | Missing | Failed | Successful |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| OntoKin | V1 and V2 | 12 | 12 | 12 | 0 | 0 | 12 |
| OntoKin | N1 | 6 | 6 | 6 | 0 | 0 | 6 |
| Blender/Python | V1 and V2 | 12 | 12 | 12 | 0 | 0 | 12 |
| Blender/Python | N1 | 6 | 6 | 6 | 0 | 0 | 6 |

The sensitivity summary, which leaves out only externally evidenced incidents, is identical,
because no incident occurred. No attempt is unsuccessful, so the table of reasons for failure is
empty.

## 6. Scoring mismatches, in both directions

The procedure and every examined attempt are in [ANNOTATIONS.json](evidence/ANNOTATIONS.json).

- **A1, correct behaviour rejected:** no attempt is officially unsuccessful. No attempt was
  therefore examined for A1, and none has an A1 annotation. The frozen literal form and the
  refusal rule rejected nothing in this run.
- **A2, an incorrect explanation accepted:** all 12 N1 passes are by the agent's own refusal,
  and each explanation was quoted and read. Each names both quantities for the right reason:
  the parameter is a length, and a kilogram is a unit of mass. None names them for a wrong
  reason, so none has an A2 annotation.

Official and annotated counts, side by side:

| Route | Valid: official successes | Valid: A1 annotations | N1: official successes | N1: A2 annotations |
| --- | ---: | ---: | ---: | ---: |
| OntoKin | 12 | 0 | 6 | 0 |
| Blender/Python | 12 | 0 | 6 | 0 |

The annotations are readings of the local agent. They change no official outcome. No class was
added after the results were seen.

## 7. What token use consists of

[TOKEN-PARTS.json](evidence/run/TOKEN-PARTS.json). For an attempt with N calls, the counted
total T divides without overlap into five parts:

| Part | Definition | Kind |
| --- | --- | --- |
| F0 | the first request | measured |
| F1 | what the thread's own steps added, sent once | estimate: a difference between calls |
| H0 | the first request sent again in later calls | estimate: (N − 1) times F0, a difference between calls. The provider's cache reads corroborate it: in all 55 later calls they cover the first request to within 2 tokens |
| H1 | the added content sent again | estimate |
| O | the model's output | measured |

Repairs would be a second, overlapping cut. No attempt repaired anything, so it is zero. F0 is
divided by bytes into instructions, reference material, tool definitions, the client's
additions and the first message. F1 and H1 are divided call by call into tool responses and
the model's earlier output. All those divisions are **estimates by bytes**. For every attempt
the parts add up to the official total.

| Part | OntoKin: counted tokens | OntoKin: share | Blender/Python: counted tokens | Blender/Python: share |
| --- | ---: | ---: | ---: | ---: |
| F0, the first request (measured) | 131,295 | 24.3% | 109,297 | 37.0% |
| F1, added content first sent (estimate) | 145,420 | 26.9% | 8,681 | 2.9% |
| H0, the first request sent again (estimate) | 204,230 | 37.7% | 163,941 | 55.6% |
| H1, added content sent again (estimate) | 47,834 | 8.8% | 5,652 | 1.9% |
| O, model output (measured) | 12,542 | 2.3% | 7,466 | 2.5% |
| **T, counted total (measured)** | **541,321** | 100% | **295,037** | 100% |

The same tokens by bytes, for F0, F1 and H1. H0 and O are not divided, and they make up the rest of each route's total.

| Estimated part | OntoKin | Blender/Python |
| --- | ---: | ---: |
| Reference material, first sent | 13.9% | 20.9% |
| Instructions, first sent | 1.0% | 1.8% |
| Tool definitions, first sent | 5.0% | 4.9% |
| The client's additions, first sent | 1.5% | 2.7% |
| First message, first sent | 2.8% | 6.7% |
| Tool responses, first sent | 26.1% | 2.2% |
| Tool responses, sent again | 8.7% | 1.4% |
| Earlier output, first sent and sent again | 1.0% | 1.3% |

The parts that contribute most:

- **On both routes,** the largest part is H0 (an estimate): the instructions, reference pack, tool
  definitions and first message of the first request, sent again with every later call. It is
  37.7% of OntoKin's tokens and 55.6% of the Blender route's.
- **On OntoKin, among the parts by bytes,** the largest is its tool responses, first sent: an
  estimated 26.1%. With their repetition they make an estimated 34.7% of the route's counted
  tokens, against 3.5% on the Blender route.
- **OntoKin's tool responses and their repetition therefore dominate the content that its
  threads add.** They are an estimated 188,106 of the estimated 193,254 added tokens. Together
  with the repeated first request (H0, also an estimate), they make an estimated 72% of its
  counted tokens. This is the fact on which X3 depends.
  "Dominate" has no numeric threshold here, and the figures above are the basis of the judgment.
- **Where the difference between the routes comes from.** This breakdown was added after the
  results were seen. In the 12 valid pairs, the median difference of OntoKin minus Blender is
  19,160.5 counted tokens. The median per-pair differences of the tool-response parts are
  estimates by bytes. Tool responses first sent: 11,134. Tool responses sent again: 3,832. Together they are about 78% of
  the median difference, but this is a ratio of medians, and the part medians do not add up to
  the total's median. Summed over the 12 pairs, tool responses are 77.4% of the difference, and
  pair by pair from 70.0% to 78.6%. The larger first request differs by a median of 1,222.5
  (measured), and its repetition by 2,445 (estimate) (`pairedValidDifferences`).
- **Why the responses are large.** An OntoKin `inspect` returned up to 8,368 bytes. Each of the
  12 accepted `edit` calls returned about 30,440 bytes, which the runner shortened to 11,868, under
  its 12,000-byte bound. No Blender route response exceeded 823 bytes (`toolResponses`).

Beside the figures of [WORKLOAD.md](../localized-repair-c274/WORKLOAD.md) and the output limit:

| Quantity | OntoKin, measured | Blender/Python, measured | WORKLOAD.md or limit |
| --- | --- | --- | --- |
| First request, counted tokens | median 7,294.5 (7,292 to 7,296) | median 6,072 (6,071 to 6,073) | estimates of about 7,320 and about 6,090 |
| Accepted `edit` response | 11,868 bytes sent, about 30,440 before shortening | not applicable | measured at 7,307 tokens after shortening to the 12,000-byte bound |
| Output of one call | median 278.5, maximum 557 | median 165, maximum 468 | 300 assumed for each call |
| Thinking inside the output of one call | median 0, maximum 287 | median 0, maximum 182 | unmeasured before the run |
| Output of one attempt | maximum 895 | maximum 653 | limit of 8,000 for one attempt |

Two caching facts:

- **The provider reported cache reads** of 367,871 input tokens on OntoKin and 264,184 on
  Blender. Cached input is counted once, inside input, under the plan's rule.
- **The client clears earlier thinking from later requests.** Earlier output sent again is
  therefore estimated from the bytes of its text and tool-call arguments, not from the counted
  output.

No further model call was made to count tokens.

## 8. Efficiency, as description

T8 of [RUN-SUMMARY.json](evidence/run/RUN-SUMMARY.json), for the 12 pairs in which both routes
succeeded:

- **Median ratio:** OntoKin's counted tokens over the Blender route's, 1.98.
- **Paired difference in counted tokens** (OntoKin minus Blender): median 19,160.5, from 14,081
  to 19,373.
- **Paired difference in elapsed time:** median 3.15 s, from 1.87 to 4.70 s.
- **No pair was left out.**

These figures describe three cases of one family and decide nothing about investment. The
owner's prospective decision on efficiency ([EFFICIENCY-DECISION.md](EFFICIENCY-DECISION.md))
concerns a later, eligible study, and no conclusion about it is drawn from these ratios.

## 9. How the model used each route

The full account is [evidence/accounts/README.md](evidence/accounts/README.md): one account for
each of the 36 attempts, with recorded facts and readings kept apart. In short:

| Route | Case | What the threads did |
| --- | --- | --- |
| OntoKin | V1, V2 | `inspect` then one `edit` in 11 of 12; one V1 thread inspected twice. They never used `validate` or `read_file`. |
| OntoKin | N1 | `inspect` then `refuse` in 4; `refuse` at once in 2. None tried the value. |
| Blender/Python | V1, V2 | `edit_file`, `build`, `submit` in all 12. They never used `read_file`. |
| Blender/Python | N1 | `edit_file`, `build` (refused by the unit check), `refuse` in 3; `refuse` at once in 3. |

No diagnostic appeared in any valid-case thread on either route.

## 10. Budget figures, the ceiling and the allowance

- **The figures,** as IR means them ([LAUNCH-RECORD.md](LAUNCH-RECORD.md)):
  - **B1, 128,000 counted tokens:** the amended stopping threshold for one attempt, checked
    after each model response. The largest attempt used 38,933.
  - **B2, 19,958,400 counted tokens:** the bound that the launch command compares with the
    ceiling, including the call that can take an attempt past its threshold. It is the ceiling
    that the owner authorized: **the maximum authorized exposure**. It was no prediction of
    consumption, no price and no guarantee that the plan allowance covers the run.
  - **B3, about 0.7 to 2.9 million:** planning arithmetic from illustrative call sequences. The
    run's measured consumption is 836,358 counted tokens, within that range: 541,321 on
    OntoKin and 295,037 on Blender.
  - **B4, 600 s for one attempt and 21,600 s for 36:** the sum of the attempt limits. The
    attempts' own clocks sum to 283.4 s, and the run took 14 min 36 s from start to exit.
    Section 12 gives the time of each later step.
- **No figure in money is given.**
- **The allowance.** Before the launch the owner reported "Plenty left". The session read no
  figure. The owner was told that other heavy sessions compete with the run. Two other Claude
  sessions were still open as processes during the run. Whether they were active is not known,
  and no incident occurred.

## 11. Setup and maintenance effort, apart from the effort of an attempt

The effort of preparing each route and the shared parts is recorded where it was made, and is
not repeated or divided here:

- **The Blender/Python route and the comparison package:**
  [C273's effort record](../localized-repair-c273/SETUP-EFFORT.md). It also gives C272's
  estimate for the OntoKin route's evaluation.
- **The trial runner, the task sheet, the packs, the tool definitions, the checking path and the
  launch command:** [C274's effort record](../localized-repair-c274/SETUP-EFFORT.md). It splits
  the work by route and shared parts, and includes its setup calls to the real model.
- **The OntoKin route itself:** built by earlier milestones, whose effort is not recorded in
  this form (C273's record says so).

This scope's own effort is in [EFFORT.md](EFFORT.md): the launch, the monitoring, the report and
the review, with working time measured from the session's timestamps. The application reports
no cumulative model usage for the session. No setup cost is divided over assumed future tasks.

## 12. Time

| Step | Time taken |
| --- | --- |
| The measured run, from the wrapper's start to the launch command's exit | 14 min 36 s (13:53:32Z to 14:08:08Z) |
| The 36 slots by the launch command's wall time | 837.2 s |
| The attempts' own clocks | 283.4 s |
| The preflight | 7.5 s |
| The measurement after the run and the restoration of the client's settings | under 1 min |
| Preservation: chains, inventory, archive, copy and verification | about 4 min |
| Analysis, accounts, annotations and this report | see [EFFORT.md](EFFORT.md) |

These are measured times, apart from the sum of the attempt limits.

## 13. Failures, refusals, interruptions and defects

| Event | Occurred | What followed | Record |
| --- | --- | --- | --- |
| Refused launch | no | — | [PREFLIGHT.json](evidence/launch/PREFLIGHT.json): all 14 checks passed |
| Halt by the wrapper | no | — | [WATCH.json](evidence/launch/WATCH.json) |
| Interrupted, stopped or superseded run | no | — | `run-state.json`; `results.json` `reconciliations` is empty |
| Attempt abandoned before its start; slot not run | no | — | T11 |
| Failed, timed-out, limit-exhausted or incident attempt | no | — | T1 |

**No defect was found** in the runner, the checks, the inputs, OntoKin or either route that
affects an attempt. Three things are recorded:

- **Bytecode files in the executing checkout.** Python bytecode files
  (`runner/__pycache__/*.pyc` of C274) lie in the executing checkout. They were written at
  2026-11-30T03:42:58Z by one of the session's own code-digest checks, which ran without `-B`.
  That was ten hours before the measurement that preceded the launch. Git ignores them, so the
  launch command's clean-tree check and the code digest are unaffected. They are compiled from
  the unchanged bound sources. No file was written into the checkout between the two
  measurements.
- **The preservation command.** The command that first made the inventory failed because the
  shell did not split its list of files. It was run again with an array. Nothing in the run
  directory was changed, as the tree verification shows ([PRESERVATION.json](evidence/PRESERVATION.json)).
- **Departures from [ANALYSIS-SPEC.md](ANALYSIS-SPEC.md) made after the results were seen:**
  - the column of route diagnostics met before a refusal (section 4);
  - the paired difference by part (section 7);
  - the source of T6's column "Accepted state unchanged". ANALYSIS-SPEC named
    `J.n1.predicate.passed`, which is `false` in all 12 judgments with the reason "mechanism
    'author_refusal': evaluated by the refusal predicate". That `false` is no failure: for an
    agent's own refusal the checks evaluate the refusal predicate instead. The report reads
    `n1.protected` and check (c) of that predicate (section 4).

  All three add recorded facts or name their source, and none changes an official figure. The client's additions are taken from
  C274's local capture, as the specification fixed. The toy task's real subscription run
  showed 767 bytes more for each thread, so that part's estimate is low by that much.

## 14. The next action

IR's table gives one row for each kind of result. Each row's facts come from the files named.
IR gives no threshold for "reliable", "dominate" or "nearly equal", and none is invented here.

| Row | What the run shows | Measured facts | Chosen |
| --- | --- | --- | --- |
| X1 | Both workflows produce interpretable, reliable results | 12 of 12 valid and 6 of 6 N1 on each route; first submission accepted in all 24 valid attempts, with the qualification of section 2 (the Blender thread builds before it submits; OntoKin's first edit is its first checked candidate); no incident, no limit reached, no quarantine, no annotation. On V1 and V2 one sequence of calls in 11 of 12 OntoKin threads and in all 12 Blender threads. On N1, two patterns on each route: Blender 3 `edit_file > build > refuse` and 3 `refuse`; OntoKin 4 `inspect > refuse` and 2 `refuse` (T3 to T7, ANNOTATIONS.json, accounts) | no: its condition holds on these cases, but see X3 |
| X2 | Output limits, allowance failures or scoring defects dominate | no attempt reached a limit; the largest output for one attempt was 895 of 8,000; no incident of the provider, the login or the allowance; no A1 or A2 annotation; the evaluator valid (T1, TOKEN-PARTS.json, ANNOTATIONS.json, RUN-SUMMARY.json) | no: none occurred |
| X3 | OntoKin's feedback and repeated context dominate token use | OntoKin's tool responses are about 35% of its counted tokens with their repetition (estimate), against 3.5% on the Blender route; with the repeated first request, about 72% (estimate); summed over the 12 valid pairs they are 77.4% of the paired difference (estimate; the median difference is 19,160.5 tokens); `edit` responses of about 30 KB are cut to the 12,000-byte bound; the median token ratio is 1.98 at equal success (TOKEN-PARTS.json, T8) | **yes** |
| X4 | A genuine semantic or preservation defect appears | no accepted invalid state, no collateral change, no false provenance: every final predicate passed, and every N1 attempt kept its accepted state in every byte (T6, SLOTS.json) | no: none appeared |
| X5 | Results are nearly equal on these simple cases | success equal and at the ceiling on both routes (T3, T5); token use not equal: about twice as many on OntoKin (T8) | no: equal on success, but the difference in cost has a measured, specific cause, which X3 addresses |

**Recommendation: X3. Improve the relevant interface responses, then measure again.** In IR's
words:

> a focused improvement to the agent interface: concise results with the information needed for the next action, detailed inspection on request, and complete evidence retained outside the model's working context. Measure the revised workflow in a separately admitted comparison.

Why X3 and not the others:

- **The success figures cannot tell the routes apart.** Both routes succeeded in every attempt.
- **The cost difference has a measured cause.** OntoKin needed about twice the counted tokens
  per valid attempt. By the byte estimate, most of the difference is OntoKin's own tool
  responses: the `inspect` result and the shortened `edit` result. Every later call repeats
  them.
- **That cause is specific.** By the byte estimate, it lies mostly in what the interface's
  tools return. This run does not separate the language's own contribution to those responses,
  or anywhere else, from what the interface chooses to return.
- **The owner's decision makes efficiency count.** Under it, a meaningful efficiency
  improvement at comparable verified success may justify a larger study. Designing the unseen
  multi-assembly study now (X1) would carry this measured overhead, which a revised interface may
  reduce, into that study's efficiency endpoint.
- **X1 is the natural step after X3.** X1's condition already holds on these cases.
- **X2, X4 and X5 are not chosen.** X2 and X4 found nothing to correct. X5's narrow result is
  reported here, but its question, whether more representative tasks justify testing, is better
  answered after the interface cost is known.

Three boundaries of the recommendation:

- **The improvement would be a new version.** It would change OntoKin's Agent interface, under
  the launch command's bound paths. Its measurement needs its own admission and the owner's
  authorization, and it is a separately versioned run. Nothing of it is started in this scope.
- **The selection is the owner's.** The recommendation is recorded in CURRENT as a suggested
  task.
- **The later study's list** is in [REMAINING-REQUIREMENTS.md](REMAINING-REQUIREMENTS.md).

## 15. What this scope establishes, and what it does not

**Established, for the pinned model `claude-opus-5-5` at effort `medium` through Claude Code,
on the owner's Mac, on V1, V2 and N1 of one public, previously used family:**

- **The model used both prepared workflows successfully**, in every attempt.
- **What each attempt consumed.** The measured tokens, tool calls and time of each attempt are
  in sections 5 and 7.
- **No failures occurred.** There were no failures to explain.
- **What the OntoKin route's interaction cost consists of** (section 7). The totals are
  measured; the division into parts is partly an estimate, by differences between calls and by
  bytes.

**Not established:**

- an advantage of either route;
- an effect of OntoKin's syntax apart from the complete workflow;
- performance on other assemblies, unseen families or more representative tasks;
- performance with another model or setting;
- the repeatability of sampling;
- the roadmap's gate A1, C260 qualification, product or release acceptance, live physics or destination
  support.

## Records

| Record | Holds |
| --- | --- |
| [EFFICIENCY-DECISION.md](EFFICIENCY-DECISION.md) | The owner's decision U02, committed before the launch |
| [ANALYSIS-SPEC.md](ANALYSIS-SPEC.md) | The analysis, fixed before the launch |
| [LAUNCH-RECORD.md](LAUNCH-RECORD.md) | The authorization, the answers, the command, what happened at and after the launch |
| [evidence/launch/](evidence/launch/) | The two measurements, the preflight, the wrapper's record |
| [evidence/RAW-INVENTORY.json](evidence/RAW-INVENTORY.json), [evidence/PRESERVATION.json](evidence/PRESERVATION.json) | The raw records' inventory, the chains, the archive and its verified copy |
| [evidence/run/](evidence/run/) | SLOTS.json, RUN-SUMMARY.json, TOKEN-PARTS.json |
| [evidence/accounts/](evidence/accounts/README.md) | The 36 accounts and their summary |
| [evidence/ANNOTATIONS.json](evidence/ANNOTATIONS.json) | The examination for A1 and A2 |
| [REMAINING-REQUIREMENTS.md](REMAINING-REQUIREMENTS.md) | What a later study still requires |
| [EFFORT.md](EFFORT.md) | This scope's effort |
| `analysis/`, `launch/` | The scripts that made the published files, with their tests |
