# C282: the candidate's compilation handed from validation to the identity comparison

The specification and compatibility decision of DEC-016's narrow repair, which the owner chose on
2026-12-03 (America/Denver; [OWNER-DECISIONS.md](OWNER-DECISIONS.md), "The ordinary ceiling"). Under
REQ-037 it is committed before any implementation commit of the repair. The owner's words were that
one edit or instantiate request compiles the candidate once and reuses that compilation for
validation and the comparison, with no limit or meaning changed.

## What is counted now

The first assembled copy of the exterior (TASK-008; 5 body panels with window openings, the glazing,
the lamps, 2 closure strips and 4 wheels: 31 objects) was counted with C279's harness
(`docs/engineering/stage3-first-shell-c279/measure/measure_edit.py`), with the ceilings lifted in the
measuring process only (diagnosis), on the owner's Mac:

| Request | Prepare (`apply_patches`) | Validate | Comparison | Total |
| --- | ---: | ---: | ---: | ---: |
| create | | 28,178 | | 28,178 |
| edit `car.wheelbase` 2,600 → 2,700 mm | 30,074 | 28,176 | 54,934 | 113,186 |
| edit `car.overall_height` → 1,500 mm | 30,074 | 28,176 | 54,934 | 113,186 |
| export | | | | 55,616 |

The ordinary ceiling is 100,000 operations. The comparison is C279's
`ParametricService._identity_gate` (`ontokin/parametric/service.py`). It compiles the base revision
and then the candidate, about 27,470 operations each. The candidate is the same immutable bundle that
validation compiled a moment earlier in the same request, under the same budget.

## The repair

Inside one `edit` request of the parametric binding (`ParametricService`), the candidate's compiler
from validation is handed to the identity comparison. The comparison takes its occurrence pairs from
that compiler instead of compiling the candidate a second time. Nothing else changes.

1. **Where.** Only `ontokin/parametric/service.py` changes. No file directly in `ontokin/` changes,
   so the generic gate, `program_runtime`, every other service class and route, and
   `implementation_identity` (which hashes only the files directly in `ontokin/`) stay as they are.
   This is the same placement as C279's comparison, for the same reason (C279's
   IDENTITY-COMPARISON.md, "Whether the candidate's compilation is handed over from validation").
2. **The holder.** For an `edit` request only, the service's request check (`_make_check`) is a
   subclass of the generic `_Check` with one slot. It counts, polls and refuses exactly as `_Check`
   does. The slot lives only as long as the request's check, so nothing compiled for one request is
   kept for another, and nothing is persisted: the store's schema and rows do not change. Every other
   operation (create, validate, inspect, evaluate, reset, export, artifact, discover) gets the
   generic `_Check` and runs the code it runs today.
3. **Validation.** When the request's check has the slot, `ParametricRuntime.validate_revision`
   runs the same stages as `program_runtime.validate_revision` for a profile outside the execution
   and reach profiles, with the same helpers, results and diagnostics. After the compilation
   succeeds, it puts the compiler in the slot with the source's `program_revision` and the
   effective budget limits. Without the slot, it calls `program_runtime.validate_revision`
   unchanged. A differential test shows that both paths return equal results at every level, for
   every parametric example and for invalid and unsupported sources.
4. **The comparison.** `_occurrence_definitions` asks the runtime for the revision's compiler with
   `kept=True`. The runtime returns the compiler in the slot only when all of these hold:
   - the request's check has the slot and it is filled;
   - the slot's `program_revision` equals the revision's (the content hash of every unit of the
     bundle);
   - the slot's budget limits equal the limits that a fresh compilation would use now.

   The runtime then applies the same support check that `compile_program` applies (`_support`), so an
   unsupported candidate refuses exactly as before. Otherwise it compiles, as today. The base revision
   is compiled as today. The pass over each compiler's occurrences, its bound of
   `min(1000, max_result_items)`, its refusals (`OKL-E-RESOURCE` with the same message; `OKL-E-ID`,
   `invalid`, `binding`, `LANG-007`, with `changed_occurrences`) and its order (base, then candidate)
   do not change.
5. **What is read from the handed compiler.** Only `model.objects`, each object's `element_id`, and
   `occurrence_provenance[path]["definition_id"]`. These are results of elaboration. Validation's
   evaluation reads the model and does not change them. A test compares the pairs from the handed
   compiler with the pairs from a fresh compilation of the same candidate.

## What does not change

- **No limits.** No limit, ceiling or budget changes: `MAX_BUDGETS`, the parametric `MAX_*` and
  `MIN_*` constants, the tessellation limits, and the interface's bounds. The preservation check
  (`checks/preservation.py`) compares them at both revisions.
- **No meanings.** No operation, request or result field, outcome, refusal, diagnostic text or
  protocol, store, source, export or sidecar version changes.
- **Same answers.** An edit that completed before completes with the same response: the same
  accepted revision, diagnostics, run state and outcome. Only its counted operations and elapsed time
  are lower.
