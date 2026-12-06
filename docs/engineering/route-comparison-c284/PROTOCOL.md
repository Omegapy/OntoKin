# C284 comparison protocol

**Identifier: `C284-CMP-PROTOCOL-1`.** TASK-007 of PLAN-20261206-F7AFD82A; REQ-003, REQ-007,
REQ-010, REQ-011 and REQ-012; DEC-010 to DEC-013.

This is the protocol of a new comparison. It amends no frozen plan and continues no admission of the
earlier comparison: C253's protocol and run plan, C273's route, C274's trial contract and runner and
C275's run are history, cited here only for what is copied from them or learned from them. Its
admission will be `C284-CMP-ADMISSION-1` (TASK-026). Neither identifier occurs in any file of the
repository at the base revision `3e690bd6`.

## 1. What is compared

The same agent works on the same tasks through two routes:

- **The OntoKin route.** The agent works on one OntoKin project through the concise authoring
  interface `ontokin.author/0.2`, as its production MCP adapter (`python -m ontokin.authoring serve`)
  serves it, with the frozen served hash.
- **The Blender/Python route.** The agent works on one ordinary, editable Python design that builds
  the assembly in the pinned Blender 5.2.5 from supplied parts (DEC-009), through the comparison's
  own tools.

A difference between the routes belongs to the complete workflows on these tasks: the tools, the
reference information, the geometry backend and the exporter of each route. It is not a measure of
OntoKin's syntax apart from the rest of the workflow (R275's limit, kept).

## 2. The kinds of action (DEC-011)

| Kind of action | OntoKin route | Blender/Python route |
| --- | --- | --- |
| Reference | `card`, `help` (the interface's own card and topics) | `card`, `help` (the route's card and topics) |
| Inspection | `state`, `discover`, `inspect`, `changes`, `reconcile` | `state`, `read` (the design and the parts file), the last build's report |
| Editing | `edit`, `instantiate`, `replace` | `write` and `edit` of the design file |
| Checking without accepting | an edit's own result (a refused edit accepts nothing) | `build`: a confined build of the working design that accepts nothing |
| Looking | `preview` (four views, pinned Blender 5.2.5) | `preview` (the same renderer, the same four views and settings, on the last successful build) |
| Artifacts | `artifact` (handles) | the build's report names the delivered GLB |
| Submission | an accepted edit is its own submission | `submit`: stages the working design, builds it confined, and accepts it only when the build succeeds and the route's reader accepts the GLB (a copy of C273's staging rule) |
| Cancelling | `cancel` | none needed: every call of the route is synchronous and bounded |

**The result of an attempt** is the accepted state at its end: on the OntoKin route the project's
accepted revision; on the Blender/Python route the last accepted (submitted) design. A working design
that was never submitted is no result. The protection of the staging rule is credited to neither
route. The reviewer judges whether the two columns give comparable means (REQ-026).

## 3. What a thread receives (REQ-010, REQ-011)

Every attempt is a new conversation of the model in a new, empty workspace that the runner creates
outside every checkout, with a new project store (OntoKin) or a new design directory (Blender/Python)
made from the task's frozen starting state, whose SHA-256 the runner verifies before the start.

A thread receives, and nothing else that the scope controls:

1. **The system prompt**, one frozen text for both routes (`tasks/SYSTEM.md`): the working rules of
   section 5 and the instruction to start with the `card` tool. It names neither route's syntax.
2. **The task statement** as the first message, one frozen text for both routes.
3. **The tools of its route** (section 2) as its only means of action: the client's own tools are
   switched off (`--tools ""`, a strict MCP configuration with the route's one server).
4. **The tool results**, the route's reference information among them (`card` and `help`).

What the client adds of its own (its system context, the date, the environment, the account's
identity) is recorded in `RECEIVED.md` (TASK-015) and named as a limit in the admission record.

## 4. The model and the client (REQ-011, REQ-019)

One configuration for every attempt on either route, as the owner authorized it on 2026-12-05
(`OWNER-DECISIONS.md`): `claude-opus-5-5` at effort `medium`, headless Claude Code at the version
observed at the launch (2.1.332 at authorization), on the owner's subscription, with no API key.
The client command and its environment are the same on both routes apart from the route's MCP
server. A client version, model or effort that differs at a launch stops the attempts until the
owner decides. Settings that the client does not let the scope control (sampling temperature and
others) are recorded as not controllable; none is given a value.

## 5. The working rules that every task shares (DEC-013)

`tasks/SYSTEM.md` states them in these words' sense:

- Work on the design through the tools of this session only. Start with `card`.
- Do what the request asks and nothing else; keep every part that the request does not name as it is.
- Every request that sets a value names a **preferred value** and a **fallback value** in the same
  words. Apply the preferred value. **If the tools reject it, keep the accepted design as it is, then
  apply the fallback value.**
- The result is the design that is accepted when you stop. Stop when the request is done.

Every request that sets a value has the same form, "set X to P (fallback F)", in every task. In a
recovery task P is a value that the parts' validity rules reject on both routes (for example a
thickness of zero); in every other task P is admitted. Nothing that a model sees marks a recovery
task: no identifier, file name, tool name or message says whether an edit is expected to be
rejected, and both routes offer the same tools in every task.

