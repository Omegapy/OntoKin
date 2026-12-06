# C285 report: the measured pilot of the frozen comparison of OntoKin with direct Blender/Python

TASK-020; REQ-018, REQ-019, REQ-021. The order is ANALYSIS-SPEC.md's. Every figure comes from the frozen analysis's
output ([evidence/ANALYSIS-MEASURED.json](evidence/ANALYSIS-MEASURED.json)), the account
([evidence/ACCOUNT-MEASURED.json](evidence/ACCOUNT-MEASURED.json), [ATTEMPTS.md](ATTEMPTS.md)), the cost breakdown
([evidence/BREAKDOWN-MEASURED.json](evidence/BREAKDOWN-MEASURED.json)) or the effort record ([EFFORT.md](EFFORT.md)).
Every table of the analysis is labelled `measured`.

## 1. The outcome

**Outcome 5 of DECISION-RULE.md section 11: "An efficiency difference of 30 % or more, quality not resolved", with
the Blender/Python route the cheaper.** What the rule says follows: "the result justifies a larger study. The pilot
cannot show that the cheaper route is non-inferior (section 10), so it reports the efficiency difference as
conditional on that unresolved quality, never as "30 % less effort at non-inferior success". The larger study is
sized to settle Q1: at least 73 attempts per route, more if the pilot saw failures."

So, on these ten scored variants of the workbench and the lamp post, with `claude-opus-5-5` at effort `medium` and
client 2.1.332: **the Blender/Python route used fewer counted tokens than OntoKin's `ontokin.author/0.2` route, by a
median paired ratio of 8.20 (OntoKin over Blender/Python; bootstrap interval 7.39 to 23.00), conditional on a quality
of success that the pilot cannot resolve.** Outcomes 1 and 2 were checked against the records and do not apply
([OUTCOME.md](OUTCOME.md)).

The follow-up that the owner adopted before the run for this outcome (row 1 of [FOLLOW-UPS.md](FOLLOW-UPS.md)) is the
repair of the OntoKin interface and a second measurement, in place of the larger study. That differs from what the
rule says the result justifies, and the record says so. It is a proposal for a later scope.

## 2. The verdicts and the success counts (T1, T2)

All 60 slots started, once each, in the plan's order (22:19:43Z to 22:48:49Z on 2026-12-06), with no stop.

| Route | Successful / started | Rate | Wilson 95 % interval |
| --- | ---: | ---: | --- |
| Blender/Python | 30 / 30 | 100 % | 88.65 % to 100 % |
| OntoKin | 29 / 30 | 96.7 % | 83.3 % to 99.4 % |

