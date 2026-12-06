# The cost breakdown of C285: specification

TASK-008, REQ-009. This file fixes before the first measured attempt what the breakdown of an attempt's effort
contains. The script is [checks/breakdown.py](checks/breakdown.py), and its test on C284's 20 practice attempts is
[evidence/BREAKDOWN-PRACTICE.json](evidence/BREAKDOWN-PRACTICE.json).

The breakdown is a description. It decides no outcome, enters no judgement of the frozen rule
([DECISION-RULE.md](../route-comparison-c284/DECISION-RULE.md)) and is no input of the frozen analysis. A figure over
this selected subset of tasks is no cost-benefit claim on its own.

## What it reads

For each attempt, three files that the frozen runner writes:

- `stream.jsonl`: the client's events, with the usage that the client reports for each model request;
- `calls.json`: the runner's list of tool calls, each with its tool, its result and the client's error mark;
- `ATTEMPT-RECORD.json`: the attempt's task, route, kind of task, end and counted tokens.

After the run it reads every attempt that the ledger lists with use `measured` (`--ledger`, `--attempts`). An
attempt that started without a record is not in that list: the report names it apart, with no breakdown.

## The quantities

| Quantity | Definition | Measured or estimate |
| --- | --- | --- |
| Model requests | The number of distinct message identifiers among the stream's `assistant` events. The client writes one event for each block of a message; all of them carry the same identifier. | Measured: the client's stream |
| Context at a request | The sum of `input_tokens`, `cache_creation_input_tokens` and `cache_read_input_tokens` in the usage that the client reports for that request (the first event of its identifier). The script counts events of one request whose fields differ; on the practice attempts there were none. | Measured: the client's usage report for each request |
| Context at the first request, at the last request | The context of the first and of the last request in the stream's order. | Measured |
| Tool calls | The number of entries of `calls.json` (every `tool_use` block of the stream). | Measured: the client's stream, as the runner lists it |
| Tool calls by kind | Each call counted under its tool's kind of action (the table below). A tool that is not in the table counts as `other`. | Measured |
| Calls that read | Calls of the kinds reference, inspection, looking and artifacts. | Measured |
| Calls that change or submit the design | Calls of the kinds editing, checking without accepting, submission and cancelling. The one checking tool, the Blender/Python route's `build`, is here, as in LR's table. | Measured |
| Refusals | On the OntoKin route, a call whose result has `"outcome": "refused"` (a refused edit, which accepts nothing). On the Blender/Python route, a call that the client marks as an error and whose result carries `C273-REFUSAL` (the build refused the design). | Measured |
| Errors | Every other call that the client marks as an error, counted by the `error.code` of its result where it has one (`unspecified` otherwise). | Measured |
| Counted tokens | The attempt record's figure: input (uncached, cache creation and cache read, each once) and output, from the client's usage report at the end of the attempt (C284 PROTOCOL section 7). | Measured |

The script computes no figure from differences between calls. If the report gives one, for example the growth of the
context from the first to the last request, it labels it as an estimate and states that it is the difference of two
measured contexts.

For a set of attempts it gives the sums of model requests, tool calls, calls that read, calls that change or submit,
refusals, errors and counted tokens; the calls by kind and the errors by code; and the medians of the context at the
first and at the last request, of model requests, of tool calls and of counted tokens. It gives them by route and by
route and kind of task.

## The kind of every tool

From C284's [PROTOCOL.md](../route-comparison-c284/PROTOCOL.md) section 2, the kinds of action (DEC-011). The tools
are those that the frozen runner offers on each route (`allowed_tools` of an attempt's `given.json`).

| Tool | OntoKin route | Blender/Python route | Group |
| --- | --- | --- | --- |
| `card` | reference | reference | read |
| `help` | reference | reference | read |
| `state` | inspection | inspection | read |
| `discover` | inspection | (not offered) | read |
| `inspect` | inspection | (not offered) | read |
| `changes` | inspection | (not offered) | read |
| `reconcile` | inspection | (not offered) | read |
| `read` | (not offered) | inspection | read |
| `preview` | looking | looking | read |
| `artifact` | artifacts | (not offered) | read |
| `edit` | editing | editing | change or submit |
| `instantiate` | editing | (not offered) | change or submit |
| `replace` | editing | (not offered) | change or submit |
| `write` | (not offered) | editing | change or submit |
| `build` | (not offered) | checking without accepting | change or submit |
| `submit` | (not offered) | submission | change or submit |
| `cancel` | cancelling | (not offered) | change or submit |

Four tools were never called in the practice attempts and are placed here before any measured attempt: `changes`,
`reconcile` and `artifact` with the calls that read, `cancel` with the calls that change or submit. On the OntoKin
route an accepted edit is its own submission (PROTOCOL section 2), so its editing calls are also its submissions.

## The test on the practice attempts

On C284's 20 practice attempts (P01 to P20, outside Git), the script gives LR's figures as REQ-009 states them:

| Over ten attempts per route | OntoKin | Blender/Python |
| --- | ---: | ---: |
| Model requests | 128 | 39 |
| Tool calls | 152 | 51 |
| Calls that read | 124 | 27 |
| Calls that change or submit the design | 28 | 24 |
| Context at the first request, median tokens | 4,525 | 2,124.5 |
| Context at the last request, median tokens | 20,637 | 5,255.5 |

It also gives 7 refusals on the OntoKin route, in 5 attempts, and 2 on the Blender/Python route, and 14 errors on the
OntoKin route (9 `result_too_large`, 3 `invalid_arguments`, 2 `service_error`) and none on the Blender/Python route.
These are practice attempts, not measurement.
