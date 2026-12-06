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

The totals for all 30 attempts of each route are at least 9,059,018 counted tokens on OntoKin and 470,786 on
Blender/Python. The OntoKin total is a lower bound because M01's output tokens are (section 11). M01 is the
largest of the six OntoKin constructions in counted tokens, so the median above does not change. In the frozen
analysis's output it is also the least in output tokens (592), so the median output of the OntoKin constructions
there (8,691) is a lower bound and lies between 8,691 and 9,508.5. M01 is in no pair, so no ratio of T6 changes.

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
committed (`c58b3970`) before the first measured attempt and unchanged since. **Every figure is measured; none is an
estimate.** The tokens and the context of each request come from the client's usage report in the attempt's stream
(for M01, which ended at the limit without a result event, from the usage of its messages; its counted tokens
are therefore a lower bound, section 11). The requests, calls,
refusals and errors are counted from the stream and the runner's call record. The kind of a call is a
classification by the specification's table of the routes' tools, not an estimate. The figures of each attempt are
in the appendix below and in [evidence/BREAKDOWN-MEASURED.json](evidence/BREAKDOWN-MEASURED.json).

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

By route and kind of task (sums over six attempts; medians of the context):

| Route / kind | Requests | Tool calls | Reading | Changing | Context, first (median) | Context, last (median) | Refusals | Errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| OntoKin / construction | 170 | 212 | 157 | 55 | 4,666.5 | 56,420.0 | 4 | 13 |
| OntoKin / local-edit | 49 | 55 | 46 | 9 | 4,511.5 | 17,408.5 | 3 | 4 |
| OntoKin / dependent-change | 55 | 62 | 55 | 7 | 4,523.5 | 19,621.0 | 1 | 12 |
| OntoKin / replacement | 63 | 79 | 72 | 7 | 4,536.5 | 25,536.5 | 1 | 14 |
| OntoKin / recovery | 58 | 67 | 52 | 15 | 4,522.5 | 18,639.0 | 9 | 11 |
| Blender/Python / construction | 27 | 39 | 27 | 12 | 2,267.5 | 6,358.0 | 0 | 0 |
| Blender/Python / local-edit | 18 | 24 | 12 | 12 | 2,112.0 | 4,187.5 | 0 | 0 |
| Blender/Python / dependent-change | 21 | 27 | 15 | 12 | 2,123.5 | 4,604.0 | 0 | 0 |
| Blender/Python / replacement | 26 | 32 | 20 | 12 | 2,138.0 | 6,588.0 | 0 | 0 |
| Blender/Python / recovery | 24 | 36 | 12 | 24 | 2,124.0 | 4,552.0 | 6 | 0 |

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
  each route. The run used one model (`claude-opus-5-5`) at one effort (`medium`), through one client version
  (2.1.332), on one host (the owner's Mac), with one interface version for each route (OntoKin's
  `ontokin.author/0.2`; the Blender/Python route as C284 prepared it). Nothing here says how either route does on
  other assemblies, tasks, models, clients, hosts or settings, or in general.
- **Workflows, not languages.** The two routes deliver through different exporters (OntoKin's GLB exporter and
  Blender 5.2.5's glTF exporter). The difference measured belongs to the complete workflows, not to the authoring
  language alone.
- **What the method cannot set or observe.** The client's additions to a conversation, its thinking settings,
  sampling, and the service's serving and internal retries (C284's `RECEIVED.md`). The run's figures include
  whatever these did.
- **Quality.** Q1 is not resolved: the pilot cannot show that the cheaper route's success is non-inferior at 5
  points (section 10). The efficiency difference is stated as conditional on that.
- **Independence.** The intervals of the differences of two rates treat the attempts as independent, which they are
  not quite. The bootstrap of the ratio resamples the scored variants, not the attempts.
