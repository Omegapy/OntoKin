# MEMORY-M1-20261128 requirements

The requirements baseline is the approved [TRD-20261128-54FA8D46](../../../../TRDs/trd_development-memory-first-release-evidence-and-ranked-recall_2026-11-28.md),
revision 3, SHA-256 `139f1b6e87331754a197aa375e75226742011f3853e78778aeb3a21946957ba1`.
It states each requirement, its sources, its acceptance criteria and its dependencies in
full, and it is the retained capture of the brief MB (text SHA-256
`d544ca54c41e484a8ba48f09ce8922d6191be708a8be498c1ce445fefd9e70ec`). This file does not
restate the requirements; the titles below are the document's own headings, and
[task.json](task.json) records status and evidence. A session reads the document's sections
for the requirements of the step it carries out.

## Authority and selection

- The owner approved the requirements document's exact content on 2026-11-28 (state `trd_done`).
- The owner approved PLAN-20261128-C8D6C4DD with its decisions DEC-002 to DEC-012 as written
  and the plan as ready (revision 3) on 2026-11-28.
- On 2026-11-28 the owner instructed, in this local session: "execute
  Implementation_Plans/Plan_development-memory-first-release-evidence-and-ranked-recall_2026-11-28_C8D6C4DD/".
  Under DEC-003 this instruction is the selection of the first release that REQ-002 requires:
  M1, this task, and then M2. No task record, branch, worktree, issue or pull request existed
  for the scope before it.

## Base and later decisions

MB names main `816a668bd0288b0f841c903c3e62ec3592dad562` as its reviewed revision. The branch starts there; that head was
read from the remote with `git ls-remote --heads origin` during the startup reconciliation and again at 2026-11-28T17:21:45Z.
The files that MB names are therefore identical at the base and at MB's revision, and no part
of MB's proposal existed ([start state](../../../engineering/development-memory-20261128/m1/START-STATE.json)).
The decisions made after that revision on which this task relies are the three above.

## Two tasks

The first release is delivered as two tasks, M1 and then M2 (DEC-002). The reason is
reviewability: together they change the helper, a new module, two test files, both catalogs,
the guide, three skills, the protocol and several documents, and a defect in the evidence
model would otherwise be found only after the recall functions were built on it. M1 is
integrated first and closes on the exit condition of MB's increment table: legacy records
preserved, source diagnostics truthful, versioned compatibility and evidence controls pass.

## Scope

