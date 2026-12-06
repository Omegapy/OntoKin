# The outcome of C285's measured pilot

TASK-018; REQ-015, REQ-016, REQ-018. The frozen analysis (C284's `analysis/analyze.py`, SHA-256
`ff9582275bd608ad5b073adbb8d2ec170f6dad0f72234f6d99d426c7a76910ac`, with `analysis/stats.py`,
`fbd3ff609e42f6ec1c5de845bd0eafbdd28b0cb6af844424600eb0a9e569a7c5`, both unchanged) ran once, at 22:49:07Z on
2026-12-06, with `--label measured` on the scope's ledger and the 60 attempt directories:

```text
.venv/bin/python -B docs/engineering/route-comparison-c284/analysis/analyze.py --label measured \
  --ledger docs/engineering/measured-pilot-c285/evidence/LEDGER.json --attempts <OntoKin-local/c285/attempts> \
  --out docs/engineering/measured-pilot-c285/evidence/ANALYSIS-MEASURED.json
```

Its output, [evidence/ANALYSIS-MEASURED.json](evidence/ANALYSIS-MEASURED.json), holds the tables T1 to T8 in their
order, each labelled `measured`, computed from the 60 measured attempts.

## T8 and the outcome

T8 names **outcome 5: "an efficiency difference of 30 % or more, quality not resolved"**, with the Blender/Python
route the cheaper. DECISION-RULE.md section 11 decides the outcome as the first of its seven that applies. The
analysis computes everything that outcomes 3 to 7 need; outcomes 1 and 2 also have conditions that it does not
compute. Each is stated here with the record it was read from.

### Outcome 1, invalid: any G4

| Condition | Found | Record |
| --- | --- | --- |
| A scored variant reached a model before the pilot | No. No message that a model received or wrote from C284's last commit to 22:19:12Z held a statement, a declaration or a scripted reference's string of a scored variant; no tool call opened a reserved file | [evidence/RESERVATION.json](evidence/RESERVATION.json), made again just before the first launch ([MEASURED-ATTEMPTS.md](MEASURED-ATTEMPTS.md)) |
| An attempt reached another attempt or another variant | No. Each attempt ran in a new directory; nothing of another scored variant occurs in any attempt's files | [evidence/CONTAMINATION.json](evidence/CONTAMINATION.json), [ATTEMPTS.md](ATTEMPTS.md) |
| An attempt reached the expected results | No. No declaration's text and no scripted-reference string occurs in what a model received, except GLB hashes of the attempt's own states, which the route reports after each change (28 occurrences in 23 attempts), and the new part's name of the attempt's own reference row, which the model had written itself first and the route echoed back (10 occurrences in M08, M27, M38, M48 and M57) | [evidence/CONTAMINATION.json](evidence/CONTAMINATION.json) |
| An attempt reached the scorer, the repository or the network | No. Every attempt used only its route's tools and server (T3's G4, 0 of 30 on each route; the account's check of each record's tools and servers) | T3 in [evidence/ANALYSIS-MEASURED.json](evidence/ANALYSIS-MEASURED.json), [evidence/ACCOUNT-MEASURED.json](evidence/ACCOUNT-MEASURED.json) |
| An attempt was given something other than its own statement | No. Every first message has the SHA-256 that the manifest records for its variant's statement | [evidence/ACCOUNT-MEASURED.json](evidence/ACCOUNT-MEASURED.json) |

No G4. Outcome 1 does not apply.

### Outcome 2, a design flaw exposed

| Condition | Found | Record |
| --- | --- | --- |
| An attempt with G1 on either route | No: 0 of 30 on each route | T3 |
| A fault of the runner, the scorer or a route's server, found after the run, that changed a verdict or a count | None found. The frozen scorer, run again on every attempt, gives the runner's verdicts (60 of 60); the ledger's counts agree with the attempts' records; the freeze check after the last attempt names no difference but the platform. The separate review checks this again | [evidence/ACCOUNT-MEASURED.json](evidence/ACCOUNT-MEASURED.json), [evidence/FREEZE-CHECK-AFTER.json](evidence/FREEZE-CHECK-AFTER.json) |
| Every attempt of a scored variant on one route failing for the same cause | No. One attempt failed (M01, WB-S1 on the OntoKin route); the other two OntoKin attempts on WB-S1 succeeded. T8 names no scored variant failed on every attempt of a route | T8, [ATTEMPTS.md](ATTEMPTS.md) |

Outcome 2 does not apply.

### Outcomes 3 to 7, as the analysis computes them

- **Success** (T2): Blender/Python 30 of 30 (100 %, Wilson interval 88.65 % to 100 %); OntoKin 29 of 30 (96.7 %,
  83.3 % to 99.4 %). Every attempt started.
- **Guardrails** (T3): no attempt on either route with G1, G2, G3 or G4.
- **Efficiency** (T6, counted tokens, the primary measure): 29 pairs included, one left out (WB-S1 repetition 1:
  M01 unsuccessful); all ten scored variants have an included pair. The paired ratio OntoKin over Blender/Python per
  scored variant runs from 6.84 (LP-S2) to 51.36 (WB-S1); their median is **8.20**, with a bootstrap interval of
  **7.39 to 23.00** (10,000 resamples, seed 20261206, none without an included pair). The whole interval lies above
  1.43, so the analysis judges the **Blender/Python route more efficient**.
- **Quality before effort** (T7): the cheaper route is Blender/Python. Its success minus the other's is +3.3 points,
  with Newcombe's interval −8.3 to +16.7 points; that interval treats the attempts as independent, which they are not
  quite (three per scored variant). The lower bound is below −5 points, so **Q1 is not resolved**; the cheaper route
  is not shown inferior either. G2/G3: 0 against 0, interval −11.4 to +11.4 points: **Q2, not shown worse**. No
  attempt with G1 or G4.
- **Outcome 3** does not apply: the cheaper route is not shown inferior. **Outcome 4** does not apply: the success
  rates differ by 3.3 points, not 20. **Outcome 5** applies: efficiency is resolved in one direction, no route is
  shown inferior or worse, and the cheaper route's observed success rate is not below the other's.

## The outcome

**Outcome 5: an efficiency difference of 30 % or more, quality not resolved, with the Blender/Python route the
cheaper.** In the rule's words, what follows: "the result justifies a larger study. The pilot cannot show that the
cheaper route is non-inferior (section 10), so it reports the efficiency difference as conditional on that
unresolved quality, never as "30 % less effort at non-inferior success". The larger study is sized to settle Q1: at
least 73 attempts per route, more if the pilot saw failures."

The follow-up that the owner adopted for this outcome is row 1 of [FOLLOW-UPS.md](FOLLOW-UPS.md) (outcome 5 with the
Blender/Python route cheaper): the repair of the OntoKin interface and a second measurement, in place of the larger
study, a difference from the rule that the record states. It is a proposal for a later scope; nothing of it starts
here.

The outcome is decided on the primary count. T4 lists no attempt whose correctness and geometry pass while another
verdict does not, so there is no second count that differs from the primary one.
