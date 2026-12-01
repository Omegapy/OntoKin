# C279 independent review of the repair: the parametric binding's identity comparison

Reviewer: one subagent of the Claude desktop application, started by the C279 Director with the
assignment it gave in its prompt (worker template `docs/workflow/templates/WORKER.md`), model
`claude-opus-5-5` as the environment names it, no agent identifier shown to me. Role: Reviewer
under `ROLE.md` (TASK-016 of PLAN-20261201-C5F03166). I wrote no file of the candidate. This
record does not merge, push or change any shared record.

- **Context mode: fresh.** I did not see the Director's conversation. The application also gave me
  the project instruction files `CLAUDE.md` and `AGENTS.md` of the owner's main checkout, a
  `git status` snapshot of that checkout, the session's skill list (no skill invoked) and **the
  owner's private memory index** (four one-line entries; I opened none of the memory files they
  name, and none bore on this review). The review is fresh in conversation history but not free of
  private memory.
- **Inspected commits:** candidate head `fe69797546d84891f43da94e9bdbcd4c55b69d1a`
  (`origin/work/c279-identity-comparison`, verified equal to the fetched remote ref), code-final
  revision `550a6173a34aa9e010850727decd804f8b931c21`, base main
  `cbcd5189bc4d3111c15f3dea563ffd39192333d8`. Commits between: `f9176c02` (harness, base counts,
  design note), `550a6173` (the change, its tests, the known-failure texts), `3b4503ed`
  (evidence), `fe697975` (checks).
- **Executor:** my own worktree `../OntoKin-worktrees/c279-review` on branch
  `work/c279-review-repair` at `fe697975`, its own `.venv` created in place by
  `python3.12 tools/bootstrap_local.py --profile python-verification` (exit 0); CPython 3.12.13,
  macOS 26.6.2 arm64, the owner's Mac. Unit tests run with `TMPDIR` resolved
  (`/private/var/folders/…/T/`). Review time: 2026-12-01, about 22:55Z to 23:30Z.
- **Outputs:** all under `/Volumes/P-SSD/Omegapy/OntoKin-local/c279/review-repair/` (abbreviated
  `RR/` below), outside every checkout.

## What I read

