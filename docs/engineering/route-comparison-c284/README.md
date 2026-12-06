# C284: a runnable comparison with direct Blender/Python on unfamiliar assemblies

PLAN-20261206-F7AFD82A (TRD-20261205-8DCFA7C1). This scope prepares and freezes a comparison of OntoKin's concise
authoring interface (`ontokin.author/0.2`) with direct Blender/Python on two assemblies that neither route had
seen: a **workbench** and a **lamp post**. Each assembly has five practice cases and five reserved scored variants,
one of each kind: construction, local edit, dependent change, replacement and recovery. The measured pilot is a task
of its own. No measured attempt is made here, and no scored variant is given to a model.

## Where things are

| What | Where |
| --- | --- |
| The protocol, its applicability and the decision rule | `PROTOCOL.md`, `APPLICABILITY.md`, `DECISION-RULE.md`, `ANALYSIS-SPEC.md` |
| The selection of the assemblies and the familiarity search | `SELECTION.md`, `FAMILIARITY.md` |
| The specifications, apart from either route, and the expected geometry | `assemblies/<assembly>/SPEC.md`, `assemblies/geometry.py` |
| The tasks: statements, declarations and the manifest | `assemblies/<assembly>/tasks/{practice,reserved}/<ID>/`, `tasks/SYSTEM.md`, `MANIFEST.json` |
| The OntoKin route: the prepared projects, starting states and scripted references | `examples/authoring/{workbench,lamp-post}`, `routes/ontokin/` |
| The Blender/Python route: parts, designs, build, server and reference | `routes/blender/` |
| How each route was prepared, and its repairs | `ROUTE-PREPARATION.md`, `REPAIRS.md` |
| The equivalence of the routes | `REFERENCE-COMPARISON.md`, `checks/start_states.py`, `checks/worked_solutions.py` |
| The runner | `runner/run_attempt.py`, with its tests in `runner/test_run_attempt.py` |
| The access boundary and what a thread receives | `runner/test_boundary.py`, `runner/received.py`, `RECEIVED.md` |
| The record before the first attempt, and the ledger of attempts | `MODEL-ATTEMPTS.md`, `evidence/LEDGER.json` |
| The practice attempts and their account | `ATTEMPTS.md`, `evidence/ATTEMPTS.json`, `checks/account.py` |
| The workload, the limits of a measured attempt and the pilot's plan | `WORKLOAD.md`, `evidence/WORKLOAD.json`, `PILOT-PLAN.json`, `checks/workload.py` |
| The analysis specification and its script | `ANALYSIS-SPEC.md`, `analysis/analyze.py`, `analysis/stats.py`, `analysis/test_analyze.py`; practice output `evidence/ANALYSIS-PRACTICE.json` |
| The freeze and its check | `FREEZE.json`, `FREEZE-CHANGES.json`, `checks/freeze.py`, `evidence/FREEZE-CHECK.json` |
| The admission record and its check | `ADMISSION.json`, `checks/admission.py`, `evidence/ADMISSION-CHECK.json` |
| Preservation at the candidate and the kept outputs | `evidence/PRESERVATION.json`, `evidence/OUTPUTS.json`, `records/candidate.py` |
| The order, reservation, archive and claim-search records named by the requirements map, and the account by REQ-020 | `evidence/ORDER.json`, `evidence/RESERVATION.json`, `evidence/ARCHIVE.json`, `evidence/CLAIM-SEARCH.json`, `records/closing.py`, `ACCOUNT.md` |
| The checks and the requirements audit | `evidence/CHECKS.json`, `records/checks.py`, `REQUIREMENTS-AUDIT.md`, `records/audit.py` |
| The report, the separate closing review and the answer to it | `REPORT.md`, `evidence/review/REVIEW.md`, `REVIEW-RESULTS.json`, `RESPONSE.md`, `REVIEW-2.md`, `REVIEW-2-RESULTS.json` |
| The decision: readiness for the measured pilot, and the proposal for it | `DECISION.md` |
| The scorer and its GLB reader | `scorer/scorer.py`, `scorer/glb_reader.py`; their unit tests `scorer/test_scorer.py`; the named practice examples `scorer/practice-examples/EXAMPLES.json` and their scripted client `scorer/practice_examples.py` |
| The scripted references of all tasks on both routes | `references/run_references.py`; record `evidence/REFERENCES.json`; the results lie outside every checkout |
| The limits measured during preparation | `checks/measures.py`; record `evidence/MEASURES.json`; account `MEASURES.md` |
| The records: owner decisions, effort, reuse, notices and evidence | `OWNER-DECISIONS.md`, `EFFORT.md`, `REUSE.md`, `evidence/` |

## The runner: one command for both routes

```bash
.venv/bin/python -B docs/engineering/route-comparison-c284/runner/run_attempt.py --task WB-P2 --route ontokin --output-dir ../OntoKin-local/c284/attempts/P01-WB-P2-ontokin --second-copy "$INTERNAL_DISK_DIR/OntoKin-c284-attempt-records/P01-WB-P2-ontokin"
```

`--route blender` runs the same task on the Blender/Python route. The same command, client, model and effort serve
both routes. Before it starts the client, the runner checks:

- the system text and the task statement against `MANIFEST.json`;
- the starting source against `evidence/START-STATES.json`;
- the OntoKin interface's served hash against the frozen one;
- the client's version against the authorized one;
- with `--measured`, every identity it records against `FREEZE.json`.

It refuses a scored variant unless the attempt is `--measured`. The output directory, and the directory of the
second copy, must be new and lie outside every checkout.

