# C281 model sessions: the record made before the first session

This record is committed before any model session of C281 starts (TASK-010; REQ-010, REQ-011,
REQ-012). The sessions are engineering evidence of how one model builds, corrects and edits the
arch-corrected first body shell through the public authoring tools. They are not a comparative
benchmark.

## The basis

**The owner's authorization of 2026-12-01** ([C279's
OWNER-DECISIONS.md](../stage3-first-shell-c279/OWNER-DECISIONS.md)) covers:

- the model `claude-opus-5-5` at effort `medium`;
- the client Claude Code, version 2.1.332, run headless on the owner's subscription;
- a cumulative ceiling of 8 sessions for the first shell;
- the construction session capped at 1,800 s and 80 tool calls, each other session at 900 s and 40;
- the scope's MCP adapter as the only tool source.

**The owner's choice of 2026-12-03** (the requirements document's U03), recorded as "Two sessions
(Recommended)":

- session 1 builds and corrects from a preview, within 1,800 s and 80 tool calls;
- session 2 makes both edits and meets both refusals, within 900 s and 40 tool calls;
- these use the last two sessions of the ceiling, leaving none for a failed or interrupted session.

No API key is read or used. A scripted client is no model session. The readiness checks, the
launcher's dry runs and its tests are scripted clients of that kind, and they are never counted here.

## The client and the launch configuration, as observed

Observed on 2026-12-03 at about 14:55Z on the owner's Mac:

    $ claude --version
    2.1.332 (Claude Code)

That is the authorized version. The record's dry run of the launcher (`--dry-run`, no model call)
for session 1, at 15:13Z at `502a22f5` with the same client version (kept in
`OntoKin-local/c281/sessions/dry-run-1/`), prepared a new store from `examples/authoring/arch-corrected-shell/bundle.json`. Its accepted revision
is `sha256:07302dad675a05f949083680b8777588fde2990df7d219ebbc4d0ed0b9d57e06`, the program revision
that [PREPARED-PROJECT.md](PREPARED-PROJECT.md) records. The dry run wrote C280's command, unchanged:

    claude -p --input-format text --output-format stream-json --verbose --model claude-opus-5-5 --effort medium
      --system-prompt <SYSTEM.md> --tools "" --strict-mcp-config --mcp-config <DIR>/mcp.json
      --allowedTools <the car server's 12 tools> --permission-prompts none --restricted
      --settings {"switchModelsOnFlag": false} --disable-slash-commands --no-session-persistence

The environment switches are C280's:

- `CLAUDE_CODE_DISABLE_CLAUDE_MDS`
- `CLAUDE_CODE_DISABLE_AUTO_MEMORY`
- `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS`
- `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`
- `ENABLE_TOOL_SEARCH=false`

Besides these, only `HOME`, `USER`, `LOGNAME`, `PATH`, `LANG` and `TMPDIR` are set. A difference at a
launch stops the sessions until the owner decides: another client version, model or effort. The
launcher records the observed version in every session's record.

## How a session starts

`sessions/launch_session.py --session N --output-dir DIR [--previous DIR]` starts a session. It is
this scope's own copy of C280's launcher, with this scope's copies of the system text (unchanged),
the verification script and the entry builder, all in [sessions/](sessions/). The focused tests,
`sessions/test_launch_session.py` and `sessions/test_session_entry.py`, use a scripted stand-in and
no model. Of their 8 tests, 6 pass. The other 2 are skipped until the sessions' raw records and
evidence/SESSIONS.json exist, and they are run again then (CHECKS.md).

**Session 1 `construction`.** It creates a new program store of the starting project from its
committed bundle. Limits: 1,800 s and 80 tool calls.

**Session 2 `edits-and-refusals`.** It continues on session 1's store in place, so that every
revision forms one line, and carries the roles of C280's sessions 2 and 3. Its instructions give the
wheelbase and height edits, then the invalid ground clearance `150` without a unit, then the body
width against a stale revision. Limits: 900 s and 40 tool calls.

The instructions state the 40-call budget, because C280's two sessions together used 51 calls.

**The stale revision, declared here.** It is the revision session 2 starts from, which is session
1's last accepted revision. The launcher writes it into the instructions. The session's own wheelbase
edit replaces it before step 5 uses it. **No second client edits the store**, so nothing lies off the
line.

**The judged shell** is the revision accepted at the end of session 2's step 3, the height edit. That
revision holds the model's construction, its correction from the preview and the two declared edits.
The two recoveries after the refusals, the ground clearance of 150 mm and the body width of 1,820 mm,
come after it on the same line. Like every revision the model accepts, they are delivered and checked
(REQ-013).

**Limits and records.** The launcher stops the client at the session's time or tool-call limit, and
refuses a limit above the authorized one. It records the client's event stream, the adapter's log
and a session record in `../OntoKin-local/c281/sessions/`, outside every checkout. It adds nothing to
a running session. `sessions/verify_session.py` reads the store read-only afterwards.

**A failed or interrupted session.** If session 1 fails or is interrupted, session 2 does not start.
The scope reports the state, and the owner decides (REQ-010).

## What a session can see besides the interface

- the system text and the session's instructions;
- the adapter's tool list and its results, including preview images;
- the lines that the client itself adds to every thread. Among them is the account's email address,
  as C274 to C280 recorded, so isolation from the account identity is not established.

The session cannot read or write files or run programs. The highlight-line view is a host
diagnostic, and the model does not receive it.

## The instructions

**Session 1.** Its [instructions](sessions/INSTRUCTIONS-1-construction.md) are C280's text plus one
sentence, the arch's admitted range (REQ-009): "Their wheel arches keep at least the car's minimum arch
clearance from the tires for every arch crown clearance from that minimum up to 85 mm with this tire."

**Session 2.** Its [instructions](sessions/INSTRUCTIONS-2-edits-and-refusals.md) join C280's
session-2 and session-3 texts, with two changes:

- the sentence on the 40-call budget;
- "what stayed the same", added to each edit step.

**What they leave out.** No instruction contains a tool call or names a component, parameter path or
value for the construction or the correction. The invalid value and the stale revision are given by
the instructions, and the account says so.

## The cumulative ledger, before the sessions

| Ledger (cumulative, from C279) | Sessions |
| --- | ---: |
| C279: construction, edits, refusals | 3 |
| C280: construction, edits, refusals | 3 |
| C281: planned | 2 |
| Ceiling authorized on 2026-12-01 | 8 |
| Left after C281's two planned sessions | 0 |
