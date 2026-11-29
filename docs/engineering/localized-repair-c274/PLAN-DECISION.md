# C274 decision on the frozen run plan

This record serves TASK-041 (REQ-006, REQ-014).

**Decision: amend.** On 2026-11-29 the owner was shown the workload record, the priced proposal and
every unsupported frozen setting. The owner chose **"Amend tokens to 128,000"** from three options:
128,000, 64,000, or keeping the limits and amending only the settings that cannot be sent.

**What the decision rests on.** [WORKLOAD.md](WORKLOAD.md): on the chosen method, the shortest
workable OntoKin thread counts about 38,700 tokens. A Blender thread that reads one supplied file
counts about 38,800. Both exceed the frozen 32,000. A thread with one repair or a second read counts
about 55,000 to 80,200. Every exposed tool call takes under 0.7 s against the 30-s limit.
[EXECUTION-FACTS.md](EXECUTION-FACTS.md) records that no method can send `temperature` or `topP`
and that `seed` and the serving fingerprint are unsupported.

**The amendment.** [RUN-PLAN-AMENDMENT-1.json](RUN-PLAN-AMENDMENT-1.json), version 1, beside the
unchanged run plan (SHA-256 `f0338df8…6b`):

| Field | Old | New | Reason |
| --- | --- | --- | --- |
| `budgets.inputPlusOutputTokensPerAttempt` | 32,000 | 128,000 | The measured workload above; one policy for both routes |
| `model.temperature` | 0 | none (not settable) | The client exposes no sampling control; the API rejects it on every current model |
| `model.topP` | 1 | none (not settable) | As above |
| `model.seed`, `model.servingFingerprint` | null | null | Unsupported, not returned |

Every other limit, the accounting rule, the design and its order, the cases, endpoints,
tolerances, scoring and analysis stay as frozen. The plan in force is `RUN-PLAN.json` with this
amendment. The runner reads it by path and SHA-256 (`runner/limits.py`), and every attempt record
names it. Under the amended plan the counted-token ceiling of the 36 attempts is
36 × 128,000 = 4,608,000 counted tokens, drawn from the owner's plan allowance and billed in no
money (PRICED-PROPOSAL.md).

**Order and review.** The amendment is dated 2026-11-29, before any measured attempt; none exists.
It is a separate item of the independent review (REQ-033). No limit, order or endpoint was changed
in any other way. The controls of PHASE-007 ran under the frozen limits or under control plans
that their records name; those runs are tests of the runner, not attempts.