- **The C279 boundaries.** A cancellation or an exhausted budget can still arrive at the boundaries
  of C279's design note. B1 is the base's compilation. B3 is the pass over the candidate's
  occurrences, which calls the request's check once per occurrence. B2 was the candidate's
  compilation in the comparison. When the candidate is handed over, B2 has no compilation, and the
  next check is the first one of B3. The C279 safety tests run unchanged: they wrap
  `compile_program`, which the comparison still calls.

## What changes, and the compatibility decision

- **Counts.** A parametric `edit` or `instantiate` request counts about one candidate compilation
  less. For the exterior above, the expected total is about 113,186 − 27,470 ≈ 85,700. A request that
  exhausted the ordinary ceiling only because of that second compilation now completes, with the
  answer it would have had under a higher ceiling. That is the repair's purpose. It is a change of
  cost, not of meaning: the same request, if it completes, gives the same answer under both
  versions.
- **Memory inside a request.** The candidate's compiler stays referenced while the comparison
  compiles the base, so two compilers are alive at once where there was one. The tessellation memory
  limit applies to each compilation as before and is not raised.
- **Code identities.** `implementation_identity` does not change. The parametric delivery's code
  digest (`delivery._code_digest`, over `ontokin/parametric/*.py`) changes, as it does for every
  change of the binding (C277, C279, C280). The report of an artifact exported after the change
  therefore records a different code digest. Its geometry does not change.
- **Decision.** The change is compatible. Every request has the same meaning, and no version
  identifier changes: the envelope `ontokin.agent/0.2`, the profile `parametric-0.1`, the destination
  `ontokin.parametric-glb/0.1` and the interface's `ontokin.author/0.2` all stay. It is not split into
  a scope of its own (REQ-008's conditions): it has no persistent cache, no store migration and no
  change across the historical routes.

## Not in this repair

- **The base's compilation in preparing.** The base is compiled twice in an edit: by
  `apply_patches` for the ownership index, and by the comparison. Removing one of them would mean
  changing `program_runtime.apply_patches` (a file directly in `ontokin/`, which would change every
  route's implementation identity) or duplicating its patch checks in the binding. Neither is
  narrow. They are left as they are.
- **Export.** An `export` request compiles twice: in validation and in delivery. It gets the generic
  check and is not changed; its 55,616 operations fit.
- **Keeping a compilation between requests.** The concise interface sends a `validate` of the base
  before each edit, as a separate request. Its compilation is not kept.

## Verification

Each of these is a test, committed with the implementation:

1. **Differential validation.** The slot path of `ParametricRuntime.validate_revision` gives the same
   results as `program_runtime.validate_revision` for every parametric example under
   `examples/authoring/` at the levels represented, constructed and evaluated, and for an invalid
   and an unsupported source.
2. **Handed pairs.** The pairs taken from the handed compiler equal those of a fresh compilation of
   the same candidate.
3. **Compilation count.** One parametric edit request compiles three times (preparing, validation,
   the base in the comparison) where it compiled four times. Create, validate, inspect and export
   compile as many times as before.
4. **Unchanged answers.** An edit with and without the handover (the second with the generic check)
   gives equal responses, apart from the counted operations and the elapsed time.
5. **Refusals.** C279's identity-comparison tests and the parametric and authoring suites pass
   unchanged. They cover the invalid candidate, the stale revision, the class substitution under a
   kept key, and cancellation and exhaustion at B1, B2 and B3.
6. **Guards of the slot.** The slot is not used for another revision, or under other budget limits.
   An unsupported candidate still refuses at the support check.

After the tests, the exterior's counts are measured again with the same harness and recorded in
`evidence/EARLY-MEASURES.json` (TASK-008). The repair is then reviewed by a reviewer that reads the
diff without this note's conclusions, before the components are written.

## Review of the implementation (2026-12-04)

A reviewer read the diff and this note's constraints, without the author's conclusions. The reviewer
compared the edit path with `program_runtime.validate_revision` line by line and found it equal apart
from the slot. Validation's evaluation does not mutate what the comparison reads: the evaluator builds
its own objects, and `occurrence_provenance` is the compiler's own dictionary. No finding changed a
response, a limit or a refusal. The findings and what was done:

| Finding | Severity | Resolution |
| --- | --- | --- |
| A no-op edit, whose candidate has the base's revision, also took the handed compiler for the base, contrary to item 4 ("the base revision is compiled as today") | low | Fixed. The comparison asks for the handed compiler only for the candidate (`kept` by role, not by revision). A test counts three compilations for a no-op edit. |
| C279's B2 exhaustion case on the small project now stops at the service's check after `_execute`, because the candidate's pass has only three occurrences; the outcome and the store are as required | low-medium | A new test places the stop at B2 directly and shows it falls at the first check of the candidate's pass. On the larger projects C279's case stops inside the pass. |
| The differential test did not reach the paths after the compilation (support, evaluation, results) | low | A new test exhausts the budget at six chosen points, from inside the compilation to late in the evaluation. It shows that both paths stop alike, with the same diagnostic and the same count. |
| A failing edit was not compared with and without the handover | low | The count test now includes a refused class substitution (`OKL-E-ID`) and a no-op edit. Each compiles three times with the handover and four without, with equal responses. |
