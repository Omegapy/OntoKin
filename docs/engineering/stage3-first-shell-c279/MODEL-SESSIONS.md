# C279 model sessions: the record made before the first session

Committed before any model session of C279 starts (TASK-033; REQ-018, REQ-023; DEC-013). The
sessions are engineering evidence of how one model builds and revises the first body shell
through the public authoring tools. They are not a comparative benchmark, and no result of them is
presented as an advantage of any workflow.

## The owner's authorization

On 2026-12-01 (America/Denver; at about 21:26Z) the owner answered the question of TASK-005 with
**"Approve as proposed (Recommended)"** ([OWNER-DECISIONS.md](OWNER-DECISIONS.md)):

- the model **`claude-opus-5-5`** at effort **`medium`**;
- the client **Claude Code**, version **2.1.332** as `claude --version` reports it on the owner's
  Mac, run headless on the owner's subscription, at the owner's cost;
- a ceiling of **8 sessions** in all. The construction session is capped at **1,800 s and 80 tool
  calls**, and each other session at **900 s and 40 tool calls**;
- the scope's MCP adapter as the only tool source and the committed instructions as the only input.

No API key is read or used. A scripted client that exercises the adapter is no model session and
needs no authorization: the host's readiness check, the non-car check and the tests are of that
kind. Such runs are never counted here.

## How a session starts

`sessions/launch_session.py --session N --output-dir DIR [--previous DIR]` takes DIR, a new
directory outside every checkout. It uses C277's form, and this copy is C279's own.

**The store.** Session 1 creates a new program store of the prepared starting project
`examples/authoring/compact-car-shell` from its committed bundle. Session 2 continues on session
1's store in place, so that the judged shell's revisions form one line. Session 3 works on a copy
of session 2's store. Its scripted second client first makes one accepted edit,
`car.rear_track = 1560[mm]`, so that the revision the instructions give is replaced. Neither that
edit nor session 3's own changes enter the judged line.

**The judged shell** is therefore the revision at which session 2 ends: the model's construction,
its correction from the preview, and the two declared edits.

**The client** is started headless with:

- `-p --output-format stream-json --model claude-opus-5-5 --effort medium`;
- `--system-prompt` with the committed [sessions/SYSTEM.md](sessions/SYSTEM.md), and the session's
  committed instructions file as its only user message;
- `--tools ""` (the client's built-in tools removed), and `--strict-mcp-config --mcp-config` with
  one stdio server, `car`, running `python -m ontokin.authoring serve` with the pinned Blender 5.2.5;
- `--allowedTools` naming only that server's tools;
- `--permission-prompts none --restricted --disable-slash-commands --no-session-persistence`;
- CLAUDE.md and auto-memory disabled through the client's environment switches, and a new, empty
  working directory outside every checkout;
- one random four-character session code given to the adapter. It is printed in the contact
  sheets' labels and in no text result, so a report that quotes it shows that an image reached the
  model.

The launcher stops the client at the session's time or tool-call limit. It records the client's
event stream, the adapter's log and a session record, and adds nothing to a running session. Any
message added to a session would be recorded as an intervention; none is planned.
`sessions/verify_session.py` reads the store read-only afterwards. Its focused tests
(`sessions/test_launch_session.py`) use a scripted stand-in, not a model.

The session's repository revision contains the repair's merge commit; the session record names it.

## What a session can see besides the interface

- the system text and the session's instructions;
- the adapter's tool list and its results: the card, help, discovery, inspection, edit and
  construction results, artifact handles and preview images;
- the lines that the client itself adds to every thread, among them the account's email address,
  as C274 to C277 recorded. Isolation from the account identity is therefore not established.

The session cannot read or write files and cannot run programs. The highlight-line view is a host
diagnostic: the model does not receive it.

## The planned sessions (three, inside the ceiling of eight)

| Session | Store | What the instructions ask | Limits |
| --- | --- | --- | --- |
| 1 `construction` | new, from the starting project | read the card and the help on construction and parametric geometry; find and inspect the components and the dimensions of `car`; build the shell from the components through the construction action, binding each component's dimensions to those of `car`; inspect and preview it; make one correction or improvement of the model's own choosing from what the preview shows, and preview again | 1,800 s, 80 tool calls |
| 2 `edits` | session 1's, continued | the wheelbase 2,600 → 2,700 mm with both overhangs kept, then the overall height 1,450 → 1,500 mm, each inspected and previewed ([EDITS.md](EDITS.md)) | 900 s, 40 tool calls |
| 3 `refusals` | a copy of session 2's, after the second client's edit | an invalid value (the ground clearance without a unit) and an edit against the replaced revision, each submitted as given, with what the answer says is needed next | 900 s, 40 tool calls |

The instructions name the task, the dimensions and the card. They contain no tool call, and they
name no component, parameter path or value that the construction or the correction should use.
In session 3 the invalid value and the replaced revision are given by the instructions, as DEC-013
plans, and the account says so. A refusal that the model meets of its own accord in any session is
recorded as its own. A failed session stays in the account, and a session that is repeated is
recorded as a repetition, inside the ceiling of eight.