One bounded task in local mode on `work/memory-m1-evidence-foundation`, in the worktree
`../OntoKin-worktrees/memory-m1`, tracked by [scope issue 285](https://github.com/Omegapy/OntoKin/issues/285). The
document's "In scope" section and the plan's PHASE-001 to PHASE-005 govern. Committed
evidence lives in [development-memory-20261128/m1](../../../engineering/development-memory-20261128/m1/);
working output lives in `../OntoKin-local/memory-m1/` beside the clone (DEC-002, DEC-011).

Before the names were used on 2026-11-28 they were looked for and not found: no local or
remote branch with `memory` in its name, no task directory `MEMORY-M1-20261128`, no
directory `docs/engineering/development-memory-20261128`, an empty `../OntoKin-worktrees`,
and no `../OntoKin-local/memory-m1` before this task created it.

## Requirements carried by M1

| Requirement | Title | Plan steps | Split |
| --- | --- | --- | --- |
| REQ-001 | Work starts in local mode from the reconciled actual state | TASK-001, TASK-002, TASK-004 | shared with M2 |
| REQ-002 | The scope gets its own task record only after the owner selects it | TASK-003, TASK-004, TASK-005 | shared with M2 |
| REQ-003 | MB's recommendations stay the design input, and each departure is recorded | TASK-004, TASK-007 | M1 only |
| REQ-004 | The work proceeds as M1, then M2, and stops at the first release | TASK-004, TASK-020 | shared with M2 |
| REQ-005 | Memory stays subordinate to current instructions and direct evidence | TASK-007, TASK-011 | shared with M2 |
| REQ-006 | The existing store is extended, and no second store, service or ledger is added | TASK-007, TASK-016 | shared with M2 |
| REQ-007 | The version-2 contract is finalized and written down once, before the migration | TASK-007 | shared with M2 |
| REQ-008 | Memory and knowledge move to schema version 2, and version 1 stays readable | TASK-008 | M1 only |
| REQ-009 | Existing records keep their identifiers, fields and substantive claims | TASK-006, TASK-012, TASK-013 | M1 only |
| REQ-010 | A version-2 record separates the kind of claim, its endorsement, its limits and its review | TASK-007, TASK-008, TASK-010, TASK-014 | M1 only |
| REQ-011 | Source bindings tie citations to exact bytes and never contradict the citation list | TASK-007, TASK-008, TASK-009, TASK-014 | M1 only |
| REQ-012 | Version 2 allows partial coverage and explicit unknowns, and it reports the gaps | TASK-007, TASK-008, TASK-009 | M1 only |
| REQ-013 | Knowledge entries carry the same evidence semantics through one shared assessment | TASK-007, TASK-008, TASK-010 | M1 only |
| REQ-014 | Support, applicability, retention and diagnostics are separate computed assessments | TASK-010 | M1 only |
| REQ-015 | "Supported" and "reviewed current" rest on a recorded review, not on matching bytes alone | TASK-007, TASK-010, TASK-014 | M1 only |
| REQ-016 | A change affects only the records that depend on it, with a precise diagnostic | TASK-007, TASK-010 | M1 only |
| REQ-017 | Missing, unavailable and altered sources are told apart | TASK-007, TASK-010 | M1 only |
| REQ-018 | Tested code, published evidence and the memory commit are kept apart, with a named byte basis | TASK-007, TASK-009 | M1 only |
| REQ-019 | A claim of executed verification needs a receipt, and none is manufactured | TASK-010, TASK-014 | M1 only |
| REQ-020 | Evidence is retained by exact immutable identity, without copying the project | TASK-009, TASK-016 | shared with M2 |
| REQ-021 | An audit command reports the assessments and changes nothing | TASK-011 | M1 only |
| REQ-022 | Lifecycle values and supersession keep their present form and gain computed navigation | TASK-007, TASK-008 | shared with M2 |
| REQ-023 | The baseline is recorded and the readers exist before any data is migrated | TASK-006, TASK-008 | M1 only |
| REQ-024 | The migration is explicit, conservative and idempotent, and it yields a mapping report | TASK-012, TASK-013 | M1 only |
| REQ-025 | The most useful records are reviewed first, and the old records are not all requalified | TASK-014 | M1 only |
| REQ-026 | Schema, readers and migrated records reach main coherently, and a rollback stays possible | TASK-008, TASK-013, TASK-016, TASK-019 | M1 only |
| REQ-027 | The guide's stale hinge guidance is corrected within its limits | TASK-015 | M1 only |
| REQ-031 | A reader takes both catalogs from one snapshot and says which one | TASK-011 | shared with M2 |
| REQ-033 | Read commands stay read-only and offline | TASK-009, TASK-011 | shared with M2 |
| REQ-034 | The first release searches the curated records only | TASK-009 | shared with M2 |
| REQ-040 | Catalog updates follow a sequence that detects stale inputs, under the existing ownership | TASK-012, TASK-013 | shared with M2 |
| REQ-042 | Changes stay within the named files and the repository's constraints | TASK-007, TASK-016 | shared with M2 |
| REQ-043 | The first-release acceptance cases are exercised on real sources and artifacts | TASK-016 | shared with M2 |
| REQ-046 | The checks that the changed scope requires are run on the prepared environment | TASK-003, TASK-017 | shared with M2 |
| REQ-047 | A failing required check is compared with main on the same host | TASK-017 | shared with M2 |
| REQ-048 | An independent reviewer accepts the exact candidate | TASK-018 | shared with M2 |
| REQ-049 | The reviewed work is integrated, the resulting main is verified and the branch is resolved | TASK-019 | shared with M2 |
| REQ-050 | The scope closes with records that say exactly what shipped | TASK-020 | shared with M2 |
| REQ-051 | Results are described within their limits | TASK-020 | shared with M2 |
| REQ-052 | The effort stays in proportion, and the scope does not grow | TASK-017 | shared with M2 |

The requirements that only M2 carries are REQ-028, REQ-029, REQ-030, REQ-032, REQ-035, REQ-036, REQ-037, REQ-038, REQ-039, REQ-041, REQ-044, REQ-045.

## Exclusions

The document's "Out of scope" section governs. In particular M1 adds no ranked lookup,
recall step, closeout procedure or generated summary (M2), no fixed context packet (M3), no
documentation index or semantic backend (M4), no second store, service, watcher, index or
ledger, no dependency beyond the Python standard library, and no change to language
semantics, adopted specifications or `GOAL.md` (DEC-012). It repairs none of main's known
failures and rewrites no earlier evidence file.

## Constraints

- The task's own records are the acceptance ledger; the plan tracker does not replace them,
  and a mismatch between the two is reported, not synchronized.
- Existing memory records, terms, relationships and capabilities keep their identifiers and
  substantive content; the one schema expectation of the helper's tests that REQ-008 names
  changes by decision and nothing else is changed to make a test pass.
- `check`, `brief`, `lookup` and the audit write nothing, contact nothing and execute
  nothing; every Git read runs with the lazy fetch disabled and without the caller's `GIT_`
  variables.
