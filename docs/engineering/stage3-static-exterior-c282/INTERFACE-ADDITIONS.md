# C282 interface additions: what each serves and its compatibility decision

Written on 2026-12-03 (America/Denver) for TASK-007 (REQ-011, REQ-012, REQ-013, REQ-016, REQ-037),
before any implementation commit under `ontokin/authoring/`. The specification is the section
"Additions of C282" of the interface's
[SPECIFICATION.md](../authoring-interface/SPECIFICATION.md); this record does not restate it.

## Each addition and the task that needs it

| Addition | Needed by | Why the existing operations do not suffice |
| --- | --- | --- |
| `preview` with `compare_with` (comparable pair) | REQ-011; the dimension change of exercise 1 (DEC-009) in session 3, and the height recovery of exercise 4 in session 4 | A single preview keeps the project's framing only while the edited object still fits it; otherwise it frames afresh and says `framing: changed`, so a before and an after image of an edit that grows the object (the wheelbase from 2,600 to 2,700 mm) can differ in scale. The host's highlight command has `--framing-of`, but it is no operation of the interface. |
| `inspect` with the field group `parameters` (focused inspection) | REQ-012; every declared exercise's inspection of a component's parameters and dependencies (REQ-014), and the model's reading of a prepared component before `instantiate` or `replace` | `values` on a parametric part returns its evaluated recipe with every knot and section, which passes the 16,384-byte bound on the complete exterior's panels (C281's inspections of a smaller shell already reached 16,224 bytes). Inspecting one `PART.PARAM` path at a time works but needs one call for each parameter; the group returns one component's parameters, source text, types and dependencies in one result without geometry. |
| `replace` (the replacement operation) | REQ-016; exercise 2 (DEC-009), the replacement of each of the four wheels by a prepared variant, in session 3 | `edit` sets authored literals only and cannot change a part's class. Changing a class under the same key is refused by the identity rule (`OKL-E-ID`), as REQ-013 requires it to stay. `instantiate` adds a part but cannot remove one, so a replacement through the existing operations would leave the old wheel in place. |

The construction of the exterior (sessions 1 and 2), the paint change (exercise 3), the invalid edit
and its correction (exercise 4) and the stale revision and its reconciliation (exercise 5) use the
existing operations `instantiate`, `edit`, `reconcile`, `state` and `preview` without change: the record
says so as REQ-013 asks. The non-car task (session 5) uses the same operations and the three additions,
and no special path.

## Compatibility decision

All three are additive. No existing operation, argument, result field, outcome, refusal or declared
bound changes its meaning, and a client of `ontokin.author/0.2` that names none of them is answered as
before. The identifier therefore stays **`ontokin.author/0.2`**, as it did for C277's `instantiate` and
C279's highlight command (REQ-037: a version follows compatibility). The interface's code identity
`interface_code_sha256` changes, as for every change of `ontokin/authoring/`, and the card's and the
help's bytes change; each judged session records one hash of the tool list, schemas, card and help
(REQ-013), so the interface the sessions used is identified exactly.

No source, protocol, store, export or sidecar version changes: `replace` writes the same source forms
that `instantiate` writes, and the pair preview renders existing GLBs under the existing settings.
Existing sources keep their bytes and meaning (REQ-003).

## Order of work

The specification's commit precedes every commit of this scope under `ontokin/authoring/` (TASK-007's
verification: `git log` order). The implementation, tests and executed protocol cases are TASK-009 to
TASK-012 of PHASE-003.
