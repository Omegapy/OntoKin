# C283 model sessions: the record made before the first session

This record is committed before any model session of C283 starts (TASK-024; REQ-019, REQ-020,
REQ-018). The sessions are engineering evidence of how one model builds the repaired static exterior,
edits it and recovers from refusals through the public authoring tools, and builds one non-car object.
They are not a comparative benchmark.

## The basis

**The owner's answers of 2026-12-04** to TASK-002 ([OWNER-DECISIONS.md](OWNER-DECISIONS.md)) authorize:

- the model `claude-opus-5-5` at effort `medium`;
- the client Claude Code, version 2.1.332, run headless on the owner's subscription, at the owner's cost;
- the scope's MCP adapter as the only tool source;
- at most 6 sessions, none of C282's allowance counted: the five planned sessions and one contingency
  session, used only when a planned session fails, is interrupted or reaches a ceiling, never to improve
  a successful one, with both attempts kept in the result record;
- a second copy of each session's raw records in a new directory of its own on the Mac's internal disk.

The split and the ceilings (DEC-012). Each ceiling is derived from C282's measured session of the same
plan ([C282's SESSIONS.json](../stage3-static-exterior-c282/evidence/SESSIONS.json)):

| # | Session | Store | Time | Tool calls | Output tokens | Cache-read tokens | C282's measured session (calls, s, output, cache-read) |
| ---: | --- | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `body`: the five body panels and a preview | new, from `examples/authoring/closed-exterior` | 1,800 s | 80 | 40,000 | 3,000,000 | 37, 175, 11,926, 696,269 |
| 2 | `detail`: glazing, lamps, wheels, a preview | session 1's, in place | 1,800 s | 80 | 40,000 | 3,000,000 | 40, 258, 13,412, 1,241,929 |
| 3 | `edits`: wheelbase, wheel replacement, paint | session 2's, in place | 1,200 s | 60 | 25,000 | 1,600,000 | 36, 340, 8,483, 870,517 |
| 4 | `recoveries`: the invalid edit and the stale revision | session 3's, in place | 900 s | 40 | 25,000 | 1,600,000 | 16, 134, 3,696, 201,288 |
| 5 | `enclosure`: the non-car task | new, from `examples/authoring/instrument-enclosure-fine` | 900 s | 50 | 25,000 | 1,600,000 | 30, 169, 7,561, 363,416 |
| 6 | contingency, only on a failure | the failed session's, in place | that session's | that session's | that session's | that session's | — |

Session 5's ceiling of 50 tool calls is the one value raised over C282's (40), so that every ceiling is
at least 1.6 times what C282's matching session measured. C282's session 5 instructions told the model
it had 40 tool calls; C283's say 50, the session's own ceiling, as every other session's instructions
state theirs (`sessions/test_launch_session.py` checks it).

The launcher stops a session at its time or tool-call limit and refuses a limit above it. The client
cannot be stopped at a token count, so the token ceilings are checked afterwards from the usage that the
client reports, and a session over one is reported as over its ceiling (CRITERIA.md, section 6).

No API key is read or used. A scripted client is no model session. The readiness run, the launcher's dry
runs and its tests are scripted clients of that kind, and they are never counted here.

## The freeze

The candidate is frozen at this record's commit. [evidence/FREEZE.json](evidence/FREEZE.json), written
by [checks/freeze_record.py](checks/freeze_record.py) `--write`, holds the SHA-256 of:

- each prepared project's bundle and source (`closed-exterior`, `closed-exterior-engineering`,
  `instrument-enclosure-fine`);
- each file of the criteria record: CRITERIA.md, CONFIGURATIONS.md, NONCAR-TASK.md, CLOSING-REPAIR.md,
  evidence/EXERCISE-DECLARATIONS.json and evidence/BOUNDARIES.json;
- the coverage matrix, COVERAGE.json and COVERAGE.md;
- each check script under `checks/` and each session tool and instruction file under `sessions/`, and
  the four tools of `tools/` that the rows run;
- the interface: its identifier, its served hash and its parts (below);
- the budgets: the model, the effort, the six sessions and each session's limits.

`checks/freeze_record.py --check` compares the files as they stand with the record. The decision record
reports its result: the hashes unchanged, or each change named with the owner's decision (REQ-019). The
reporting scripts written after the sessions (the result table, the outputs manifest) are not check
scripts; each is added under its own name, and `--check` lists it as added.

## The interface, frozen

Every judged session is served one interface:

- served hash ``sha256:f3172ccadadc26a749d89b0a796f8089f598fab1a907de7dfea94909a3d11f86``, computed by
  [checks/interface_freeze.py](checks/interface_freeze.py) over the tool definitions, the card and every
  help topic. It equals C282's frozen hash: C283 changed no part of the interface;
- the launcher computes the served hash at every start, refuses to start when it differs from
  `FROZEN_SERVED_SHA256`, and writes it into the session's record. A change of the interface between
  judged sessions needs the owner's decision (CRITERIA.md, section 6).

## The criteria, fixed

The criteria record and the coverage matrix were committed before the first render of the scripted sequence
(`97b0b252`). After it they changed only under the owner's decisions of 2026-12-05 (OWNER-DECISIONS.md): CV's
two-sided contrast, and REQ-010's declared framings of CV being its three detail framings; and the matrix's CB-control
text was corrected to name the control that the criteria declare (text only). The readiness record
([READINESS.md](READINESS.md)) passed, and the independent readiness review accepted it
([evidence/readiness-review/](evidence/readiness-review/)), before this record. Their SHA-256 at the freeze are
FREEZE.json's `files.criteria` and `files.matrix`.
After session 1 starts, no criterion, tolerance, threshold or rule changes without the owner's decision.
The result record reports the hashes again and states whether they still hold.

## The client and the launch configuration, as observed

Observed on 2026-12-05 before the freeze, by `claude --version` and by the launcher's dry runs of sessions 1 and 5
(`--dry-run`: everything prepared, the command printed, no client started; outside Git:
`OntoKin-local/c283/dry-runs/`):

- the client: `2.1.332 (Claude Code)`, the authorized version;
- the model `claude-opus-5-5` and the effort `medium`, as the command passes them;
- the served hash above, computed by the launcher at each dry run and equal to `FROZEN_SERVED_SHA256`;
- the tool list: the adapter's 13 tools for the car (`mcp__car__…`) and for the enclosure (`mcp__enclosure__…`),
  and no other tool source.

The command is C282's, unchanged:

    claude -p --input-format text --output-format stream-json --verbose --model claude-opus-5-5 --effort medium
      --system-prompt <SYSTEM.md> --tools "" --strict-mcp-config --mcp-config <DIR>/mcp.json
      --allowedTools <the server's 13 tools> --permission-prompts none --restricted
      --settings {"switchModelsOnFlag": false} --disable-slash-commands --no-session-persistence

The environment switches are C282's:

- `CLAUDE_CODE_DISABLE_CLAUDE_MDS`
- `CLAUDE_CODE_DISABLE_AUTO_MEMORY`
- `CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS`
- `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`
- `ENABLE_TOOL_SEARCH=false`

Besides these, only `HOME`, `USER`, `LOGNAME`, `PATH`, `LANG` and `TMPDIR` are set. A difference at a
launch stops the sessions until the owner decides: another client version, model or effort. The
launcher records the observed version in every session's record.

## How a session starts

`sessions/launch_session.py --session N --output-dir DIR [--previous DIR] --second-copy DIR2` starts a
planned session, and `--contingency-of N --reason TEXT --previous DIR --second-copy DIR2` the
contingency session. The launcher, the verification script, the entry builder and the counts are this
scope's own copies of C282's, in [sessions/](sessions/). The system text and the instructions of
sessions 1 to 4 are C282's, unchanged; session 5's differ from C282's only in the ceiling they state
(above). C282's files keep their bytes.

**The second copy.** With `--second-copy`, the launcher copies the session's directory after the
client has ended (for a continuing session, the store it continued as well) into a new directory on
the Mac's internal disk, compares every file's SHA-256 in both places and writes the comparison,
`SECOND-COPY.json`, into both. The record names that place only by its label, "Mac internal disk".

**Sessions 1 to 4 form one line.** Session 1 creates a new program store of the starting project from
its committed bundle, and sessions 2, 3 and 4 continue on it in place, so that every revision of the car
is on one line. If session N stops early, its successor does not start until the contingency session
has finished session N's steps or the owner has decided.

**The judged revision** is the revision accepted at the end of exercise 3 (session 3's paint edit), as
CRITERIA.md section 5 declares. Sessions 1 and 2 build it. Exercises 1 and 2 edit it. Session 4's
recoveries come after it on the same line. Every revision the model accepts is delivered and checked
(`checks/result_checks.py`).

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
`OntoKin-local/c283/sessions/`, outside every checkout. It adds nothing to a running session.
`sessions/verify_session.py` reads the store read-only afterwards.

## How the result is judged from the records

Every judgment reads the raw records and the stores, never the model's report:

- `checks/exercises.py` finds each exercise's requests by their content in the car's sessions (C282's
  script named the model's request ids after its sessions; this one is frozen before them) and judges
  them against evidence/EXERCISE-DECLARATIONS.json (row PR);
- `checks/noncar.py` judges session 5 against NONCAR-TASK.md;
- `checks/result_checks.py` replays every accepted request under the counting harness and judges every
  accepted revision by the rows that apply to it, with the scripted sequence's own functions, and the
  seven tasks' declared outcomes;
- `sessions/write_sessions.py` writes the account of the sessions, with the measures beside these
  ceilings and the ceilings' derivation.

Each was tested before the freeze, `exercises.py` and `noncar.py` on C282's own session records, where
they give C282's results.

## What a session can see besides the interface

- the system text and the session's instructions;
- the adapter's tool list and its results, including preview images;
- the lines that the client itself adds to every thread. Among them is the account's email address,
  as C274 to C282 recorded, so isolation from the account identity is not established.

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

| C283 sessions | Count |
| --- | ---: |
| Authorized on 2026-12-04 | 6 |
| Planned | 5 |
| Contingency, only on a failure | 1 |
| Started before this record | 0 |
