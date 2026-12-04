# C282 model sessions: the record made before the first session

This record is committed before any model session of C282 starts (TASK-024; REQ-023, REQ-024,
REQ-013). The sessions are engineering evidence of how one model builds the complete static exterior,
edits it and recovers from refusals through the public authoring tools, and builds one non-car object.
They are not a comparative benchmark.

## The basis

**The owner's answers of 2026-12-03** to TASK-002 ([OWNER-DECISIONS.md](OWNER-DECISIONS.md)) authorize:

- the model `claude-opus-5-5` at effort `medium`;
- the client Claude Code, version 2.1.332, run headless on the owner's subscription, at the owner's cost;
- the scope's MCP adapter as the only tool source;
- at most 6 sessions: the five planned sessions and one contingency session, used only when a planned
  session fails, is interrupted or reaches a ceiling, never to improve a successful one, with both
  attempts kept in the result record.

The split and the ceilings (DEC-010):

| # | Session | Store | Time | Tool calls | Output tokens | Cache-read tokens |
| ---: | --- | --- | ---: | ---: | ---: | ---: |
| 1 | `body`: the five body panels and a preview | new, from `examples/authoring/static-exterior` | 1,800 s | 80 | 40,000 | 3,000,000 |
| 2 | `detail`: glazing, lamps, wheels, a preview | session 1's, in place | 1,800 s | 80 | 40,000 | 3,000,000 |
| 3 | `edits`: wheelbase, wheel replacement, paint | session 2's, in place | 1,200 s | 60 | 25,000 | 1,600,000 |
| 4 | `recoveries`: the invalid edit and the stale revision | session 3's, in place | 900 s | 40 | 25,000 | 1,600,000 |
| 5 | `enclosure`: the non-car task | new, from `examples/authoring/instrument-enclosure` | 900 s | 40 | 25,000 | 1,600,000 |
| 6 | contingency, only on a failure | the failed session's, in place | that session's | that session's | that session's | that session's |

The launcher stops a session at its time or tool-call limit and refuses a limit above it. The client
cannot be stopped at a token count, so the token ceilings are checked afterwards from the usage that the
client reports, and a session over one is reported as over its ceiling (CRITERIA.md, section 6).

No API key is read or used. A scripted client is no model session. The readiness run, the launcher's dry
runs and its tests are scripted clients of that kind, and they are never counted here.

## The interface, frozen

