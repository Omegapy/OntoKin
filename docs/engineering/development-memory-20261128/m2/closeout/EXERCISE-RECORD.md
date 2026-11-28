# Closeout exercise record

Worker: Claude Opus 5.5, acting in the fixture as Director and assigned canonical writer.
Run: 2026-11-28, about 21:04Z to 21:20Z.

## Inputs, scope and conventions

- Procedure followed: "Reconcile at closeout" and "Capture under current ownership" of
  `ontokin-learning/SKILL.md` (worktree copy and fixture copy identical, SHA-256 `b6b22406…`), and
  "Changing the catalogs" of `MEMORY-POLICY.md` **revision 2**, as committed in worktree commit
  `02b5b021`. Revision 3 (`b8837e12`, committed 2026-11-28T21:15:33Z) appeared after commits C4
  and C5 were made. Its eight steps are unchanged; see the procedure feedback, item 16.
- Helper prefix:
  `H = /Volumes/P-SSD/Omegapy/OntoKin-worktrees/memory-m2/.venv/bin/python -B …/tools/chat_workflow.py --root /Volumes/P-SSD/Omegapy/OntoKin-local/memory-m2/closeout-run/repo`.
  It was always run with `--root`, from `closeout-run/`.
- Fixture commits: C0 `5c58a053c444fe877d98e2a64c56cfc537d1a3ed`, C1 `5b674e0fa8c9cb9bb390d6a5c6573cd8c507eec0`,
  C2 `fb98e30544428c3ea3c634b4f3549c74c24739c1` (T2), C3 `5475abfd8c60acafef1ba499a69f64cc82208c6f` (T3).
- Writes: only inside `closeout-run/`. That covers the fixture repository (commits C4 and C5),
  `candidates/t2/` (the candidate), `scripts/build_t2_candidate.py` (the candidate builder),
  `logs/` (the raw output of every command named below) and this record. Two disposable clones,
  `candidates/t2-audit-clone` and `candidates/f8-variant-clone`, were created and then removed.
  Nothing was written in `/Volumes/P-SSD/Omegapy/OntoKin` or in the worktree: the worktree's
  `git status` is clean, and the main checkout shows only its three pre-existing entries.
- The fixture commits use the identity `Fixture closeout worker <fixture@example.invalid>`, set
  per command with `git -c`. No configuration was changed.
- No test of the fixture was executed. The closeout reconciles records only.

## Exercise 1: closeout of T2 (milestone two)

Starting state: `main` at C3 `5475abfd…`, with a clean working tree.

### Commands, in order, with their essential output

1. `$H check` gave exit 0 and "Workflow structure passed (3 tasks)."
2. `$H knowledge-summary --check` gave exit 0 with `drift: false`. The knowledge catalog's
   SHA-256 was `00bd93b9…`.
3. **Step 1 (identify).** `git diff --name-only C1 C2` listed `docs/workflow/CURRENT.json`,
   `docs/workflow/tasks/T2/task.json`, `evidence/report-milestone-2.md`, `src/feature.py` and
   `tests/test_feature.py`.
   - Evidence that T2 actually produced: `evidence/report-milestone-2.md`, which says "Tests
     passed at C2", and T2's check record, `python3 tests/test_feature.py` with result `passed`.
     Neither is a receipt, log or output digest.
   - Implementation at C2: `wider()` returns `VALUE + 1`. The test asserts `VALUE == 1` and
     `wider() == 2`.
