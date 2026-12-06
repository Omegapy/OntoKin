# What a thread receives

TASK-015 and TASK-020; REQ-011, REQ-024. What a thread receives besides the system text (`tasks/SYSTEM.md`), the task statement,
the reference information and the tool results, on each route. The record is `evidence/RECEIVED.json`, written by
`runner/received.py` at commit `0b18aabc` (TASK-020), the runner's commit that caps each of the client's calls at
the attempt's output limit. The first capture, at `00d00901` (TASK-015), differed from this one only in that cap: it
sent `max_tokens` 128,000 on every request; every other setting, addition and result is the same in both.

## How it was seen

`runner/received.py` follows C274's method (`localized-repair-c274/runner/received.py`). It starts the installed
client, version 2.1.332, with the runner's own preparation, command and environment (`run_attempt.prepare`, `argv`,
`environment`). Two names are added:

- `ANTHROPIC_BASE_URL` points the client at C274's local recorder of the Messages API (`recorder.py`, imported
  unchanged).
- `ANTHROPIC_API_KEY` holds a placeholder that is not a credential.

No key was read, no model was called and the plan was not used. The recorder answered the first request with one call
of the route's `card` tool, which the route's real server answered, and the second with `done`. There were four
captures: WB-P1 (a construction, from the empty start) and LP-P2 (a local edit, from the assembled start), on each
route. Practice tasks only; no scored variant was given.

## What the captures show

All four captures agree:

| Check | ontokin WB-P1 | ontokin LP-P2 | blender WB-P1 | blender LP-P2 |
| --- | --- | --- | --- | --- |
| The system text is sent unchanged | yes | yes | yes | yes |
| The task statement is sent unchanged, as the first user message | yes | yes | yes | yes |
| The tools are the route's server's, and no other | 13, yes | 13, yes | 9, yes | 9, yes |
| Markers of an instruction file, memory, the repository or the comparison's private files | none | none | none | none |
| The second request repeats the first conversation | yes | yes | yes | yes |
| Its tool result equals the one in the client's stream | yes | yes | yes | yes |
| Its other additions | none | none | none | none |

The marker search covers:

- instruction files and memory: `CLAUDE.md`, `AGENTS.md`, `MEMORY.md`, auto memory, `userEmail`, `gitStatus`;
- the repository and the owner's own lines: the clone's and the worktrees' directory names, "Working on OntoKin", "Owner
  authorization", `git status`;
- this comparison's private files: `route-comparison-c284`, the earlier scopes' directories, `declaration.json`,
  `scorer.py`, `reference.py`, `REFERENCES`, `/reserved/`, and the scored variants' identifiers.

The record shows that the search is sensitive: each marker, planted in a request, is found
(`marker_search_sensitive`).

## What the client adds to every thread

The client adds three things to every thread, on both routes. They are the same as those that C274 recorded
(`localized-repair-c274/EXECUTION-CONTRACT.md`):

- **A billing header**, system block 0 (74 bytes): `x-anthropic-billing-header: cc_version=2.1.332.<suffix>;
  cc_entrypoint=sdk-cli;`. The suffix depends on the task, not on the route: `bc1` for WB-P1 and `e5a` for LP-P2,
  on both routes.
- **The line** "You are a Claude agent, built on Anthropic's Claude Agent SDK.", system block 1 (62 bytes).
- **An `# Environment` system message** after the first user message: 1,129 bytes on the OntoKin route and 1,107 on
  the Blender route. It contains:
  - a new, empty working directory, `/private/tmp/attempt-<random>`;
  - "Is a git repository: false";
  - the platform, shell and OS version;
  - two general instructions about downloaded files and `curl`;
  - the model's name and knowledge cutoff;
  - the MCP server's own instructions;
  - the date.

  The two routes' messages differ in one line only, the server's instructions:

  | Route | The server's instructions |
  | --- | --- |
  | OntoKin | "Experimental OntoKin interface ontokin.author/0.2. Call the card tool first." |
  | Blender/Python | "Blender/Python design tools. Call the card tool first." |

  Each route's server sets its own line, so the line is part of that route's reference information. Within a route,
  the two tasks' messages are the same.