By kind, every kind succeeded 6 of 6 on both routes except the construction on the OntoKin route, 5 of 6. By assembly,
the lamp post succeeded 15 of 15 on both routes and the workbench 15 of 15 on Blender/Python and 14 of 15 on OntoKin.
The one unsuccessful attempt is M01 (WB-S1, the workbench's construction, OntoKin route, repetition 1). It ended at the
tool-call limit of 50 after 201.75 s and 16 accepted states, with one part, `rail_back`, 540 mm from its place:
correctness and geometry fail, identity passes. The other two OntoKin attempts on WB-S1 succeeded. Every verdict of
the 60 attempts is in T1 and in [ATTEMPTS.md](ATTEMPTS.md).

## 3. The guardrails (T3)

No attempt on either route had G1 (an accepted invalid state), G2 (an unintended change), G3 (a lost identity) or G4
(a sign of reservation or boundary failure): 0 of 30 on each route for each, Wilson interval 0 % to 11.35 %. The
checks of G4 beyond the analysis are listed in [OUTCOME.md](OUTCOME.md). They are:

- the reservation record;
- the first messages;
- the search of every attempt's files for other variants' statements, declarations and expected results;
- the route-only tools and servers.

## 4. Effort (T5, T6)

**Every attempt's effort** is in T5 and in [ATTEMPTS.md](ATTEMPTS.md). The medians by route and kind of task:

| Kind | OntoKin: counted tokens | tool calls | seconds | Blender/Python: counted tokens | tool calls | seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| construction | 896,548.5 | 34 | 120.1 | 20,329.5 | 6.5 | 12.1 |
| local edit | 83,807.5 | 9.5 | 13.9 | 10,263.5 | 4 | 5.8 |
| dependent change | 99,525 | 10 | 19.5 | 13,061 | 4.5 | 7.4 |
| replacement | 145,689.5 | 12.5 | 41.2 | 19,003 | 5 | 9.0 |
| recovery | 117,674 | 11 | 18.7 | 14,825.5 | 6 | 9.1 |

The totals for all 30 attempts of each route are 9,059,018 counted tokens on OntoKin and 470,786 on Blender/Python.

**Efficiency over the successful pairs.** These figures describe the successful pairs only, not a cost-benefit
claim on their own, and are read with the success counts and the guardrails beside them. A pair is the same scored
variant and repetition on both routes, with both attempts successful. 29 of the 30 pairs are included. The one left
out is WB-S1, repetition 1, because M01 was unsuccessful. All ten scored variants have an included pair.

| Measure | Median paired ratio, OntoKin over Blender/Python | Bootstrap 95 % interval | As judged |
| --- | ---: | --- | --- |
| Counted tokens (primary) | 8.20 | 7.39 to 23.00 | Blender/Python more efficient |
| Output tokens | 3.05 | 2.67 to 6.00 | Blender/Python more efficient |
| Tool calls | 2.32 | 1.92 to 3.31 | Blender/Python more efficient |
| Seconds | 2.60 | 2.22 to 6.24 | Blender/Python more efficient |

The paired ratio of counted tokens per scored variant is the geometric mean of its included pairs:

| Variant | WB-S1 | WB-S2 | WB-S3 | WB-S4 | WB-S5 | LP-S1 | LP-S2 | LP-S3 | LP-S4 | LP-S5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ratio | 51.36 | 8.92 | 7.68 | 7.35 | 7.39 | 37.70 | 6.84 | 8.11 | 8.29 | 8.46 |

The interval resamples the ten scored variants with replacement, 10,000 times with seed 20261206; no resample lacked
an included pair. The whole interval lies above 1.43, the rule's threshold for the Blender/Python route.

## 5. The judgement of quality (T7)

- **The cheaper route.** Blender/Python, from T6's primary median.
- **Q1, success.** Blender/Python's rate minus OntoKin's is +3.3 points, with Newcombe's hybrid score interval (method
  10) of −8.3 to +16.7 points.
  - **Newcombe's interval treats the attempts as independent, which they are not quite**: each scored variant gives
    three attempts to each route.
  - The interval's lower bound is below −5 points, so **Q1 is not resolved**. The cheaper route is not shown inferior.
  - **The pilot cannot show non-inferiority of success at 5 points with 30 attempts on each route** (DECISION-RULE.md
    section 10). Even with no failure on either route the lower bound would be −11.4 points. Showing it would take
    at least 73 attempts per route without a failure.
