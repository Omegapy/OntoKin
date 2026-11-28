# Closeout exercises (MEM-AC-10 and MEM-AC-16) and the scope's dispositions

Task [MEMORY-M2-20261128](../../../workflow/tasks/MEMORY-M2-20261128/task.json), step TASK-029.
Requirements REQ-036 and REQ-037 of TRD-20261128-54FA8D46.

The tool parts of these cases are covered by the focused tests `CloseoutToolTests` and
`WorkIdentityTests` in [test_workflow_memory.py](../../../../tests/test_workflow_memory.py). The
procedure itself was exercised by a worker that followed the changed skill, as recorded below,
and the scope applied it to the state it found, as recorded at the end.

## The worker and what it was given

- **Worker:** a separate Claude Code subagent (type general-purpose) with fresh context, started
  by the Director on 2026-11-28 with the Agent tool; model not overridden (it names itself Opus
  5.5). As M1 observed (`memory-subagent-private-memory`), the application gives such a subagent
  the owner's private memory index; the exercise is therefore not described as free of private
  memory. Observed effort: 65 tool calls in about 16 minutes (969 s), 239,127 subagent tokens.
- **Procedure:** the sections "Reconcile at closeout" and "Capture under current ownership" of
  `.agents/skills/ontokin-learning/SKILL.md` as committed in `02b5b021` (SHA-256 `b6b22406…`), and
  the section "Changing the catalogs" of `docs/workflow/MEMORY-POLICY.md` revision 2. Revision 3
  was committed at 21:15:33Z, after the worker's fixture commits; it changed none of the eight
  steps.
- **Fixture:** a schema-2 project with Git history, built outside the checkout at
  `<OntoKin-local>/memory-m2/closeout-run/repo`: C0 `5c58a053` (milestone one: `VALUE = 1`, the
  report `evidence/report-milestone-1.md`, the capability `feature`), C1 `5b674e0f` (milestone
  one's closeout: lesson M02 reviewed and bound to C0's blobs), C2 `fb98e305` (task T2: the
  feature gains `wider()` and a second report; no catalog change), C3 `5475abfd` (task T3: a typo
  fix in the user guide).
- **Helper:** the M2 worktree's `tools/chat_workflow.py` with `--root` on the fixture. The worker
  wrote only beside the fixture; the worktree stayed clean.
- **Record:** [closeout/EXERCISE-RECORD.md](closeout/EXERCISE-RECORD.md), the worker's own record,
  committed unchanged (SHA-256 `df8205fdfb68e7cbfc1da0a073d2a4e03ab5ea9f1a06dd458d2f44b4bc0f24d8`).
  Its 63 raw logs stay beside the clone in `<OntoKin-local>/memory-m2/closeout-run/logs/`.

## What happened

| Exercise | Outcome | Disposition |
| --- | --- | --- |
| 1. Closeout of T2, the later milestone (MEM-AC-10) | `memory-audit --path src/feature.py` and `--capability feature` found the capability `feature` and the lesson M02 through the reverse map; M02's inputs had changed (`source_changed`, `needs_review`). The worker updated `feature` (description, limits, sources, bindings, origin T2 and a self-review) and set M02 to `historical` with a new self-review, by the update sequence with `memory-apply` and expected digests, rendered the summary and committed C4 `11dab366`. | `updated` |
| 2. Closeout of T3, the typo fix (MEM-AC-16) | No record, capability or term cites the changed files; the ranked lookup found nothing; no catalog changed. Commit C5 `a0f1d903` holds only T3's task record. | `no durable change` |
| 3. Repeated closeout of T2 (MEM-AC-16) | Working from the committed state only, the worker found T2's disposition, `feature` with origin T2 and its pinned report binding, and M02 as historical; nothing was added. Running `memory-apply` again with the original digests reported `already_applied` for both catalogs and wrote nothing. | none added |

Throughout, `evidence/report-milestone-1.md` kept SHA-256
`8ee11eed2c79f45e3da780179fdda732e69ec88f89e756707a5e91b101867e98`, in the working tree and in the
C4 blob. The worker ran no test of the fixture: its update of `feature` rests on reading the code,
and its record says that the report's "Tests passed at C2" has no receipt.

## The worker's feedback and what the scope did with it