- **Platform.** The admission names Darwin 25.6.0 arm64. The measured attempts ran on the upgraded system, Darwin
  27.2.0 arm64, which the owner permitted by decision D1 ([OWNER-DECISIONS.md](OWNER-DECISIONS.md)). C284's 20
  practice attempts and the scripted references of the scored variants ran before the upgrade and were not run
  again. The requalification on the upgraded system ran the practice cases' scripted references and the tests and
  reproduced C284's results ([REQUALIFICATION.md](REQUALIFICATION.md)).
- **The OntoKin help.** The OntoKin route's `parametric` and `materials` help topics give examples from the car
  (`wheel_tire.tire.outer_radius`, the car's paint), which do not exist in these projects (C284's review, F7). The
  text is frozen with the route; the attempts on the workbench and the lamp post got no example of their own
  assembly from it.
- **Measurement only.** The pilot measured model attempts through two tool interfaces. It says nothing about human
  authoring, learning over time, larger assemblies such as the car, or any destination, exporter or tool that the
  attempts did not use. It gives no cost in money and supports no decision to invest on its own (DECISION-RULE.md
  sections 7 and 13).
- **During the run.** The directing session did more than follow the run: while the attempts ran it read the
  scope's and C284's records and wrote three new scripts (`checks/contamination.py`, `records/attempts_table.py`,
  `records/archive.py`), untracked until after the run, the reviewer's brief, and a shell script for the computations
  after the run, outside the checkout. It ran no check, build, test,
  worker or model work, and changed no tracked file: every attempt record names the same revision with no tracked
  change. The notice of the start did not tell the owner that other heavy sessions on the same subscription compete
  with the run. Neither is known to have changed a figure, but the wall-time figures include whatever load the host
  carried. REQ-011 line 6 is therefore not met (the requirements audit).
- **M01's usage is a lower bound.** M01 ended at the tool-call limit without a result event, so the runner summed the
  usage of its messages. Each message carries its output count at its start, not its final count, so M01's output
  tokens (592) and its counted tokens (1,618,382) are lower bounds, and so is every total that includes them. On the
  59 attempts with a result event the summed output is 1.5 to 37 times below the result's. The client did not report
  M01's final output count, and it entered the totals and the frozen analysis's output as a number. That falls
  short of REQ-017 line 4, which the requirements audit records as not met. M01 is in no pair, so no ratio and no
  outcome condition changes. Found by the review (F1); the frozen outputs keep the runner's figures.
- **Spent variants.** The ten scored variants are spent. A later measurement needs fresh reserved tasks under a new
  freeze and a new admission.
- **Practice.** The practice results measured nothing. They informed the limits and the rule's statement of
  precision.

## Appendix: the breakdown of each attempt

From [evidence/BREAKDOWN-MEASURED.json](evidence/BREAKDOWN-MEASURED.json); all figures measured.

