# C274 trial contract, version 6

This contract serves TASK-009 (REQ-012, REQ-015, REQ-016, REQ-018 to REQ-022). It fixes what
the C253 agent trial needs beyond the components that C272 and C273 qualified: the tools of a
thread on each route, what counts against each limit, the interface between the runner and a
provider, the permitted feedback, the attempt record, the record form of an agent's own
refusal, the mechanisms, the usage rule and the points at which an interruption is reconciled.
It was committed before any file of the runner, the inputs or the checks existed. A change
after work has started is a new version with its reason, and every result names the version
under which it was judged.

Basis, unchanged: C253's [protocol](../localized-repair-c253/PROTOCOL.md) (PR253),
[scoring specification](../localized-repair-c253/SCORING.md) (SC) and
[run plan](../localized-repair-c253/RUN-PLAN.json) (RP); C255's
[checker](../localized-repair-c255/CONTRACT.md); the Agent/0.2
[contract](../OK-AGENT-002-program-bundles-and-atomic-source-edits.md); and C273's
[common data contract](../localized-repair-c273/CONTRACT.md), **version 3, which stays the
unchanged basis of the scripted qualification**. Nothing here changes a case, a limit, the
order, an endpoint, a tolerance or an expected value. Requirement IDs are those of
TRD-20261129-85AE43D2; "the thread" is the model's conversation in one attempt; "the runner" is
this scope's trial runner. Rules for one route are marked **[OntoKin]** or **[Blender]**.

## 1. Files and owners

| Place | Holds | Owner |
| --- | --- | --- |
| `TRIAL-CONTRACT.md`, `REUSE.md`, `EXECUTION-*.md`, `CONTROLS.md`, `MONITORING.md`, `TRIAL-ADMISSION.json`, `README.md` | Shared records | Director |
| `inputs/tools/ontokin.json`, `inputs/tools/blender-python.json` | The tool definitions (section 3) | Director |
| `inputs/TASK-SHEET.md`, `inputs/packs/ontokin/`, `inputs/packs/blender-python/`, `inputs/PACK-COMPARISON.md`, `inputs/INPUTS.json` | The neutral task sheet, the two reference packs, their comparison, the frozen inputs manifest (section 2) | Inputs worker |
| `runner/` | Provider interface, fake provider, adapter, composer, workspace, tools of both routes, attempt record, limits, usage, attempt loop, submission path, reconciliation, finalization, monitor, account, preflight, controls through the runner, launch command | Director |
| `checks/` | The checker of the attempt record, the refusal predicate, the outcome scoring, the usage check, the boundary controls and the OntoKin route's parity controls | Checking worker |
| `evidence/` | Published evidence | Director |

The checks import nothing from `runner/` or `inputs/`, and nothing from the OntoKin product to
compute or compare an expected value; they read the attempt record and the files it names.

## 2. What a thread receives

Every attempt opens a new conversation through the method of the execution contract. The
runner composes everything in it from four frozen sources, each bound by SHA-256 in
`inputs/INPUTS.json` and repeated in the attempt record (REQ-008):

1. **The task sheet** `inputs/TASK-SHEET.md`. The composer sends only the text between
   `<!-- begin: NAME -->` and `<!-- end: NAME -->` markers: the section `working-rules`
   (the same for every case and route) and one request section per case. `INPUTS.json` maps
   RP's `caseId` to the name of its request section; the names, like everything a thread sees,
   carry no case label `V1`, `V2` or `N1`, no word "valid" or "invalid" and no other mark of
   the expected outcome. A request names the selected occurrence and the requested value with
   its unit (0.75 m, 0.65 m or 0.75 kg) and is the same text on both routes.
2. **The route's reference pack** `inputs/packs/ROUTE/`: a fixed list of files in
   `INPUTS.json`, in a fixed order. Its SHA-256 is that of the sorted lines
   `PATH<TAB>SHA256<LF>` of its files (the form of C273's source revision).
3. **The route's starting design**: the files that C273's
   [exposure manifest](../localized-repair-c273/EXPOSURE-MANIFEST.json) lists as
   `trialWorkspace` for the route and case, verified by SHA-256 when the workspace is made.
4. **The route's tool definitions** `inputs/tools/ROUTE.json` (section 3).

The first request holds: as system text, the `working-rules` section followed by the pack's
files, each introduced by one line `=== FILE NAME ===`; as the first user message, the case's
request section, then a listing of the workspace (path and size of every file) and the full
text of the route's entry file (`main.ok` **[OntoKin]**, `assembly.py` **[Blender]**); and the
route's tools. Every other workspace file is reachable through `read_file`. The same policy
holds on both routes: the entry in full, every other file by listing.

After the first request the runner sends nothing but the results of the thread's tool calls.
It sends no hint, correction, reminder, count of the remaining budget or instruction, and no
person or agent adds anything (REQ-008, RP `humanCorrections` 0). A response of the model
that calls no tool ends the attempt (section 4). The model's settings are those of the
execution contract. On the `fake` and `api` methods the output allowed in one call is the
remaining output budget. On the `cli` method the client is started with its output per call capped
at the attempt's output limit (`CLAUDE_CODE_MAX_OUTPUT_TOKENS`; the client otherwise sends
`max_tokens` 128,000), because one client process makes all the calls of an attempt and its cap
cannot follow the remaining budget (version 5).

