# C274 priced proposal for the qualification run

This record serves TASK-040 (REQ-007). The chosen method is the owner's subscription through Claude
Code (EXECUTION-CONTRACT.md). It is not billed per token, so **no figure in money applies to the
run**. What the run consumes is stated in tokens instead, and it draws on the owner's plan
allowance.

| Line | Under the frozen plan | Note |
| --- | --- | --- |
| Counted-token ceiling of the planned attempts | 36 × 32,000 = **1,152,000** counted tokens | The run cannot consume more under RP's rule; most input of later calls is read from the cache, and the rule counts it in full |
| Output tokens at most | 36 × 8,000 = 288,000 | |
| Setup calls of this scope, apart | the toy task, 2,071 input and 86 output tokens; eight counting calls, about 70,000 input and 32 output tokens | Recorded in SETUP-EFFORT.md and the evidence |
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
