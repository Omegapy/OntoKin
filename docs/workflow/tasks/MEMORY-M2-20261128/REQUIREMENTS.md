# MEMORY-M2-20261128 requirements

The requirements baseline is the approved [TRD-20261128-54FA8D46](../../../../TRDs/trd_development-memory-first-release-evidence-and-ranked-recall_2026-11-28.md),
revision 3, SHA-256 `139f1b6e87331754a197aa375e75226742011f3853e78778aeb3a21946957ba1`. It states each requirement, its sources, its acceptance criteria
and its dependencies in full; this file does not restate them, and [task.json](task.json) records
status and evidence.

## Authority and selection

The owner's instruction of 2026-11-28 to execute PLAN-20261128-C8D6C4DD selected the first release,
M1 and then M2 (DEC-003). [MEMORY-M1-20261128](../MEMORY-M1-20261128/task.json) closed at `47e0194d` after its merge with
[PR286](https://github.com/Omegapy/OntoKin/pull/286); M2 is the next step of that selection, and
the owner did not stop or redirect it at that boundary.

## Base and later decisions

The branch starts at main `47e0194d32acbb4c95311d04815884042b1f15c6`, which holds M1. The decisions after the brief's revision on which
M2 relies are the approval of the requirements and the plan, the instruction to execute the plan,
M1's integration, and revision 2 of the memory policy and schema mapping.

## Scope

One bounded task in local mode on `work/memory-m2-recall-and-maintenance`, in the worktree
`../OntoKin-worktrees/memory-m2`, tracked by [scope issue 287](https://github.com/Omegapy/OntoKin/issues/287). The plan's PHASE-006 to
PHASE-008 govern. Committed evidence lives in
[development-memory-20261128/m2](../../../engineering/development-memory-20261128/m2/); working output
lives in `../OntoKin-local/memory-m2/` beside the clone.

Before the names were used they were looked for and not found: no branch with `memory-m2` in its
name, no task directory `MEMORY-M2-20261128`, no directory `docs/engineering/development-memory-20261128/m2`, no
worktree `../OntoKin-worktrees/memory-m2` and no `../OntoKin-local/memory-m2` before this task made it.

## Requirements carried by M2

| Requirement | Title | Plan steps | Split |
| --- | --- | --- | --- |
| REQ-001 | Work starts in local mode from the reconciled actual state | TASK-021 | shared with M1 |
| REQ-002 | The scope gets its own task record only after the owner selects it | TASK-021 | shared with M1 |
| REQ-004 | The work proceeds as M1, then M2, and stops at the first release | TASK-021, TASK-033, TASK-037 | shared with M1 |
| REQ-005 | Memory stays subordinate to current instructions and direct evidence | TASK-023, TASK-026, TASK-027, TASK-031 | shared with M1 |
| REQ-006 | The existing store is extended, and no second store, service or ledger is added | TASK-033 | shared with M1 |
| REQ-007 | The version-2 contract is finalized and written down once, before the migration | TASK-031 | shared with M1 |
| REQ-020 | Evidence is retained by exact immutable identity, without copying the project | TASK-033 | shared with M1 |
| REQ-022 | Lifecycle values and supersession keep their present form and gain computed navigation | TASK-024, TASK-031 | shared with M1 |
| REQ-028 | A ranked mode is added beside the literal lookup, and existing callers keep working | TASK-023, TASK-026 | M2 only |
| REQ-029 | Ranking is a deterministic keyword ranking over the curated records | TASK-023 | M2 only |
| REQ-030 | Default recall is bounded, shows current guidance and says what it left out | TASK-024, TASK-031 | M2 only |
| REQ-031 | A reader takes both catalogs from one snapshot and says which one | TASK-025 | shared with M1 |
| REQ-032 | An exact ID always shows the record, its status and its replacement | TASK-024 | M2 only |
| REQ-033 | Read commands stay read-only and offline | TASK-025 | shared with M1 |
| REQ-034 | The first release searches the curated records only | TASK-023 | shared with M1 |
| REQ-035 | A session starts with a bounded, recorded recall | TASK-026 | M2 only |
| REQ-036 | Closing substantive work reconciles the affected memory, capabilities and summaries | TASK-027, TASK-029, TASK-037 | M2 only |
| REQ-037 | A closeout that finds nothing, or that is repeated, leaves a short disposition and no duplicate | TASK-027, TASK-029 | M2 only |
| REQ-038 | The guide's capability summary is generated from the knowledge catalog and checked for drift | TASK-028 | M2 only |
| REQ-039 | Capture opt-outs are preserved | TASK-027, TASK-037 | M2 only |
| REQ-040 | Catalog updates follow a sequence that detects stale inputs, under the existing ownership | TASK-030, TASK-031 | shared with M1 |
| REQ-041 | An interrupted catalog update never gives committed readers a mixed state | TASK-030, TASK-031 | M2 only |
| REQ-042 | Changes stay within the named files and the repository's constraints | TASK-027, TASK-033 | shared with M1 |
| REQ-043 | The first-release acceptance cases are exercised on real sources and artifacts | TASK-033 | shared with M1 |
| REQ-044 | A retrieval evaluation set is frozen before the ranking is tuned | TASK-022, TASK-032 | M2 only |
| REQ-045 | Usefulness is measured on the frozen set and reported without overstatement | TASK-022, TASK-032 | M2 only |
| REQ-046 | The checks that the changed scope requires are run on the prepared environment | TASK-034 | shared with M1 |
| REQ-047 | A failing required check is compared with main on the same host | TASK-034 | shared with M1 |
| REQ-048 | An independent reviewer accepts the exact candidate | TASK-035 | shared with M1 |
| REQ-049 | The reviewed work is integrated, the resulting main is verified and the branch is resolved | TASK-036 | shared with M1 |
| REQ-050 | The scope closes with records that say exactly what shipped | TASK-037 | shared with M1 |
| REQ-051 | Results are described within their limits | TASK-037 | shared with M1 |
| REQ-052 | The effort stays in proportion, and the scope does not grow | TASK-034, TASK-037 | shared with M1 |

## Carried from M1

Observation O7 of M1's independent review: the literal lookup returns the stored review verdicts of
the records, not the computed assessment. The literal output stays as it is (REQ-028); the ranked
mode returns the computed assessment beside each original record.

## Exclusions

The document's "Out of scope" section governs: no fixed context packets (M3), no documentation index
or semantic backend (M4), no comparative study, no second store, service, watcher, index or ledger, no
dependency beyond the Python standard library, and no change to language semantics, adopted
specifications or `GOAL.md` (DEC-012).
