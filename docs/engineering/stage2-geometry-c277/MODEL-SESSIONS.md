# C277 model sessions: the record made before the first session

Committed before any model session of C277 starts (TASK-027; REQ-024; DEC-013). The sessions are
engineering evidence of how one model uses the interface on these objects, not a comparative
benchmark, and no result of them is presented as an advantage of any workflow.

## The owner's authorization

On 2026-11-30 (America/Denver; at about 02:58Z on 2026-12-01) the owner answered the question of
TASK-005 with **"Approve as proposed (Recommended)"**
([OWNER-DECISIONS.md](OWNER-DECISIONS.md)):

- model **`claude-opus-5-5`** at effort **`medium`**;
- client **Claude Code**, version **2.1.332** as `claude --version` reports it on the owner's Mac
  before the first session, on the owner's subscription (the owner's cost);
- a ceiling of **8 sessions** in all, each capped at **900 s** and **40 tool calls**;
- the scope's MCP adapter as the only tool source and the committed instructions as the only
  input.

No API key is read or used. A scripted client exercising the adapter is no model session and
needs no authorization; such runs are never counted here.

## How a session starts

`sessions/launch_session.py --session N --output-dir DIR` (DIR a new directory outside every
checkout) creates a new program store for each project of the session from committed bundles and
starts the client headless with:

- `-p --output-format stream-json --model claude-opus-5-5 --effort medium`;
- `--system-prompt` with the committed [sessions/SYSTEM.md](sessions/SYSTEM.md); the session's
  committed instructions file as its only user message;
- `--tools ""` (the client's built-in tools removed), `--strict-mcp-config --mcp-config` with one
  stdio server per project, `python -m ontokin.authoring serve`, and `--allowedTools` naming only
  those servers' tools;
- `--permission-prompts none --restricted --disable-slash-commands --no-session-persistence`;
  CLAUDE.md and auto-memory disabled through the client's environment switches; a new, empty
  working directory outside every checkout;
- one random four-character session code given to the adapters, printed in the contact sheets'
  labels and in no text result, so that a report quoting it shows that an image reached the model.

The launcher stops the client at the time or tool-call limit, records the client's event stream,
each adapter's log and a session record, and adds nothing to a running session. Any message added
to a session would be recorded as an intervention; none is planned. `sessions/verify_session.py`
reads the stores read-only afterwards.

## What a session can see besides the interface

The system text, the session's instructions, the adapters' tool list and their results (the card,
help, inspection, edit results, artifact handles and preview images), and the lines that the
client itself adds to every thread, among them the account's email address, as C274 to C276
recorded. Isolation from the account identity is therefore not established. The session cannot
read or write files and cannot run programs.

## The planned sessions (four, inside the ceiling of eight)

| Session | When | Projects | What the instructions ask |
| --- | --- | --- | --- |
| 1 `checkpoint-specimens` | the checkpoint (TASK-028) | `wheel` (wheel and tire), `panel` (curved panel), `housing` (instrument housing) | read the card; for each project inspect, then make one valid edit of its own choosing: one dimension of the wheel or the tire, one dimension of a window opening, one dimension of the housing; preview each result; report the values, the accepted revisions and the session code |
| 2 | completion (TASK-042) | the wheel and tire | change one basic material, preview it, and make a justified second edit |
| 3 | completion | the wheel and tire | submit an invalid value and an edit against a stale revision as the instructions give them, and report the answers |
| 4 | completion | a project with an instantiable component | construct a component through the public construction action, then edit it |

The instructions of sessions 2 to 4 are written and committed before those sessions, after this
record. **Added on 2026-12-01, before session 2:** they are `sessions/INSTRUCTIONS-2-material-preview.md`,
`INSTRUCTIONS-3-refusals.md` and `INSTRUCTIONS-4-construction.md`. Session 3's stale revision is the
project's starting revision, which the launcher, acting as the scripted second client, replaces by
an edit of `wheel_tire.flange_height` before the model starts; the session record names that edit.
Session 4 uses the instrument housing, whose `Bezel` is a placeable component of the construction
action. No instructions contain a tool call or supply a second edit. A failed session stays in
the record, and no session is replaced silently.

## Sessions run

None at the time of this record. `evidence/SESSIONS.json` records each session after it ends.

**Added after the sessions (2026-12-01):** four sessions of the eight authorized were run, session 1
at the checkpoint and sessions 2 to 4 for the completion, each ending normally inside its limits
and without an intervention. [ACCOUNT](ACCOUNT.md) gives the account and
[SESSIONS.json](evidence/SESSIONS.json) the records.
