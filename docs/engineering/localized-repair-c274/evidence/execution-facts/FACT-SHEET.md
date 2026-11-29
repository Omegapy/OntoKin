# C274 execution contract: fact sheet for the four DEC-009 methods (draft)

Investigator draft, 2026-11-29. Fact gathering only; no decision is proposed here.

## How these facts were gathered

- **Observed** means I ran a command on the owner's Mac (macOS arm64) and quote its output. The only commands run were `--version` and `--help` forms, plus shell tests of whether an environment variable is set and whether two config files exist.
- **Documented** means a provider documentation page, read on 2026-11-29 through a web-fetch tool. Some long pages were summarized by that tool rather than returned verbatim; those are marked "(fetch summary)". Wherever I could, I cross-checked a summary against a second page.
- No model was called, no request was sent to any provider API endpoint (token counting included), nothing was installed, and no credential or config file contents were read.
- "Not established" means neither observation nor documentation settled the point. Each one says why.

## 0. Environment facts (observed)

| Fact | Evidence |
| --- | --- |
| `claude` is at `~/.local/bin/claude`, version 2.1.332 | `which claude` -> `~/.local/bin/claude`; `claude --version` -> `2.1.332 (Claude Code)` |
| `codex` is at `~/.local/bin/codex`, version 0.139.0 | `which codex` -> `~/.local/bin/codex`; `codex --version` -> `codex-cli 0.139.0` |
| `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `CODEX_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `CLAUDE_CODE_OAUTH_TOKEN` are all **unset** | `[ -n "${VAR+x}" ] && echo VAR=set \|\| echo VAR=unset`, one per variable -> all `unset` |
| `ANTHROPIC_BASE_URL` is **set** and `OPENAI_BASE_URL` is unset in this investigator's shell | Same test. Caveat: this shell is a child of a Claude Code desktop session, so the variable probably comes from that host. The owner's own terminal may differ. A runner started from inside a Claude Code session would inherit it. I did not print its value. |
| `~/.codex/config.toml` exists; `~/.claude/settings.json` exists | `[ -e ~/.codex/config.toml ]` -> exists; `[ -e ~/.claude/settings.json ]` -> exists (contents not read) |
| Which login (subscription or API key) each CLI would use | **Not established.** That needs `claude auth status` / `codex login status` or reading credential stores, which this task did not allow. |

Observed, about injected context: this investigator is itself a Claude Code session started in the OntoKin repository. Its context arrived with the repository's `CLAUDE.md`, the `AGENTS.md` that file imports, and the owner's per-project auto-memory index (`MEMORY.md`), none of which the parent agent composed. This is direct evidence of what a non-bare `claude` started in this repository loads.

---

## 1. `claude` CLI (Claude Code 2.1.332) as a non-interactive child

