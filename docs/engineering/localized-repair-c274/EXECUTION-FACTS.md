# C274 execution facts: the four candidate methods

This record serves TASK-011 (REQ-004 to REQ-007, REQ-016). It sets out, for each of the four
candidates of DEC-009, what can be established about S1 to S6 before the owner chooses the
model and the method. It is facts only, plus the consequences for the frozen run plan. The
choice, the authorization and the ceiling are recorded in
[EXECUTION-CONTRACT.md](EXECUTION-CONTRACT.md) (TASK-012).

**How the facts were gathered (2026-11-29).** An Investigator worker of the Director's session
(fresh context; it reports that the project's instruction files and the owner's private memory
index were in its context) read the providers' current documentation. It ran only `--version`
and `--help` forms of the two installed clients, tests of whether environment variables are set,
and tests of whether two configuration files exist. **No model was called, no request was sent
to any provider endpoint, nothing was installed, and no credential or configuration content was
read.** Its full sheet, with every command, URL and date, is
[evidence/execution-facts/FACT-SHEET.md](evidence/execution-facts/FACT-SHEET.md). The Director
cross-checked the Anthropic facts against the Claude API reference bundled with Claude Code
2.1.330 (cached 2026-11-03), and they agree. "Observed" means a command on the owner's Mac;
"documented" means a provider page read on 2026-11-29. Where neither settles a point it is
**not established**.

## Facts of this host

