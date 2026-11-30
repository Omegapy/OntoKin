# C276 model sessions: the pre-session record

Written and committed before the first model session (REQ-030, TASK-026). The owner's decision
is recorded in [OWNER-DECISIONS.md](OWNER-DECISIONS.md).

## The owner's choice and authorization

- **Model:** `claude-opus-5-5`, effort `medium`.
- **Client:** Claude Code, version `2.1.332 (Claude Code)` as `claude --version` reports it (no
  model call), on the owner's subscription; the same client and method as C274 and C275.
- **Authorization:** the owner approved this proposal as written on 2026-11-30 at about 19:52Z
  ("Approve as proposed"): at most **six** model sessions, each a headless run of the client with
  a turn limit and a time limit. The use is billed to the owner's subscription allowance; no API
  key is read or used and no metered spend is authorized.
- **Planned sessions:** three. (1) The loop on the keyed rack. (2) The invalid edit and the
  stale-revision attempt on the rack. (3) The second object. A failed session stays in the account;
  a further session starts only inside the ceiling of six.

## How a session is started

One command per session, from the root of the scope's worktree, writing a new directory outside
every checkout:

```bash
.venv/bin/python -B docs/engineering/authoring-loop-c276/sessions/launch_session.py --session 1 --output-dir ../../OntoKin-local/c276/sessions/session-1
```

The launcher ([launch_session.py](sessions/launch_session.py)) creates the session's own program
store with its project, gives the client exactly one MCP server, the production adapter
`python -m ontokin.authoring serve` with the pinned Blender 5.2.5 and a random four-character
session code, and starts the client with:

- its built-in tools removed (`--tools ""`), `--strict-mcp-config` with only that server,
  `--allowedTools` naming only the adapter's eleven tools, `--restricted`, no slash commands,
  `--no-session-persistence`, no model fallback;
- `CLAUDE_CODE_DISABLE_CLAUDE_MDS`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY`, `ENABLE_TOOL_SEARCH=false`,
  `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` and `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS`;
- a new, empty working directory under `/private/tmp`, outside every checkout and outside the
  project's memory directory of the desktop application;
- the system text [SYSTEM.md](sessions/SYSTEM.md) and the session's instructions as its only
  input. Nothing is added to a session after it starts; any addition would be recorded as an
  intervention.

**Limits, enforced by the launcher:** 900 s of wall time and 40 tool calls per session; the
launcher stops the client at either and records the stop.

For session 2 the launcher first lets a scripted second client (the interface, called in process)
replace the starting revision of the rack with an accepted edit of `second.mounts`, so that the
older revision that the instructions give is stale. The account says so.

## What a session can see

- The system text and the session's instructions:
  [1](sessions/INSTRUCTIONS-1-rack-loop.md), [2](sessions/INSTRUCTIONS-2-rack-refusals.md),
  [3](sessions/INSTRUCTIONS-3-second-object.md).
- The adapter's eleven tool definitions, its results and the compact contact sheets that the
  adapter returns as image content.
- What the client adds by itself to every thread. C274 established (with client 2.1.332) that the
  client adds two system lines and an environment message, and on the subscription the account's
  email address; its working directory here is the new empty directory. Isolation from the
  account identity is therefore not established, as in C274.
- Not: the repository, its files, CLAUDE.md, the application's memory, other MCP servers, a shell,
  the web or a file system tool.

## What is recorded

For each session, outside Git under `../OntoKin-local/c276/sessions/`: the given configuration
(`given.json`, the system text referred to by file), the client's event stream, its standard
error, the adapter's log (each tool call with its result bytes, envelope bytes and duration), the
session code, and `SESSION-RECORD.json` with the model identity that the client reports. The
committed account (`ACCOUNT.md`) and `evidence/SESSIONS.json` are derived from them and contain
no account identifier, email address or home-directory path. Tests of the launcher and of the
adapter use scripted stand-ins, need no authorization and are not model sessions.