TRD revision 2 (`TRDs/trd_stage-3-first-body-shell-checkpoint_2026-12-01.md`): REQ-004 to
REQ-008 in full with their acceptance lines, and the "nine facts" list. The design note
`docs/engineering/stage3-first-shell-c279/IDENTITY-COMPARISON.md` in full, and its change between
`f9176c02` and `550a6173` (one bullet's wording on how the generic reading was taken). The code:
`ontokin/parametric/service.py` at the candidate (whole file), `ontokin/agent.py`
(`_Check`, `implementation_identity`, `_identity_gate`, `_execute`), `ontokin/agent_runtime.py`
(`_Interrupt`, `_Budget.tick`), `ontokin/program_runtime.py` (`ProgramRuntime`, `_request_budget`,
`_compile`, `compile_program`, `_support`, `_result`, `_index`, `_index_context`,
`inspect_revision`), `ontokin/authoring/interface.py` (edit, instantiate, budgets),
`ontokin/authoring/registry.py` (`BUDGETS`, known failures), `ontokin/parametric/delivery.py`
(`_code_digest`). Both new test modules in full. The evidence files CHECKS.json,
ROUTE-COMPARISON.json, IDENTITY-CASES.json, PROTOCOL-CASES.json, EDIT-COUNTS.json; the driver
output `OntoKin-local/c279/checks/driver-3b4503ed/` (summary, unit log) and the comparison
`OntoKin-local/c279/checks/driver-3b4503ed-vs-c277-71fab1c8.json` (read only). The diffs of
`CARD.md`, both `SPECIFICATION.md` files and `registry.py`.

## What I ran

| # | Command (in my worktree unless stated) | Outcome | Output |
| --- | --- | --- | --- |
| 1 | `git diff --name-only cbcd5189 550a6173`, filtered to files directly in `ontokin/` | none | console |
| 2 | Import every `ontokin` module, walk `AgentService.__subclasses__()` recursively, name the class that defines `_identity_gate` for each | 19 classes; 16 resolve to `BudgetAgentService`, `AgentService` and `ProgramAgentService` to `AgentService`, `ParametricService` to itself (only `ontokin.authoring.blender_studio` not importable: needs `bpy`; it declares no service class) | console |
| 3 | `PYTHONPATH=tests .venv/bin/python -B -m unittest -v test_parametric_identity_comparison test_authoring_mcp_cases_large_assembly` | 12 tests OK in 101.5 s | `RR/tests-candidate.log` |
| 4 | `measure_edit.py --bundle examples/authoring/static-assembly/bundle.json --output RR/edit-counts-candidate.json` (ordinary mode) | all 8 steps succeeded; every step's status, total operations, tessellation units and per-phase operations equal EDIT-COUNTS.json's `candidate` runs 0 and 1 and `probe` run 0 exactly (edit 77,760; follow-up 77,760; instantiate 78,022; follow-up 78,292; exports 37,939 and 38,198; 356,636 tessellation units per edit request); implementation identity `sha256:e1c95934…` equal to the base's | `RR/edit-counts-candidate.json`, `RR/measure-candidate.log` |
| 5 | `ontokin/parametric/service.py` replaced by `git show cbcd5189:…`, then the identity module and the harness; file restored with `git checkout --`, `git status` clean | identity module FAILED (failures=13, errors=6), the same 19 subtests that IDENTITY-CASES.json `old_code` lists; harness: edit and instantiate `failed` at 100,001 operations, comparison 57,982 and 57,841, exports 37,939, equal to EDIT-COUNTS.json `base` runs 0 and 1 | `RR/tests-identity-with-base-service.log`, `RR/edit-counts-base-service.json` |
| 6 | `C279_CASES_OUT=RR/protocol-cases … -m unittest test_authoring_mcp_cases_large_assembly` | 5 tests OK; the four delivered files are byte-identical to PROTOCOL-CASES.json's (`2ac89aeb…`, `6fe129c7…`, `91fdc500…`, `2b8160bd…`) | `RR/protocol-cases/` |
| 7 | `check_delivery.py RR/protocol-cases/edit RR/protocol-cases/instantiate --node /opt/homebrew/opt/node@22/bin/node --tools ../OntoKin-worktrees/c279/tools --output RR/delivery-checks.json` (the node packages of the Director's worktree, read only) | see "Delivery checks" below | `RR/delivery-checks.json` |
| 8 | Probe `RR/probe_bounds.py`: on the small project, an edit with `budgets` `max_result_items` 2 and 3, and `max_result_bytes`, at the candidate and with `ParametricService._identity_gate` deleted (the inherited generic gate, the base behaviour) | identical at both: items 2 refused with the gate's `OKL-E-RESOURCE` message and phase `edit`; items 3 accepted; `max_result_bytes` is not a program budget (request rejected) | `RR/probe-bounds.log` |
| 9 | Probe `RR/probe_names.py`: invalid, substitution, exhaustion at B2 and B3, cancellation at B1 and B2 on the small project | each response names the unchanged accepted revision in `accepted_program_revision` | `RR/probe-names.log` |
| 10 | Verified sizes and SHA-256 of the driver summary, unit log, comparison file, the four case logs, the delivery record and C272's RESULTS.json against the values the evidence records | all equal | console |
| 11 | `git merge-base --is-ancestor 71fab1c8 cbcd5189`; `git diff --name-only 71fab1c8 cbcd5189 -- ontokin tests fixtures examples tools` | ancestor; only seven files of `examples/unreal-trial` | console |
| 12 | `grep` of the importers of `parametric.service` and `authoring.registry`; of module-level caches in `ontokin/parametric/`, `construction.py`, `linker.py`, `program_runtime.py` | importers only in `ontokin/authoring/` (interface, mcp_server, `__main__`); no module-level cache | console |

### Delivery checks

Run 7 passed for both deliveries, with Node v22.23.5: structure, normals, deviation against the
1.0 mm target, Khronos validator with the Three.js loader, and the sidecar naming its GLB
(`RR/delivery-checks.json`, SHA-256 `293bc37b…`). The inputs are byte-identical to the deliveries
that PROTOCOL-CASES.json records, so this repeats its `fresh_delivery_checks` independently.

## Checking the design note against the code

- **Same pairs.** The generic gate (`ontokin/agent.py:385-402`) keeps
  `(tuple(element_id), identity.definition_id)` per object record. Object records come from
  `model.objects` with `definition_id=provenance["definition_id"]`
  (`ontokin/program_runtime.py:423-432`), serialised as a list or `None` (`_record`, line 363). The
  binding reads the same two values from the same structures (`service.py:104-127`). The
  differential test confirms equality on all six parametric fixtures, 108 occurrences on the
  assembly. Confirmed.
- **Same refusal and fields.** `OKL-E-ID`, category `invalid`, phase `binding`, `LANG-007`,
  sorted `changed_occurrences` are textually identical (`service.py:142-144` and
  `agent.py:399-401`). The occurrence bound `min(1000, max_result_items)` gives the same refusal
  (probe 8). Confirmed, with the exceptions in O1.
- **Cancellation and exhaustion.** The request check raises inside `_Budget.tick`, is wrapped in
  `_Interrupt` and re-raised unwrapped by `compile_program` (`agent_runtime.py:57-62`,
  `program_runtime.py:129-137`); `_Cancelled` is not an `OntoKinError`, so the binding's
  `except OntoKinError` does not touch it, and the request's `OKL-E-RESOURCE` is re-raised.
  Confirmed.
- **Nothing persists across requests.** The compilers are locals of `_identity_gate`; the
  parametric profile is not an execution profile, so `_compile` stores no compiler on a budget
  context (`program_runtime.py:97-120`); no module-level cache exists (run 12). The store schema is
  untouched. Confirmed.
- **No file directly in `ontokin/` changed** (run 1); the implementation identity is equal at base
  and candidate (run 4 and ROUTE-COMPARISON.json). Confirmed.
- **Class list.** 19 classes, one changed (run 2). Confirmed.
- **Split decision (REQ-008).** One method of one binding, request-local, no store change.
  Confirmed.

## Verdicts

- **REQ-004: met.** The base failure is on record and I reproduced it on the same host
  (run 5: 100,001 operations, comparison stopped at 57,982 and 57,841). At the candidate the edit
  and the instantiate are accepted through the MCP adapter, each followed by an accepted edit and a
  fresh GLB and sidecar (runs 3, 6); counts, tessellation units and elapsed times are recorded
  beside the base values in EDIT-COUNTS.json and reproduce exactly (run 4). No ceiling or budget
  limit is raised and no override is used; the new comparison's work is counted by the request's
  check (`service.py:114`, `124`). Unaddressed parts are compared from the stored sources
  (see O2).
- **REQ-005: met.** The five cases run on the small project and on the assembly, with
  cancellation and exhaustion at B1, B2 and B3, the three points inside the comparison, which the
  note lists; the store snapshot (accepted revision, accepted source bytes, artifact bytes, other
  tables) is unchanged, and the response names the accepted revision (run 9). The substitution is
  refused with the existing diagnostic and fields; it reaches the gate (the small project's
  substitute is valid, so the refusal can only come from the gate). The protocol cases (lost
  response, time limit, repeat, reused identity) pass through the production adapter. The test
  weaknesses in O3 to O5 do not change the observed outcomes.
- **REQ-006: met.** The note was committed before the change (`f9176c02` before `550a6173`) and
  says what data is used, where it comes from, why it is complete, how it is bound and what
  happens when the binding fails; nothing persists; the class list is complete and
  `BudgetAgentService` is untouched; the historical routes are not reached by the changed files,
  and the driver's agent, construction, impulse, source and surface routes give the same answers
  as the recorded run. The note's "the same way as the generic gate" is not exact in three
  conditions that the adapter cannot reach (O1).

## Mandatory findings

None.

## Optional findings

- **O1 — the note and the specification's change entry overstate sameness on paths the adapter
  cannot reach.** `IDENTITY-COMPARISON.md:65-68` says a failed compilation refuses "the same way as
  the generic gate does when its inspection is not valid", and the authoring specification's change
  entry says every outcome keeps its meaning. Three conditions differ from the generic gate:
  (a) a revision that does not compile with a non-resource error: `_index_context` returns only file
  records and `inspect_revision` returns outcome `valid` with no object items
  (`program_runtime.py:531-539`, default outcome at line 156), so the generic gate compares an
  empty set and passes, while the binding refuses (`service.py:115-118`); (b) `compile_program`
  also runs `_support` (`program_runtime.py:134`), so an accepted base with an unsupported
  construction is refused where the generic inspection (no `_support`) passed; (c) an
  `OKL-E-RESOURCE` raised by the runtime's own limits (value entries, objects, tessellation) is
  re-raised with its own diagnostic (`service.py:116-117`), where the generic gate turns it into the
  gate's refusal via the inspection's error result. Through the adapter none is reachable: the
  adapter sends only `max_operations` and `max_elapsed_ms` (`registry.py:42-44`), every accepted
  revision was validated at `evaluated`, and the request check always fires before the runtime's
  own operation and time counters. The new behaviour is stricter, not looser. Suggested: one
  sentence in the note naming these as deliberate, unreachable-through-the-adapter differences.
- **O2 — the unaddressed-parts comparison reads the stored sources, not the artifacts.** REQ-004
  asks for a comparison that "reads the stored source and artifacts directly".
  `tests/test_authoring_mcp_cases_large_assembly.py:81-96` recompiles the stored source and
  compares identity, definition, geometry recipe, appearance and placement; no GLB or sidecar is
  compared per part. The instantiate case compares the start with the instantiated revision only,
  not with the final one (line 155). The substance (identity, geometry parameters, material values)
  is shown; a per-node comparison of the two sidecars would close the wording.
- **O3 — the B3 cancellation case does not prove the loop's check.**
  `tests/test_parametric_identity_comparison.py:342-343` sets the cancel flag after the candidate's
  compilation; if the per-occurrence `check()` (`service.py:124`) were removed, the cancellation
  would still be caught at publication and the case would pass. The B3 exhaustion case does catch
  that regression. The exhaustion cases also do not assert `state["compiles"]`, so on the assembly
  they pass at the base for the wrong reason (IDENTITY-CASES.json says so honestly).
- **O4 — `assert_unchanged` accepts a response that names no revision.**
  `tests/test_parametric_identity_comparison.py:272` allows `accepted_program_revision` to be
  `None`. Every response does name it (run 9), but a regression that dropped it would pass.
  `assertNotIn("artifact_id", result)` (line 275) is vacuous for edits at level `evaluated`, which
  never produce artifacts; the store snapshot carries that part of the check.
- **O5 — the lost-response record shows `repeated_same_identity: "unknown"` without saying why.**
  The fault plan loses every response whose request ID ends in `lost-1`
  (`ontokin/authoring/__main__.py:30-38`), so the repeat is lost too; the test does not assert it
  (`test_authoring_mcp_cases_large_assembly.py:167-170`). The "applied once" property is shown by
  the separate repeat case. PROTOCOL-CASES.json could say so. Its argument that the protocol
  mechanics behave as at the base would also be stronger if it cited the existing small parametric
  cases (`tests/test_authoring_mcp_cases_parametric.py:119`, `131`), which pass in both driver runs.
- **O6 — ROUTE-COMPARISON.json's reach statement omits one importer.** It says `registry.py` is
  imported by "interface, `__main__`"; `ontokin/authoring/mcp_server.py:17` imports it too. Same
  package, so the conclusion stands.
- **O7 — the baseline is C277's recorded run at `71fab1c8`, not a run of main `cbcd5189`.** AGENTS
  asks for main's recorded run or one run of main. I checked that `71fab1c8` is an ancestor of
  `cbcd5189` and that the executed paths differ only by seven files of `examples/unreal-trial`
  (run 11), so the classification (one failure and three skips, same IDs and reasons) is sound.
  The DEC-015 reasoning is recorded in CHECKS.json.

## Known-failure texts

`registry.py`, `CARD.md` and both specifications drop only the 103-part editing failure and keep
the other known failures. "About 78,000 counted operations on the reference Mac" matches 77,760
to 78,292 (run 4). "Nothing is claimed for larger assemblies" is stated in both specifications.
The card's text is not overclaiming. The headroom is about 22,000 operations (22 %); nothing in
the texts suggests more.

## What I could not check

- The full routine driver (`tools/check_local.py`, about 32 minutes): I did not re-run it; I read
  its output and verified its hashes. Its `--full` and `--force-agent` steps were not run by the
  candidate either; `--force-agent` does not apply because no file directly in `ontokin/` changed.
- C272's V1, V2, N1: not re-run; I verified RESULTS.json's hash only.
- Conditions O1 (a) to (c) are found by reading code, not executed; none is reachable through
  the adapter.
- The focused `tools/check_authoring.py` run (895.9 s) cited in CHECKS.json: its log was not
  inspected beyond its path.
- Elapsed times are host- and load-dependent; my runs (2.0 s per edit request) agree with the
  record but prove nothing beyond this Mac.
