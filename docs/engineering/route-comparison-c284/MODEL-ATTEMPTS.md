# C284 model attempts: the record before the first attempt

TASK-020; REQ-006, REQ-013, REQ-019, REQ-020. Written and committed before the first practice attempt. It states what
the owner authorized, what the runner will run, how much may be run and what happens to each
attempt, whatever its end. The ledger is `evidence/LEDGER.json`, and the account of the attempts will
be `ATTEMPTS.md` (TASK-021).

## The owner's authorization

On 2026-12-05 (America/Denver), answered at 02:08:11Z on 2026-12-06, the owner chose "Authorize
(Recommended)" for this offer (`OWNER-DECISIONS.md`):

> "C284 practice attempts (DEC-014): authorize claude-opus-5-5 at effort medium through headless
> Claude Code 2.1.332 on your subscription (your cost), each route's tools as the only tool source, no
> API key, with 30 practice attempts (20 planned = each of 10 practice cases once per route; 4 for the
> closing reviewer; 6 contingency, used only when an attempt fails, is interrupted or hits a ceiling,
> or after a runner/route repair, every attempt kept). Ceilings, same on both routes: construction
> 900 s / 50 calls / 25k output / 1.6M cache-read tokens; other kinds 600 s / 30 calls / 15k output /
> 1.0M cache-read. Nothing of an earlier scope's allowance counted."

It permits practice cases only. Each attempt may start only once the manifest, the scorer's test
record and the first part of the decision rule are committed, and once the case's scripted reference
has passed on both routes.

## The configuration, as observed

| Item | Value | Where it is checked |
| --- | --- | --- |
| Client | Claude Code, headless (`claude -p`), version **2.1.332** | the runner refuses any other version |
| Model and effort | `claude-opus-5-5`, effort `medium` | the runner's command (`--model`, `--effort`); the client's init event, recorded in each attempt |
| Login | the owner's subscription; **no API key is read or set** | the runner's environment holds no key |
| Tools | the route's MCP server only (`--tools ""`, `--strict-mcp-config`, one server named `design`) | the init event's tools and servers; any other is listed in the attempt record |
| Output cap of one call | the attempt's output limit (`CLAUDE_CODE_MAX_OUTPUT_TOKENS`): 25,000 for a construction, 15,000 otherwise | the runner's environment (`given.json`, `output_cap_per_call`); seen as `max_tokens` on every captured request (RECEIVED.md) |
| Settings that the scope cannot control | the client's additions, thinking, sampling and the account's email address in a system reminder | RECEIVED.md lists each; none is given a value |

## The allowance

| Use | Attempts |
| --- | ---: |
| Planned: each of the 10 practice cases once on each route | 20 |
| The closing reviewer (TASK-030) | 4 |
| Contingency | 6 |
| **Authorized** | **30** |

A contingency attempt is used only to repeat a case after an attempt that failed, was interrupted or
reached a ceiling, or after a repair of the runner or a route. Nothing of an earlier scope's allowance
counts here. The ledger counts every started attempt against the allowance, and no attempt starts
beyond it.

## The ceilings of one attempt

The same on both routes (PROTOCOL.md section 6):

| Limit | Construction | Other kinds | How it is held |
| --- | ---: | ---: | --- |
| Wall time | 900 s | 600 s | enforced by the runner |
| Tool calls | 50 | 30 | enforced by the runner |
| Output tokens | 25,000 | 15,000 | each call capped by the client; the sum checked afterwards |
| Cache-read tokens | 1,600,000 | 1,000,000 | checked afterwards |

## The rule for every attempt

- **Every started attempt is kept and counted**, whatever its end: finished by the model
  (`model_ended`), stopped at the time or tool-call limit (`time_limit`, `tool_call_limit`), over a
  token ceiling (`ceiling_exceeded`), ended by a client error (`client_error`), or by a fault of the
  runner after the client started (`runner_error`). The runner records the end in
  `ATTEMPT-RECORD.json` (PROTOCOL section 9). None is discarded or replaced. A repeated case is a new
  attempt with a new number.
