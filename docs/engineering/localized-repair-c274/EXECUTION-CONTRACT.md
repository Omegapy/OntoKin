# C274 execution contract

This record serves TASK-012 (REQ-004 to REQ-007). It holds the owner's choice of the model and
of the way it is reached, the authorization and the ceiling, and it states S1 to S6 for the
chosen method with what cannot be observed or controlled and the narrower claim that results
then support. The facts behind it are in [EXECUTION-FACTS.md](EXECUTION-FACTS.md). It precedes
every provider-specific part of the runner in the branch's history (REQ-004).

## The owner's decisions, 2026-11-29

| Decision | The owner's words or choice | Time (UTC) |
| --- | --- | --- |
| Method | "I don't want to use API. I want to use my subscription to do this." Asked to choose between three ways of starting an independent thread on the subscription, the owner chose **"Runner starts claude CLI"**: for every attempt the runner starts the installed Claude Code client as a fresh, non-interactive session, signed in with the owner's subscription. This is candidate 1 of DEC-009. The owner did not choose a subagent of the local agent's session or a desktop session per attempt | message 17:30Z; choice before 17:38Z |
| Model | **Claude Opus 5.5**, `claude-opus-5-5` ("Let's use Opus 5.5") | 17:30Z |
| Reasoning setting | **effort `medium`**, the model's documented default, passed explicitly on every attempt of both routes | before 17:38Z |
| Authorization in this scope | **"Both"**: (a) capturing what the client sends, by pointing it at a local recorder on this host, with no model call and no use of the plan; (b) **one toy-task call** (DEC-013) through the subscription, run once, recorded apart as setup | before 17:38Z |
| Token counting (TASK-039) | **"Neutral counting calls"**: eight calls through the subscription, four per route, each with the route's composed system text and tools and a neutral message that asks only for the reply OK, three of them with one appended piece (the starting design or one representative tool response); no case request is sent | asked at TASK-039, before the calls at 18:59Z |
| Ceiling | Use through the subscription is not billed per token: it draws on the owner's plan allowance. No API key is used and no per-token spending is authorized. No measured attempt is authorized in this scope; the run of the 36 attempts is the following scope, and its authorization is recorded with that scope's selection | before 17:38Z |

The earlier question, which offered four candidates with the API first, was not answered; the
owner replied with the message quoted above instead.

## The method: what the runner starts

