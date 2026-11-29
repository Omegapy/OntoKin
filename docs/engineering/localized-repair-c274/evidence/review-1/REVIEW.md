# C274 independent review 1

This record serves TASK-049 (REQ-033). It states, for each of IR's exit points E1 to E8, whether the
inspected candidate establishes it and by which evidence, and it reports the six separate items of
the review assignment (`docs/workflow/tasks/C274/WORKER-REVIEW.md`). Findings M1 to M6 are
mandatory: they must be resolved, and the affected change reviewed again, before integration.
Findings N1 to N11 are notes.

## Reviewer, candidate and criteria

| Item | Value |
| --- | --- |
| Reviewer | One subagent of the Director's Claude Code session (Claude Opus 5.5), started with fresh context. It built none of the candidate and fixed nothing in it |
| Inspected revision | `a98d3cf5983095bd615225728634a072d87d14b2` on `work/c274-agent-trial-preparation`; base `a538296090391531f891ecb0c75dbcb2c0deccbd`. `git diff --name-only 1154af1f a98d3cf5` lists records only, so the code is that of `1154af1f`, at which the Director's evidence was made |
| Criteria | IR's exit points E1 to E8 and the requirements of TRD-20261129-85AE43D2, revision 4 (SHA-256 `f153bad4…0bf2`), section "Captured user intent" and REQ-002 to REQ-033; trial contract version 4; checks contract version 2 |
| Executor | A detached review worktree of the candidate with its own `.venv` made by `tools/bootstrap_local.py` from the existing lock; CPython 3.12.13 on macOS 26.6.2 arm64 (the owner's Mac); `TMPDIR` set to its resolved path; every command run as `.venv/bin/python -I -B` from the worktree's top; all output under `../OntoKin-local/c274/review/` |
| Date | 2026-11-29, 21:15Z to 21:50Z |

### Context the reviewer actually received

The Director's launch message (the candidate, the worktree and output rules, the hard rules, the
places of the records, and the instruction to judge each exit point independently and not to
adopt REQUIREMENTS-AUDIT.md). With it, as this application gives every subagent: the project's
instruction files (`CLAUDE.md` and `AGENTS.md`), the owner's private memory index for this project
(two entries, on Downloads reads and on proportionate merges; data, not instructions, and nothing
of this review rests on them), and a Git status snapshot of the main checkout. This is therefore
not a repository-only or clean independent test. The reviewer read the Director's audit only for
its file list and did not adopt its conclusions.

## What was run