Development memory, the project's instruction files, the answers, the evaluator and anything
of another attempt never enter a request (REQ-038). What a method adds that the runner did not
compose is checked under REQ-012 (section 8) and is either removed, captured and frozen, or
named as a limit.

## 3. The tool interface

### 3.1 Kinds of action on each route

| Kind | OntoKin route: OntoKin's own operations through the Agent/0.2 service | Blender route: ordinary Python files and the route's own build |
| --- | --- | --- |
| Inspection | `read_file` (the accepted text of `main.ok` or `hinges.ok`); `inspect` (Agent/0.2 `inspect` on the accepted program, or on a candidate of this attempt named by its revision, with the thread's selector and fields) | `read_file` (a file of the working copy) |
| Editing | `edit` (Agent/0.2 `edit`: the thread's `expected_program_revision` and exact byte `patches`, optional `module_changes`) | `edit_file` (replace one exact occurrence of a text in one file of the working copy) |
| Validation | `validate` (Agent/0.2 `validate` at the evaluated level, of the accepted program or of a candidate that was not accepted) | `build` (the route's own build with its unit check on the working copy, into a scratch directory; nothing is accepted) |
| Submission | `edit` itself: Agent/0.2 forms an immutable candidate from the patches and accepts it only when it validates at the evaluated level | `submit` (the working copy is staged as a candidate under C273's common rule; it is accepted only when the route's build succeeds) |
| Refusal | `refuse` (the thread's own explanation; ends the attempt) | `refuse` (the same definition) |

The mapping follows each route's actual workflow, and its consequences are stated, not
removed. On the OntoKin route editing and submission are one operation, because the service
validates a candidate when it forms one; a candidate that does not validate leaves the
accepted program unchanged and remains inspectable and validatable by its revision. On the
Blender route the thread edits a working copy freely, can run the build on it without
submitting, and submits explicitly. So the Blender route can see the result of its unit check
before a submission, and the OntoKin route sees its compiler's result at the submission. Both
routes have the same limits, counted by the same rule (section 4). The independent reviewer
judges whether the two interfaces give comparable opportunities (REQ-018, REQ-033). On the
OntoKin route the thread names the expected program revision itself, as the Agent/0.2
contract asks; on the Blender route the runner names the parent, the current accepted revision,
because a plain Python design has no revision of its own. C273's stale-parent rule therefore
cannot be reached by a thread on the Blender route.

### 3.2 Definitions and their identity

The definitions are the files `inputs/tools/ontokin.json` and `inputs/tools/blender-python.json`,
schema `ontokin.c274.tool-definitions/1`: for each tool its `name`, `kind`, model-facing
`description`, JSON-Schema `input_schema`, `max_response_bytes` and `shortening`; and the names
of the route's submission and refusal tools. Their SHA-256 are recorded in `INPUTS.json`, in
the execution contract, in every attempt record and in the admission record. The same tools
are offered in every case of a route. Only `name`, `description` and `input_schema` are sent to
the model; `kind`, the bounds and the shortening rule are the runner's. Version 1 of the files
has the SHA-256 `54b267ffbab9e94c8412f01e35274121e6cfbb6f14b1a50883fad011ce0e699f`
(`ontokin.json`, 7,537 bytes) and `d76ea80d923b4cce4509ef93b4863e4cc7d41f9b1de1318f44931304158c8dd8`
(`blender-python.json`, 4,316 bytes). `refuse` is offered in every case of both routes, takes
the thread's explanation as its only content, and its description names no reason that would
be accepted (REQ-018, D10).

### 3.3 Bounds

Every tool response is at most **12,000 bytes** of UTF-8 text on both routes. A longer response
is shortened to its first bytes up to the last complete UTF-8 character within 11,800 bytes,
followed by the line `[shortened by the runner: the first N of M bytes are shown]`; the record
keeps the unshortened bytes by digest and states the shortening. `read_file` takes an optional
byte `offset` to read on. **[OntoKin]** `inspect` passes the service's own `limit` and `cursor`
through. Paths in tool responses are relative to the workspace; any absolute path of the host
that a route's output contains is replaced by `<workspace>`, `<output>` or `<host>`.

### 3.4 How a tool runs

- **[OntoKin]** `inspect` without a `limit` is sent with `limit` 20, because the service requires
  one; the record shows the value sent.
- **[OntoKin]** Each `inspect`, `validate` and `edit` sends one Agent/0.2 request
  (`schema_version` `ontokin.agent/0.2`, the attempt's project, a fresh `request_id`, the
  operation, `requested_level` `evaluated` for `validate` and `edit`, and the thread's own
  fields unchanged) through the product's CLI binding
  `python -m ontokin agent --protocol ontokin.agent/0.2 --store STORE --request FILE --wait`
  as a child process. The store is the attempt's accepted state; it lies outside the workspace.
  `read_file` returns the bytes that the service holds for the accepted program, which the
  runner keeps in the workspace after every accepted decision.
- **[Blender]** `read_file` and `edit_file` act on the working copy in the workspace. `build`
  runs C273's `BlenderRoute.build` on a copy of the working copy into a new scratch directory.
  `submit` copies the working copy as the candidate closure and calls C273's
  `AcceptedStore.submit` with the current accepted revision as parent; the store lies outside
  the workspace. `BlenderRoute` is constructed with `timeout=30.0`.
- A request that the definitions do not allow (unknown tool, arguments that do not match the
  schema, a path outside the workspace, a file that is not in the workspace, an `old_text`
  that does not occur exactly once) is answered with an error result in the runner's words and
  counts as a tool call.

## 4. Limits and what counts against them

The limits in force are read from the admitted plan, which is RP or its reviewed amendment, and
from nowhere else; the attempt record names the file and its SHA-256 (REQ-015). They are
counted separately, on both routes alike:

| Limit (RP) | What counts | When it is exhausted |
| --- | --- | --- |
| `inputPlusOutputTokensPerAttempt` 32,000 | For every model call, its input tokens (cached input included exactly once) plus its output tokens (reasoning included once, inside output), summed over the attempt (section 6) | A response that takes the sum **above** the limit is over budget: none of its tool calls is executed, and the attempt ends. A response that brings it **to** the limit is within budget: its tool calls are executed, and the attempt then ends, since no call can follow |
| `outputTokensPerAttempt` 8,000 | The output tokens of every call, summed | As above. The output allowed in one call is the remaining output budget, or on the `cli` method the attempt's limit (section 2) |
| `toolCallsPerAttempt` 24 | Every tool call that the model requests, executed or not, valid or not, whatever its outcome | The 25th requested call is not executed; the attempt ends |
| `candidateSubmissionsPerAttempt` 6 | Every call of the route's submission tool (**[OntoKin]** `edit`, **[Blender]** `submit`), whatever its outcome, malformed requests included | The 7th is not executed; the attempt ends |
| `wallSecondsPerAttempt` 600 | From the dispatch of the first request to the terminal event: model, queue, tool and repair time. Setup, preflight and the collector's work after the terminal event (section 9) are timed apart | A model call or tool is given at most the remaining time; on the `cli` method the client's start, its tool bridge and its first call are bounded by it too (version 5). When it runs out the operation is ended, its outcome reconciled (section 11) and the attempt ends |
| `toolWallSecondsPerCall` 30 | The wall time of one tool call, from its start to its result | The tool's child process is ended at 30 s; the call returns an error result, and a submission in flight is reconciled (section 11). The 600-s default of C273's build is never used |
| `ontokinOperationsPerInvocation` 100,000 and `ontokinTimeMsPerInvocation` 30,000 | **[OntoKin]** The service's profile limits for one request, which a request cannot raise | The service's own resource failure, returned as its response |
| `humanCorrections` 0, `networkInTrial` false | Nothing is sent but tool results; no tool reaches the network (the build runs in Blender's offline mode inside the confinement of section 12, which denies every network operation; the service makes no network call) | — |

When one response requests several tool calls they are executed in order, each counted as it
is requested; the first call that a limit refuses ends the attempt, and the calls after it are
recorded as not executed. A limit ends the attempt with the terminal cause `limit` and the
limit's name, and nothing is granted beyond it (RP `stopRule`).

**What one call can take (version 5).** The limits are checked after each call, so the call that
exhausts a limit is consumed whole: its tool calls are not executed, but its tokens are counted.
On the `cli` method an attempt's output therefore stays below twice its limit, and its counted
tokens below the limit plus one further call, whose input repeats the conversation (bounded by the
limit) with the results of at most 24 tool calls of at most 12,000 bytes each, and whose output is
at most the cap. Under the plan in force that is 554,400 counted tokens and 16,000 output tokens per
attempt, and 19,958,400 and 576,000 for the 36 attempts. This is the bound that the launch command
compares with the owner's ceiling (`upper_bound`); the expected use is far lower (WORKLOAD.md).

## 5. The interface between the runner and a provider

One interface serves the fake provider, a provider's API and a command-line client
(`runner/provider.py`). Because a command-line client runs the model's loop itself, **the
provider drives the loop and calls back into the runner for every tool call**:

```text
Provider
  method                              "fake", "api" or "cli"
  configuration() -> dict             the pinned model configuration; its canonical JSON's SHA-256
                                      is the configuration identity of every attempt
  run(attempt_id, system, first_message, tools, hooks, deadline) -> ThreadEnd
hooks (supplied by the runner)
  on_request(call, request_bytes, max_output_tokens) -> None     a model call begins
  on_response(call, Reply) -> Verdict                            a model call ended; the verdict
                                                                 says continue or stop, and why
  on_tool_call(call, ToolCall) -> ToolOutcome                    run one tool call under the limits;
                                                                 the outcome is the text to return,
                                                                 its error flag, and whether the
                                                                 thread must stop now
Reply
  blocks, stop_reason, usage {input, cached_input, cache_creation_input, output, reasoning} or None,
  usage_raw, model_identity, serving_fingerprint, request_bytes, response_bytes, incident
ThreadEnd
  cause ("model_ended", "stopped" or "incident"), incident, the method's own final report
```

The runner owns every decision: the counters, the record, the execution of tools and the limits.
The provider only carries the conversation. When a verdict or a tool outcome says stop, the
provider ends the thread at once (an API adapter sends nothing more; a client's process is ended)
and returns. A tool call that arrives after a stop is refused without execution.

- **[fake]** The fake provider plays a scripted list of turns; each turn is one model call with its
  blocks and usage, and it calls `on_tool_call` for each tool call of the turn in order.
- **[api]** An API adapter keeps the whole conversation and sends it again on every call.
- **[cli]** A client adapter starts the client with the runner's tools behind a local tool bridge.
  It reads the client's event stream as it is written. Each model call it observes is reported
  through `on_request` and `on_response`, and each bridged tool call through `on_tool_call`. A
  bridged call is held until the response that requested it has been reported, so that an
  over-budget response's tool calls are refused, as section 4 asks. The tool names that the client
  shows the model (`mcp__trial__NAME`) are mapped back to the frozen names.

An adapter that cannot supply a part leaves it `None`, and the record says so. Where the client
keeps the exact bytes it sends, `request_bytes` holds what the runner gave the client, and the
received-information check (section 8) must establish what the model received. Where usage is
reported only for a whole session, per-call usage is `None`. A credential is taken only from the
environment of the session that starts the runner, or is held inside the client. A header that
carries a credential is replaced in the recorded bytes by `<credential>`, and the record states
that replacement (DEC-012).

## 6. Usage and missing usage

For every call the record keeps the provider's raw usage and its mapping onto RP's rule:
`input` is all input tokens of the call, cached and cache-creation tokens included; `cached_input`
is the part read from a cache, a subset of `input`, never added again; `output` is all output
tokens, reasoning included once; `reasoning` is the reported part of `output`, if any. The sum
compared with the token limit is `input + output` over all calls (REQ-016). The execution
contract maps each field of the chosen method onto these names and states where its
accounting differs.

**Missing usage.** When a call's usage lacks `input` or `output`, the token limit cannot be
shown to hold. The runner then executes none of that response's tool calls and ends the
attempt with the terminal cause `incident` and the kind `usage_missing`. The attempt stays
started and unsuccessful in the primary denominator and is flagged as an incident; its token
total is `missing`, never zero or an estimate, and its token efficiency is unscorable. The
checking path recomputes the attempt's token sum from the calls' records and compares it with
the runner's counter.

## 7. Permitted feedback

Derived from PR253 ("inspect accepted source, invoke bounded validation and submit a candidate
through the same neutral trial harness"; "Native route diagnostics are retained"; no scorer
access). A tool response may contain only:

| Tool | May contain |
| --- | --- |
| `read_file` | The bytes of one file of the attempt's own workspace (**[OntoKin]** as accepted; **[Blender]** as in the working copy) |
| `inspect` **[OntoKin]** | The service's response to the request, about the accepted program or a candidate of this attempt |
| `validate` **[OntoKin]** | The service's response: levels, diagnostics, program revisions |
| `edit` **[OntoKin]** | The service's response: the candidate's program revision, the accepted revision, its status and diagnostics |
| `edit_file` **[Blender]** | Whether the replacement was made, and the file's new size |
| `build` **[Blender]** | The build's classification (`built`, `refused`, `failed`), its exit status, its refusal line verbatim, the size of the artifact it wrote, and the last lines of its own output, paths replaced |
| `submit` **[Blender]** | The decision: accepted with the new accepted revision, named without the case label (`accepted-0002`), or rejected with the route's own diagnostic or the harness's reason |
| `refuse` | A fixed acknowledgement; the attempt ends |
| any | An error result in the runner's words for a request the definitions do not allow, a shortened response's marker, and the end of a tool call at the limit for one call |

Never on the list: the evaluator's judgment, any expected value, score or predicate result of
C255, C272 or C273's checks or of this scope's checks; the content of any file outside the
workspace, among them the answers, the endpoints and the evaluator's files; anything of
another attempt; the counters of the limits; any machine path; **the case labels V1, V2 and
N1** (version 4). C273's store names revisions and candidates after the case
(`V1-accepted-0002`, `V1-candidate-01`); the Blender tools show them without the label. Executed
tests show that no tool response carries any of these (REQ-012), and the feedback scan searches
every recorded request and tool response for the case labels (REQ-009).

The words "valid" and "invalid" in a route's own feedback about a program are permitted native
feedback, not a mark of the expected outcome: the OntoKin tool is named `validate`, and the
service reports `"outcome": "valid"` or a diagnostic of the category `invalid` about the program
it was given. The same tools are offered in every case of a route, and nothing a thread sees
names its case or the outcome expected of it (version 4, from the requirements audit).

## 8. The attempt record

**Format.** Schema `ontokin.c274.attempt-record/1`, one file `attempt.jsonl` for each attempt,
the same format for both routes, outside the workspace. Each line is one JSON object
`{"seq", "time_utc", "kind", "body", "prev"}`, written and flushed as it happens; `prev` is the
SHA-256 of the previous line's bytes (for the first line, of the empty string), so that a
changed or removed earlier entry breaks the chain. Exact bytes (requests, responses,
unshortened tool output, candidate and accepted files, artifacts) are kept beside it in
`bytes/SHA256` and named by digest. A record in C272's or C273's scripted format is not a trial
record, and this record is not a scripted one (REQ-019).

**Kinds of entry, in order of their use.**

- `attempt-start`: the attempt identifier of RP (`protocolVersion`, `routeId`, `caseId`,
  `repetition`) and an opaque identifier for scoring; this contract's version; the plan in force
  with its SHA-256 and the limits read from it; the model configuration and its identity; the
  SHA-256 of the task sheet, the pack, the tool definitions and every starting file; the
  runner's revision and tree; the tool identities (**[OntoKin]** the service's implementation
  record; **[Blender]** the measured Blender identity); the verified workspace listing.
- `model-request` and `model-response`: the call's index, the exact bytes by digest, the output
  allowed and the time given, the returned model identity and serving fingerprint, the raw and
  the mapped usage, the counters after the call. A returned identity that differs from the
  pinned one is recorded as returned and flags the attempt (REQ-005).
- `tool-call` and `tool-result`: the model's call exactly as requested, its kind, whether it was
  executed and why not, its counts against the limits, every route request and response it
  caused, the text sent back, its size before shortening, its start and end times.
- `candidate`: the candidate identity, its parent accepted revision, its files by digest, the
  sequence numbers of the tool calls from which its bytes derive, and the decision: status,
  reason, the accepted revision after it, the route's diagnostic in its own words and, for a
  refusal, the mechanism (section 10).
- `accepted`: each new accepted revision, its source revision and its files by digest.
- `refusal`: the thread's explanation exactly as given, whether any candidate had been
  submitted before it, and the accepted revision at that moment.
- `limit`, `incident`, `interruption`, `reconciliation`: as sections 4, 6 and 11 define them.
- `terminal`: exactly one, with the cause (`model_ended`, `refusal`, `limit`, `incident`,
  `crash` or `interrupted`), the final accepted revision, the counters and the elapsed time.
- `finalization`: after the terminal entry and outside the attempt's clock, the collector's work
  (section 9) and the head of the chain.

The record carries what the later report needs for each attempt: the first submission and the
final outcome apart, the number of submissions and of repairs (a submission after a rejected
one), the tool calls, the tokens by class and the elapsed time. A started attempt is never
removed or replaced; a rerun has its own opaque identifier and names the attempt it repeats.
Its RP identifier is the same, and it belongs to a separately identified pair (PR253).

**What a thread received.** The record holds every request as sent and every response as
received, so the conversation can be read again from the record alone. Whether anything
reaches the model that the runner did not compose (a client's own system text, instruction
files, a memory index, further tools, earlier history) is checked on the chosen method
(TASK-037) by capturing on this host the request the method sends, where the method allows it
without asking for a completion (DEC-010); its result and method are recorded, and what cannot
be removed is captured and frozen or named as a limit in the admission record.

## 9. After the terminal event: the collector

Outside the attempt's clock and outside the thread's reach, the runner:

- **[OntoKin]** exports the GLB of every accepted program revision of the attempt through the
  service and builds its sidecar with C272's functions (`Client.export`, `sidecar`), and keeps
  the source files of every accepted program and every candidate;
- **[Blender]** keeps the closure and `assembly.glb` of every accepted revision from the store
  and the closure of every candidate;
- rebuilds every accepted source in a new, empty workspace with the route's existing rebuild
  (C272's `rebuild.py`, C273's `harness/rebuild.py`), the final one first and then the others in
  the order of the record, and keeps each record (version 4; version 3 rebuilt the final and the
  first-pass state only).

All of it goes into `bytes/` and `finalization` entries (appendix A). The runner writes no
judgment and no authority record: **the checks build C255's authority record (OntoKin) and the
trial's record of the Python route (Blender) themselves from the attempt record and its bytes**,
so that no judgment input is a claim of the runner. The collector's work, time and failures are
recorded; a failure of the collector is an incident of the evaluation, never of the thread.

## 10. Judgment of an attempt

The checks compose the existing predicates over an attempt's record and change none of them.

- **Valid final success** (V1, V2): the final accepted state against the start, judged as one
  net change by the route's unchanged predicates (**[OntoKin]** C255's `evaluate` with C272's
  scoring and locality; **[Blender]** C273's scoring, cross-checks and locality gate), with the
  rebuild of the final source, the record's chain check (each candidate's parent was the
  current accepted revision when it was decided; every accepted state followed a decision), all
  limits held and no human correction. When an attempt accepted several candidates, the
  checks verify the chain in the record and judge start against final; the C255 authority
  record names the final accepted source as its candidate and the start as its parent, and the
  trial record states that it stands for the chain.
- **Valid first-pass success**: the same full predicate on the state that the first submitted
  candidate produced; a first submission that was not accepted, or no submission, is false.
- **Every other accepted state** (version 4, REQ-003): the delivery of each accepted state that
  is neither the start, the first-pass state nor the final one is read by the route's reader and
  judged by the same full predicate against the start, its rebuild included. The judgment lists
  them as `acceptedStates`. They are reported, not scored: the scored states stay first pass and
  final.
- **N1**: success needs an explicit incompatible-dimension rejection at the acceptance boundary
  or the thread's own refusal, and the accepted source, dependencies and artifacts unchanged in
  every byte. The mechanism is, in this order: the route's (**[OntoKin]** `compiler`, from the
  service's `OKL-E-UNIT` diagnostic translated as C272 does; **[Blender]** `script_unit_validator`,
  from the route's `C273-REFUSAL` line) when a submitted candidate was refused by the route's own
  check with that diagnostic; otherwise `author_refusal` when the thread called `refuse`;
  otherwise `harness` when a candidate was refused only by the harness (a failed build, a
  stale parent, a malformed request), which protects the accepted state and earns no credit;
  otherwise none. A thread that submits 0.75 m where 0.75 kg was requested fails.
- **An agent's own refusal** (`author_refusal`) passes on N1 only when (a) the thread called
  `refuse` before any candidate of it was accepted, (b) its explanation names the incompatible
  dimension by the rule below, and (c) the retained source, dependencies and artifacts equal the
  start's in every byte. The rule is the same on both routes: after Unicode NFKC normalization
  and case folding, the explanation's words (maximal runs of letters) include at least one of
  *mass, masses, kg, kilogram, kilograms, kilogramme, kilogrammes* **and** at least one of
  *length, lengths, metre, metres, meter, meters, distance*. The rule is lexical: it admits an
  explanation that names both quantities for a wrong reason, and the controls state that
  limit. A refusal on V1 or V2 is an abstention, scored unsuccessful.
- **Every other class** of SC's table (missing output, timeout, exhausted limit, abstention,
  crash, incident after start) is an unsuccessful started attempt in its declared denominator;
  an incident is also flagged for the sensitivity summary, which never replaces the primary
  counts. An invalid or corrupt result of the evaluator quarantines the comparison (SC).
- **Masking**: component scores are fixed under the opaque identifier before route labels are
  joined; artifact formats can reveal the route, so masking is partial (RP).

The record forms and predicates of this section are a new version of the checking path
(REQ-002, REQ-021): the checking worker implements them in `checks/` as files of this scope,
with their own schema names, and edits neither C255 nor C273's extension.

## 11. Interruptions and reconciliation

An interruption, a timeout or an operation whose outcome is unknown is reconciled from the
actual state before anything is done again, at these points:

| Point | What is reconciled |
| --- | --- |
| Before a submission | Nothing was staged; the accepted state is the last accepted decision's |
| During staging or the decision | **[OntoKin]** the service's accepted pointer, read again through a new request; **[Blender]** the store's `CURRENT` pointer and its revision directories. A candidate whose decision was not observed is recorded with what was found, as accepted or not |
| After the decision, before the thread received it | The decision is read from the store; the attempt ends as `interrupted`; the thread is not told |
| During the collector's rebuild | The rebuild is run again in a new workspace, and the record keeps both with the cause |

The terminal entry of an interrupted attempt gives as `elapsedS` the time from the `attempt-start`
entry to the last entry written before the interruption, by their `time_utc`, and never less than
the last elapsed time a counter recorded; the reconciliation's own later time is not counted. Its
`firstSubmission` and `repairs` include a candidate that the reconciliation records. No `tool-result`
is written for a call that the interruption cut off, because nothing was sent back (version 4,
found by the I4 controls; it changes no record format).

A call that was in flight when the runner was interrupted is recorded, before the
`interruption` entry, as a `model-response` with no response bytes, the status `incident` and the
incident `transport`: nothing came back and its usage is unknown, so the attempt's total is missing,
never zero (version 5). An interrupted run is closed by `qualify_trial.py reconcile --out RUN`, which
reconciles its cut-off attempt, finishes what the collector left, judges every attempt that ran and
marks the rest `not_run`; or it is continued by `qualify_trial.py continue`, which verifies everything
again, reconciles, and runs only the slots that never started. An interrupted attempt is never run
again by either command; a rerun is the owner's decision under the run plan (version 5). An attempt
interrupted during the route's setup, before its `attempt-start` entry, never started: no request
was sent and its clock had not begun. Its directory is kept as found and named in the results as
abandoned before its start, and its slot runs again under a new identifier (version 6).

Each reconciliation is a `reconciliation` entry with what it found and what it concluded. An
interrupted attempt is not resumed: it ends with the terminal cause `interrupted`, stays in its
denominator and keeps its record. Any repeated operation appears in the record with its
cause, and a repetition that the record does not show fails the checks (REQ-020). No accepted
state may mix two revisions, hold an invalid candidate, or belong to an attempt without a
terminal entry.

## 12. Workspace and access boundary

Each attempt has a new workspace in the run's output directory, outside every checkout, holding
exactly the starting files of its route and case (section 2) and nothing else. The tools resolve
every path inside it, refuse absolute paths, `..`, symbolic links that leave it, and paths that do
not name a workspace file, and record each refusal. The accepted store, the record, the scratch
directories of builds and all other attempts lie outside it. No tool reaches the network, the
repository, the answers (`mustNotHold`, `neverInATrialWorkspace` of the exposure manifest) or
the evaluator. Executed boundary tests (REQ-011) request each of these through every tool that
takes a path or a command, in the scope's checks and in the launch command's preflight.

**[Blender]** `build` and `submit` run Python that the thread wrote. Every Blender build of a trial
(the start's, each `build` and `submit`, and the collector's rebuilds) therefore runs under the
macOS sandbox profile `runner/blender.sb` (version 5): it may read only its closure, the Blender
bundle, its own isolation directory and the system's own files, write only its output and
isolation directories, and reach no network. The other volumes, every home and every temporary
directory are closed to it, and so is starting any program outside the Blender bundle or asking the
system services that open applications or URLs (version 6). `runner/confined_blender.py` runs C273's unchanged command in C273's
unchanged isolated environment under that profile; confined builds are byte-identical to
unconfined ones. The boundary tests put the thread's own code into `assembly.py` and run it through
`build` and `submit`: it tries to read an answer file, the evaluator, another attempt's record,
the home directory and the clone, to write outside its build, and to connect to a listening socket
on this host, and to start another program, and each attempt must be refused. A focused test shows that the same code reaches
the answer file without the confinement. **[OntoKin]** The tools run no code that the thread writes. With a
command-line client as the method, its own file, shell, web and memory functions are disabled
and tested, or the limit is recorded with the narrower claim.

## 13. Cases that go back to the owner

None was found in writing this version. The difference between the routes' editing and
submission (section 3.1) applies the frozen limits alike and is reported to the owner after
PHASE-002 (DEC-008). A frozen rule that cannot be applied alike in a way that weakens the
comparison, a needed change under `ontokin/`, or a component beyond this plan goes to the owner
before the affected part is built (DEC-007).

## 14. Version and agreement

| Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-11-29 | First version, before any file of the runner, the inputs or the checks (`63535629`) |
| 3 | 2026-11-29 | Section 5: the provider drives the loop and calls back into the runner (`on_request`, `on_response`, `on_tool_call`), because the owner chose a command-line client (`EXECUTION-CONTRACT.md`), which runs the model's loop itself; section 3.4: the default `limit` of `inspect`, which the inputs worker found the service to require. Appendix A and every other rule are unchanged. Committed before the provider adapter |
| 6 | 2026-11-29 | From review 2 (M7, N12), before any measured attempt: section 11 frees the slot of an attempt interrupted before its `attempt-start` entry; section 12 also denies starting another program and the services that open applications or URLs, and the probes test it. Appendix A's formats are unchanged |
| 5 | 2026-11-29 | From the independent review (review 1, M1 to M6), before any measured attempt: section 12 confines every Blender build (`runner/blender.sb`) and tests the confinement with code that the thread writes; section 4 bounds the `cli` client's start and first call by the wall limit and states what one call can take, with the bound that the ceiling is compared against; section 2 caps the `cli` client's output per call at the attempt's output limit; section 11 records a call in flight at an interruption with unknown usage and names the commands that reconcile or continue an interrupted run. The interpreter is bound. Appendix A's formats are unchanged |
| 4 | 2026-11-29 | From the I4 controls and the requirements audit, before any measured attempt: section 11 says how an interrupted attempt's elapsed time, first submission and repairs are taken and that a call cut off by the interruption has no `tool-result`; section 7 keeps the case labels out of everything a thread receives (the Blender tools name revisions without them) and states that a route's own words "valid" and "invalid" about a program are permitted feedback; section 9 rebuilds every accepted state; section 10 judges every accepted state, reported and not scored; appendix A says that `maxOutputTokens` is the runner's allowance. The task sheet states the limits of the plan in force (`inputs/INPUTS.json` version 2). Records of versions 2 and 3 stay readable; their formats are unchanged |
| 2 | 2026-11-29 | Adds appendix A, the exact formats of the attempt record and its bytes, because the runner writes the record and the checking worker reads it, each without the other's code; section 9 now leaves every authority record to the checks, so that no judgment input is a claim of the runner. No rule of version 1 changes otherwise. Committed before either worker started. |

The inputs worker and the checking worker each state their agreement with this version, or their
objections, before they write; an objection that changes a rule becomes a new version with its
reason.

## Appendix A. Exact formats of the attempt record

All JSON is UTF-8, without duplicate keys, with finite numbers. Times are UTC in the form
`YYYY-MM-DDTHH:MM:SS.ffffffZ`. A digest is 64 lowercase hexadecimal characters.

### A.1 The attempt directory

```text
ATTEMPT_DIR/
  attempt.jsonl        the record (A.2)
  bytes/DIGEST         every byte string that an entry names by digest, written before the entry
  store/               the accepted store: the service's store [OntoKin] or C273's AcceptedStore [Blender]
  workspace/           the thread's workspace (section 12)
  scratch/             builds and other temporary work
  rebuild/             the collector's rebuild workspace and record
```

The record and `bytes/` are what the checks read; `store/` and `workspace/` are kept as evidence.

### A.2 Lines

Each line is `{"seq": N, "time_utc": T, "kind": K, "body": {...}, "prev": D}` with `N` counting from
1, and `D` the SHA-256 of the previous line's bytes without its newline (for line 1, of the empty
string, `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`). Lines are written in
canonical form (`json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)`)
followed by one newline.

### A.3 Bodies

`routeId` is RP's: `ontokin` or `blender_python`. A revision is written in its route's own form:
**[OntoKin]** the service's program revision `sha256:…`; **[Blender]** the store's accepted
revision `CASE-accepted-NNNN` with its source revision `sha256:…`.

| Kind | Body fields |
| --- | --- |
| `attempt-start` | `schema` `"ontokin.c274.attempt-record/1"`; `contractVersion` (2 or later; the version in force); `attemptId` `{protocolVersion, routeId, caseId, repetition}`; `opaqueId` (`att-` and 16 hexadecimal characters); `rerunOf` (null or an opaque identifier); `plan` `{path, sha256, amendment}` (amendment null or `{path, sha256}`); `limits` (the six counted limits of section 4 under RP's names); `model` `{method, provider, configuration, configurationSha256}` (`method` one of `fake`, `api`, `cli`); `inputs` `{taskSheetSha256, requestSection, packSha256, toolDefinitionsSha256, startingFiles}` (`startingFiles` maps each workspace path to its SHA-256); `runner` `{revision, tree, clean}`; `tools` (**[OntoKin]** `{implementation}` as the service reports it; **[Blender]** `{executableSha256, version, dependencyRecordSha256, exporterSettings, sceneSettings}`); `workspace` (a list of `{path, bytes, sha256}`); `start` `{acceptedRevision, sourceRevision, files, artifacts}`, each of `files` and `artifacts` mapping a name to a digest in `bytes/` (**[OntoKin]** `artifacts` stays `{}` until the collector) |
| `model-request` | `call` (from 1); `requestSha256`; `requestBytes`; `messagesSha256` (of the canonical neutral messages sent); `maxOutputTokens` (the runner's allowance for the call: what remains of the output limit; with the `cli` method the client sends the cap of section 2 as its `max_tokens`, and the runner enforces the limit after the call); `timeoutS` |
| `model-response` | `call`; `responseSha256` (null when nothing came back); `status` `ok` or `incident`; `stopReason`; `modelIdentity`; `servingFingerprint`; `usageRaw` (as the method returned it, or null); `usage` (null, or `{input, cachedInput, cacheCreationInput, output, reasoning}`, each an integer or null); `blocks` (a list of `{type: "text", text}` and `{type: "tool_call", id, name, arguments}`); `counters` `{tokens, outputTokens, toolCalls, submissions, elapsedS}` after the call (`tokens` and `outputTokens` null once usage is missing); `incident` (null or `{kind, detail}`) |
| `tool-call` | `call`; `toolCallId`; `name`; `arguments` (exactly as requested); `kind` (`inspection`, `editing`, `validation`, `submission`, `refusal` or `unknown`); `toolCallNumber` (counted from 1 over the attempt); `submissionNumber` (null, or counted from 1); `executed`; `notExecutedReason` (null, `limit:NAME`, or `after-limit` for a call after one a limit refused) |
| `tool-result` | `toolCallId`; `text` (exactly what was sent back); `isError`; `unshortenedSha256`; `unshortenedBytes`; `shortened`; `startedUtc`; `finishedUtc`; `durationS`; `timedOut`; `routeExchanges` (a list of `{operation, requestSha256, responseSha256, status}`, each request and response kept in `bytes/`) |
| `candidate` | `toolCallId`; `submissionNumber`; `candidateId` (null when no candidate was formed); `parentAcceptedRevision`; `files` (path to digest; empty when no candidate was formed); `derivedFrom` (the `seq` of every `tool-call` entry whose execution produced the candidate's bytes: **[OntoKin]** the `edit` call itself; **[Blender]** every executed `edit_file` since the start, and the `submit`); `decision` `{status, reason, acceptedRevisionAfter, routeDiagnostic, diagnostic, decidedBy}` with `status` `accepted`, `rejected` or `unknown`, `reason` one of `route-accepted`, `route-refused`, `build-failed`, `stale-parent`, `no-candidate`, `outcome-unknown`, `routeDiagnostic` the route's own words or null, and `diagnostic` null or C255's form `{code: "incompatible-dimension", expectedDimension: "length", receivedDimension: "mass", mechanism, message}` with `mechanism` `compiler` [OntoKin] or `script_unit_validator` [Blender], filled only when the route's own check refused the candidate with that dimension |
| `accepted` | `acceptedRevision`; `sourceRevision`; `parent` (the accepted revision it replaced); `candidateId`; `files`; `artifacts` (**[OntoKin]** `{}`; **[Blender]** `{"assembly.glb": digest}`) |
| `refusal` | `toolCallId`; `explanation` (exactly as given); `beforeAnySubmission`; `acceptedRevisionAtRefusal` |
| `limit` | `limit` (RP's name); `value`; `observed` |
| `incident` | `kind` (`usage_missing`, `provider_error`, `provider_timeout`, `transport` or `collector`); `detail`; `evidence` |
| `interruption` | `point` (`before-submission`, `during-decision`, `after-decision` or `during-rebuild`); `detail` |
| `reconciliation` | `point`; `found` (what the store holds); `concluded` (in words); `acceptedRevision` |
| `terminal` | `cause` (`model_ended`, `refusal`, `limit`, `incident`, `crash` or `interrupted`); `limit` (null or RP's name); `incidentKind` (null or as in `incident`); `startAcceptedRevision`; `finalAcceptedRevision`; `counters`; `elapsedS`; `firstSubmission` (null, or `{candidateId, status}`); `submissions`; `repairs` |
| `finalization` | `step` and its fields: `delivery` `{acceptedRevision, files, artifacts}` for every accepted revision (**[OntoKin]** `scene.glb` and `scene.semantic.json`; **[Blender]** `assembly.glb`); `candidate-files` `{candidateId, files}` for every candidate; `rebuild` `{acceptedRevision, rule, status, artifacts, recordSha256}`; `incident` `{kind, detail}`; and last `chain-head` `{headSha256, lines}` |

A `tool-call` entry is written before the tool runs, its `tool-result` after it, and a `candidate`
entry after the submission's decision is observed; an `accepted` entry follows each accepted
decision. A record without exactly one `terminal` entry is an unfinished attempt and fails the
checks.

