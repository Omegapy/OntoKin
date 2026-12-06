# C284 analysis specification

TASK-008 (draft of the order) and TASK-024 (fixed with its script); REQ-023. **State: draft order,
committed with part 1 of the decision rule.** TASK-024 fixes it, writes the analysis script and runs
it on the practice attempts, each table labelled as practice.

## Order of the outputs

1. **The four verdicts.** For every attempt: correctness, geometry, identity preservation and, for a
   recovery task, recovery with its mechanism, each with the measurement behind it. Then the counts of
   success by route, by route and kind, and by route and assembly, with every attempt in the
   denominator (DECISION-RULE.md section 2).
2. **The guardrails** G1 to G4 by route, with the identity of each attempt that shows one.
3. **The quality requirement** Q1 and Q2 with the rule's handling of uncertainty (part 2).
4. **Effort.** Counted tokens, output tokens, tool calls and wall time for every attempt; then the
   paired summaries of DECISION-RULE.md section 5 over the pairs in which both attempts succeeded,
   with the **number and the identity of the attempts left out** of each figure and why.
5. **The outcome** that the rule returns, with what it justifies and what it cannot support.

## Which attempts enter which figure

- Every started attempt enters the success counts and the guardrails.
- Only pairs in which both routes' attempts succeeded enter the paired efficiency ratios; every other
  attempt is listed with its figures and the reason it is left out.
- **A figure over a selected subset (such as the jointly successful pairs) is no cost-benefit claim
  on its own**; the report states this beside each such figure.