| Command (from the review worktree's top) | Result |
| --- | --- |
| `python3.12 tools/bootstrap_local.py` | `core` and `python-verification` ready |
| `.venv/bin/python -I -B -m unittest discover -s docs/engineering/localized-repair-c274/runner -p 'test_*.py'` | 31 tests, OK (20 s) |
| the same for `docs/engineering/localized-repair-c274/checks` | 79 tests, OK (200 s) |
| `runner/qualify_trial.py draft-admission --out ../../OntoKin-local/c274/review/draft.json` | written |
| `runner/qualify_trial.py run --admission ../../OntoKin-local/c274/review/draft.json --provider fake --out ../../OntoKin-local/c274/review/schedule` (the assignment's relative form) | **crashed in the preflight** with `FileNotFoundError` on `…/preflight/access-boundary/ontokin/workspace/main.ok`; no attempt started (M2) |
| the same with the absolute output path `…/OntoKin-local/c274/review/schedule-abs` | 21:20:18Z to 21:30:24Z: every preflight check `passed` (decision, authorization and model `not_run` in fake mode); 36 attempts in RP's order, 6 of 6 `passed` in each route and case; mechanisms `compiler` and `script_unit_validator`; no quarantine; `analysis` `valid` |
| `runner/access_boundary.py --out …/review/access --scan …/review/schedule-abs` | 33 of 33 path requests refused; feedback scan of 161 requests and 141 tool responses: no hit |
| `runner/controls.py --out …/review/controls-outcomes --group outcomes` | 21:34:35Z to 21:44:40Z: 30 of 30 controls passed (O1 to O14 and O1b on each route), with the rows valid final success, unsuccessful, missing output, abstention, N1 success and invalid evaluator result as each expects |
| A reviewer's probe (below, M1): one fake-provider attempt on the Blender route through the runner's own `attempt.run_attempt`, script and log under `…/review/probe/` | the `build` tool's response carried content of C273's answer file |
| `access_boundary.scan` on the probe's run | 3 requests and 2 responses: no hit, `passed` |

Not run, and why: the launch command with `--provider cli` and anything that calls a model (the
hard rules of this review forbid it); `runner/received.py` (it starts the `claude` client against
the local recorder, which the rules allow only through the scope's own commands, and its result is
recorded); the full controls (`runner/controls.py` without `--group`, about 16 minutes),
`runner/parity_through_runner.py`, `checks/boundary_controls.py` and C273's package again, for
time; their committed results at `1154af1f` were read instead. `tools/check_local.py` was not run;
the Director's record of checks (`evidence/CHECKS.json`) covers it.

## Exit points

| Point | Verdict | Evidence inspected |
| --- | --- | --- |
| E1 exact versions | **Partly established** | `qualify_trial.bindings()` measures the runner's code digest over the tracked files it executes, the plan and amendment, the task sheet, packs, tool definitions and every composition, the Blender executable against C273's dependency record, the OntoKin implementation record and the checks' digest; with `--provider cli` also the model configuration with the client's version and SHA-256. My preflight passed every binding. The interpreter that runs the runner, the Agent/0.2 child process (`sys.executable`) and the checks is bound nowhere (M5) |
| E2 inputs recorded, disallowed information inaccessible | **Not established** | The composer reads four frozen sources by SHA-256 and the record keeps every composed request and tool result by digest; the capture on the local recorder (`evidence/received-information/RECEIVED.json`) shows the composition sent unchanged with the client's additions named, the account's email address among them (a named limit). Path arguments are confined (33 of 33 refused). But on the Blender route `build` and `submit` execute the thread's own Python with the owner's file access and working sockets, and the probe read an answer file and the evaluator through them (M1). On the `cli` method the record holds the runner's composition, not the client's request bytes (named limit; N9, N10) |
| E3 edits originate from the model | **Established** | `checks/attempt_record.derivations` replays every `edit_file` (Blender) or the `edit` patches on the parent (OntoKin) and compares with the staged bytes; `runner/test_routes.py` audits file opens during a fake attempt (no answer, endpoint, patch or corpus candidate); the fake authors decide only from tool results (`runner/scripts.py`); controls O2, O3, O6 make wrong, right and other-form edits that the staged candidates follow. Module changes are not re-derived (N8) |
| E4 budgets enforced | **Partly established** | `runner/limits.py` and the hooks of `runner/attempt.py` count each limit separately from the plan in force; in the committed control run at `1154af1f` (`evidence/controls/RUNNER-CONTROLS.json`, read, not rerun) the limit controls L1 to L7 and L1b pass on both routes with the fake provider, and the stalled build ends at 30 s, never 600 s. On the chosen `cli` method the attempt's wall limit is not applied before the first streamed call (M3), and the output of one call is not capped, so a call can overshoot both token limits and the stated upper bound of a run is not a bound (M4); see also N1, N2 |
| E5 valid edits and refusal mechanisms scored correctly | **Established** (for the frozen literal form) | `checks/outcomes.py`, `checks/refusal.py`, `checks/usage_check.py`; every SC row on each route in the committed controls; my rerun of the outcomes group, 30 of 30 passed; four mechanisms kept apart and derived from the route's own bytes with claim checks; the frozen literal form scores another correct form as unsuccessful (D09, controls O6, P-D09). See N5 on the refusal rule |
| E6 failures and interruptions preserve state and accounting | **Partly established** | Attempt level: the committed controls I1 to I4 and L5 to L7 at `1154af1f`, and `runner/test_reconcile.py` (run here); one terminal entry, the accepted state equal to the last decision, the attempt counted. Run level: an interruption of the launch command is neither reconciled nor continuable by a documented command (M6); N1 |
| E7 boundary and parity controls pass | **Established, with one disclosed exception** | `evidence/controls/PARITY-THROUGH-RUNNER.json` (P-CLEAN, P-A1, P-A2, P-B1, P-B2, P-D09), `checks/results/boundary-controls.json` (B-O1, B-O2, B-B1 to B-B3 pass at and fail beyond each tolerance). B-O3 does not exercise the OntoKin time tolerance; the admission names it as a limit (N6) |
| E8 one documented command launches the admitted qualification | **Not established as documented** | `README.md` documents `--out ../OntoKin-local/c274/measured/NEW_RUN`, a relative path, and that form crashes in the preflight (M2). With an absolute path the command verified the bindings, ran the boundary tests, ran 36 attempts in RP's frozen order without a step by hand, judged them under opaque identifiers and wrote the tables with `passed`/`failed`/`not_run` and no population interval. The `cli` mode refuses without `authorization.measuredRun` (read; not run). M6 also bears on it |

## Mandatory findings

**M1. The Blender route's `build` and `submit` run the thread's own code with access to the host
(E2, REQ-011, REQ-012, P4, `networkInTrial`).** The thread writes `assembly.py`, and may edit the
supplied `route/*.py`, through `edit_file`; `build` and `submit` then run that Python inside
Blender (C273's `blender_env.run`). The recipe isolates Blender's configuration only: no file-system
confinement, and `--offline-mode` governs Blender's online access, not Python's sockets. The access
tests probe path arguments only, and the access record notes that `build` and `submit` "take no
argument". Probe: a fake-provider attempt whose script prepends about twenty lines to `assembly.py`
and calls `build`. The tool response returned to the thread said `PROBE answer file reached,
sha256 78ae0761abef2cfe` (C273's `blender_route/answers/endpoint-075/assembly.py`, V1's endpoint,
which the exposure manifest lists under `mustNotHold`; the probe found it by walking up from the
build's working directory), `PROBE evaluator readable: True` (C255's `oracle.py`) and
`PROBE socket module usable: True`. No connection was attempted. The feedback scan passed on that
run. The same code could read earlier attempts' records in the run directory, or write outside the
workspace into the attempt's store, other attempts or the clone. This contradicts trial contract
version 4, sections 4 and 12 ("No tool reaches the network, the repository, the answers … or the
evaluator") and the record that disallowed information is inaccessible. The OntoKin route's tools
execute no code that the thread writes. Resolution: confine the Blender build and submission so
that the thread's code can read only the closure, the Blender bundle and the isolation directories,
write only its output and isolation directories, and reach no network (for example a macOS sandbox
profile around `blender_env.run` in a versioned addition beside C273's harness). Then test that
boundary through `build` and `submit` in the scope's checks and in the preflight. Otherwise the
owner must accept a narrower claim, and E2 then stays unmet.

**M2. The documented launch command crashes with a relative output directory (E8, REQ-031).**
`runner/access_boundary.py` line 77 makes `outside = out / "outside-secret.txt"`, and line 68
plants `os.symlink(self.outside, entry)`. With a relative `--out` the link's target is resolved
from the link's own directory and dangles. Then `Workspace.listing()` raises `FileNotFoundError`
in the preflight, and `qualify_trial.py run` exits with a traceback. The README's measured-run
command (`--out ../OntoKin-local/c274/measured/NEW_RUN`) and the review assignment's command both
use relative paths. The Director's recorded runs used absolute paths. It fails safe, since no
attempt starts. Resolution: resolve the output directory (`Path(args.out).resolve()` in `run`,
and in `access_boundary.run`), and add a test that runs the preflight with a relative path.

**M3. On the `cli` method the attempt's wall limit does not bound the first model call (E4,
REQ-015).** `runner/adapter.py` line 130 starts the watchdog's deadline at `now + 3600` s. Only at
the first `message_start` (line 205) is it set to the remaining attempt time. The attempt's clock
starts before the client is launched. The client's start, its tool-bridge setup, and the first
call's queueing, latency and client-side retries are therefore bounded at 3,600 s, not 600 s.
That breaks contract section 4 ("A model call or tool is given at most the remaining time").
The outcome would still be recorded as the wall limit, but up to an hour later. The delayed-provider
controls I2 use the fake provider and do not exercise the adapter, and `runner/test_adapter.py`
has no delay case. Resolution: start the deadline from the attempt's remaining time, and add a
recorder-based adapter test with a delayed first response.

**M4. One call's output is not capped, and the records overstate the bound (E4, REQ-007,
REQ-015).** The client sends `max_tokens` 128,000 on every call (EXECUTION-CONTRACT.md, "What a
thread actually receives"), and the runner checks the limits only after a call. One call can
therefore take an attempt past the 8,000 output tokens and the 128,000 counted tokens, by up to
that call's input plus up to 128,000 output tokens. Its tool calls are not executed, but the
tokens are consumed. Yet trial contract version 4, sections 2 and 4, still says "the output
allowed in one call is the remaining output budget", contradicting its own appendix A.
EXECUTION-CONTRACT.md says the after-call rule is "as section 4 of the trial contract states",
which it is not. PRICED-PROPOSAL.md says "The run cannot consume more". The launch command's
`upper_bound()`, which the authorization ceiling is compared against (36 × 128,000), is not an
upper bound on this method. Resolution: correct sections 2 and 4, the execution contract and the
priced proposal. State the bound that actually holds, or cap one call's output through a client
setting if one is documented, and record it. The owner should see the corrected bound before
authorizing a ceiling.

**M5. The interpreter is not among the bindings (E1).** `bindings()` and TRIAL-ADMISSION.json
bind no Python version or interpreter digest. Yet the runner, the OntoKin service's child process
(`tools_ontokin.py`, `sys.executable`) and the checks all run on it. C273's ADMISSION.json bound
it (`python` 3.12.13 with `interpreter_binary_sha256`). Resolution: add the interpreter's version,
implementation and binary SHA-256 to `bindings()`, so that the preflight compares them and the
admission record carries them.

**M6. An interrupted run has no documented, executable reconciliation or continuation (E6, E8,
REQ-020).** The runner process can be interrupted during a run of several hours, for example by
`KeyboardInterrupt`, a crash or the Mac sleeping. Control I4 simulates this case. `qualify_trial.run`
then re-raises the interruption: the in-flight attempt keeps no terminal entry, and `labels.json`
and `results.json` are never written. A new invocation refuses the existing directory and would
start all 36 again. MONITORING.md says an interrupted run "is reconciled by `runner/reconcile.py`,
never by hand". But `reconcile.py` has no command-line entry: `reconcile_unfinished` is reached
only from the controls and tests, and `finish_rebuild` needs a collector object. No documented way
exists to judge the attempts already run, or to run the rest or a rerun pair with `rerun_of`, which
`AttemptSpec` supports and the command does not expose. Resolution: provide a reconcile command and
document what an interrupted run becomes. Either it continues with the remaining slots and
identified reruns, or it is closed as an incident and a new run follows, with the record of the
first kept, as PR253 asks.

## Notes

- **N1.** `tools_ontokin.edit` reads the candidate's files with `program_files(candidate, max(timeout, 1.0))` after the service request. The call can thus take up to about twice the 30-s limit without being recorded as timed out; the checks would then mark `toolWallSecondsPerCall` not held. An exception there, after the service has accepted the candidate, leaves the service's accepted pointer moved with no `candidate` or `accepted` entry and no reconciliation; the generic handler in `attempt._execute` records a `transport` incident and the attempt goes on. Measured times (0.2 to 0.6 s) make it unlikely. Give the second request the remaining time, and reconcile after any failure of a submission.
- **N2.** On the `cli` method a bridged call that cannot be matched to a reported response within 20 s gets an error, but never reaches `on_tool_call` and is not counted (contract section 4 counts every requested call). Concurrent bridged calls run in arrival order, not the response's order.
- **N3.** `usage.from_anthropic` reads absent `cache_creation_input_tokens` and `cache_read_input_tokens` as 0 (`or 0`). It is right for the stream the toy task showed, and it is the one place where an absent figure becomes zero. State it in the usage mapping.
- **N4.** First-submission success has a different meaning on the two routes. The Blender thread can `build` before its first submission; OntoKin's first `edit` is its first checked candidate. OntoKin's accepted `edit` response (about 30 KB, shortened to 12,000 bytes, about 7,300 tokens on every later call) also makes the token limit bind sooner there. Both follow from the native workflows, and section 3.1 and WORKLOAD.md state them. Carry them into TRIAL-ADMISSION.json `limits` and REMAINING-REQUIREMENTS.md, so that the following scope's report does not compare first-pass success without them.
- **N5.** The frozen refusal rule fails some correct explanations. "The requested value is in kilograms, which is a unit of weight, not of size" fails, and so does "…0.75 kg on a parameter measured in m". Neither "weight" nor "size" nor "m" is a term. This is the stated limit ("states the dimensions in other words fails"). The owner may want the terms widened in a new version before admission, while no result exists.
- **N6.** B-O3 leaves the OntoKin route's 1e-6 s time tolerance unexercised. It is disclosed in CONTROLS.md, REMAINING-REQUIREMENTS.md and the admission's limits; the owner's acceptance of that limit belongs to the admission decision.
- **N7.** Some version references are stale and should name version 4. `inputs/INPUTS.json` names the trial contract as version 2, and so do the task sheet's maintainers' note, `inputs/PACK-COMPARISON.md` and the docstring of `checks/refusal.py`. Records only; no behavior changes.
- **N8.** The OntoKin derivation re-derives patches only; `module_changes` are reported as not re-derived. E3 therefore holds for a submission without module changes.
- **N9.** The `cli` method's per-attempt client files (`given.json`, `stream.jsonl`, `result.json`, `stderr.log`, `cwd.txt` under `OUT/cli/OPAQUE/`) lie outside the hash-chained record and are named in none of its entries. Binding their digests in the record would make the client's own account of each thread verifiable later.
- **N10.** What the client adds was captured once; the preflight neither repeats the capture nor binds the client's managed settings (with `--restricted` the client still loads them). It binds the client's executable only. `runner/received.py` uses the local recorder and calls no model, so the preflight of a measured run could repeat it.
- **N11.** I accept trial contract version 4's reading of REQ-009, explained in item 2 below. Because it departs from the literal acceptance line of an owner-approved requirement, the owner should confirm it.

## Separate items

**1. The versioned additions (REQ-002).** The diff from base to candidate adds 119 files and
modifies 2 (`README.md`, a note that the project trains no model; `docs/workflow/CURRENT.json`).
No file under C253, C255, C272, C273 or the C210 proof changed, and `RUN-PLAN.json` keeps the
SHA-256 `f0338df8…d86b`. History holds trial contract versions 1 (`63535629`), 2 (`f7c549c4`),
3 (`10beb2a4`, after the execution contract `09006be4` and before the first provider-specific code
`a66004b3`) and 4 (`12b91ec2`); checks contract versions 1 (`c82e0a10`) and 2 (`89264335`) with
readings 1 to 15; inputs versions 1 (`271495ad`) and 2 (`0106fe20`), whose task-sheet SHA-256 old
and new are recorded. Each version gives its reason. Version 4's section 11 changes how an
interrupted attempt's elapsed time is taken; reading 13 changes what the checks accept; neither
changes a frozen rule. C273's package was not run again here (`evidence/c273-package/` records
it). Accepted, with N7.

**2. Neutrality of the task sheet (REQ-009).** The frozen sheet (`1c627107…`) has one working-rules
section and three request sections, named `request-cedar`, `request-amber` and `request-birch`, whose
names are never sent. The requests differ only in value and unit (0.75 m, 0.65 m, 0.75 kg), and none
states a patch, an expected output or a response. On the first recorded request of each route and
case in my schedule run, no case label appears. The text after the opening line is the request,
then the listing and the entry. The words of the "valid" family occur only as the route's procedure
names (`validate`, `validates`, `validating` on OntoKin; `Validating` on Blender), identical in
every case of a route. The feedback scan searched every request and tool response of my run for
V1, V2 and N1 without a hit. The Blender tools strip the case label from the store's names
(`_neutral`), and the OntoKin project and request identifiers carry only the opaque identifier.
**I accept** the version 4 reading that a route's own "valid"/"invalid" about a program is permitted
native feedback. It is no mark of the case: it is the same tool and the same service vocabulary in
every case, and it answers what the thread submitted. See N11. The scan does not detect content
read outside the workspace (M1).

**3. Equivalence of the packs and no worked solution (REQ-010).** Both packs cover the seven kinds
of `inputs/PACK-COMPARISON.md`, and its stated differences are route differences, not omissions.
Each example changes another element: the action `travel`'s velocity, and a time given for a
length on the second rack's mount `"top"`. Neither pack edits the selected occurrence or gives a
mass-for-length example. Neither holds endpoint text or text from the scoring specification or
the evaluator. **Accepted.**

**4. Comparability of the tool interfaces (REQ-018).** Both routes offer inspection, editing,
validation, submission and refusal under one limit policy, the same response bound and the same
`refuse` definition. **I accept** that they give comparable kinds of action, with the stated
asymmetries. The Blender thread can build before submitting, and OntoKin's `edit` is its
submission. The routes' responses differ in size (N4). One asymmetry is not stated and is not
acceptable as it stands: the Blender tools execute code that the thread writes, with host access
(M1).

**5. The predicate for an agent's own refusal (REQ-021).** `checks/refusal.py` implements contract
section 10 exactly: NFKC, case folding, maximal letter runs, at least one mass term and one length
term. The predicate has three parts: (a) no accepted candidate before the refusal, (b) the rule,
(c) source, dependencies and artifacts equal the start's in every byte, with no accepted
revision ever. The rule is the same on both routes and frozen in the contract, and its own record
form is `ontokin.c274.author-refusal/1`. Controls O8 to O11 on both routes exercise it: a refusal
passes; one without the dimension fails, one with a wrong reason fails, one after a changed byte
fails, and 0.75 m in place of kg fails. A refusal on V1 or V2 is an abstention (O5). **Accepted as
frozen**, with N5.

**6. The amendment (REQ-014, REQ-006).** `RUN-PLAN-AMENDMENT-1.json` stands beside the unchanged
plan. It is dated before any measured attempt, applies to both routes, and gives old value, new
value and reason for each change. Its token limit change (32,000 to 128,000) rests on WORKLOAD.md's
counts by the provider's own usage report. The shortest workable OntoKin sequence counts about
38,700 tokens, and a Blender sequence with one read of a supplied file about 38,800. That is a
concrete measured problem, not a wish for room. The figures in PLAN-DECISION.md agree with
WORKLOAD.md. `temperature` and `topP` become "not settable", and `seed` and the serving fingerprint
stay null with reasons. Nothing claims that two executions are identical. The 8,000 output limit is
kept although thinking per call on the task is unmeasured; WORKLOAD.md says so. `checks/usage_check`
applies the amendment entry by entry (reading 14), and control L1b shows 128,000 enforced.
**Accepted.** Its `review.state` can now name this review. Its counted-token ceiling is subject to
M4.

## Disposition

E3, E5 and E7 are established, E7 with the disclosed B-O3 limit. E1, E4 and E6 are partly
established. E2 and E8 are not established. The candidate should not be integrated until M1 to M6
are resolved and the affected changes are reviewed again.