| Attempt | Variant | Route | Requests | Tool calls | Reading | Changing | Context, first | Context, last | Refusals | Errors | Counted tokens |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| M01 | WB-S1 | OntoKin | 41 | 51 | 34 | 17 | 4,675 | 69,846 | 1 | 3 | ≥ 1,618,382 |
| M02 | WB-S1 | Blender/Python | 4 | 6 | 4 | 2 | 2,277 | 6,493 | 0 | 0 | 18,856 |
| M03 | WB-S2 | Blender/Python | 3 | 4 | 2 | 2 | 2,114 | 4,423 | 0 | 0 | 10,655 |
| M04 | WB-S2 | OntoKin | 13 | 13 | 11 | 2 | 4,514 | 20,967 | 1 | 2 | 167,441 |
| M05 | WB-S3 | OntoKin | 10 | 12 | 11 | 1 | 4,525 | 16,925 | 0 | 3 | 100,738 |
| M06 | WB-S3 | Blender/Python | 4 | 5 | 3 | 2 | 2,127 | 5,668 | 0 | 0 | 17,390 |
| M07 | WB-S4 | Blender/Python | 4 | 5 | 3 | 2 | 2,163 | 6,600 | 0 | 0 | 19,026 |
| M08 | WB-S4 | OntoKin | 11 | 13 | 12 | 1 | 4,561 | 20,306 | 0 | 3 | 128,525 |
| M09 | WB-S5 | OntoKin | 10 | 11 | 9 | 2 | 4,527 | 23,900 | 1 | 2 | 140,459 |
| M10 | WB-S5 | Blender/Python | 4 | 6 | 2 | 4 | 2,128 | 4,812 | 1 | 0 | 15,461 |
| M11 | LP-S1 | Blender/Python | 5 | 7 | 5 | 2 | 2,257 | 6,223 | 0 | 0 | 21,761 |
| M12 | LP-S1 | OntoKin | 21 | 23 | 16 | 7 | 4,658 | 43,239 | 1 | 1 | 580,142 |
| M13 | LP-S2 | OntoKin | 5 | 5 | 4 | 1 | 4,507 | 13,287 | 0 | 0 | 44,320 |
| M14 | LP-S2 | Blender/Python | 3 | 4 | 2 | 2 | 2,110 | 3,933 | 0 | 0 | 9,875 |
| M15 | LP-S3 | Blender/Python | 4 | 5 | 3 | 2 | 2,121 | 4,732 | 0 | 0 | 15,207 |
| M16 | LP-S3 | OntoKin | 9 | 10 | 9 | 1 | 4,522 | 18,937 | 0 | 2 | 98,312 |
| M17 | LP-S4 | OntoKin | 9 | 12 | 11 | 1 | 4,512 | 31,814 | 0 | 2 | 153,561 |
| M18 | LP-S4 | Blender/Python | 4 | 5 | 3 | 2 | 2,113 | 5,737 | 0 | 0 | 16,962 |
| M19 | LP-S5 | Blender/Python | 4 | 6 | 2 | 4 | 2,120 | 4,307 | 1 | 0 | 14,208 |
| M20 | LP-S5 | OntoKin | 9 | 11 | 8 | 3 | 4,520 | 18,555 | 2 | 1 | 112,663 |
| M21 | WB-S1 | Blender/Python | 5 | 7 | 5 | 2 | 2,279 | 6,678 | 0 | 0 | 22,747 |
| M22 | WB-S1 | OntoKin | 33 | 43 | 32 | 11 | 4,677 | 72,911 | 1 | 2 | 1,495,181 |
| M23 | WB-S2 | OntoKin | 11 | 12 | 10 | 2 | 4,513 | 20,783 | 1 | 1 | 145,218 |
| M24 | WB-S2 | Blender/Python | 3 | 4 | 2 | 2 | 2,116 | 4,425 | 0 | 0 | 10,672 |
| M25 | WB-S3 | Blender/Python | 3 | 4 | 2 | 2 | 2,125 | 4,452 | 0 | 0 | 10,884 |
| M26 | WB-S3 | OntoKin | 9 | 9 | 8 | 1 | 4,526 | 20,021 | 0 | 2 | 96,663 |
| M27 | WB-S4 | OntoKin | 12 | 14 | 12 | 2 | 4,564 | 20,989 | 1 | 3 | 147,847 |
| M28 | WB-S4 | Blender/Python | 4 | 5 | 3 | 2 | 2,162 | 6,600 | 0 | 0 | 19,005 |
| M29 | WB-S5 | Blender/Python | 4 | 6 | 2 | 4 | 2,128 | 4,795 | 1 | 0 | 15,425 |
| M30 | WB-S5 | OntoKin | 10 | 12 | 10 | 2 | 4,527 | 16,920 | 1 | 3 | 108,356 |
| M31 | LP-S1 | OntoKin | 28 | 37 | 32 | 5 | 4,657 | 59,100 | 0 | 4 | 1,032,331 |
| M32 | LP-S1 | Blender/Python | 4 | 6 | 4 | 2 | 2,256 | 6,084 | 0 | 0 | 17,980 |
| M33 | LP-S2 | Blender/Python | 3 | 4 | 2 | 2 | 2,109 | 3,952 | 0 | 0 | 9,888 |
| M34 | LP-S2 | OntoKin | 8 | 10 | 8 | 2 | 4,508 | 17,876 | 1 | 0 | 93,414 |
| M35 | LP-S3 | OntoKin | 9 | 10 | 9 | 1 | 4,521 | 19,627 | 0 | 2 | 107,895 |
| M36 | LP-S3 | Blender/Python | 4 | 5 | 3 | 2 | 2,120 | 4,732 | 0 | 0 | 15,226 |
| M37 | LP-S4 | Blender/Python | 4 | 5 | 3 | 2 | 2,112 | 5,705 | 0 | 0 | 16,914 |
| M38 | LP-S4 | OntoKin | 9 | 11 | 10 | 1 | 4,512 | 28,481 | 0 | 1 | 131,978 |
| M39 | LP-S5 | OntoKin | 10 | 11 | 8 | 3 | 4,519 | 19,484 | 2 | 1 | 126,007 |
| M40 | LP-S5 | Blender/Python | 4 | 6 | 2 | 4 | 2,121 | 4,309 | 1 | 0 | 14,211 |
| M41 | WB-S1 | OntoKin | 25 | 31 | 22 | 9 | 4,678 | 49,515 | 0 | 1 | 759,810 |
| M42 | WB-S1 | Blender/Python | 4 | 6 | 4 | 2 | 2,279 | 6,502 | 0 | 0 | 18,934 |
| M43 | WB-S2 | Blender/Python | 3 | 4 | 2 | 2 | 2,114 | 4,423 | 0 | 0 | 10,639 |
| M44 | WB-S2 | OntoKin | 5 | 6 | 5 | 1 | 4,516 | 9,347 | 0 | 0 | 35,330 |
| M45 | WB-S3 | OntoKin | 9 | 9 | 8 | 1 | 4,526 | 19,894 | 0 | 2 | 96,251 |
| M46 | WB-S3 | Blender/Python | 3 | 4 | 2 | 2 | 2,126 | 4,476 | 0 | 0 | 10,915 |
| M47 | WB-S4 | Blender/Python | 4 | 5 | 3 | 2 | 2,163 | 6,576 | 0 | 0 | 19,001 |
| M48 | WB-S4 | OntoKin | 10 | 12 | 11 | 1 | 4,562 | 22,592 | 0 | 3 | 143,532 |
| M49 | WB-S5 | OntoKin | 9 | 10 | 8 | 2 | 4,525 | 17,266 | 1 | 2 | 97,357 |
| M50 | WB-S5 | Blender/Python | 4 | 6 | 2 | 4 | 2,127 | 4,796 | 1 | 0 | 15,426 |
| M51 | LP-S1 | Blender/Python | 5 | 7 | 5 | 2 | 2,258 | 6,169 | 0 | 0 | 21,725 |
| M52 | LP-S1 | OntoKin | 22 | 27 | 21 | 6 | 4,657 | 53,740 | 1 | 2 | 760,766 |
| M53 | LP-S2 | OntoKin | 7 | 9 | 8 | 1 | 4,510 | 16,941 | 0 | 1 | 74,201 |
| M54 | LP-S2 | Blender/Python | 3 | 4 | 2 | 2 | 2,110 | 3,933 | 0 | 0 | 9,849 |
| M55 | LP-S3 | Blender/Python | 3 | 4 | 2 | 2 | 2,122 | 3,974 | 0 | 0 | 9,984 |
| M56 | LP-S3 | OntoKin | 9 | 12 | 10 | 2 | 4,520 | 19,615 | 1 | 1 | 116,305 |
| M57 | LP-S4 | OntoKin | 12 | 17 | 16 | 1 | 4,511 | 38,754 | 0 | 2 | 223,348 |
| M58 | LP-S4 | Blender/Python | 6 | 7 | 5 | 2 | 2,114 | 6,750 | 0 | 0 | 27,734 |
| M59 | LP-S5 | Blender/Python | 4 | 6 | 2 | 4 | 2,120 | 4,302 | 1 | 0 | 14,226 |
| M60 | LP-S5 | OntoKin | 10 | 12 | 9 | 3 | 4,519 | 18,723 | 2 | 2 | 122,685 |