- **Settings of the client's own**, the same on both routes:
  - model `claude-opus-5-5`, with effort `medium` (`output_config`);
  - `max_tokens` equal to the attempt's output limit, 25,000 for a construction and 15,000 otherwise, on every
    request. The runner sets it (`CLAUDE_CODE_MAX_OUTPUT_TOKENS`; PROTOCOL section 6), so that no single call can
    exceed the limit; the sum over the attempt's calls is checked afterwards.
  - adaptive thinking with display `updates`, and a thinking-clearing context edit;
  - streaming;
  - `metadata.user_id`, whose value is not recorded.
- **Headers**, the same on both routes:
  - the user agent `claude-cli/2.1.332 (external, sdk-cli)`;
  - `anthropic-version` and the client's list of beta features;
  - the credential header, which the recorder replaced (`x-api-key`). The placeholder appears in no recorded request.

## What the subscription login adds

Attempts run on the owner's subscription (OWNER-DECISIONS.md), and the recorder cannot show that login. Its addition
is known from earlier records:

- **C274** (`localized-repair-c274/EXECUTION-CONTRACT.md`) records a `<system-reminder>` in the first user turn, about
  650 bytes. It gives the model the logged-in account's email address, with instructions to treat it as private. No
  documented option removes it. It holds nothing about the task or the routes, and it is the same in every thread of
  both routes.
- **C283** (`stage3-geometry-repair-c283/MODEL-SESSIONS.md` and `ACCOUNT.md`) records the same addition in its
  subscription sessions.

So isolation from the account's identity is **not established**: every thread receives the account's email address.
No committed record of this scope holds the address.

With the placeholder key, the client reported on stderr that claude.ai connectors were disabled, because a key took
precedence over the login. Under the subscription login, connectors could load. Two things guard against that:

- `--strict-mcp-config` admits only the servers of the given configuration. In C283's subscription sessions, the
  client's init event lists only the session's own server and its tools. Those sessions' local streams
  (`../OntoKin-local/c283/sessions/session-*/stream.jsonl`) show it; no committed record of C283 states it.
- The runner records the init event's tools and servers. Each attempt record lists any tool or server that is not the
  route's (`tools_other_than_the_routes`, `servers_other_than_the_routes`). The runner's tests show such a tool and
  server listed.

The practice attempts (TASK-020) show these fields under the subscription login.

## What the scope sets, and what it cannot

| Setting | Set by | Value |
| --- | --- | --- |
| Model and effort | the runner (`--model`, `--effort`) | `claude-opus-5-5`, `medium` |
| System text, first message, tools | the runner | `tasks/SYSTEM.md`, the statement, the route's server only (`--tools ""`, `--strict-mcp-config`) |
| Instruction files, memory, git instructions | the runner turns them off (`CLAUDE_CODE_DISABLE_CLAUDE_MDS`, `..._AUTO_MEMORY`, `..._GIT_INSTRUCTIONS`) | none seen in any capture |
| Wall time and tool calls | the runner, during the attempt | 900 s and 50 calls for a construction, 600 s and 30 otherwise |
| Output and cache-read tokens | the runner, checked afterwards | the ceilings of OWNER-DECISIONS.md |
| Billing header, Agent SDK line, `# Environment` message | the client; **not controllable** | as above |
| `max_tokens` of each call | the runner (`CLAUDE_CODE_MAX_OUTPUT_TOKENS`), seen on every captured request | the attempt's output limit: 25,000 for a construction, 15,000 otherwise |
| Thinking (adaptive, display `updates`) and the thinking-clearing context edit | the client; **not controllable** | as above |
| Temperature and other sampling settings | **not controllable**: the client sends none, and the service's defaults apply | not sent |
| `metadata.user_id` | the client; **not controllable** | not recorded |
| The account's email address in a system reminder | the client, under the subscription login; **not controllable** | not recorded |
| The service's model serving, retries inside the client | **not observable** from the runner | — |

## The narrower claim

A thread receives:

- the runner's system text, the task statement, the route's tools and their results;
- the client's additions listed above, as far as the captures and C274's and C283's records show them.

It receives nothing from the project's files, the owner's instructions or memory, the comparison's private files or
another attempt. The two routes differ only in their own tools, their results and their server's line of
instructions.