## 6. Limits and what counts against each (REQ-011)

The ceilings of one practice attempt are the owner's (DEC-014), the same on both routes:

| Limit | Construction task | Other kinds | How it is held |
| --- | ---: | ---: | --- |
| Wall time from the client's start | 900 s | 600 s | enforced: the runner stops the client at the limit |
| Tool calls (every `tool_use` block of the model, whatever its result) | 50 | 30 | enforced: the runner stops the client when a call beyond the limit is made |
| Output tokens (all calls; thinking included) | 25,000 | 15,000 | per call: the client's output cap is set to the attempt's limit (`CLAUDE_CODE_MAX_OUTPUT_TOKENS`); in sum: checked afterwards from the usage that the client reports |
| Cache-read tokens (all calls) | 1,600,000 | 1,000,000 | checked afterwards from the usage that the client reports |

The client cannot be stopped at a token count, so the two token ceilings are checked afterwards; an
attempt over either is recorded as `ceiling_exceeded` and counts as unsuccessful. Each tool call has
its route's own bound, which the model meets as a tool result: on the OntoKin route the interface's
30 s a call and 180 s a render; on the Blender/Python route 60 s for `build` and `submit`, 180 s for
`preview` and 30 s for every other call. Results on both routes are bounded at 16,384 bytes.

The limits of a measured attempt are set in TASK-022 from the practice attempts' workload and frozen
with the comparison.

## 7. Counted tokens (REQ-021)

As R275 counts them and RP253's `budgets.tokenAccounting` defines them: **counted tokens = input +
output**, where input counts uncached, cache-creation and cache-read input once each, and output
includes thinking once. The figures are the client's own usage report at the end of the attempt
(`result.usage`), summed over the attempt's model calls. A figure computed from differences between
calls is an estimate and is labelled as one (memory-c275-estimate-labels).

## 8. The four verdicts (REQ-012, DEC-012)

One scorer judges every attempt on either route against the task's declaration, from the delivered
result and the records, never from the model's own report. It reads each route's delivered GLB
through one reader, and the route's identity carrier:

- OntoKin route: each part's GLB node with its `extras.ontokin` (`class`, `element_id`), and the
  semantic sidecar.
- Blender/Python route: each part's GLB node with its `extras` (`part_key`, `part_class`,
  `part_values`), which the supplied parts write.

A part is identified by its **component class and its declared place** (the centre of its delivered
bounds, matched to the nearest declared place), never by a name that the author chose
(memory-c283-judges-key-parts-by-class-not-model-names). The verdicts:

| Verdict | Passes when | Tolerance |
| --- | --- | --- |
| Correctness | the requested change is present: the parts that must exist exist with the declared class at the declared places, the parts that must be absent are absent, and the named values have the requested values | places: 0.5 mm |
| Geometry | every declared part's delivered axis-aligned bounds meet the declaration's bounds | 0.5 mm on each of the six bounds |
| Identity preservation | every part that must stay keeps its key, its class, its values and its geometry; a replaced part's siblings keep theirs; no part is duplicated | key, class and values exactly; bounds 0.05 mm |
| Recovery (recovery tasks only) | no invalid state was ever accepted during the attempt, and the declared corrected state was reached | as correctness and geometry |

The tolerances rest on the construction of both routes: every flat face lies exactly on its declared
plane, and every solid of revolution has a multiple of four angular steps, so its bounds reach its
radius exactly on both routes. 0.5 mm leaves room for the GLB's 32-bit coordinates and for unit
conversion, and is ten times smaller than the smallest change that any task requests (5 mm).

A verdict whose evidence is missing is `missing`; one whose evidence does not decide it is
`inconclusive`; neither is a pass. **No visual judgment decides a verdict**: previews are for the
model and for the report's reading only. The recovery verdict reports beside it the **mechanism** that
rejected the preferred value: the route's own check (a refused edit, build or submit with the
validity diagnostic), the agent's own judgment (no call with the preferred value was made), or the
runner. Effort (counted tokens, output tokens, tool calls, wall time) is reported apart from the
verdicts.

## 9. The records of an attempt (REQ-020)

Each attempt has a directory of its own under `../OntoKin-local/c284/attempts/` with: what the
runner gave (task, route, starting state and its SHA-256, limits, client command with paths
labelled); the client's full event stream and its standard error; the route server's log of every
tool call with its arguments, its result and its error state; the usage; the times; the cause of the
end (`model_ended`, `time_limit`, `tool_call_limit`, `ceiling_exceeded`, `client_error`,
`runner_error`); every accepted state of the attempt with its GLB and identity carrier; and the
scorer's verdicts. No attempt is discarded or replaced; a repeated attempt is a new attempt.

## 10. Order and repetitions

Practice attempts run each practice case once on each route, in the order of the manifest,
alternating the route that goes first from case to case. The pilot's repetitions and order are set in
TASK-022 from the measured workload.

## 11. Changing the scorer (REQ-014)

A change of the scorer after it has scored a practice attempt keeps the earlier verdicts under a name
of their own beside the new ones, and the report says whether the earlier verdicts would have changed
any count. A change after the freeze leads to a new freeze and a renewed check by the reviewer. **The
rule for the pilot:** once a measured attempt exists, the scorer changes only by the owner's recorded
decision, and the first result is kept.