**The limits.** A construction attempt has 900 s and 50 tool calls. Every other kind has 600 s and 30 tool calls.
The token ceilings are checked afterwards: 25,000 output and 1,600,000 cache-read tokens for a construction, 15,000
and 1,000,000 for the other kinds. Each of the client's calls is capped at the attempt's output limit
(`CLAUDE_CODE_MAX_OUTPUT_TOKENS`). A lower limit may be given with `--time-limit` and `--tool-call-limit`, never a
higher one.

**What it writes.** In the output directory:

| File | What it holds |
| --- | --- |
| `given.json` | everything sent |
| `stream.jsonl` | the client's events |
| `server.log` | the route's server log |
| `calls.json` | every tool call with its arguments and result |
| `states/NNN/` | every accepted state, as delivered |
| `ATTEMPT-RECORD.json` | identities, limits, times, usage, tool calls, the cause of the end (`model_ended`, `time_limit`, `tool_call_limit`, `ceiling_exceeded`, `client_error` or `runner_error`) and the accepted states |
| `VERDICTS.json` | the scorer's verdicts on the attempt, and whether it succeeded |

**Other options.** `--dry-run` prepares everything and prints the command without starting the client.

To score an attempt, give the scorer the runner's output directory and the task's declaration:

```bash
.venv/bin/python -I -B docs/engineering/route-comparison-c284/scorer/scorer.py --attempt ../OntoKin-local/c284/attempts/A001 --declaration docs/engineering/route-comparison-c284/assemblies/workbench/tasks/practice/WB-P2/declaration.json
```

## Checks of this scope

All the commands run from the checkout's root.

| Check | Command |
| --- | --- |
| The tasks and the manifest | `.venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/manifest.py` |
| The starting states of both routes | `.venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/start_states.py --ontokin DIR --blender DIR` |
| No worked solution in either route's supplied files | `.venv/bin/python -I -B docs/engineering/route-comparison-c284/checks/worked_solutions.py` |
| The generators | `projects.py --check`, `designs.py --check`, `reference_pack.py --check`, `write_tasks.py --check` |
| The runner, with stand-ins for the client | `TMPDIR=… .venv/bin/python -B -m unittest -v docs/engineering/route-comparison-c284/runner/test_run_attempt.py` |
| The access boundary, on both routes (`evidence/BOUNDARY.json`) | `TMPDIR=… .venv/bin/python -B -m unittest -v docs/engineering/route-comparison-c284/runner/test_boundary.py`; `--record FILE` writes the record |
| What a thread receives (`RECEIVED.md`, `evidence/RECEIVED.json`) | `TMPDIR=… .venv/bin/python -B docs/engineering/route-comparison-c284/runner/received.py --out NEW_DIR --record FILE` |
| The scorer and its reader, with wrong artifacts (`evidence/SCORER-UNIT-TESTS.log`) | `.venv/bin/python -I -B docs/engineering/route-comparison-c284/scorer/test_scorer.py -v` |
| The scorer's named tests on practice examples of both routes (`evidence/SCORER-TESTS.json`) | `TMPDIR=… .venv/bin/python -B docs/engineering/route-comparison-c284/scorer/practice_examples.py --out NEW_DIR --record FILE` |
| The scripted references (`evidence/REFERENCES.json`); a development run uses `--set practice`, since this is the one permitted execution of a scored variant | `TMPDIR=… .venv/bin/python -B docs/engineering/route-comparison-c284/references/run_references.py --out NEW_DIR --record FILE` |
| The measured limits (`evidence/MEASURES.json`) | `TMPDIR=… .venv/bin/python -B docs/engineering/route-comparison-c284/checks/measures.py --references REFERENCES_DIR --work NEW_DIR --record FILE` |
| The account of the attempts and the archive in both places (`evidence/ATTEMPTS.json`) | `TMPDIR=… .venv/bin/python -B docs/engineering/route-comparison-c284/checks/account.py --attempts ATTEMPTS_DIR --second-root SECOND_COPIES_DIR --archive NEW_DIR --record FILE` |
| The workload and the pilot's plan (`evidence/WORKLOAD.json`, `PILOT-PLAN.json`) | `.venv/bin/python -B docs/engineering/route-comparison-c284/checks/workload.py --attempts ATTEMPTS_DIR --record FILE --plan FILE` |
| The analysis (`evidence/ANALYSIS-PRACTICE.json`; `--label measured` for the pilot) and its tests | `.venv/bin/python -B docs/engineering/route-comparison-c284/analysis/analyze.py --label practice --ledger FILE --attempts ATTEMPTS_DIR --out FILE`; `C284_ATTEMPTS=ATTEMPTS_DIR TMPDIR=… .venv/bin/python -I -B docs/engineering/route-comparison-c284/analysis/test_analyze.py -v` |
| The freeze (`FREEZE.json`) and its check | `TMPDIR=… .venv/bin/python -B docs/engineering/route-comparison-c284/checks/freeze.py build`; `… checks/freeze.py check [--root COPY] [--record FILE]` |
| The admission (`ADMISSION.json`) and its check | `.venv/bin/python -B docs/engineering/route-comparison-c284/checks/admission.py build`; `… checks/admission.py check [--record FILE]` |
| Preservation and outputs (`evidence/PRESERVATION.json`, `evidence/OUTPUTS.json`) | `TMPDIR=… .venv/bin/python -I -B docs/engineering/route-comparison-c284/records/candidate.py preservation --regeneration ../OntoKin-local/c284/preservation/regenerate-3 --revision 47eb65db --notice N017`; `… records/candidate.py outputs --local ../OntoKin-local/c284` |
| The boundary on the reserved paths, with the reference results | `test_boundary.py --reference-results DIR --record FILE`, or `C284_REFERENCE_RESULTS=DIR` for the unittest |
