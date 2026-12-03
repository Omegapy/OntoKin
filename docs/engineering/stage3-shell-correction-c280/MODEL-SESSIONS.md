# C280 model sessions: the record made before the first session

Committed before any model session of C280 starts (TASK-027; REQ-023 to REQ-026). The sessions are
engineering evidence of how one model builds, corrects and edits the corrected first body shell through the
public authoring tools. They are not a comparative benchmark, and no result of them is presented as an
advantage of any workflow.

## The basis: the owner's authorization of 2026-12-01

On 2026-12-01 (America/Denver; at about 21:26Z) the owner authorized, for the first shell
([C279's OWNER-DECISIONS.md](../stage3-first-shell-c279/OWNER-DECISIONS.md), "Approve as proposed
(Recommended)"):

- the model **`claude-opus-5-5`** at effort **`medium`**;
- the client **Claude Code**, version **2.1.332**, run headless on the owner's subscription, at the
  owner's cost;
- a ceiling of **8 sessions** in all; the construction session capped at **1,800 s and 80 tool calls**,
  each other session at **900 s and 40 tool calls**;
- the scope's MCP adapter as the only tool source and the committed instructions as the only input.

The requirements document of this scope (TRD-20261202-13C76E9A, REQ-023) applies that authorization to the
corrected shell, within what is left of its ceiling: no new authorization is sought, and nothing here
enlarges the allowance. No API key is read or used. A scripted client that exercises the adapter is no model
session: the host's probe of the starting project, the readiness checks and the tests are of that kind, and
they are never counted here.

## The client and the launch configuration, as observed before the first launch

On 2026-12-02 at about 19:13 (America/Denver), on the owner's Mac:

    $ claude --version
    2.1.332 (Claude Code)

This is the authorized version. The launcher's dry run (`--dry-run`, no model call) for session 1, at
`b85b1b8f`, prepared a new store from the first starting bundle (revision `sha256:618583895df7…b187`) and
wrote the command below. The starting project then changed once, before any session: the closing ends' slot
was narrowed to 0.25 mm (SHELL-CORRECTION.md, change 11). A second dry run at about 19:55, at `a328780f`,
with the same client version, prepared a new store from the new bundle, whose accepted revision is
`sha256:ec9939b5…ea63`, the program revision that [PREPARED-PROJECT.md](PREPARED-PROJECT.md) records, and
wrote the same command. Each session's record names the revision it starts from.

    claude -p --input-format text --output-format stream-json --verbose --model claude-opus-5-5 --effort medium
      --system-prompt <SYSTEM.md> --tools "" --strict-mcp-config --mcp-config <DIR>/mcp.json
      --allowedTools <the car server's tools> --permission-prompts none --restricted
      --settings {"switchModelsOnFlag": false} --disable-slash-commands --no-session-persistence

with the environment switches `CLAUDE_CODE_DISABLE_CLAUDE_MDS`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY`,
`CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` and
`ENABLE_TOOL_SEARCH=false`, and only `HOME`, `USER`, `LOGNAME`, `PATH`, `LANG` and `TMPDIR` besides. A
difference from this at a launch (another client version, another model or effort) stops the sessions until
the owner decides; the launcher records the observed version in every session's record.

## How a session starts

`sessions/launch_session.py --session N --output-dir DIR [--previous DIR]`, this scope's own copy of C279's
launcher (C277's form), with this scope's copies of the system text, the verification script and the entry
builder in [sessions/](sessions/). Their focused tests (`sessions/test_launch_session.py`) pass with a
scripted stand-in, not a model: 7 tests, 2 of them skipped until the sessions' raw records exist.

**The store.** Session 1 creates a new program store of the starting project
`examples/authoring/corrected-shell` from its committed bundle. Session 2 continues on session 1's store in
place, so that the judged shell's revisions form one line. Session 3 works on a copy of session 2's store.

**The scripted second client (declared here, before the sessions).** Before session 3's model starts, the
launcher, acting as a second client, makes one accepted edit on that copy, `car.rear_track = 1560[mm]`
(request `second-client-1`), only so that the revision the instructions give becomes stale. That edit is
listed in the account and is not on the judged line; neither are session 3's own changes.

**The judged shell** is the revision at which session 2 ends: the model's construction, its correction from
the preview, and the two declared edits ([EDITS.md](EDITS.md)).

The launcher stops the client at the session's time or tool-call limit, and refuses a limit above the
authorized one. It records the client's event stream, the adapter's log and a session record outside every
checkout (`../OntoKin-local/c280/sessions/`), and adds nothing to a running session; any message added would
be recorded as an intervention, and none is planned. `sessions/verify_session.py` reads the store read-only
afterwards.

## What a session can see besides the interface

- the system text ([sessions/SYSTEM.md](sessions/SYSTEM.md)) and the session's instructions;
- the adapter's tool list and its results: the card, help, discovery, inspection, edit and construction
  results, artifact handles and preview images;
- the lines that the client itself adds to every thread, among them the account's email address, as C274 to
  C279 recorded. Isolation from the account identity is therefore not established.

The session cannot read or write files and cannot run programs. The highlight-line view is a host
diagnostic: the model does not receive it.

## The planned sessions (three; the cumulative ledger)

| Session | Store | What the instructions ask | Limits |
| --- | --- | --- | --- |
| 1 `construction` | new, from the starting project | read the card and the help on construction and parametric geometry; find and inspect the components and the dimensions of `car`; build the shell from the components through the construction action, binding each component's dimensions to those of `car`; inspect and preview it; make one correction or improvement of the model's own choosing from what the preview shows, and preview again | 1,800 s, 80 tool calls |
| 2 `edits` | session 1's, continued | the wheelbase 2,600 → 2,700 mm with both overhangs kept, then the overall height 1,450 → 1,500 mm, each inspected and previewed ([EDITS.md](EDITS.md)) | 900 s, 40 tool calls |
| 3 `refusals` | a copy of session 2's, after the second client's edit | an invalid value (the ground clearance without a unit) and an edit against the replaced revision, each submitted as given, with what the answer says is needed next | 900 s, 40 tool calls |

At most two further sessions are kept for contingency, inside the ceiling.

| Ledger (cumulative, from C279) | Sessions |
| --- | ---: |
| C279: construction, edits, refusals | 3 |
| C280: planned | 3 |
| Ceiling authorized on 2026-12-01 | 8 |
| Left after this scope's three planned sessions | 2 |

**The instructions** ([sessions/](sessions/)) keep C279's form and wording. They name the task, the
dimensions and the card, contain no tool call, and name no component, parameter path or value that the
construction or the correction should use. The one change from C279's text is a parenthesis in each:
"each tool result has a size bound, so inspect a few items or field groups at a time" (REQ-026: in C279 four
inspections exceeded the result bound and the editing session used all 40 calls). In session 3 the invalid
value and the replaced revision are given by the instructions, and the account says so. The prepared
project contains no defect placed to draw a particular answer: its components are the corrected shell that
passed the readiness gate ([READINESS.md](READINESS.md)).

A refusal that the model meets of its own accord is recorded as its own. A failed session stays in the
account, and a repeated session is recorded as a repetition, inside the ceiling.

## The cumulative ledger after the sessions (added on 2026-12-02, after session 3)

The three planned sessions ran on 2026-12-02 (America/Denver), from about 19:51 to 19:58, at `4c7b7225`;
[ACCOUNT.md](ACCOUNT.md) gives each one.

| Ledger (cumulative, from C279) | Sessions | Seconds | Tool calls |
| --- | ---: | ---: | ---: |
| C279 1 `construction` | 1 | 165.59 | 37 |
| C279 2 `edits` | 1 | 127.37 | 40 |
| C279 3 `refusals` | 1 | 56.99 | 14 |
| C280 1 `construction` | 1 | 180.39 | 34 |
| C280 2 `edits` | 1 | 119.54 | 34 |
| C280 3 `refusals` | 1 | 63.03 | 17 |
| **Used** | **6** | | |
| Ceiling authorized on 2026-12-01 | 8 | | |
| **Remaining** | **2** | | |

C279's rows are as its [ACCOUNT.md](../stage3-first-shell-c279/ACCOUNT.md) gives them. No session of either
scope failed, was repeated, was interrupted or was stopped by a limit; none had an intervention.