4. **Step 2 (find related).** `$H memory-audit --path src/feature.py` matched 2 entries:
   - `memory:M02`: `current`, historical support `supported`, `identity_check: failed`,
     applicability `needs_review`, `retained`. Diagnostics: `source_changed` (impl),
     `source_changed` (test) and `review_required` ("inputs impl, test do not match the reviewed
     version").
   - `capability:feature`: `partial`, `unverified`, `unknown`, `unconfirmed`, `legacy_unverified`.
5. `$H memory-audit --path tests/test_feature.py` matched 1 entry, M02.
6. `$H memory-audit --path evidence/report-milestone-2.md` matched 0 entries.
7. `$H memory-audit --path docs/workflow/tasks/T2/task.json` matched 0 entries.
8. `$H memory-audit --path docs/workflow/CURRENT.json` matched 0 entries.
9. `$H memory-audit --capability feature` matched 2 entries, M02 and the capability `feature`.
   The reverse map listed `src/feature.py` → [capability:feature, memory:M02] and
   `feature` → [capability:feature, memory:M02]. **The capability `feature` was found through
   the reverse map**, both by path and by capability ID.
10. `$H lookup "feature wider value test milestone" --mode ranked --limit 5` returned 3 entries:
    M02 (score 13.05, warning `needs_review`), `feature` (9.89, `support_unverified`) and
    `feature-term` (1.07).
11. **Step 5 (duplicates, committed state).**
    - `$H memory-audit --ref 5475abfd… --path evidence/report-milestone-2.md`: snapshot
      `commit`, matched 0.
    - `$H lookup "T2" --mode ranked --include-history --ref 5475abfd…`: 0 candidates.
    - `$H lookup "report-milestone-2" … --include-history --ref …` returned `feature` and M02, on
      the tokens `report` and `mileston`. Neither of them cites the file.
    - `$H lookup "milestone two wider" …` returned `feature` and M02.
    - `git grep` at HEAD: only T2's own task record names `report-milestone-2`. No committed task
      record had a `closeout` field.
    - Literal `$H lookup T1` and `$H lookup T2` both returned `[]`, although M02's `origin.task`
      is `"T1"`.
12. **Update sequence, steps 1 and 2.** Recorded at 21:10:43Z, before any edit:
    - Baseline: HEAD `5475abfd…`, clean.
    - Expected digests: memory `895c543e7d7bddd11546c91ceef413f87621dd4597d77d328f4ea3b31e9917b2`
      and knowledge `00bd93b9f492aa246a0778009da8458823303d2a6c1500ec46b7484dd8ce2aec`. In both
      cases the working tree equals the HEAD blob.
13. **Step 3 (candidate).** I ran `python3 -I scripts/build_t2_candidate.py repo 5475abfd… <expected digests> 2026-11-28T21:11:28Z candidates/t2`.
    - It reads both catalogs from the baseline commit's objects and asserts their digests.
    - It wrote memory `8825a1023d91134e888aebc1fa09e4559a48bca243a9d09e554072c711165f97` and
      knowledge `375ce78a311a05d495cca888129f47d2c47d22e594861c1e0968bb5df0173e52`.
    - New `record_sha256` values: M02 `7cd1b8ae…`, feature `1d5c215c…`.
14. **Step 4 (validate).** `$H memory-apply --candidate-dir …/candidates/t2 --expect-memory-sha256 895c543e… --expect-knowledge-sha256 00bd93b9…`
    (check mode) gave `passed: true`, plan replace/replace and `written: []`.
15. **Step 4 (audit of the candidate).** Interpretation: the helper cannot audit a candidate
    directory (feedback item 3), so I cloned the fixture to `candidates/t2-audit-clone` and copied
    the candidate catalogs into the clone.
    - `check` gave exit 0.
    - `memory-audit` gave M02 `historical`, `supported`, `historical_only`, `retained`, with
      diagnostics `source_changed` ×2. It gave `feature` `partial`, `supported`,
      `identity_check: passed`, `reviewed_current` (target `5475abfd…`, working tree), `retained`,
      with no diagnostics.
    - `knowledge-summary --check` gave exit 1, with drift in the limits line.
16. **Step 5 (recheck).** `shasum` at 21:12:00Z showed both digests unchanged and HEAD unchanged.
    Step 6 (another writer) did not arise.
17. `$H memory-apply … --write` gave `passed: true`, plan replace/replace and
    `written: [memory.json, knowledge.json]`. The catalogs are byte-equal to the candidate.
18. **Skill step 6.** `$H knowledge-summary --write` reported `drift: true` and `written: true`.
    Section SHA-256 went from `08d823e1…` to `f99d97c2…`. A following `--check` gave
    `drift: false`. Only the limits row of the generated section changed.
19. Added `closeout` to `docs/workflow/tasks/T2/task.json`, placed after `completion`.
20. `$H check` gave exit 0. `$H memory-audit` (working tree, dirty) gave the same assessments as
    item 15.
21. **Diff review.** Four files changed: `KNOWLEDGE.md` (1 line), `knowledge.json`, `memory.json`
    and T2's `task.json`. `git diff -- src tests evidence` was empty.
22. **Commit C4**, `11dab3666b996f238ccd2b4c76d47ed866cc8a38` (21:12:39Z): "C4: closeout of task
    T2 (milestone two), disposition updated".
23. **Step 8 (read back).**
    - Blobs at C4: memory `8825a102…`, knowledge `375ce78a…`, report-milestone-1 `8ee11eed…`.
    - `check` gave exit 0 and `knowledge-summary --check` gave exit 0.
    - `memory-audit --ref C4` gave snapshot `commit` `11dab366…`. M02 was `historical`,
      `supported`, `historical_only`, `retained`. `feature` was `supported`, `reviewed_current`,
      `retained`.
    - My first read-back command mistyped `$C4:evidence/…`, which zsh expanded as a modifier, so
      that line hashed empty input. I reran it as `${C4}:…`, and the log holds the corrected
      output.

### Decisions for each affected claim

- **M02**, "The feature returns the value one, and its test checks exactly that.": decided
  **narrower scope, kept as historical**.
  - The bound C0 blobs still match, and at C0 the claim is true.
  - Since C2 the test also asserts `wider() == 2`, so "checks exactly that" is false for the
    current code. The claim holds only in its declared condition, "as of milestone one".
  - Per the skill ("use `historical` for valid old-context observations") and the policy ("An
    earlier result is true only in its earlier context → Keep it as `historical`"), I set
    `status: historical`. Its summary, sources, limitations, bindings, applicability and origin
    are unchanged.
  - Changing the status changes `record_sha256`, so I recorded a new self-review: `supported`,
    `historical_only`, `inspected_revision` `5475abfd…`, with a rationale naming the replaced C1
    review. The C1 review survives only in commit `5b674e0f`.
  - Nothing supersedes M02, so `superseded` was rejected.
- **`feature`**: decided **updated**. Its limits said "no wider behavior is established", which
  the C2 implementation contradicts.
  - Status stays `partial`.
  - Description: "Returns the fixed value VALUE = 1 and, through wider(), that value plus one."
  - Limits: "Milestones one and two only: VALUE is one and wider() returns two; no other behavior
    is established."
  - Sources gain `tests/test_feature.py` and `evidence/report-milestone-2.md`.
  - Bindings (git_blob): impl and test at C2 (`use: both`), report1 at C0 and report2 at C2
    (`evidence`).
  - Applicability condition: "as of milestone two (task T2, commit fb98e305)".
  - Origin: `{task: T2, work_ref: evidence/report-milestone-2.md}`.
  - Self-review: `supported`/`current`, at `5475abfd…`. Its rationale states that the support
    rests on inspection, and that "Tests passed at C2" is a narrative statement without a
    receipt.
- **`feature-term`** ("The fixture's one function.", authority `docs/decision.md`): unaffected.
  It was found only by the ranked lookup, and its authority did not change, so it is unchanged
  ("Change knowledge definitions … only with their authoritative source").
- **M01**: not related. It was not returned, and `docs/decision.md` is unchanged.
- **Step 4 (new lesson)**: none. The `wider()` fact belongs to the capability, and a parallel
  memory "lesson" would duplicate it.
- **Step 5 (duplicates)**: none existed in the committed state.

**Disposition (T2, `task.json` → `closeout`): `updated`.** Reason as recorded: "Capability
feature updated for wider(), with bindings pinned at fb98e305 and a recorded self-review; M02 kept
as historical, since its test also asserts wider() from fb98e305 on and the claim holds only as of
milestone one; no new memory record."

**`evidence/report-milestone-1.md` SHA-256**: before
`8ee11eed2c79f45e3da780179fdda732e69ec88f89e756707a5e91b101867e98`. After, in both the working
tree and the C4 blob, the value is the same. The Git blob is `09e2e782…` at C0 and C4.

## Exercise 2: closeout of T3 (typo fix)

Starting state: HEAD C4 `11dab366…`, clean.

1. **Step 1.** `git diff --name-only C2 C3` listed `docs/user-guide.md`,
   `docs/workflow/CURRENT.json` and `docs/workflow/tasks/T3/task.json`. The diff is "retuns" →
   "returns". The evidence is the corrected file and T3's check record (`check`, `passed`).
2. **Step 2.** `$H memory-audit --path` for each of the three paths matched 0 entries. The reverse
   map has no entry for any of them, so no capability ID is affected.
3. `$H lookup "user guide typo" --mode ranked --limit 5` returned 0 candidates.
4. `$H lookup "feature returns one" --mode ranked --limit 5` returned `feature` and
   `feature-term`. M02 was counted under `excluded_statuses: {historical: 1}`.
5. **Step 5 (committed state).**
   - `$H lookup "T3 user guide" --mode ranked --include-history --ref 11dab366…` returned 0.
   - `git grep` at HEAD found no T3 or `user-guide` entry in the catalogs. The only hits for T3's
     commit `5475abfd` are the `inspected_revision` of T2's two reviews, which are not T3
     records.
   - T3's committed record has no `closeout` field.
6. **Step 6.** `$H knowledge-summary --check` gave exit 0, with no drift.
7. **Decisions.** No affected claim. The correction changes no meaning, so `feature` and
   `feature-term` stay applicable. No durable lesson. No catalog change, so the update sequence
   was not run. Catalogs before and after: `8825a102…` and `375ce78a…`.
8. Added `closeout` to T3's `task.json`. `$H check` gave exit 0 and `knowledge-summary --check`
   gave exit 0.
9. **Commit C5**, `a0f1d90345d8f9eddfaa6fce3d89754ed41e6c98` (21:14:00Z): "C5: closeout of task
   T3 (typo fix), disposition no durable change".

**Disposition (T3): `no durable change`.** Reason: "A typo correction in docs/user-guide.md
('retuns' to 'returns') that changes no meaning; no record, capability or term cites the changed
files, and the work yields no durable lesson."

**`evidence/report-milestone-1.md` SHA-256**: `8ee11eed…` before and after.

Observed and not acted on (interpretation): `docs/user-guide.md` says "The feature returns one."
and does not mention `wider()`. This is documentation coverage and possible task work, not memory,
so nothing was recorded in the catalogs.

## Exercise 3: repeated closeout of T2 (resumed session)

Starting state: HEAD C5 `a0f1d903…`, clean. I relied on the committed state, not on exercise 1.

1. **State.**
   - `git status`, `git log`.
   - `git log -- T2 task.json + catalogs + KNOWLEDGE.md` listed C4 "closeout of task T2 …
     disposition updated", then C2, C1 and C0.
   - `git log --diff-filter=A` showed that T2's work entered at C2 `fb98e305`.
   - T2's committed record holds `closeout.disposition: updated`. Its `next_action` still says
     "Apply ontokin-learning's closeout reconciliation and record its disposition."
2. **Step 1.** C2's five changed files, as in exercise 1.
3. **Step 2.** `$H memory-audit --ref a0f1d903… --path …`:
   - `src/feature.py` and `tests/test_feature.py` each matched M02 (`historical`, `supported`,
     `historical_only`, `retained`, `source_changed` ×2) and `feature` (`supported`,
     `reviewed_current` at target `a0f1d903…`, inspected `5475abfd…`, `retained`, no
     diagnostics).
   - `evidence/report-milestone-2.md` matched `feature`.
   - T2's `task.json` and `CURRENT.json` matched 0.
   - `--capability feature` matched M02 and `feature`.
4. **Ranked lookups**, all `--include-history --ref a0f1d903…`:
   - "feature wider value test milestone" returned `feature` (origin T2), M02 (historical, origin
     T1) and `feature-term`.
   - "T2" returned 0. The C2 SHA returned 0. Literal `lookup T2` returned `[]`.
   - "report-milestone-2" returned `feature` and M02.
   - "evidence/report-milestone-2.md" ranked `feature` first on the whole token; M02, M01 and
     `feature-term` followed on partial tokens.
5. **Step 5 (identity of work and evidence, committed state).** I used `git grep` and JSON reads
   at HEAD, because no helper searches `origin`. Findings:
   - `feature.origin` is `{T2, evidence/report-milestone-2.md}`.
   - Binding `report2` is pinned at `fb98e305` with SHA-256 `2bba7325…`, equal to the report at
     HEAD. The impl and test bindings are pinned at `fb98e305`.
   - The M02 review rationale begins "Closeout of T2".
   - T2's `closeout` is `updated`. T3's is `no durable change`. T1 has none.
6. **Steps 3, 4 and 6.** The claims are unchanged since C4 and assess as intended at C5. No new
   lesson. `knowledge-summary --check` showed no drift and `check` gave exit 0.
7. **Result.** The committed state already represents T2's reconciliation truthfully, so I reused
   it. **Nothing had to be added**: no second disposition, no catalog change and no fixture
   commit.
8. **Supplementary retry check.** This relies on exercise 1's candidate, which the committed
   state does not name. `$H memory-apply --candidate-dir candidates/t2 --expect-memory-sha256 895c543e… --expect-knowledge-sha256 00bd93b9… --write`
   gave plan `already_applied` ×2 and `written: []`. The digests are unchanged.

**`evidence/report-milestone-1.md` SHA-256**: `8ee11eed…` before and after.

## Supplementary observation for feedback item 8

In a disposable clone of C5, I set M02 to `historical` while keeping the C1 review. `memory-audit
--path src/feature.py` then gave M02 historical support `unverified`, with `review_required`: "The
recorded review cannot be used: the record changed after its review…". The clone was removed.

## Procedure feedback

1. **Skill steps 6 and 7 are in the wrong order for the tool.** Step 6 says "Update the capability
   record when the evidence justifies it, then `knowledge-summary --write`", and only step 7
   "applies the change by the update sequence". However, `knowledge-summary --write` renders from
   the checkout's `knowledge.json`, so in the written order it renders the old catalog. I ran it
   after `memory-apply --write`.
2. **Where the candidate is prepared.** Policy step 3 says "Prepare the candidate in the assigned
   worktree.", but `memory-apply --help` requires a "directory outside the checkout", and revision
   3 says "the candidate's two files lie outside the checkout". My interpretation: the candidate
   files go outside, and the assigned worktree is where `memory-apply` writes and the commit is
   made.
3. **The candidate cannot be audited before it is written.** Policy step 4 says "Validate the
   complete candidate with `check` and the audit, and inspect its evidence." But `check` and
   `memory-audit` read only a checkout or a commit. `memory-apply` without `--write` validates
   structure and runs no audit. To audit before writing I needed a disposable clone. Otherwise the
   audit is possible only after `--write`.
4. **Unguarded writes and unnamed files.** The policy says "Every write path of the helper takes
   the expected digests of its inputs". `knowledge-summary --write` takes none: it accepts only
   `--check|--write`. The sequence also names only the two catalogs, and does not say that the
   guide and the task record's disposition belong in the same validated commit. I committed all
   four files together.
5. **Summary drift can be committed unnoticed.** `check` does not detect summary drift: in the
   clone, `check` passed while `knowledge-summary --check` exited 1. `memory-apply`'s `next` text
   ("commit both catalogs together and publish…") does not mention the summary either.
6. **No search by the identity of the work.** Step 5 says "Check for duplicates by the identity of
   the work and of its evidence". No helper searches `origin.task`, `origin.work_ref` or commit
   SHAs: lookup by "T2", "T1" or a SHA returns nothing, and the audit output omits `origin`. The
   evidence identity is exact only through `memory-audit --path`, and only when a record cites or
   binds that path. A grep by commit SHA gave a false lead: T3's commit appears as
   `inspected_revision`.
7. **Vocabularies are not mapped.** Step 3's outcomes ("stays applicable, needs a narrower scope,
   is superseded or needs review"), the lifecycle statuses and step 8's dispositions are not
   mapped to each other. Choosing `historical` and counting it as `updated` was my
   interpretation.
8. **Re-review after a status change.** Neither document says that changing a reviewed record's
   status requires a new review, as observed above, nor whether a self-review is acceptable, nor
   whether the replaced review is kept. "inspected_revision … at which the bound sources were
   inspected" is ambiguous when the sources are pinned at C0 and inspected at HEAD; I used HEAD.
9. **Where the disposition goes, and stale task state.** Step 8 says "in the task's existing
   closeout evidence and session checkpoint", but the fixture had neither a closeout field nor a
   checkpoint (`CURRENT.checkpoint` is null). Nothing says whether to update `next_action`. T1's,
   T2's and T3's still say "Apply ontokin-learning's closeout reconciliation…", so a resumed
   session reading only that field would redo the closeout. I left them unchanged.
10. **What evidence suffices.** Step 1 says "the evidence actually produced" and step 6 says "when
    the evidence justifies it", but neither says whether checks are re-run, or whether an
    unreceipted "Tests passed at C2" is enough. I re-ran nothing and relied on inspection.
11. **Diagnostics persist on historical records.** M02 keeps two `source_changed` diagnostics
    after becoming historical, because of "Keep it as `historical` with its original evidence".
    Nothing says whether its `use: both` bindings should stay. The persistent diagnostics may look
    like pending work in a later closeout.
12. **The ranked lookup is loosely specified.** "a bounded ranked lookup" has no rule for the
    query. Default recall hides historical records, so duplicate searches need
    `--include-history`. The ranked results include near neighbours on shared tokens (M02 for
    "report-milestone-2"), so the lookup cannot prove absence.
13. **Uncatalogued documents are not surfaced.** The reverse map finds only catalog-linked files,
    so T2's closeout cannot surface `docs/user-guide.md` (interpretation).
14. **"Substantive" is undefined.** "At the close of substantive verified work" does not say
    whether a typo fix qualifies. The policy's no-change row covered T3.
15. **Publication was not exercised.** Policy step 7 refers to "pull-request procedure" and the
    lease, but the fixture has no remote, PR or lease. I committed on the fixture's `main`, so
    publication was not exercised.
16. **Revision 3.** Revision 3 changes none of the eight steps. It names `memory-apply` and puts
    the candidate outside the checkout, which answers part of item 2, but step 3 still says "in
    the assigned worktree". Items 1 and 3 to 12 still apply to it as I read it, and its Recall
    section confirms that `origin` is not searched.