| Fact | Evidence |
| --- | --- |
| `claude` 2.1.332 (Claude Code) and `codex` 0.139.0 are installed under the owner's home | observed: `--version` |
| `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `CODEX_API_KEY`, `ANTHROPIC_AUTH_TOKEN` and `CLAUDE_CODE_OAUTH_TOKEN` are unset in the session's environment | observed: set/unset tests; no value printed |
| `ANTHROPIC_BASE_URL` is set in a shell started from the Claude Code desktop session; its value was not read | observed: set/unset test. A runner started from such a shell would inherit it. **The trial's adapter must use a fixed, recorded endpoint and ignore this variable** |
| Which login each client would use (subscription or API key) | not established: it needs `claude auth status` / `codex login status`, which this step did not run |
| A non-bare `claude` session started in this repository receives the repository's `CLAUDE.md`, the `AGENTS.md` it imports and the owner's auto-memory index | observed by the Investigator about its own context; agrees with memory record `memory-subagent-private-memory` |

## S1 to S6 by method

| Item | 1 `claude -p` (child process) | 2 `codex exec` (child process) | 3 Anthropic Messages API (runner's own requests) | 4 OpenAI API (runner's own requests) |
| --- | --- | --- | --- | --- |
| **S1** exact, verifiable model identity | A full model name pins a snapshot, but documented content-based fallback can switch models mid-run unless `switchModelsOnFlag: false`; the stream reports the model per call; no serving fingerprint | Passes an OpenAI ID; whether its events report the model used is not established | Every model ID is a fixed snapshot (documented); the response carries `model`; no serving fingerprint; server-side fallbacks only if requested | Older models have dated snapshots; the flagship `gpt-6.2-astra` lists none, so whether it is immutable is not established; `system_fingerprint` exists only on Chat Completions |
| **S2** one reasoning configuration for both routes | `--effort`, reported in the init event | `model_reasoning_effort` by `-c`; echo not established | `output_config.effort` on every request; on `claude-opus-5-5` thinking is always on (default effort `medium`); not echoed; thinking tokens reported | `reasoning.effort`, echoed in the response |
| **S3** sampling controls actually supported | none exposed | none exposed | `temperature`, `top_p`, `top_k` return a 400 on every model under API version `2026-10-21`; on Claude 4.7 and later models only default values were ever accepted; no seed | GPT-6.2 guide: omit `temperature` and `top_p`; no seed on Responses; Chat Completions `seed` is best effort, applicability not established |
| **S4** input, cached input, output, reasoning usage | Per run and per model only; per-call `output_tokens` is a documented placeholder | Per turn (`input_tokens`, `cached_input_tokens`, `output_tokens`, `reasoning_output_tokens`); per call not established | Per call: total input is `input_tokens + cache_creation_input_tokens + cache_read_input_tokens` (`input_tokens` is the uncached part); `output_tokens` includes thinking, with `output_tokens_details.thinking_tokens` ≤ it | Per call: `input_tokens` with `cached_tokens` inside it, `output_tokens` with `reasoning_tokens` billed as output |
| Token count without a completion | not established | not established | `POST /v1/messages/count_tokens`, documented as free and as an estimate | `POST /v1/responses/input_tokens`, documented as exact; whether billed is not established |
| **S5** only the runner's tools | Not achievable in full: runner tools only through an MCP server; the built-in `EndConversation` stays whenever an MCP tool exists, and MCP tools sit behind `ToolSearch` unless `ENABLE_TOOL_SEARCH=false` | Not established: no documented "only these tools" state | Only the tools the runner sends | Only the tools the runner sends |
| Injected content | Removable only with `--bare` (CLAUDE.md, auto memory, hooks, plugins, reminders), which needs an API key; the API's tool-use system prompt remains | Partly removable (instruction file, memories, skills); environment context removal not established | Only the documented tool-use system prompt that the API adds when tools are present (286 tokens on Claude Opus 5.5) | Hidden additions not established |
| Request capturable without a completion | Only by pointing the client at a local recorder | `codex debug prompt-input` (not run; coverage not established) | The runner owns the exact bytes | The runner owns the exact bytes |
| Fresh conversation per attempt | yes (`--no-session-persistence`) | yes (`--ephemeral`), memories excepted unless disabled | yes: stateless | yes, with `store: false` |
| **S6** billing and spending limit | Subscription plan or API key (bare mode: API key only); `--max-budget-usd` is a client-side estimate that can overshoot | ChatGPT plan allowance or API key; no spending flag observed | Per token with an API key; `max_tokens` per request; no per-call dollar cap | Per token with an API key; `max_output_tokens` per request |

## Documented prices, USD per million tokens, standard tier (read 2026-11-29)

| Model | Input | Cache write (5 min) | Cache read | Output |
| --- | --- | --- | --- | --- |
| `claude-fable-5-2` | 8.00 | 10.00 | 0.20 | 40.00 |
| `claude-opus-5-5` | 4.00 | 5.00 | 0.20 | 20.00 |
| `claude-sonnet-5-5` | 2.00 | 2.50 | 0.10 | 10.00 |
| `claude-haiku-5-5` (prompts up to 100k) | 0.10 | 0.125 | 0.01 | 0.50 |
| `gpt-6.2-astra` | 8.00 | 10.00 (30 min) | 0.40 | 40.00 |
| `gpt-6.2-sol` | 2.00 | 2.50 (30 min) | 0.10 | 10.00 |

The OpenAI rows other than `gpt-6.2-astra` came from a paraphrase of the pricing page and are
not cross-checked. The priced proposal of TASK-040 reads the chosen provider's page again.

**Upper bound of the frozen plan, as arithmetic on these rates only.** RP bounds one attempt at
32,000 counted tokens, at most 8,000 of them output, so 36 attempts count at most 1,152,000
tokens. Without caching, the dearest split of one attempt is 8,000 output and 24,000 input
tokens. On `claude-opus-5-5` that is 8,000 × 20 + 24,000 × 4 = 256,000 micro-dollars, US$0.256,
so at most US$9.22 for 36 attempts. On `claude-sonnet-5-5` it is US$0.128, at most US$4.61. This
is a bound from documented rates and frozen limits, not an estimate of actual spend and not the
priced proposal; setup calls (a toy task) are separate.

## Consequences for the frozen run plan

- **`temperature` 0 and `topP` 1 cannot be sent by any of the four methods.** On the Anthropic API
  they are rejected; the OpenAI guide for GPT-6.2 says to omit them; neither client exposes them.
  Under REQ-006 and RP `model.requiredAdmission` this needs a reviewed, versioned amendment before
  any measured attempt (decided at TASK-041). No record of this scope will hold a value for them,
  and none states that a temperature of zero would make two executions identical.
- **`seed` is unsupported** on methods 1 to 3 and on the Responses API; it stays null, with the
  reason.
- **`servingFingerprint` is unsupported** on methods 1 to 3 (the documentation says the serving
  infrastructure behind a fixed Anthropic model ID can change); only Chat Completions returns one.
- **Missing usage.** Methods 1 and 2 do not report exact per-call usage, so under the contract's
  rule (section 6) every attempt would end as `usage_missing` after its first call; with either
  client the token limit could not be enforced per call, and an amendment or a narrower claim
  would be needed.
- **What a thread receives.** With methods 3 and 4 the runner composes and records every byte;
  the only known addition is the provider's own tool-use system prompt, which is documented,
  cannot be removed, and is named in the admission record. With methods 1 and 2 the client's own
  additions and tools must be disabled and tested, or isolation is not established and results
  support a narrower claim (REQ-012).
- **Credentials.** No credential is available to the session. A method that calls a provider needs
  the owner to supply one in the environment of the shell that starts the runner; the runner reads
  it from there only and records it as `<credential>` (DEC-012).

## What stays open after the choice

The adapter of the chosen method (TASK-036); the check of what a thread receives on it (TASK-037);
whether a toy-task call is needed and authorized (TASK-038); the token counts of the composed
requests (TASK-039); the priced proposal (TASK-040); and the owner's decision on the frozen plan,
which must include the unsupported settings above (TASK-041).
