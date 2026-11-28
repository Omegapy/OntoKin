# MEMORY-M2-20261128 report: recall and maintenance, and the first release

**Task:** [MEMORY-M2-20261128](../../../workflow/tasks/MEMORY-M2-20261128/task.json), M2 and the
last task of the development-memory first release, executing PLAN-20261128-C8D6C4DD (revision 3)
on the owner's instruction of 2026-11-28, from the requirements TRD-20261128-54FA8D46 (revision
3). Local mode, on the owner's Mac (macOS 26.6.2 arm64, CPython 3.12.13).

## Result

**MEMORY-M2-20261128 is complete, and with it the first release of OntoKin's development
memory.** M2 is integrated into main at `ad7298a05f4a7d5e0dd61ccb9ec580be2f13df47` with [PR288](https://github.com/Omegapy/OntoKin/pull/288)
([scope287](https://github.com/Omegapy/OntoKin/issues/287)); M1 was integrated at `1c9fab46`
with [PR286](https://github.com/Omegapy/OntoKin/pull/286). An independent reviewer required changes to the first candidate `e0a982f1` (four mandatory findings) and accepted the corrected candidate `c593ce4f` with no mandatory finding; the integrated head `b472e691` adds records only. The resulting main passed
its checks; the branch is deleted and its history retained. Fixed context packets (M3) and a
documentation index or semantic backend (M4) are deferred.

## What M2 shipped

- **Ranked recall beside the literal lookup.** `lookup QUERY` keeps the literal search, its four
  keys and its records. `lookup QUERY --mode ranked` is a deterministic keyword ranking over the
  two catalogs of one snapshot, with the output schema `ontokin.memory-lookup/1`: the original
  record with its sources and bindings, the reasons, warnings, the computed assessment,
  diagnostics, limitations and navigation; filters for kind, tag, capability, status and
  execution mode; history only on request; a strict mode; five results by default and at most
  twenty; a budget of 20,000 characters (a measured departure from the brief's 12,000,
  [LIMITS-CHECK](LIMITS-CHECK.json)); counts of everything left out; `--ref` for one commit. No
  alias table, no index, no inference.
- **Recorded recall and closeout reconciliation.** [ontokin-session](../../../../.agents/skills/ontokin-session/SKILL.md)
  runs the ranked recall after the mode's required reads and records it in the session checkpoint,
  whose template gained one line; [ontokin-learning](../../../../.agents/skills/ontokin-learning/SKILL.md)
  carries the eight closeout steps and the four dispositions; [ontokin-delivery](../../../../.agents/skills/ontokin-delivery/SKILL.md)
  and [PROTOCOL section 6](../../../workflow/PROTOCOL.md#6-memory-knowledge-and-learning) refer to it.
- **Maintenance tools.** `knowledge-summary --write/--check` renders and checks the marked
  capability summary of [KNOWLEDGE.md](../../../workflow/KNOWLEDGE.md#capability-summary) from the
  knowledge catalog; `memory-apply` applies a validated catalog candidate only where the expected
  digests still hold and reuses a change already applied; `memory-audit --task` selects records by
  their origin.
- **Policy, revision 3.** [MEMORY-POLICY](../../../workflow/MEMORY-POLICY.md) adds the rules of
  recall, recall at session start, closeout reconciliation, the summary, the write path and the
  recovery after an interrupted write. The catalogs' data contract is unchanged.
- **Catalog changes.** The capability `localized-repair-qualification` now states what C272
  qualified and what it does not; the lesson `memory-routine-driver-partial-copy` records why a
  test that validates the whole checkout fails under the routine driver.
- **Tests.** 35 new tests in `tests/test_workflow_memory.py`, on fixture repositories with real
  bytes and the helper's own reader; `tests/test_chat_workflow.py` unchanged.

## First-release checklist (MB section 17)

| Item | State | Evidence |
| --- | --- | --- |
| CL-01 Versioned readers and the explicit migration preserve the catalog and history | Done (M1) | [M1 report](../m1/REPORT.md), [M1 COMPARISON](../m1/COMPARISON.json) |
| CL-02 Exact source bindings and truthful historical and current diagnostics | Done (M1, used by M2's assessments) | [M1 acceptance](../m1/ACCEPTANCE.md); MEM-AC-04 to MEM-AC-09 |
| CL-03 Ranked bounded recall is useful on the frozen evaluation set | Done within the published limits: core 12/12, held-back 6/6, no misleading result; two open misses | [RETRIEVAL.md](RETRIEVAL.md) |
| CL-04 Legacy CLI consumers have a tested compatibility path | Done: the literal default unchanged, tested for both catalog versions; callers listed | MEM-AC-22; [task record](../../../workflow/tasks/MEMORY-M2-20261128/task.json) `lookup_callers` |
| CL-05 Read commands stay offline and non-mutating | Done | MEM-AC-13 |
| CL-06 Known summary drift corrected with the original limits kept | Done: the hinge paragraph (M1), the generated summary and the C272 capability (M2) | [M1 GUIDE-CORRECTION](../m1/GUIDE-CORRECTION.md), MEM-AC-17, [CLOSEOUT-EXERCISES](CLOSEOUT-EXERCISES.md) |
| CL-07 Closeout reconciliation and a valid no-change capture are documented and exercised | Done; the procedure ran once by one worker, its corrections were not exercised again | MEM-AC-10, MEM-AC-16, [CLOSEOUT-EXERCISES](CLOSEOUT-EXERCISES.md) |
| CL-08 Canonical writes respect ownership and reject stale inputs | Done | MEM-AC-14, MEM-AC-15, [UPDATE-EXERCISES](UPDATE-EXERCISES.md) |
| CL-09 Focused tests and applicable checks have recorded outcomes and classified baseline failures | Done: only main's known baseline test does not pass | [CHECKS.json](CHECKS.json) |
| CL-10 An independent reviewer accepts the candidate | Done after one round of changes | [REVIEW](review/REVIEW.md), [RESPONSE](review/RESPONSE.md), [REVIEW-2](review/REVIEW-2.md) |
| CL-11 The merged revision is checked, evidence retained, push and integration observed, branch resolved | Done | [INTEGRATION.json](INTEGRATION.json) |
| CL-12 Task and session records say what shipped, what remains optional and the next product action | Done with this report | [task record](../../../workflow/tasks/MEMORY-M2-20261128/task.json), [SESSION](../../../workflow/tasks/MEMORY-M2-20261128/SESSION.md) |

## Acceptance cases

All 18 first-release cases, MEM-AC-01 to MEM-AC-17 and MEM-AC-22, passed at `ee0f7c92`, whose code
equals the code-final revision `3b723bd4`; [ACCEPTANCE.md](ACCEPTANCE.md) maps each to its tests or recorded exercises.
No case is uncovered. MEM-AC-18 to MEM-AC-21 do not apply to this release: they belong to M3
(fixed packets) and to an index or backend, neither of which exists.

## Measured retrieval

On the frozen evaluation set, version 1, at the final corpus revision `3bec31dc` on the Mac named
above. The ranking was frozen before the six held-back entries were opened (`6878352f`); the first
independent review then changed it, so these final numbers no longer count the held-back entries as
unseen, and they equal the numbers at `d7d12f47` and `f4a88cf6` in every class:

| Class | Literal | Ranked |
| --- | --- | --- |
| Core | 0/12 | 12/12 |
| Keyword | 2/4 | 4/4 |
| Paraphrase | 0/6 | 5/6 |
| No-match | 2/2 | 1/2 |
| Held-back | 1/6 | 6/6 |
| Misleading results | 2 | 0 |

The ranked misses are PP-01, a vocabulary gap that no alias table bridges, and NM-01, whose
no-match premise no longer holds since this scope's own lesson added the word "driver". The first
measurement, at `6878352f`, before that record existed, had no-match 2/2. Context size, run times
and causes: [RETRIEVAL.md](RETRIEVAL.md).

## Checks

At `ee0f7c92`: the workflow check, the helper's 119 tests, the 88 memory tests, the 71 doctor
tests, the documentation verifier and the summary's drift check passed. The routine driver ran at
the code-final revision `3b723bd4`, with the resolved temporary directory in a clean worktree: 5,077
unit tests whose only non-passing test is main's known baseline, with the same test ID and reason
as main's recorded run at `407fef2a`, and every other step passed. Two earlier runs are kept: at
`b249dbca` one new error in a test of this scope, which `4bfd28ab` resolved, and at `4bfd28ab` a run
that the review's code changes superseded. Not run: the `--full` visual job and the `--force-agent` job,
since no exporter, viewer or Agent/0.5 code changed (DEC-010). Resulting main: [INTEGRATION.json](INTEGRATION.json).

## This scope's own closeout

Disposition **`updated`**:
- one durable lesson, `memory-routine-driver-partial-copy`, recorded and reviewed by the update
  sequence;
- the capability `localized-repair-qualification` updated after C272;
- four entries re-reviewed after their sources changed: `memory-local-state-in-checkpoint` after
  PROTOCOL's change, and `MEM-001`, `MEM-002` and `accepted-source` after the edit of `GOAL.md`;
- the phrase "historical input admission: separate queued interface" in `GOAL.md`, first left for
  the owner (`review required`), then **changed with the owner's approval** in the session on
  2026-11-28 to "historical input admission: the separate C268 interface, exact historical bytes
  only" (`74c7ff93`). That approval sets aside, for this phrase, DEC-012's choice to change nothing
  in `GOAL.md`; the independent re-review covered the edit.

No persistent capture preference was added. The default of `lookup` stays the literal search.

## Deferred, with the brief's conditions

- **M3, fixed context packets** (MEM-AC-18 to MEM-AC-20): "Implement this after the core release,
  before a study that depends on controlled memory access", and "M3 should be tied to an actual
  evaluation need".
- **M4, a documentation index or semantic backend** (MEM-AC-21): "Consider it only if the
  evaluation set shows important misses after reasonable keyword and alias improvements."

## What remains open

- The ranked misses PP-01 (a reviewed alias table could close it) and NM-01 (a fixture version 2
  should replace the question with one checked against the catalogs of its time).
- 27 of the 42 catalog entries are unreviewed and `legacy_unverified`, and the capability `localized-repair-qualification` carries no review after its
  update.
- The ranked lookup does not search `origin`; `memory-audit --task` does. Documents outside the
  catalogs are never surfaced; that is M4's domain.
- The closeout procedure's corrections after its exercise were not exercised again by a worker.
- The re-review's optional points R2-O1 (a module comment still says 41 entries; there are 42), R2-O5 (a compact reference saves little now that it keeps scope, claim class and review) and R2-O6 (the output's lifecycle block does not name the two new exclusions) are left for the next change of the module.
- No product action is selected; CURRENT awaits the owner's direction. The plan ends with this
  release.

## Limits

- This is development memory. It gives no running 3D object memory, changes no language, trains
  no model and does not show that OntoKin improves agent performance. It qualifies no part of the
  language, completes no Blender baseline and demonstrates no comparative authoring benefit.
- Nothing is learned automatically: a session finds a record only by running the recall that the
  session skill names.
- The capability records say no more about C267, C268 or C272 than their reports state.
- The retrieval numbers describe 30 questions on one corpus revision (`3bec31dc` for the final
  measurement, `6878352f` for the first) on the Mac named above. They show no saving of tokens or time and no
  faster development. The implementer saw the 24 public questions; only six held-back entries were
  unseen until the ranking was frozen. No fresh-agent recovery run took place.
- The reviewer and both workers were subagents with fresh conversation context to which the
  application also gave the owner's private memory index; none of their work is described as a
  repository-only or clean independent test.
- The number of tests and checks is no evidence of correctness; the checks cover the commands
  that ran on this Mac.