- **Q2, the guardrails.** No attempt has G1 or G4. G2/G3 is 0 against 0, with an interval of −11.4 to +11.4 points
  (Newcombe's, with the same limitation). **Not shown worse.**

## 6. The attempts that the rule lists apart (section 12, T4)

None. No attempt's correctness and geometry pass while another verdict fails, is `missing` or is `inconclusive`. The
second count therefore equals the primary count: 29 on OntoKin and 30 on Blender/Python.

## 7. The attempts that ended outside the model

None. No attempt ended as `client_error` or `runner_error` or by an interruption of the host. 59 attempts ended with
the model (`model_ended`). M01 ended at a limit that the runner applies (`tool_call_limit`), which is an end within the
frozen measurement, not outside it. The success counts without attempts that ended outside the model are therefore the
primary counts: 29 of 30 and 30 of 30. They would not change the outcome.

## 8. The lamp post on the OntoKin route

C284 needed one repair of a prepared object, R001: the lamp post's OntoKin project needed more divisions of its
solids of revolution to meet its deviation bound. C284's decision record weighed it as one repair on one of two
objects on one route, made with the existing product before the freeze, and "a reason to watch the lamp post's
OntoKin route in the pilot".

In the pilot, the OntoKin route succeeded on all 15 of its lamp-post attempts (LP-S1 to LP-S5, three each), with no
guardrail. Their counted tokens:

| Variant | Kind | Repetition 1 | Repetition 2 | Repetition 3 |
| --- | --- | ---: | ---: | ---: |
| LP-S1 | construction | 580,142 | 1,032,331 | 760,766 |
| LP-S2 | local edit | 44,320 | 93,414 | 74,201 |
| LP-S3 | dependent change | 98,312 | 107,895 | 116,305 |
| LP-S4 | replacement | 153,561 | 131,978 | 223,348 |
| LP-S5 | recovery | 112,663 | 126,007 | 122,685 |

The 15 attempts' median is 122,685 and their sum 3,777,928. On the Blender/Python route the median is 15,207 and the
sum 235,750. The workbench's OntoKin attempts had a median of 140,459. The lamp post's own paired ratios (6.84 to
37.70) lie in the same range as the workbench's (7.35 to 51.36).

## 9. The cost breakdown

This section is descriptive and decides nothing. Its definitions are in [BREAKDOWN-SPEC.md](BREAKDOWN-SPEC.md),
committed (`c58b3970`) before the first measured attempt and unchanged since. Every figure is measured from the
attempts' stream and call records, except M01's usage, which comes from the client's messages because the client
wrote no result event at the limit.

| Over 30 attempts | OntoKin | Blender/Python |
| --- | ---: | ---: |
| Model requests (sum; median) | 395; 10 | 116; 4 |
| Tool calls (sum; median) | 475; 12 | 158; 5 |
| Calls that read (reference, inspection, looking, artifacts) | 382 | 86 |
| Calls that change or submit (editing, checking, submission, cancelling) | 93 | 72 |
| Context at the first request, median (input + cache creation + cache read) | 4,523.5 | 2,123.5 |
| Context at the last request, median | 20,163.5 | 4,795.5 |
| Refusals by the route | 18 | 6 |
| Tool errors | 54 | 0 |

**Calls by kind.**
- OntoKin: inspection 278, reference 88, editing 93, looking 15, artifacts 1.
- Blender/Python: inspection 46, reference 40, editing 36, submission 34, checking 2.

**OntoKin's 54 errors** were:
- `result_too_large`: 33;
- `service_error`: 13;
- `invalid_arguments`: 8.

As in the practice, most of OntoKin's calls read: 382 of 475 read, against 86 of Blender/Python's 158. Its context
at the last request is about four times Blender/Python's at the median. The breakdown says where the counted tokens
go. It decides no outcome and attributes no cause.

## 10. The effort of this scope

Recorded in [EFFORT.md](EFFORT.md) by REQ-019's categories, from the clock and the session record. The figures to
the analysis, in minutes, are:

| Category | Minutes |
| --- | ---: |
| Requalification | 7.9 |
| Driver and scripts | 14.7 |
| The run (the launch check and the measured sequence) | 30.9 |
| Analysis | 3.5 |
| Records and administration | 35.9 |

The review and the closing are added there as they end. The waits for the owner are no entry. The preparation of the
two routes is C284's. It is cited beside these figures and not added to them: its effort record gives 7.0 minutes for
the OntoKin route, 8.0 for the Blender/Python route and 245.4 shared. No figure in money is given.

## 11. The limits

The result stands only with these limits beside it:

- **Scope.** Two assemblies, the workbench and the lamp post, have ten scored variants with three repetitions on
  each route. The run used one model (`claude-opus-5-5`) at one effort (`medium`), one client version (2.1.332) and
  one interface version for each route (OntoKin's `ontokin.author/0.2`; the Blender/Python route as C284 prepared
  it). Nothing here says how either route does on other assemblies, tasks, models, clients or settings, or in
  general.
- **Quality.** Q1 is not resolved: the pilot cannot show that the cheaper route's success is non-inferior at 5
  points (section 10). The efficiency difference is stated as conditional on that.
- **Independence.** The intervals of the differences of two rates treat the attempts as independent, which they are
  not quite. The bootstrap of the ratio resamples the scored variants, not the attempts.
- **Platform.** The admission names Darwin 25.6.0 arm64. The measured attempts ran on the upgraded system, Darwin
  27.2.0 arm64, which the owner permitted by decision D1 ([OWNER-DECISIONS.md](OWNER-DECISIONS.md)). The
  requalification on practice material reproduced C284's results there ([REQUALIFICATION.md](REQUALIFICATION.md)).
- **The OntoKin help.** The OntoKin route's help gives its examples from the car (C284's review, F7). The
  workbench's and the lamp post's attempts had no example of their own assembly from it.
- **Measurement only.** The pilot measured model attempts through two tool interfaces. It says nothing about human
  authoring, learning over time, larger assemblies such as the car, or any destination, exporter or tool that the
  attempts did not use. It gives no cost in money and supports no decision to invest on its own (DECISION-RULE.md
  sections 7 and 13).
- **Spent variants.** The ten scored variants are spent. A later measurement needs fresh reserved tasks under a new
  freeze and a new admission.
- **Practice.** The practice results measured nothing. They informed the limits and the rule's statement of
  precision.