For each attempt the runner starts one child process of the installed client (`claude`, version
2.1.332 at the time of choice; its executable's SHA-256 is recorded in every attempt record):

```text
claude -p --input-format text --output-format stream-json --verbose --include-partial-messages
       --model claude-opus-5-5 --effort medium
       --system-prompt <the composed system text>
       --tools "" --strict-mcp-config --mcp-config <one stdio server: the runner's tool bridge>
       --allowedTools <the route's bridged tool names> --permission-prompts none
       --restricted --settings '{"switchModelsOnFlag": false}'
       --disable-slash-commands --no-session-persistence
```

with the first user message on standard input, the working directory an empty directory outside
every checkout, and an environment that the runner builds itself: `HOME` and `PATH`, the
switches `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`,
`ENABLE_TOOL_SEARCH=false`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` and
`CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS=1`, the output cap `CLAUDE_CODE_MAX_OUTPUT_TOKENS` set to the
attempt's output limit (trial contract version 5, section 2; the client then sends `max_tokens`
8,000, which the capture on the local recorder shows), and none of the session's own variables
(`ANTHROPIC_BASE_URL` and `ANTHROPIC_API_KEY` among them, so that the subscription login is
used). The exact argument vector and environment names are recorded in every attempt record; the
received-information check (TASK-037) establishes what this invocation actually sends, and an
option that does not behave as documented is corrected there and recorded.

The trial's tools reach the model as the bridge's MCP tools. The client names them
`mcp__trial__NAME`; their descriptions and input schemas are the frozen tool definitions
unchanged. Each call goes from the client to the bridge, from the bridge to the runner, which
executes it under the limits and records it, and back. The runner reads the client's event stream
as it is written.

## The tool definitions

The tool definitions that the adapter offers through its bridge are the frozen files of the
inputs manifest (trial contract, section 3.2):

| Route | File | SHA-256 |
| --- | --- | --- |
| OntoKin | `inputs/tools/ontokin.json` | `54b267ffbab9e94c8412f01e35274121e6cfbb6f14b1a50883fad011ce0e699f` |
| Blender/Python | `inputs/tools/blender-python.json` | `d76ea80d923b4cce4509ef93b4863e4cc7d41f9b1de1318f44931304158c8dd8` |

## S1 to S6 for this method

| Item | What is fixed | What cannot be observed or controlled | Narrower claim |
| --- | --- | --- | --- |
| S1 model identity | `--model claude-opus-5-5`, a pinned snapshot ID; content-based fallback is turned off through the session settings (`switchModelsOnFlag: false`) and no `--fallback-model` is given | The stream reports the model of each call; a call served by another model is recorded as returned and flags the attempt. There is no serving fingerprint (documented), and the serving infrastructure behind a fixed ID can change | Results hold for `claude-opus-5-5` as served through Claude Code 2.1.332 on the dates of the run |
| S2 reasoning | `--effort medium` on every attempt; adaptive thinking, which cannot be turned off on this model | The effort is reported in the client's init event; the thinking itself is not returned | — |
| S3 sampling | Nothing: the client exposes no temperature, top_p or seed | RP's `temperature` 0 and `topP` 1 cannot be applied; `seed` is unsupported | An amendment beside the unchanged plan, decided by the owner at TASK-041, before any measured attempt (REQ-006) |
| S4 usage | Mapped onto RP's rule: `input` = the call's `input_tokens + cache_creation_input_tokens + cache_read_input_tokens` (an absent cache figure is read as 0, the one place where an absent figure becomes zero; an absent `input_tokens` or `output_tokens` makes the usage missing; review 1, N3); `cachedInput` = `cache_read_input_tokens`; `output` = `output_tokens`, thinking included | The client documents per-step `output_tokens` as a placeholder; exact per-call output is expected from the streamed `message_delta` events of `--include-partial-messages`, and exact totals from the result message. The toy-task call establishes which holds. Where exact per-call output is not available, the token limit cannot be enforced per call and the rule of the trial contract's next version applies | Token efficiency is scorable only where every call's usage is complete |
| S5 tools | Only the route's five bridged tools are allowed; built-in tools are removed with `--tools ""` | The client keeps its built-in `EndConversation` tool whenever an MCP tool exists (documented). Whether it adds further tools, reminders or system text is established by the capture | A thread may end its conversation through `EndConversation`; the runner records that as the end of its turn |
| S6 execution and cost | The owner's subscription login; no per-token billing; no API key | Plan usage per attempt is not reported in money; the client's own cost estimate (`total_cost_usd`) is recorded as reported and is not billing data | No figure in money is given for the run; setup and trial usage are reported in tokens |

## What else this method leaves unobserved

- The exact bytes that the client sends to the provider in a real run stay inside the client.
  The runner records what it gives the client (arguments, environment names, system text, first
  message, tool definitions, every tool result) and everything the client emits. What the client
  adds is established once, by the capture check on a local recorder with the same invocation.
  Its finding is frozen and named in the admission record. If a real run could send something
  that the capture does not show, isolation holds only as far as the capture shows.
- Retries, queueing and errors inside the client are visible only as far as its event stream
  reports them.
- The client's own state directories under the owner's home (logs, telemetry switches) are not
  part of a thread's context. They are kept out of the workspace and out of the record.

## Authorization and refusal rules for the runner

- The runner calls no real model unless the method is `cli` and an authorization record of this
  file names the purpose: in this scope the toy task and the eight neutral counting calls of the
  table above, and nothing else.
- The launch command refuses to start measured attempts with the real method until an
  authorization for the measured run, given with the following scope's selection, is recorded
  in the admission record's `authorization.measuredRun` with its `date`, its `method` (`cli`) and
  its `ceiling` in counted tokens. It also refuses when the run's upper bound exceeds that
  ceiling (REQ-007, REQ-031). The limits are checked after each call, so the bound is not 36 times
  the limit: it is 36 × 554,400 = 19,958,400 counted tokens and 36 × 16,000 = 576,000 output tokens
  (trial contract version 5, section 4, `upper_bound`). **No such authorization was given in this
  scope.**
- No API key is read or used. A credential that the client holds stays inside the client; the
  recorder of the capture check replaces any credential header by `<credential>` before anything
  is written (DEC-012).

## What a thread actually receives (TASK-037)

Established on 2026-11-29 by [evidence/received-information/RECEIVED.json](evidence/received-information/RECEIVED.json).
The installed client was started with the adapter's arguments and environment for every route and
case, pointed at the local recorder (no model call). Its first request was compared with the
runner's composition. The toy task's real run on the subscription
([evidence/toy-task/TOY-TASK.json](evidence/toy-task/TOY-TASK.json)) shows what the subscription
login adds.

- **Unchanged:** the composed system text, the first message and the five tool definitions of
  every route and case reach the model byte for byte. No other tool is offered: neither the client's
  built-in tools nor `EndConversation` appear in the request. No text of the project's instruction
  files or of the owner's memory index appears.
- **Added by the client in every thread** (cannot be removed without `--bare`, which needs an API
  key):
  - a system block with a billing header line and per-request identifiers;
  - the system line "You are a Claude agent, built on Anthropic's Claude Agent SDK.";
  - a system message `# Environment` after the first user message. It names a neutral working
    directory (`/private/tmp/thread-<random>`), "Is a git repository: false", the platform, shell
    and OS version, two general instructions about downloaded files and `curl`, the model's name
    and knowledge cutoff, and the date;
  - request settings of the client's own: adaptive thinking with display `updates`, a
    thinking-clearing context edit, `max_tokens` (128,000 by default, which this capture showed;
    since version 5 of the trial contract the runner sets the client's cap to the attempt's output
    limit, and the capture then shows 8,000; the runner enforces the limits after each call, as
    section 4 of the trial contract states), and session metadata.
- **Added only with the subscription login:** a `<system-reminder>` in the first user turn (about
  650 bytes) that gives the model **the logged-in account's email address**, with instructions to
  treat it as private. The client takes it from the login and drops it only under internal flags;
  no documented option removes it. It holds nothing about the task, the routes or the evaluator.
  It is the same in every thread of both routes. It is named as a limit in the admission record,
  and the address is written to no committed record.
- **Narrower claim.** A thread's context holds exactly the runner's composition plus the client's
  additions listed here, as far as the capture and the toy task's real bodies show them. Isolation
  from the project's files, the owner's memory and other attempts is established to that extent.
  Isolation from the owner's account identity is not established: every thread receives the account's
  email address.