- **Each attempt is scored** by the scorer (`c284-scorer/1`) from its accepted states and its calls.
  The runner writes the verdicts beside the attempt's record (`VERDICTS.json`), with whether the
  attempt succeeded: every verdict of its task passes and it ended within every ceiling
  (DECISION-RULE.md section 2). A fault of the scorer is recorded there and the attempt counts as
  unsuccessful. The verdicts enter the account.
- **Each attempt's directory** lies under `../OntoKin-local/c284/attempts/`, and the runner copies it
  into a second, new directory on the Mac's internal disk (`OntoKin-c284-attempt-records`, apart from
  earlier scopes' copies), comparing the SHA-256 of every file of both copies.
- **A launch that the runner refuses** (a version, a model, an input or a limit that differs) starts no
  client and is no attempt. It is recorded in the ledger and stops the attempts until the cause is
  fixed, or until the owner decides when the cause is a configuration that differs from the authorized
  one.
- **An interruption by the host** (the session or the machine) ends the attempt. It is recorded as
  interrupted and counts as unsuccessful.
- **Before each run of attempts** the owner is told in a message of its own, and the notice's time is
  recorded in `evidence/NOTICES.json`.

## The order

The practice cases run in the manifest's order (WB-P1 to WB-P5, then LP-P1 to LP-P5). The route that
goes first alternates from case to case, starting with the OntoKin route on WB-P1 (PROTOCOL.md section
10).

## What came before this record

| Record | Commit | Last changed |
| --- | --- | --- |
| The manifest, with the scored variants' SHA-256 (`MANIFEST.json`) | `6f47e257` | in that commit |
| The first part of the decision rule (`DECISION-RULE.md`) | `88cc5169` | in that commit |
| The scorer's test record (`evidence/SCORER-TESTS.json`) | `814396f6` | in that commit |
| The scripted references of every task, passed on both routes (`evidence/REFERENCES.json`) | `431564c1` | in that commit |
| The runner with the per-call output cap, PROTOCOL section 9's ends and the verdicts (`runner/run_attempt.py`) | `0b18aabc` | in that commit |
| What a thread receives, captured with that runner (`RECEIVED.md`, `evidence/RECEIVED.json`) | `1fe70670` | in that commit |

Each is an ancestor of this record's own commit (`git merge-base --is-ancestor`), and none has changed
since. LEDGER.json repeats the order. The practice attempts may therefore start: the manifest, the
scorer's test record and the first part of the decision rule are committed, and every practice case's
scripted reference has passed on both routes.

## The dry runs

The documented command of an attempt, with `--dry-run`, on WB-P1 on each route, at `1fe70670` with no
tracked change:

```bash
TMPDIR=… .venv/bin/python -B docs/engineering/route-comparison-c284/runner/run_attempt.py --task WB-P1 --route ontokin --output-dir ../OntoKin-local/c284/dry-runs-2/WB-P1-ontokin --dry-run
```

and the same with `--route blender`. Each exited 0 and wrote only what the runner prepares: `given.json`,
`mcp.json`, `session-code.txt` and the route's starting store (`store` on the OntoKin route, `attempt` on the
Blender/Python route). **No client was started**: neither directory holds a stream, a standard error, a call
record or an attempt record. Each `given.json` names client 2.1.332, model `claude-opus-5-5`, effort `medium`,
the construction's limits (900 s, 50 tool calls, 25,000 output and 1,600,000 cache-read tokens), an output cap
of 25,000 per call, and the environment's names (the five switches of C283, `CLAUDE_CODE_MAX_OUTPUT_TOKENS`,
`HOME`, `LANG`, `LOGNAME`, `PATH`, `TMPDIR` and `USER`; no key).

An attempt adds `--second-copy` and drops `--dry-run`:

```bash
TMPDIR=… .venv/bin/python -B docs/engineering/route-comparison-c284/runner/run_attempt.py --task WB-P1 --route ontokin --output-dir ../OntoKin-local/c284/attempts/P01-WB-P1-ontokin --second-copy <internal disk>/OntoKin-c284-attempt-records/P01-WB-P1-ontokin
```

Practice attempts are numbered `P01` onwards in the order they start.
