# C274 workload of an attempt

This record serves TASK-039 (REQ-013). It measures, before anyone decides whether the frozen
limits fit, the tokens of an attempt's requests and the wall time of the exposed operations, on
the chosen method and on the owner's Mac. No completion was requested for a frozen case.

## How the tokens were counted

The subscription offers no counting mechanism that asks for no completion. On 2026-11-29 the
owner chose neutral counting calls. Eight calls (`runner/count_tokens.py`), four for each route,
were made through the adapter exactly as a thread is started: the route's composed system text
and tools, with a neutral message that asks only for the reply OK. Three of the four calls append
one piece each: the workspace listing and starting design, or one representative tool response.
The provider's own usage report (`input_tokens + cache_creation_input_tokens +
cache_read_input_tokens`) is the count, and a piece's count is the difference from the baseline
call. The case requests were never sent; their size is **estimated from bytes** at each route's
measured ratio and labelled so. The counts are of V1's composition; V2 and N1 differ from it only
in the request's value and unit and, on the OntoKin route, in V2's starting design, which is
estimated the same way. The task sheet then stated the frozen limit of 32,000 tokens; version 2
of the inputs states 128,000, one byte more, which changes no figure here materially. Raw counts:
[evidence/workload/COUNTS.json](evidence/workload/COUNTS.json). Each call returned 4 output tokens
and 0 thinking tokens.

| Piece | OntoKin | Blender/Python |
| --- | ---: | ---: |
| Fixed part of every call: system text (working rules and pack), tool definitions and the client's additions, with the neutral message | 6,367 | 4,923 |
| Workspace listing and starting design (the first message without its request) | 902 | 1,124 |
| The case request (about 200 bytes), **estimate from bytes** | about 111 | about 77 |
| **First request of a thread**: the fixed part with the first message; about 50 tokens of the neutral message replaced by the request (estimate) | **about 7,320** | **about 6,090** |
| Representative response: OntoKin `inspect` of the selected length, fields `source` (7,745 bytes) | 3,830 | — |
| Representative response: OntoKin accepted `edit` (shortened to the 12,000-byte bound from about 30 KB) | 7,307 | — |
| Representative response: Blender `read_file route/definitions.py` (9,576 bytes) | — | 3,790 |
| Representative response: Blender `read_file route/build.py` (shortened to the bound) | — | 4,439 |
| Measured ratio, bytes per token | 1.78 | 2.56 |

## Output and reasoning usage

On this method each call's output is the stream's `message_delta` `output_tokens`, and it includes
any thinking (`output_tokens_details.thinking_tokens`). The toy task confirmed this: the per-call
figures sum to the client's own totals, and thinking was 0 tokens on both of its calls. How much a
model will think on the real task cannot be measured without a completion on a frozen case, which
this scope does not request. The sequences below therefore assume **300 output tokens per call**.
That figure is an assumption, labelled as such.

## Plausible sequences against the token limit

RP counts, for every call, its whole input (cached input included once) plus its output, summed
over the attempt. Every call resends the whole conversation. A thread ends only by a reply without
a tool call, which needs one more call after its last tool result.

| Sequence | Calls and their input tokens | Counted total, with 300 output tokens per call | Limit 32,000 |
| --- | --- | ---: | --- |
| OntoKin, shortest workable: `inspect` (source), `edit` (accepted), end | 7,320; 11,450; 19,057 | about **38,700** | **exceeded** by about 6,700 |
| OntoKin, one repair: `inspect`, `edit` rejected (about 1,900), `edit` accepted, end | 7,320; 11,450; 13,650; 21,257 | about **54,900** | exceeded |
| Blender, shortest workable: `edit_file`, `submit`, end | 6,090; 6,410; 6,735 | about **20,100** | fits, margin about 11,900 |
| Blender, reading one definition file first: `read_file definitions.py`, `edit_file`, `submit`, end | 6,090; 10,180; 10,500; 10,825 | about **38,800** | **exceeded** by about 6,800 |
| Blender, reading both supplied files and building: `read_file` ×2, `edit_file`, `build`, `submit`, end | 6,090; 10,180; 14,919; 15,239; 15,839; 16,164 | about **80,200** | exceeded |

Even the shortest workable OntoKin sequence, which no repair could shorten, exceeds the frozen
token limit, because `edit` needs revisions that only an `inspect` gives. On the Blender route, any
reading of the supplied definitions does too. Under the frozen limit, the outcome of most attempts
would be decided by the budget, not by the route.

## Wall time of the exposed operations

Every executed tool call of the 50 control runs at `7a7e5003` (tests of the runner with the fake provider) was timed on the real
components: [evidence/workload/TOOL-DURATIONS.json](evidence/workload/TOOL-DURATIONS.json). The
limit for one tool call is 30 s.

| Route | Operation | Calls | Median | Maximum | Fits, margin |
| --- | --- | ---: | ---: | ---: | --- |
| OntoKin | `inspect` | 9 | 0.21 s | 0.23 s | yes, 29.8 s |
| OntoKin | `edit` (evaluated validation and acceptance) | 21 | 0.54 s | 0.62 s | yes, 29.4 s |
| OntoKin | `read_file` | 37 | under 0.01 s | under 0.01 s | yes |
| Blender | `submit` (staging and the route's build) | 21 | 0.56 s | 0.67 s | yes, 29.3 s |
| Blender | `edit_file`, `read_file` | 51 | under 0.01 s | under 0.01 s | yes |

A second measurement, `runner/workload.py timing`, ran every tool of each route on each case's
starting design three times, without a model
([evidence/workload/TIMING.json](evidence/workload/TIMING.json)). The maxima over its 9 runs per
route were: OntoKin `validate` 0.36 s, `inspect` 0.30 s, `edit` 0.59 s; Blender `build` 0.62 s,
`submit` 0.62 s. `read_file` and `edit_file` were under 0.01 s on both routes. All 48 timed
operations fit the 30-s limit. Setup (the creation of the start at the evaluated
level, the start's build) and the collector run outside the attempt's clock. The wall time of an
attempt (600 s) is then bound by the model's own time, which cannot be measured before a real
thread.

## What this record establishes

- The frozen limit of 32,000 counted tokens does not fit the shortest workable OntoKin sequence on
  this method. It also does not fit any Blender sequence that reads one supplied definition file.
  The limit of one tool call (30 s) fits every exposed operation with a wide margin.
- The fixed part of every call includes the client's own additions (EXECUTION-CONTRACT.md,
  "What a thread actually receives"). It is counted as input, as RP's rule asks.
- Output and thinking per call on the real task are not measured. The 8,000-token output limit is
  neither shown to fit nor shown not to fit.
