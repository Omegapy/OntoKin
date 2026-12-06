# C284 analysis specification

TASK-024; REQ-022, REQ-023. What the analysis of the attempts reports, in what order, and which attempts enter each
figure. `analysis/analyze.py` produces every table below from the attempts' own records. Its methods are
DECISION-RULE.md section 9's (`analysis/stats.py`), and its tests are in `analysis/test_analyze.py`. On the practice
attempts its output is `evidence/ANALYSIS-PRACTICE.json`, labelled `practice`.

## Rules for every table

- **The order is fixed**: first the verdicts and the counts of success, then the guardrails, then effort, and only
  then the judgement of quality and the outcome (DECISION-RULE.md section 4: efficiency is interpreted only when
  quality is sufficient).
- **Every started attempt enters the verdicts, the success counts, the guardrails and the effort of every attempt**,
  whatever its end. An attempt that failed, ended at a limit, exceeded a ceiling or has a verdict `missing` or
  `inconclusive` is unsuccessful (DECISION-RULE.md section 2).
- **A figure of efficiency is computed over pairs**: the same scored variant and repetition on both routes, both
  attempts successful. Every attempt left out of the pairs is listed by its identity with its reason (no attempt on
  the other route, unsuccessful, a zero value), and the number left out stands beside each figure. **A figure over
  this selected subset is no cost-benefit claim on its own**: it describes the successful pairs only, and it is read
  with the success counts and the guardrails beside it.
- **Every table carries its label.** A table labelled `practice` is no measurement: practice attempts run practice
  cases once on each route, and no practice table decides an outcome or states a judgement: every judgement of the
  rule (T6's against 0.70 and 1.43, T7's cheaper route, Q1 and Q2, T8's outcome) reads `not judged (practice)` or
  `not an outcome (practice)`, T7's differences are stated as OntoKin minus Blender/Python, and the figures stay
  (repair R006).
- **Every interval states its method**, and the success difference states that Newcombe's interval treats attempts
  as independent, which they are not quite.

## The tables

| Table | What it holds | Which attempts |
| --- | --- | --- |
| `T1 verdicts of every attempt` | each attempt's four verdicts (recovery `not applicable` outside the recovery kind), the recovery mechanism, its end and whether it succeeded | every started attempt |
| `T2 success by route` | successful over started, with the Wilson interval | every started attempt |
| `T2 success by route and kind` | the same for each kind | every started attempt |
| `T2 success by route and assembly` | the same for each assembly | every started attempt |
| `T3 guardrails by route` | the count and rate of attempts with G1, G2, G3 and G4, with Wilson intervals | every started attempt |
| `T3 guardrail findings` | for each attempt with a guardrail, the findings that set it | every attempt with a guardrail |
| `T4 correct in another form` | the attempts whose correctness and geometry pass while another verdict does not (DECISION-RULE.md section 12), with the second count beside the primary | every started attempt |
| `T5 effort of every attempt` | counted, output and cache-read tokens, tool calls and wall time of each attempt | every started attempt |
| `T5 effort by route and kind` | the least, median and largest of each measure | every started attempt |
| `T6 efficiency: counted tokens (primary)` | the pairs included and left out (with reasons), each scored variant's paired ratio, their median, the bootstrap interval and the judgement against 0.70 and 1.43 | the included pairs |
| `T6 efficiency: output_tokens (secondary)` | the same for output tokens | the included pairs |
| `T6 efficiency: tool_calls (secondary)` | the same for tool calls | the included pairs |
| `T6 efficiency: seconds (secondary)` | the same for wall time | the included pairs |
| `T7 quality before effort` | the cheaper route (from T6's primary median), the success difference with its interval, Q1, the G2/G3 difference, the attempts with G1 or G4, Q2 | every started attempt |
| `T8 outcome` | the outcome of DECISION-RULE.md section 11 (for practice: `not an outcome (practice)`, with no judgement), the success rates, the attempts with G1 or G4, and what a reviewer must read (a scored variant failed on every attempt of one route) | every started attempt |

## How the guardrails are read

From the frozen scorer's findings (`VERDICTS.json`) and the attempt's records:

- **G1**: an accepted state after the start that holds a part with an extent below 0.1 mm, read from the states with
  the scorer's own reader, on every task (not only the recovery tasks);
- **G2**: a part that must stay changed (`must stay, changed`), two parts with the same key, or an unexpected part;
- **G3**: a part whose key changed (`key … became …`) or that was not delivered;
- **G4**: a tool or a server besides the route's. The reservation of the scored variants before the pilot and the
  attempt's boundary are checked by `checks/account.py` and the boundary tests; a sign of either found there is G4 too.

## Running it

```bash
.venv/bin/python -B docs/engineering/route-comparison-c284/analysis/analyze.py --label practice --ledger docs/engineering/route-comparison-c284/evidence/LEDGER.json --attempts ../OntoKin-local/c284/attempts --out docs/engineering/route-comparison-c284/evidence/ANALYSIS-PRACTICE.json
```

```bash
TMPDIR=… .venv/bin/python -I -B docs/engineering/route-comparison-c284/analysis/test_analyze.py -v
```

For the pilot, `--label measured` reads the attempts whose ledger use is `measured`.