| Feedback (record, "Procedure feedback") | Disposition |
| --- | --- |
| 1. The skill rendered the summary before the catalogs were applied | Corrected in the commit that follows this exercise: step 7 now applies the catalogs, then runs `knowledge-summary --write`, and commits catalogs, guide and disposition together |
| 2. "Prepare the candidate in the assigned worktree" against a candidate outside the checkout | Corrected in the policy's step 3 |
| 3. A candidate cannot be audited before it is written | Step 4 now says that `memory-apply` without `--write` validates the candidate and that `check` and the audit run on the worktree after it is applied and before the commit, the publication boundary |
| 4. `knowledge-summary --write` takes no digest; the guide and the disposition belong in the commit | The policy now limits the digest rule to catalog writes and says why, and names the files of the commit |
| 5. `check` does not detect summary drift; `memory-apply`'s next step omits the summary | `memory-apply`'s next step now names `knowledge-summary --write` and the disposition. `check` is unchanged: the drift check stays the explicit `knowledge-summary --check` (REQ-038) |
| 6. No search by the identity of the work | `memory-audit --task ID` now selects the records whose `origin` names the task, and the audit shows each record's `origin`; the skill's step 2 names it. The ranked lookup still searches the fields that REQ-029 lists, not `origin` |
| 7. Outcomes, statuses and dispositions are not mapped | The policy maps each outcome to a record and a disposition |
| 8. A status change withdraws a review; who re-reviews | The policy now says so and what a new review names |
| 9. Where the disposition goes; stale `next_action` | Step 8 now says to update the task's next action. The fixture had no session checkpoint; the real records have one |
| 10. What evidence suffices | Step 1 now says that the closeout reruns no check and that an unreceipted statement supports no verified claim |
| 11. Diagnostics on historical records | The policy now says that they stay visible and ask for no action |
| 12. The ranked lookup proves no absence | Step 2 now says so and adds `--include-history` |
| 13. Uncatalogued documents are not surfaced | Kept as a limit: the first release searches the curated records only (REQ-034); a documentation index is M4 |
| 14. "Substantive" is undefined | Kept: the term is PROTOCOL's; the no-change disposition covers small work |
| 15. Publication was not exercised in the fixture | Kept: the fixture has no remote; this task's own integration exercises publication |

The corrections change the order of one command and the wording of the steps; they were not
exercised again by a worker. The independent review of the candidate covers the corrected text.

## On the state that the scope found

These two dispositions were made by the Director of MEMORY-M2-20261128, as the scope's
canonical writer, by the changed closeout procedure. They are recorded here and in
[task.json](../../../workflow/tasks/MEMORY-M2-20261128/task.json).

### The capability `localized-repair-qualification` after C272: `updated`

- **Found:** C272 closed on 2026-11-28 with three new memory records and no change to the
  knowledge catalog (TRD, "Facts observed that MB does not state", item 3). The capability cited
  C253, C255 and C261 only, and its limits read "Complete semantic, source/rebuild, native/model
  trial and comparative-benefit claims are not established by component results."
- **C272's own sources:** its [report](../../localized-repair-c272/REPORT.md) states that one command
  ran the three frozen C253 cases through the Agent/0.2 route, that the accepted edits, the 126
  poses at seven sampled times and the clean rebuilds checked out, with a scripted client and no
  model, and that the result "qualifies this machinery on that family only. It is not an unseen
  test and says nothing about authoring advantage." Its section "Limits that go with every result"
  names the delivered semantic metadata, the missing live physics and the untested destinations.
- **Decision:** the record's limits were stale but its status `partial` and description still
  hold. The limits now read: "C272 qualified the C253 edit, animation-pose and clean-rebuild route
  for the three frozen cases of one public, previously used keyed-rack family, on one host, with a
  scripted client and no model; its semantic values are delivered producer metadata checked
  against C255's expectations. Complete semantics, other families, unseen tests, live physics,
  destinations other than the offline viewer, native or model trials and comparative benefit are
  not established." The report joined the record's sources.
- **How:** the update sequence of the policy. Baseline `02b5b021` with memory `1f5ce216…` and
  knowledge `5a097fe1…`; the candidate was prepared outside the checkout
  (`<OntoKin-local>/memory-m2/catalog-updates/c272-capability/`); `memory-apply` planned
  `already_applied` for memory and `replace` for knowledge; `--write` replaced
  `docs/workflow/knowledge.json` only; `knowledge-summary --check` then reported drift (result 1),
  `--write` rendered the section again and the next check reported none; `check` passed. Commit
  `ee70eae3`.
- **Left open:** the record has no review and no binding; the audit reports it as
  `legacy_unverified`, with the report among its unbound citations. A reviewed binding is open
  work for a later closeout.

### The phrase in `GOAL.md`: `review required`, then `updated` with the owner's approval

- **Found:** `GOAL.md` line 29 reads `[C260](docs/engineering/localized-repair-c260/README.md)
  unchanged; historical input admission: separate queued interface`. Since C268, historical hinge
  input admission is implemented within finite limits: the capability
  `hinge-historical-admission` is `partial`, "Exact historical byte identity only".
- **Decision:** the phrase is out of date, but the same paragraph of `GOAL.md` delegates "exact
  component states" to STATUS and CURRENT, and `GOAL.md` is outside this scope's writes
  (DEC-012). It stays unchanged: `git diff 47e0194d -- GOAL.md` is empty.
- **Proposed wording, for the owner's decision in the closing report:** `[C260](…) unchanged;
  historical input admission: the separate C268 interface, exact historical bytes only.`
- **Afterwards:** the owner approved this wording in the session on 2026-11-28. That sets aside,
  for this phrase, DEC-012's choice to change nothing in `GOAL.md`. The scope's writer applied it in
  `74c7ff93` as a reviewed edit; the entries `MEM-001`, `MEM-002` and `accepted-source`, which bind
  `GOAL.md` as a current input, then needed review, and their re-reviews pin the new version, since
  the statements they cite did not change.
