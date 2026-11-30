# The owner's decision on efficiency (U02)

- **Decision record of C275**, serving REQ-007.
- **Decided by:** the project owner.
- **Date:** 2026-11-29 (America/Denver), at 02:36Z on 2026-11-30.
- **Committed:** before the preflight of the measured run, on `work/c275-measured-agent-trial`.
- **Source:** U02, the owner's answer to the one question that the capture of
  [TRD-20261129-22EAACD0](../../../TRDs/trd_c253-measured-agent-trial-run-report-audit-and-next-action_2026-11-29.md)
  asked. The TRD is cited at revision 2, SHA-256
  `00b3b5cd4ec94bd614b025b51e44300724c7985a5366a6879aea147f55abeb83`; its section "Captured
  user intent" quotes the question and the answer.

## The decision

The question was whether, before this run shows any token ratio, substantially lower
interaction cost at comparable verified success can justify continuing with OntoKin. The
owner chose the answer "Yes, as the recommendation words it". In those words, from IR,
section 3:

> A meaningful efficiency improvement at comparable verified success may justify a larger study and, if confirmed there, further investment.

The decision is prospective. It says what kind of result may justify a larger study. It was
made before any measured attempt existed, and it is committed before the first one starts.

## What it sets for the later study

IR, section 3, says:

> For the later study, use the existing 30% reduction and five-point success margin as the starting proposal. Justify and freeze the complete decision rule before execution, including uncertainty and how alternative success criteria will be handled. Those numbers are project choices, not established standards.

Accordingly:

- **The two numbers are a starting proposal.** The 30% reduction in counted tokens and the
  five-point margin on success are the starting proposal for the later study on new, unseen
  assembly families.
- **The rule is frozen before that study runs.** The study's complete decision rule is
  justified and frozen before it runs: its uncertainty, and how it handles other success
  criteria.
- **The numbers are project choices.** They are not established standards.

## What it stands beside

- **GOAL.md, "Evidence before expansion",** offers the "20 percentage-point success gain or
  30% effort reduction at non-inferior success" as provisional investment thresholds. They are
  not adopted standards, release criteria or results.
- **`RUN-PLAN.json` of C253** has the secondary rule `analysis.secondaryEffortRule`: 30% fewer
  counted tokens with success at most five points worse, under all guardrails. That rule
  calls the efficiency target secondary. It "cannot substitute for the unmet primary
  investment criterion", and the current one-family corpus "cannot pass it as an advantage
  claim".

The two statements differ about a later study, and both are kept (the TRD's D05). The run
plan's rules govern the analysis of this qualification. This decision says how a later,
eligible study is to be designed.

## What does not change

- **The plan in force keeps its bytes.** `RUN-PLAN.json` keeps SHA-256
  `f0338df8f33d4a9c58aa9b41d03c22260f22a0820b3e17ac834e65059d74d86b`, and
  `RUN-PLAN-AMENDMENT-1.json` keeps `9bca9b258b5f0270d3b3f84b9f31c5ce7a3bd54234e8b135946f270345ac1714`.
- **The analysis rules stay frozen.** This qualification's endpoints, its secondary rule, its
  decision states and its guardrail rule apply unchanged.
- **The results are descriptive.** This run's population, one public and previously used
  family, is ineligible for an advantage claim.
- **No investment conclusion follows from this run.** No record of C275 draws one from this
  run's token ratios.