Every judged session is served the interface frozen at TASK-012
([INTERFACE-ADDITIONS.md](INTERFACE-ADDITIONS.md#the-freeze-task-012)):

- served hash `sha256:f3172ccadadc26a749d89b0a796f8089f598fab1a907de7dfea94909a3d11f86`, computed by
  [checks/interface_freeze.py](checks/interface_freeze.py) over the tool definitions, the card and every
  help topic;
- frozen at `50c92412a683f2e86ca14a8cf37411cdd5060cb3`, where `tools/check_authoring.py` with the pinned
  Blender passed all five steps.

The launcher computes the served hash at every start, refuses to start when it differs, and writes it
into the session's record. A change of the interface between judged sessions needs the owner's decision
(CRITERIA.md, section 6).

## The criteria, fixed

The criteria record consists of four files, committed before session 1. Their SHA-256 at this record's
commit:

| File | SHA-256 |
| --- | --- |
| [CRITERIA.md](CRITERIA.md) | `sha256:3b8d9294f7f6e2d76bec707aa1f851f62e1575e48c007220c370487e5b0e17e8` |
| [NONCAR-TASK.md](NONCAR-TASK.md) | `sha256:09bbe8eca207d914307d703e5019b02c694b49c3b5a7f3b05aab8610c2f722cd` |
| [evidence/EXERCISE-DECLARATIONS.json](evidence/EXERCISE-DECLARATIONS.json) | `sha256:1210bf31caf2e5475eff226bf375649f7e33295799a829642e190b1b2ed9e649` |
| [CONFIGURATIONS.md](CONFIGURATIONS.md) | `sha256:796897612d79e7f816eebbe0c9f8cdbf2fc447acf0d217b25517f6363824e3f9` |

The rows are measured by the scope's checks as they stand at `4f3c450b`. That commit includes the
owner's two decisions on row SL's measure, made before session 1 (READINESS.md). CRITERIA.md's
threshold for SL did not change.

After session 1 starts, no criterion, tolerance, threshold or rule changes without the owner's decision.
The result record reports these four hashes again and states whether they still hold.

## The client and the launch configuration, as observed

Observed on 2026-12-03 (America/Denver) at 05:01Z on 2026-12-04, on the owner's Mac:

    $ claude --version
    2.1.332 (Claude Code)

That is the authorized version. The launcher's dry runs (`--dry-run`, no model call) for sessions 1 and
5, at 05:01Z at `cd5175d7` with that client version, are kept in
`OntoKin-local/c282/sessions/dry-run-1-cd5175d7/` and `dry-run-5-cd5175d7/`:

- session 1 prepared a new store from `examples/authoring/static-exterior/bundle.json`, whose accepted
  revision is `sha256:ec6eea48dae564cdf975e221d6bc4cd34e28948053ae12f29eb0ed6d60e49a35`, the program
  revision that [PREPARED-PROJECT.md](PREPARED-PROJECT.md) records;
- session 5 prepared a new store from `examples/authoring/instrument-enclosure/bundle.json`, whose
  accepted revision is `sha256:119b48677914f18cb96e1aa3e7138286b7e340bbcb4a5b959fb93bb5d7d7bfb2`, the
  starting revision of [evidence/ENCLOSURE-ASSEMBLY.json](evidence/ENCLOSURE-ASSEMBLY.json);
- both recorded the served hash `sha256:f3172cca…1f86`, equal to the frozen one.

Earlier dry runs are superseded and kept:

- at 02:11Z at `9eaa29c8`, in `dry-run-1/` and `dry-run-5/`: the car's project before the readiness
  repair (`sha256:e0ccc281…4a092`);
- at 04:27Z at `1e6992ee`, in `dry-run-1-1e6992ee/` and `dry-run-5-1e6992ee/`: the car's project before
  the tail lamps moved to 30 mm (`sha256:821fd38a…635a`).

The command is C281's, unchanged except for the server's name and its 13 tools (C282's interface adds
`replace`):

    claude -p --input-format text --output-format stream-json --verbose --model claude-opus-5-5 --effort medium
      --system-prompt <SYSTEM.md> --tools "" --strict-mcp-config --mcp-config <DIR>/mcp.json
      --allowedTools <the server's 13 tools> --permission-prompts none --restricted
      --settings {"switchModelsOnFlag": false} --disable-slash-commands --no-session-persistence

The environment switches are C281's:

- `CLAUDE_CODE_DISABLE_CLAUDE_MDS`
- `CLAUDE_CODE_DISABLE_AUTO_MEMORY`
- `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS`
- `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`
- `ENABLE_TOOL_SEARCH=false`

Besides these, only `HOME`, `USER`, `LOGNAME`, `PATH`, `LANG` and `TMPDIR` are set. A difference at a
launch stops the sessions until the owner decides: another client version, model or effort. The
launcher records the observed version in every session's record.

## How a session starts

`sessions/launch_session.py --session N --output-dir DIR [--previous DIR]` starts a planned session, and
`--contingency-of N --reason TEXT --previous DIR` the contingency session. The launcher is this scope's
own copy of C281's, as are the verification script and the entry builder, all in
[sessions/](sessions/). The system text is C281's, unchanged. C281's launcher keeps its bytes.

The focused tests, `sessions/test_launch_session.py` and `sessions/test_session_entry.py`, use a
scripted stand-in and no model. Of their 10 tests, 8 pass. The other 2, session_entry's attribution
tests, are skipped until the sessions' raw records and evidence/SESSIONS.json exist, and they run again
then.

**Sessions 1 to 4 form one line.** Session 1 creates a new program store of the starting project from
its committed bundle, and sessions 2, 3 and 4 continue on it in place, so that every revision of the car
is on one line. If session N stops early, its successor does not start until the contingency session
has finished session N's steps or the owner has decided.

**The judged revision** is the revision accepted at the end of exercise 3 (session 3's last step, the
paint), as DEC-009 and CRITERIA.md section 5 declare. Sessions 1 and 2 build it. Exercises 1 and 2 edit
it. Session 4's recoveries come after it on the same line. Like every revision the model accepts, they
are delivered and checked.

**The stale revision, declared here.** It is the revision session 4 starts from, which is the judged
revision. The launcher writes it into session 4's instructions. The session's own valid height edit
(step 2) replaces it before step 3 sends it. **No second client edits the store.** A contingency of
session 4 keeps that same stale revision.

**The contingency session** continues the failed session's store with that session's instructions,
after one stated note: why the planned session did not finish, and the accepted revision it left. What
the failed session accepted stays and is judged as it is.

**Session 5** creates a new store of the non-car project. Its instructions name the object, the parts it
needs and where the knobs go, and the task's steps. They give no parameter path, binding or value except
the new width.

**Records.** The launcher records the client's event stream, the adapter's log and a session record in
`OntoKin-local/c282/sessions/`, outside every checkout. It adds nothing to a running session.
`sessions/verify_session.py` reads the store read-only afterwards.

## What a session can see besides the interface

- the system text and the session's instructions;
- the adapter's tool list and its results, including preview images;
- the lines that the client itself adds to every thread. Among them is the account's email address,
  as C274 to C281 recorded, so isolation from the account identity is not established.

The session cannot read or write files or run programs. The highlight-line view is a host diagnostic,
and the model does not receive it.

## The instructions

| Session | Instructions | What they give |
| --- | --- | --- |
| 1 | [INSTRUCTIONS-1-body.md](sessions/INSTRUCTIONS-1-body.md) | the object, the named dimensions, the body to build and look at |
| 2 | [INSTRUCTIONS-2-detail.md](sessions/INSTRUCTIONS-2-detail.md) | the glazing, lamps and wheels to add and look at |
| 3 | [INSTRUCTIONS-3-edits.md](sessions/INSTRUCTIONS-3-edits.md) | exercises 1 to 3: the wheelbase, the wheel variant, the paint |
| 4 | [INSTRUCTIONS-4-recoveries.md](sessions/INSTRUCTIONS-4-recoveries.md) | exercises 4 and 5: the height without a unit, then the stale revision |
| 5 | [INSTRUCTIONS-5-enclosure.md](sessions/INSTRUCTIONS-5-enclosure.md) | the non-car task of NONCAR-TASK.md |

**What they leave out.** No instruction contains a tool call or a parameter path, and none names a
component, a binding or a value for the construction. The edits' values, the invalid value and the
stale revision are given by the instructions, and the account says so. The launcher's test checks this.

## The ledger, before the sessions

| C282 sessions | Count |
| --- | ---: |
| Authorized on 2026-12-03 | 6 |
| Planned | 5 |
| Contingency, only on a failure | 1 |
| Started before this record | 0 |