### S1 Model identity
- **Pinning (documented).** `--model` accepts an alias or a full name. "Aliases point to the recommended version for your provider and update over time. To pin to a specific version, use the full model name, for example `claude-opus-5-5`" (https://code.claude.com/docs/en/model-config, read 2026-11-29, fetch summary). On the Anthropic side every model ID is a pinned snapshot; see method 3.
- **Model actually used (documented).**
  - The `system/init` stream event carries `model: string`.
  - The result message carries `modelUsage: { [modelName: string]: ModelUsage }`.
  - Each `assistant` stream message nests the API `BetaMessage`, whose `model` field is per API call.
  - Sources: https://code.claude.com/docs/en/agent-sdk/typescript and https://code.claude.com/docs/en/agent-sdk/cost-tracking, read 2026-11-29.
- **The model can change mid-run (documented).**
  - *Content-based fallback:* "When Claude Code switches a flagged request to the fallback model for its category, it re-runs the request on that model … After a fallback, the session continues on the fallback model." It applies to Fable, Opus 5.5, Sonnet 5.5 and Opus 5, and the setting `switchModelsOnFlag: false` controls it.
  - *Availability fallback:* only with `--fallback-model` or the `fallbackModel` setting.
  - Source: model-config page as above.
- **Serving fingerprint:** none. No fingerprint field appears in the result or init types listed above.

### S2 Reasoning configuration
- **Observed (help).** `--effort <level>  Effort level for the current session (low, medium, high, xhigh, max)`.
- **Documented.** `CLAUDE_CODE_EFFORT_LEVEL` "takes precedence over `--effort`, `/effort`, and the `modelSettings` and `effortLevel` settings". The value `auto`/`unset` sends no effort level (https://code.claude.com/docs/en/env-vars).
- **Documented.** `MAX_THINKING_TOKENS=0` disables thinking "except on Opus 5.5, Sonnet 5.5, Haiku 5.5, and the Fable models, which can't have thinking turned off" (env-vars).
- **Reported back (documented).** The `system/init` event has `effort?: "low" | "medium" | "high" | "xhigh" | "max" | null` (agent-sdk/typescript). Thinking tokens are reported per model in `ModelUsage.thinkingTokens?`.

### S3 Sampling controls
- **Observed.** `claude --help` has no temperature, top_p or seed option. A grep of the help output for `temperature|top-p|seed` found no flag.
- Underneath, the Anthropic API rejects these parameters (method 3, S3), so they are unavailable either way.

### S4 Usage reporting
- **Result message fields (documented, agent-sdk/typescript):** `total_cost_usd`, `usage` (Anthropic usage shape), `modelUsage` with per-model `inputTokens`, `outputTokens`, `thinkingTokens?`, `cacheReadInputTokens`, `cacheCreationInputTokens`, `cacheCreationEphemeral5mInputTokens?`, `cacheCreationEphemeral1hInputTokens?`, `webSearchRequests`, `costUSD`, `contextWindow`, `maxOutputTokens`, `costBasis?`, plus `num_turns`, `duration_ms`, `duration_api_ms`, `session_id`, `stop_reason`, `permission_denials`.
- **Per model call (documented limitation).**
  - Each `assistant` message carries the API `usage`. Messages from one API response share an `id`, so dedupe by id.
  - "Per-step `output_tokens` is a placeholder, so read output tokens from the result message."
  - So exact per-call input and cache tokens are recoverable, but exact per-call output and thinking tokens are not. Only per-run and per-model totals are.
  - Source: https://code.claude.com/docs/en/agent-sdk/cost-tracking.
- **Scope (documented).** `usage` excludes subagents; `total_cost_usd` and `modelUsage` include them (cost-tracking).
- **Cost (documented).** "The `total_cost_usd` and `costUSD` fields are client-side estimates, not authoritative billing data." A resumed session reports the whole session's total (cost-tracking; https://code.claude.com/docs/en/headless).
- **Token count without completion:** no count-only mode is documented for the CLI. **Not established.**

### S5 Tool interface and built-in tool removal
- **Observed (help):**
  - `--tools <tools...>  Built-in tools to make available: "" for none, "default" for the default set, or tool names`
  - `--disallowedTools … list of tool names to deny`
  - `--mcp-config <configs...>  Load MCP servers from JSON files or strings`
  - `--strict-mcp-config  Only use MCP servers from --mcp-config, ignoring all other MCP configurations`
  - `--disable-slash-commands  Disable all skills and commands`
- **Runner-defined tools (documented).** The only route is an MCP server (stdio or HTTP) passed with `--mcp-config` plus `--strict-mcp-config`. "To add custom tools, connect an MCP server" (https://code.claude.com/docs/en/tools-reference).
- **Limits on "runner tools only" (documented):**
  - `--tools` "doesn't affect MCP tools", and "A list that omits `EndConversation` doesn't remove it; `""` removes it only when no MCP tools remain" (https://code.claude.com/docs/en/cli-reference).
  - EndConversation: "While any other tool remains … neither `--disallowedTools` nor a `--tools` list can remove it" (tools-reference). So with any runner MCP tool present, the built-in `EndConversation` tool is still offered to the model.
  - MCP tool search: `ENABLE_TOOL_SEARCH` "Unset or `true` defers MCP tools … `false` loads all tools upfront" (env-vars). By default the model therefore sees a built-in `ToolSearch` tool rather than the runner's tool schemas.
  - `ListMcpResourcesTool` and `ReadMcpResourceTool` exist as built-ins for connected MCP servers (tools-reference). **Not established:** whether `--tools ""` removes them.
- **Other documented levers:** `--restricted` "removes WebFetch and built-in tools that run commands or code … loads only managed settings and `--settings`" (cli-reference). `--bare` gives Claude "Bash, file read, and file edit tools" (headless), and `--tools ""` is still needed on top of it.

### Injected content (what the CLI adds beyond the runner's text)
Documented on https://code.claude.com/docs/en/memory, /headless, /cli-reference and /env-vars:

| Injected item | Present by default in `claude -p` | Removed by |
| --- | --- | --- |
| Claude Code's own system prompt (tool guidance, environment, git status) | yes | `--system-prompt` / `--system-prompt-file` "Replaces the entire default prompt". With replacement "the run also starts without the git status snapshot". `--append-system-prompt` keeps the default. |
| CLAUDE.md / CLAUDE.local.md from the working directory and every parent; `~/.claude/CLAUDE.md`; managed policy CLAUDE.md; AGENTS.md when no CLAUDE.md exists | yes. "CLAUDE.md content is delivered as a user message after the system prompt, not as part of the system prompt itself", so `--system-prompt` does **not** remove it | `--bare` ("skip … CLAUDE.md auto-discovery"), or `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1` ("prevent loading any CLAUDE.md memory files … including user, project, and auto memory files") |
| Auto memory: `MEMORY.md` index from `~/.claude/projects/<project>/memory/`, "up to the first 200 lines or 25KB" | yes ("on by default in local sessions") | `--bare`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, or `autoMemoryEnabled: false` |
| Hooks from user and project settings; plugins; skills list; custom agents; output styles | yes. "Without `--bare`, a `-p` session runs the hooks in a project's `.claude/settings.json` and connects the servers in its `.mcp.json`, even in a folder you've never trusted." | `--bare` (hooks, plugins, skills discovery, system reminders); `--setting-sources`; `--safe-mode`; `--disable-slash-commands` |
| MCP servers from `~/.claude.json`, `.mcp.json` and plugins | yes | `--strict-mcp-config` (with only the runner's `--mcp-config`); `--bare` |
| System reminders added next to prompts and tool results | yes | `--bare` ("Claude receives your prompts and the tool results without the system reminders") |
| Git status and commit/PR instructions | yes | `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS=1`, or replacing the system prompt |
| Anthropic API's own tool-use system prompt | yes whenever tools exist (see method 3) | cannot be removed |

**Not established:** whether anything else (cwd, date, platform) is re-added outside the system prompt when `--system-prompt` replaces it.

**Auth constraint (documented).** `--bare`: "Anthropic auth is strictly ANTHROPIC_API_KEY or apiKeyHelper via --settings (OAuth and keychain are never read)" (observed in help; also headless). Bare mode therefore cannot use a subscription login, and `ANTHROPIC_API_KEY` is unset here.

**Capturing the exact request without a completion (documented, not tried):**
- `ANTHROPIC_BASE_URL`: "Override the API endpoint to route requests through a proxy or gateway" (env-vars). A local recording endpoint could capture the request bytes, but the CLI would then get no real completion.
- `OTEL_LOG_RAW_API_BODIES`: "Emit Anthropic Messages API request and response JSON as `api_request_body` / `api_response_body` log events … `file:<dir>` to write untruncated bodies" (env-vars). It records requests that are actually sent.
- `--debug` / `--debug-file`: **not established** whether debug logs contain request bodies.
- `--system-prompt-snapshot`, observed in help: "Record the system prompt once per conversation and reuse it verbatim". This records the prompt locally; **not established** where or in what form.

### Conversation history
- **Fresh per invocation (documented).** A `claude -p` run without `-c/--continue` or `-r/--resume` starts a new conversation (headless). Resuming needs one of those flags, so an accidental resume would need the runner to pass one.
- **Observed (help).** `--no-session-persistence  Don't save sessions to disk; they can't be resumed (only works with --print)`. `--session-id <uuid>` is also available.
- **Documented.** `CLAUDE_CODE_SKIP_PROMPT_HISTORY=1` does the same in any mode (env-vars).

### S6 Execution and cost
- **Credential order (documented, https://code.claude.com/docs/en/authentication):**
  1. cloud provider
  2. `ANTHROPIC_AUTH_TOKEN`
  3. `ANTHROPIC_API_KEY` ("In non-interactive mode (`-p`), the key is always used when present")
  4. `apiKeyHelper`
  5. `CLAUDE_CODE_OAUTH_TOKEN`
  6. Anthropic profile
  7. subscription OAuth from `/login`
- **Billing.** A subscription login draws on the Claude plan. `ANTHROPIC_API_KEY` or a Console login is per-token API billing at the method 3 prices.
- **Spending limit.**
  - *Observed:* `--max-budget-usd <amount>  Maximum dollar amount to spend on API calls (only works with --print)`.
  - *Documented:* it is checked "against its client-side cost estimate, which can differ from your bill … Spend can pass the cap" (cli-reference).
  - *Documented:* `--max-turns` caps agentic turns (cli-reference). It does not appear in `claude --help`; observed with grep.

### Network and file access of the child
- **Bash sandbox (documented, https://code.claude.com/docs/en/sandboxing).** Off by default. When enabled it covers only Bash, PowerShell and Monitor: "Claude's file tools, MCP servers, and hooks run outside it". Default reads cover "most of the machine"; network goes through a proxy with an empty allowlist. macOS uses Seatbelt.
- **File tools.** Governed by permission rules. `permissions.blockReadsOutsideWorkingDirectories` exists; `--restricted` "confines built-in file tools to the working directories" (cli-reference).
- **Permission modes, observed in help:** `acceptEdits, auto, bypassPermissions, manual, dontAsk, plan`, plus `--permission-prompts none` ("anything that would prompt is denied automatically").
- With `--tools ""`, the model has no built-in file or shell tool, so file access reduces to what the runner's MCP tools do.
- **The CLI process itself** is not sandboxed. It reads `~/.claude` and the working directory (settings, CLAUDE.md, memory) unless the levers above are used. It also sends nonessential traffic unless `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` is set (env-vars).

---

## 2. `codex` CLI (codex-cli 0.139.0) via `codex exec`

### S1 Model identity
- **Observed (help).** `-m, --model <MODEL>  Model the agent should use`; `-c model="…"` overrides the config.
- Pinning depends on OpenAI model IDs; see method 4.
- **Documented.** "Model to use (e.g., `gpt-6.1-sol`)" (https://learn.chatgpt.com/docs/config-file/config-reference.md, which `developers.openai.com/codex/config-reference` redirects to; read 2026-11-29, fetch summary).
- **Not established:** whether `codex exec --json` events report the model actually used. The non-interactive docs list event types and a usage example but no model field.
- **Not established:** the default model in 0.139.0. Seeing it would mean reading `~/.codex/config.toml` or running `codex debug models`.

### S2 Reasoning configuration
- **Documented.** `model_reasoning_effort` ("Reasoning effort advertised by the selected model, such as `low`, `medium`, `high`, `xhigh`, `max`, or `ultra`") and `model_reasoning_summary` (config-reference, fetch summary). Both can be fixed per run with `-c`; observed in help that `-c key=value` overrides `~/.codex/config.toml`.
- **Reported back:** `turn.completed.usage.reasoning_output_tokens` appears in the documented example. **Not established** whether the effort level is echoed.

### S3 Sampling controls
- No temperature, top_p or seed flag in `codex --help` or `codex exec --help` (observed; grep found nothing).
- No such key in the config-reference rows read (documented, fetch summary). A web search found no official key either. **Effectively unsupported**; I did not verify against source.

### S4 Usage reporting
- **Documented** (https://learn.chatgpt.com/docs/non-interactive-mode, which `developers.openai.com/codex/noninteractive` redirects to):
  - Event types: "`thread.started`, `turn.started`, `turn.completed`, `turn.failed`, `item.*`, and `error`".
  - Example: `"usage":{"input_tokens":24763,"cached_input_tokens":24448,"output_tokens":122,"reasoning_output_tokens":0}` on `turn.completed`.
- Usage is per turn. **Not established:** whether a turn that contains several model calls is broken down per call. The docs do not say, and no cost estimate field is documented.
- **Not established:** whether `cached_input_tokens` is a subset of `input_tokens`. The example values suggest so (24448 < 24763).
- Cache-write tokens do not appear in the example.
- **Token counting without completion:** no CLI mode documented. **Not established.**

### S5 Tool interface and built-in tool removal
- **Observed (help):**
  - `codex mcp add [OPTIONS] <NAME> (--url <URL> | -- <COMMAND>...)` (writes to config)
  - `-c` can set `mcp_servers.<id>.*` inline
  - `--search  Enable live web search`
  - `--ignore-user-config  Do not load $CODEX_HOME/config.toml; auth still uses CODEX_HOME`
- **Documented keys (config-reference, fetch summary):**
  - `mcp_servers.<id>.enabled`, `enabled_tools` ("Allow list of tool names exposed by the MCP server"), `disabled_tools`
  - `features.shell_tool` ("Enable command execution tools (stable; on by default)")
  - `web_search` (default `"cached"`; allowed `disabled`, `cached`, `indexed`, `live`)
  - `features.view_image`, `features.multi_agent`, `features.apps` ("on by default")
  - `memories.use_memories`
  - `skills.include_instructions`
- **Not established:** that these switches leave *only* runner MCP tools. No key for the file-edit (apply_patch) or plan tool turned up in the parts of the reference I read, and the docs make no "only these tools" statement.

### Injected content
- **Built-in base instructions.** These are replaceable: `model_instructions_file`, "Replacement for built-in instructions" (config-reference; the older name `experimental_instructions_file` was renamed). `developer_instructions` adds more.
- **AGENTS.md (documented, https://learn.chatgpt.com/docs/agent-configuration/agents-md):**
  - Global `AGENTS.override.md` or `AGENTS.md` from `~/.codex` (or `CODEX_HOME`).
  - Then "Starting at the project root (typically the Git root), Codex walks down to your current working directory", one file per directory, up to `project_doc_max_bytes` (32 KiB default).
  - "Codex reads `AGENTS.md` … and includes a limited amount of project guidance in the first turn of a session" (https://learn.chatgpt.com/docs/config-file/config-advanced).
  - **Not established:** a documented switch that disables discovery entirely. `project_root_markers = []` only stops the upward search. Running in a non-git scratch directory with an isolated `CODEX_HOME` would sidestep it; that is inferred from the discovery rules, not documented as a feature.
- **Also present (documented):** memories (`memories.use_memories` "When `false`, Codex skips injecting existing memories"), the skills instructions (`skills.include_instructions`), and apps/connectors (`features.apps`).
- **Project config.** "Project configuration and project-defined MCP servers load only for trusted projects" (non-interactive-mode).
- **Not established:** the environment context Codex adds (cwd, shell, sandbox or approval text) and any key that removes it. Not found in the pages read.
- **Capture without a completion:**
  - *Observed (help):* `codex debug prompt-input [PROMPT]  Render the model-visible prompt input list as JSON`.
  - *Documented (cli/reference):* "Render the model-visible prompt input list as JSON, optionally with a prompt and images". This is the strongest local inspection route.
  - **Not established:** whether it includes the tool list and base instructions, and whether it makes any network call (for example a model-catalog refresh). Not run.
  - *Also documented:* `openai_base_url` ("Base URL override for the built-in `openai` model provider") and `model_providers.<id>.base_url`, which could point at a local recording endpoint; and OTel `log_user_prompt`.

### Conversation history
- **Fresh per invocation.** Each `codex exec` starts a new thread; resuming needs `codex exec resume [SESSION_ID] | --last` (observed in help).
- **Observed:** `--ephemeral  Run without persisting session files to disk`.
- **Documented:** `[history] persistence = "none"` stops `history.jsonl` (config-advanced). "Trust persists with `--ephemeral`" (non-interactive-mode).

### S6 Execution and cost
- **Auth (documented, https://learn.chatgpt.com/docs/auth):** "Sign in with ChatGPT for subscription access" or "Sign in with an API key for usage-based access".
  - "OpenAI bills API key usage through your OpenAI Platform account at standard API rates."
  - "You can use `CODEX_API_KEY` with `codex exec`" (non-interactive-mode).
  - Observed: `codex login --with-api-key` reads the key from stdin.
- **ChatGPT plan (documented, https://learn.chatgpt.com/docs/pricing.md).** Usage counts against a plan allowance, estimated "local messages per 5 hours" (for example Plus: GPT-6.2 Astra 6-50, GPT-6.2 Sol 17-180, GPT-6 Luna 350-3,000). "Weekly limits may also apply"; credits extend use after the limit.
- **Spending limit:** none observed in `codex exec --help` (grep for `budget` found nothing). **Not established** elsewhere.

### Network and file access of the child
- **Observed (help):** `-s, --sandbox <SANDBOX_MODE> … [possible values: read-only, workspace-write, danger-full-access]`, `-C, --cd <DIR>`, `--skip-git-repo-check`, `--add-dir`.
- **Documented:**
  - "By default, `codex exec` runs in a read-only sandbox" (non-interactive-mode).
  - "By default, the agent runs with network access turned off"; `sandbox_workspace_write.network_access` turns it on (https://learn.chatgpt.com/docs/agent-approvals-security.md).
  - macOS uses Seatbelt via `sandbox-exec`.
- The sandbox applies to model-generated commands. The Codex process itself contacts OpenAI.
- **Not established:** whether read-only mode blocks *reads* outside the workspace. The documented protected paths concern writes only.
- **Observed vs documented.** The web CLI reference documents an `exec` flag `--approve-for-me` that 0.139.0's help does not list, so the web docs may describe a newer version.

---

## 3. Anthropic Messages API, called directly (stdlib `urllib`)

### S1 Model identity
- **Documented** (https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions):
  - "Each Claude model ID identifies a pinned version of the model … the underlying model remains constant for the lifetime of that ID."
  - "For the 4.6 generation and later, the dateless ID is the canonical model ID … It maps to a single, fixed model snapshot."
  - Caveat: "the serving infrastructure around the model can change over time … request router, safety classifiers, and sampling logic."
- **Current IDs (documented, https://platform.claude.com/docs/en/about-claude/models/overview):** `claude-fable-5-2`, `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`.
- **Response identity (documented, https://platform.claude.com/docs/en/api/messages/create):** the Message has `model`.
  - Top-level fields: `type, id, container, content, diagnostics, model, role, stop_details, stop_reason, stop_sequence, usage`.
  - No serving fingerprint field. Only `usage.service_tier`, `usage.speed` and `usage.inference_geo` describe serving.
- **Silent model switch.** Server-side `fallbacks` is opt-in, so there is none unless requested (claude-api skill reference; the docs describe fallbacks as an opt-in beta parameter).

### S2 Reasoning configuration
- **Documented** (https://platform.claude.com/docs/en/build-with-claude/effort):
  - Set `output_config.effort` to `low | medium | high | xhigh | max`.
  - On Claude Opus 5.5: "Adaptive thinking is always on and can't be turned off … Requests that set `thinking: {"type": "disabled"}` return a 400 error at every effort level", and its default is `medium`. "Setting `effort` to the model's default … produces exactly the same behavior as omitting the `effort` parameter."
- **Fixable for all calls.** Yes: the runner sends the same `output_config.effort` on every request.
- **Reported back.** The effort value is not echoed; there is no such response field in the Message object above. Thinking volume is reported as `usage.output_tokens_details.thinking_tokens`.

### S3 Sampling controls
- **Documented** (https://platform.claude.com/docs/en/api/versioning, version `2026-10-21`): "The `temperature`, `top_p`, and `top_k` request parameters are removed. A request that sends any of them returns a 400 error on every model."
- No `seed` parameter appears in the request reference.
- So none of temperature, top_p or seed is available.

### S4 Usage reporting
- **Documented fields** (messages/create): `usage.input_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`, `cache_creation.ephemeral_5m_input_tokens` / `ephemeral_1h_input_tokens`, `output_tokens`, `output_tokens_details.thinking_tokens`, `server_tool_use`, `service_tier`, `speed`, `inference_geo`.
- **Arithmetic (documented):**
  - "Total input tokens in a request is the summation of `input_tokens`, `cache_creation_input_tokens`, and `cache_read_input_tokens`." So `input_tokens` excludes cached tokens, which is the opposite of OpenAI's convention.
  - "`output_tokens` remains the inclusive, authoritative total used for billing … `thinking_tokens` … Always ≤ `output_tokens`."
  - Usage is reported per call.
- **Token counting (documented, https://platform.claude.com/docs/en/build-with-claude/token-counting):**
  - `POST /v1/messages/count_tokens` returns `{"input_tokens": N}`.
  - "Token counting is **free to use** but subject to requests per minute rate limits" (Start 5,000 / Build 10,000 / Scale 20,000 RPM).
  - "The token count is an **estimate**."
  - Server tools and the MCP connector are rejected.

### S5 Tool interface
- **Documented** (messages/create):
  - Custom tool = `{name, description, input_schema (JSON Schema, type object), strict?}`.
  - The model returns `tool_use` blocks (`id`, `name`, `input`); the runner replies with `tool_result` blocks (`tool_use_id`, content, `is_error`).
  - `tool_choice` takes `auto | any | tool | none`. The claude-api skill reference notes that forced `any`/`tool` returns a 400 on Claude Opus 5.5 and Sonnet 5.5, so only `auto`/`none` remain there.
- Only the tools the runner sends exist.

### Injected content
- The runner composes everything sent, with one documented exception: "When you use `tools`, the API also automatically includes a special system prompt for the model that enables tool use", 286 tokens on Claude Opus 5.5 (https://platform.claude.com/docs/en/about-claude/pricing).
- Token counting may also "include tokens added automatically by Anthropic for system optimizations. **You are not billed for system-added tokens**" (token-counting).
- **Request capture.** Trivial and complete for the runner-composed body: the runner logs its own bytes.

### Conversation history
- Stateless: the full history is sent each time. The beta `thread` field is opt-in (claude-api skill reference; not read on a live page today).

### S6 Execution and cost
- **Auth.** API key in the `x-api-key` header (the token-counting curl example shows `-H "x-api-key: $ANTHROPIC_API_KEY"`, `anthropic-version: 2026-10-21`). Billed per token.
- **Prices, standard tier, USD per million tokens (documented, https://platform.claude.com/docs/en/about-claude/pricing, read 2026-11-29):**

  | Model | Input | 5m cache write | 1h cache write | Cache read | Output |
  | --- | --- | --- | --- | --- | --- |
  | Claude Fable 5.2 | $8 | $10 | $16 | $0.20 | $40 |
  | Claude Opus 5.5 | $4 | $5 | $8 | $0.20 | $20 |
  | Claude Sonnet 5.5 | $2 | $2.50 | $4 | $0.10 | $10 |
  | Claude Haiku 5.5 (prompts ≤100k) | $0.10 | $0.125 | $0.20 | $0.01 | $0.50 |

  Batch is 50% off. `inference_geo: "us"` multiplies by 1.1.
- **Spending limit.** There is no per-call dollar cap; `max_tokens` caps output per request. Account-level spend limits are **not established** in this pass.

---

## 4. OpenAI API, called directly (Responses and/or Chat Completions)

### S1 Model identity
- **Current flagship IDs (documented, https://developers.openai.com/api/docs/models, fetch summary):** `gpt-6.2-astra` (flagship), `gpt-6.2-sol`, `gpt-6.1-terra`, `gpt-6-luna`.
- **Snapshots, older models (documented).** Older model pages say "Snapshots let you lock in a specific version of the model so that performance and behavior remain consistent" and list dated IDs, for example `gpt-5.4-2026-03-05` (https://developers.openai.com/api/docs/models/gpt-5.4).
- **Snapshots, current flagship.** The `gpt-6.2-astra` page lists **no** dated snapshot (https://developers.openai.com/api/docs/models/gpt-6.2-astra). **Not established:** whether `gpt-6.2-astra` is itself immutable or an alias.
- **Response identity (documented, Responses API reference https://developers.openai.com/api/reference/resources/responses/methods/create, fetch summary):** `model` is the "Model ID used to generate the response, like `gpt-6.2-astra`". **Not established:** whether it returns a resolved snapshot ID.
- **Serving fingerprint.**
  - *Chat Completions:* `system_fingerprint`, "represents the backend configuration that the model runs with" (https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create/).
  - *Responses API:* no `seed` or `system_fingerprint` field was found in the Response object section.
  - Deprecation status of `system_fingerprint`/`seed` is **not established**. A search-result summary called them deprecated; a direct fetch of the reference found no "Deprecated" marker and calls `seed` "Beta".

### S2 Reasoning configuration
- **Documented** (https://developers.openai.com/api/docs/guides/reasoning):
  - `reasoning.effort` values "can include `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, and `max`", with model-dependent defaults.
  - The gpt-6.2-astra page: "The API rejects requests that set reasoning effort to `none`."
  - Fixed per request: yes.
- **Reported back.** The Response object has a `reasoning` field; the guide says "The response's `reasoning.effort` continues to report the request-level setting".
- **Raw reasoning.** Not exposed: summaries are available via `reasoning.summary`, and reasoning items carry `encrypted_content` when stateless.

### S3 Sampling controls
- **Documented** (https://developers.openai.com/api/docs/guides/latest-model, GPT-6.2 family):
  - "For Responses requests, omit `temperature`, `top_p`, and `top_logprobs`."
  - "When migrating Chat Completions requests, omit `temperature`, `top_p`, `logprobs`, and `top_logprobs`."
  - **Not established:** whether sending them errors or is ignored.
- **Seed.**
  - Responses API: no `seed` parameter found.
  - Chat Completions: `seed` is documented as "Beta … best effort to sample deterministically … Determinism is not guaranteed". Whether it applies to the current reasoning models is **not established**.

### S4 Usage reporting
- **Responses fields (documented, Responses reference, fetch summary):** `usage.input_tokens`, `input_tokens_details.cached_tokens`, `input_tokens_details.cache_write_tokens`, `output_tokens`, `output_tokens_details.reasoning_tokens`, `total_tokens`.
- **Cache tokens (documented, https://developers.openai.com/api/docs/guides/prompt-caching):**
  - "`cached_tokens` counts billed reads and excludes tokens charged as writes".
  - Newer models split writes as `cache_write_tokens_details.ttl_30m_tokens` / `ttl_12h_tokens`.
  - Caching "is enabled by default"; minimum 1,024 tokens on GPT-5.6 and later.
- **Reasoning tokens (documented, reasoning guide).** They are "billed as output tokens" and reported under `output_tokens_details`. That they are included in `output_tokens` is implied by "detailed breakdown of the output tokens"; it is not stated outright.
- **Chat Completions fields (documented):** `prompt_tokens`, `prompt_tokens_details.cached_tokens`, `completion_tokens`, `completion_tokens_details.reasoning_tokens`.
- Usage is reported per call.
- **Token counting (documented, https://developers.openai.com/api/docs/guides/token-counting.md):** `POST /v1/responses/input_tokens` returns `input_tokens` and "returns the exact count the model will receive". **Not established:** whether it is billed. The page does not say.

### S5 Tool interface
- **Documented** (https://developers.openai.com/api/docs/guides/function-calling):
  - Function tool = `{type:"function", name, description, parameters (JSON Schema), strict}`.
  - The output contains `function_call` items (`call_id`, `name`, `arguments` as a JSON string); the runner returns `function_call_output` (`call_id`, `output`).
  - `tool_choice`: `auto`, `required`, a forced function, `allowed_tools`, `none`; `parallel_tool_calls: false` allows at most one call.
- Only the runner's tools exist.

### Injected content
- The runner composes the request.
- **Not established:** whether OpenAI adds a hidden tool-use system prompt. No statement was found either way.
- **Request capture:** trivial, since the runner logs its own body.

### Conversation history
- **Documented** (https://developers.openai.com/api/docs/guides/conversation-state): requests are "independent and stateless". However, "Response objects are saved for 30 days by default"; `store: false` turns that off.
- Prior context is used only via `previous_response_id` or `conversation`.
- An accidental chain needs one of those fields.

### S6 Execution and cost
- **Auth.** API key, billed per token.
- **Prices, Standard tier, USD per million tokens, short context ≤272K (documented, https://developers.openai.com/api/docs/pricing, read 2026-11-29; fetch summary):**

  | Model | Input | Cached input | Cache write (30m / 12h) | Output |
  | --- | --- | --- | --- | --- |
  | gpt-6.2-astra | $8.00 | $0.40 | $10 / $20 | $40.00 |
  | gpt-6.2-sol | $2.00 | $0.10 | $2.50 / $5 | $10.00 |
  | gpt-6.1-terra | $1.00 | $0.05 | not read | $5.00 |
  | gpt-6-luna | $0.10 | $0.01 | not read | $0.50 |

  - The gpt-6.2-astra row was cross-checked on its model page: input $8, cached $0.40, cache writes $10, output $40.
  - Long context (>272K): astra $16 / $0.80 / $60 output; sol $4 / $0.20 / $15 output.
  - The prompt-caching guide gives write rates as 1.25× (30m) and 2.5× (12h) of uncached input, as "total write rates, not surcharges".
  - The fetch tool returned the pricing rows as a paraphrase rather than verbatim (it said the page contained quoting instructions it would not follow). Treat the non-cross-checked cells as needing a manual look before they are relied on.
- **Spending limit.** No per-call dollar cap was found; `max_output_tokens` caps output. Project-level budgets are **not established** in this pass.

---

## 5. Compact comparison

Cell values are **supported**, **unsupported**, **not observable** or **not established**, each with a short reason.

| Item | 1 `claude` CLI | 2 `codex exec` | 3 Anthropic Messages API | 4 OpenAI API |
| --- | --- | --- | --- | --- |
| Model identity pinning | supported: full name such as `claude-opus-5-5` is a pinned snapshot. But content-based auto-fallback can switch models unless `switchModelsOnFlag: false` | not established: `-m` passes an OpenAI ID, and no dated snapshot is listed for `gpt-6.2-astra` | supported: every model ID is a fixed snapshot (documented) | not established for current models: older models have dated snapshots; gpt-6.2-astra lists none |
| Serving fingerprint | unsupported: none in the output | unsupported: none documented | unsupported: no field; docs say infrastructure can change under a fixed ID | supported on Chat Completions only (`system_fingerprint`; deprecation status not established); unsupported on Responses |
| Reasoning setting fixed and reported | supported: `--effort` / `CLAUDE_CODE_EFFORT_LEVEL`; init event reports `effort`; `thinkingTokens` per model | fixed: supported (`-c model_reasoning_effort`); reported: not established (only `reasoning_output_tokens`) | fixed: supported (`output_config.effort`; thinking always adaptive on Opus 5.5); effort not echoed, `thinking_tokens` reported | supported: `reasoning.effort` is fixed and echoed in `response.reasoning`; `reasoning_tokens` reported |
| temperature | unsupported: no flag, and the API rejects it | unsupported: no flag or key found | unsupported: 400 on API version 2026-10-21 | unsupported for GPT-6.2 ("omit"); effect if sent not established |
| top_p | unsupported: same as temperature | unsupported: same as temperature | unsupported: 400 | unsupported for GPT-6.2 ("omit") |
| seed | unsupported: no flag | unsupported: no flag | unsupported: no parameter | unsupported on Responses; Chat Completions Beta best-effort, applicability to current models not established |
| Usage fields incl. cached and reasoning | partly: per-run and per-model totals incl. cache read/write and thinking; per-call output is a placeholder | partly: per-turn `input_tokens`, `cached_input_tokens`, `output_tokens`, `reasoning_output_tokens`; no cache-write field, no per-call split documented | supported per call: input excludes cache; `cache_creation`/`cache_read`; `thinking_tokens` ≤ `output_tokens` | supported per call: `cached_tokens`, `cache_write_tokens`, `reasoning_tokens` (billed as output) |
| Token counting without completion | not established: no CLI mode | not established: `debug prompt-input` renders input but counts nothing | supported: `count_tokens`, free, estimate | supported: `/v1/responses/input_tokens`, "exact"; billing not established |
| Custom tools only | unsupported in full: built-ins can go (`--tools ""`), but `EndConversation` stays whenever an MCP tool exists, and `ToolSearch` defers MCP tools unless `ENABLE_TOOL_SEARCH=false` | not established: MCP plus feature switches exist; no documented "only these tools" state | supported: only the tools sent | supported: only the tools sent |
| Injected content removable | mostly: `--bare` + `--system-prompt` + `--strict-mcp-config` remove system prompt, CLAUDE.md, auto memory, hooks, plugins, reminders. Bare needs an API key. API tool-use prompt remains | partly: `model_instructions_file`, isolated `CODEX_HOME`, non-git cwd, memories/skills/apps switches. Environment context removal not established | nearly: all runner-composed except the documented tool-use system prompt (286 tokens, Opus 5.5) | supported as far as documented; hidden provider additions not established |
| Request capturable without a completion | partly: only via `ANTHROPIC_BASE_URL` to a local recorder (no real completion then); `OTEL_LOG_RAW_API_BODIES` logs actual calls | partly: `codex debug prompt-input` (documented, not run; tools and base instructions coverage not established) or `openai_base_url` to a recorder | supported: runner owns the bytes | supported: runner owns the bytes |
| Fresh conversation per attempt | supported: new session unless `-c`/`-r`; `--no-session-persistence` | supported: new thread unless `exec resume`; `--ephemeral`; but memories can inject past content unless disabled | supported: stateless | supported: stateless unless `previous_response_id`/`conversation`; stored 30 days unless `store:false` |
| Billing basis | subscription plan (OAuth) or per-token (API key; required by `--bare`); which applies here not established | ChatGPT plan allowance (5h and weekly windows, credits) or per-token (API key); which applies here not established | per-token, API key (unset here) | per-token, API key (unset here) |
| Spending limit | supported but soft: `--max-budget-usd` on a client-side estimate that can overshoot; `--max-turns` | not established: no flag observed | per request only (`max_tokens`); account limits not established | per request only (`max_output_tokens`); project budgets not established |

## 6. Not established in this pass

- Which credential each CLI would actually use on this Mac. This needs `claude auth status` / `codex login status`, both outside this task's allowed commands.
- The value and origin of `ANTHROPIC_BASE_URL` (it is set in this investigator's shell). Not printed, by rule.
- The default Codex model and the contents of `~/.codex/config.toml` and `~/.claude/settings.json`. Not read, by rule.
- Whether `gpt-6.2-astra` is an immutable snapshot, and whether the OpenAI `model` response field returns a resolved snapshot ID.
- Whether OpenAI `/v1/responses/input_tokens` is billed.
- What happens when temperature or top_p is sent to GPT-6.2 (error or ignored).
- Whether `codex exec --json` reports the model or per-call usage, and whether `codex debug prompt-input` touches the network or includes tools and base instructions.
- Whether Codex can be reduced to runner MCP tools only (no apply_patch or plan-tool switch found), and how to remove its environment context.
- Whether Codex read-only mode blocks reads outside the workspace.
- Whether `claude --tools ""` removes `ListMcpResourcesTool`/`ReadMcpResourceTool`, and what (if anything) `claude` re-adds about cwd and date when `--system-prompt` replaces the default.
- Account-level spend limits on either provider.

## 7. Sources (all read 2026-11-29)

Anthropic:
- https://platform.claude.com/docs/en/about-claude/pricing
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions
- https://platform.claude.com/docs/en/api/messages/create
- https://platform.claude.com/docs/en/api/versioning
- https://platform.claude.com/docs/en/build-with-claude/token-counting
- https://platform.claude.com/docs/en/build-with-claude/effort

Claude Code:
- https://code.claude.com/docs/en/headless
- https://code.claude.com/docs/en/cli-reference
- https://code.claude.com/docs/en/memory
- https://code.claude.com/docs/en/settings
- https://code.claude.com/docs/en/env-vars
- https://code.claude.com/docs/en/authentication
- https://code.claude.com/docs/en/tools-reference
- https://code.claude.com/docs/en/sandboxing
- https://code.claude.com/docs/en/model-config
- https://code.claude.com/docs/en/agent-sdk/cost-tracking
- https://code.claude.com/docs/en/agent-sdk/typescript

OpenAI API:
- https://developers.openai.com/api/docs/pricing
- https://developers.openai.com/api/docs/models
- https://developers.openai.com/api/docs/models/gpt-6.2-astra
- https://developers.openai.com/api/docs/models/gpt-5.4
- https://developers.openai.com/api/docs/guides/reasoning
- https://developers.openai.com/api/docs/guides/latest-model
- https://developers.openai.com/api/docs/guides/prompt-caching
- https://developers.openai.com/api/docs/guides/conversation-state
- https://developers.openai.com/api/docs/guides/function-calling
- https://developers.openai.com/api/docs/guides/token-counting.md
- https://developers.openai.com/api/reference/resources/responses/methods/create/index.md
- https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create/

Codex (each `developers.openai.com/codex/...` URL redirected with a 308 to the learn.chatgpt.com address shown):
- https://learn.chatgpt.com/docs/non-interactive-mode
- https://learn.chatgpt.com/docs/agent-configuration/agents-md
- https://learn.chatgpt.com/docs/config-file/config-reference.md
- https://learn.chatgpt.com/docs/config-file/config-advanced
- https://learn.chatgpt.com/docs/auth
- https://learn.chatgpt.com/docs/pricing.md
- https://learn.chatgpt.com/docs/agent-approvals-security.md
- https://learn.chatgpt.com/docs/cli/reference
