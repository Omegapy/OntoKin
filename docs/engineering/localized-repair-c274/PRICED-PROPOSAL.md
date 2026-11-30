# C274 priced proposal for the qualification run

This record serves TASK-040 (REQ-007). The chosen method is the owner's subscription through Claude
Code (EXECUTION-CONTRACT.md). It is not billed per token, so **no figure in money applies to the
run**. What the run consumes is stated in tokens instead, and it draws on the owner's plan
allowance.

| Line | Under the frozen plan | Note |
| --- | --- | --- |
| Counted-token ceiling of the planned attempts | 36 × 32,000 = **1,152,000** counted tokens | Under the frozen plan, as first written. **Corrected after review 1 (M4):** the limits are checked after each call, so the call that exhausts a limit is consumed whole, and this figure is no upper bound; see the bound below. Most input of later calls is read from the cache, and the rule counts it in full |
| Output tokens at most | 36 × 8,000 = 288,000 | |
| Setup calls of this scope, apart | the toy task, 2,071 input and 86 output tokens; eight counting calls, about 66,500 input and 32 output tokens | Recorded in SETUP-EFFORT.md and the evidence |
| Money | none | Subscription use; the client reports its own list-price estimate (`total_cost_usd`), which is not billing data and is recorded only as reported |

For reference only, and not a cost of this method: Anthropic's documented list rates read on
2026-11-29 (EXECUTION-FACTS.md) for `claude-opus-5-5` are US$4 per million input tokens, US$0.20
per million cache-read tokens, US$5 per million cache-write tokens and US$20 per million output
tokens. The toy task's own client estimate at list rates was US$0.0105.

Under the owner's amendment of 2026-11-29 (PLAN-DECISION.md, RUN-PLAN-AMENDMENT-1.json), the plan in
force has 128,000 counted tokens per attempt. The counted-token ceiling of the 36 attempts then is
36 × 128,000 = **4,608,000** counted tokens, and the output ceiling stays 288,000. No figure in
money applies.

The launch command refuses a measured run with the real method unless an authorization of the
measured run is recorded beside the execution contract. With the subscription that authorization
needs no money ceiling; it names the run and the plan usage it allows.

## The bound that holds on this method (after review 1, M4)

The client is started with its output per call capped at the attempt's output limit, 8,000
tokens. An attempt's output then stays below 2 × 8,000 = 16,000 tokens. Its counted tokens stay
below the limit plus one further call, whose input repeats the conversation (at most the limit)
with at most 24 tool results of at most 12,000 bytes each and the client's wrapper, and whose
output is at most 8,000: 128,000 + (128,000 + 24 × 12,100) + 8,000 = **554,400** counted tokens per
attempt. For the 36 attempts the bound is **19,958,400** counted tokens and **576,000** output
tokens. It is a worst case; the measured workload expects about 20,000 to 80,000 counted tokens per
attempt (WORKLOAD.md). The owner's ceiling for a measured run is compared with this bound
(`runner/qualify_trial.py`, `upper_bound`). No figure in money applies.
