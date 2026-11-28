# Retrieval on the frozen evaluation set: literal and ranked lookup

Task [MEMORY-M2-20261128](../../../workflow/tasks/MEMORY-M2-20261128/task.json), step TASK-032.
Requirements REQ-044 and REQ-045 of TRD-20261128-54FA8D46. The measurement was taken after the
ranking was frozen and again at the candidate's corpus (see the section below). The full first result, with every question,
the first five entries of each mode and the reasons for each misleading result, is
[RETRIEVAL-RESULTS.json](RETRIEVAL-RESULTS.json) (SHA-256
`b714b3baf95f7bcfe0600914d3df8aed89c2d7dd27b64093d28971e28d458eef`).

## What was measured

- **Questions:** [retrieval-evaluation-v1.json](../../../../tests/fixtures/workflow_memory/retrieval-evaluation-v1.json),
  version 1 (SHA-256 `9818c214…`): 12 core questions EQ-01 to EQ-12, 4 keyword queries, 6
  paraphrases, 2 no-match questions, and 6 held-back entries (4 core, 1 paraphrase, 1 no-match).
  The expected IDs are relevance judgments, not evidence of verified applicability.
- **Corpus revision:** `6878352f69ff49d8c6a99d1ee50eea2ed3fb743d`, clean, the same for both modes:
  memory catalog `1f5ce216…`, knowledge catalog `3bbde34b…`.
- **Commands:** each question once, as a caller runs it: `lookup QUERY` (literal) and
  `lookup QUERY --mode ranked --json` (ranked), with no other option, by
  [measure_retrieval.py](measure_retrieval.py), on the M2 worktree's `.venv` (CPython 3.12.13,
  macOS 26.6.2, arm64). Measured at 21:26Z on 2026-11-28.
- **Scoring:** the fixture's own rules: a hit when the primary record is among the first five
  entries (for a no-match question, when nothing is returned); a misleading result when a returned
  entry is superseded, historical or proposed without a warning that names it, is listed among the
  question's exclusions and presented as current, carries a support or applicability verdict that
  the audit of the same snapshot does not compute, or breaks the question's execution-mode scope.

## The held-back entries

A separate subagent wrote them at 2026-11-28T20:41:25Z into
`<OntoKin-local>/memory-m2/held-back/`, outside the checkout, and reported only their file's
identity (SHA-256 `a7d5a98c9e52354961597965aa9bac57178423423c249dfdea49f6f4670a1e03`), the counts
per class and the IDs. The Director, who implemented the ranking, recomputed the digest and did
not open the file. The ranking was frozen in commit `6878352f`, which records the code revision
`85f4d89f` and the SHA-256 of `tools/workflow_memory.py` (`de79b9af…`) and
`tools/chat_workflow.py` (`2ab9c676…`); the measurement found the same digests. The measurement
opened the file at 21:26:17Z (literal) and 21:26:25Z (ranked). The application also gave the
writing subagent the owner's private memory index, which holds nothing about these catalogs.

## Primary record among the first five

| Class | Literal | Ranked | Misses |
| --- | --- | --- | --- |
| Core (EQ-01 to EQ-12) | 0/12 | 12/12 | literal: all twelve |
| Keyword | 2/4 | 4/4 | literal: KW-01, KW-02 |
| Paraphrase | 0/6 | 5/6 | literal: all six; ranked: PP-01 |
| No-match | 2/2 | 2/2 | none |
| Held-back, core | 0/4 | 4/4 | literal: HB-01, HB-03, HB-05, HB-06 |
| Held-back, paraphrase | 0/1 | 1/1 | literal: HB-02 |
| Held-back, no-match | 1/1 | 1/1 | none |

The ranked mode meets the target for the core questions: every primary record is among the first
five. Of the 27 questions with a primary record, 26 hit, and the primary record ranks first in 21
of them; it ranks fifth for EQ-01, second for EQ-08, KW-02 and PP-05, and third for HB-06. For EQ-12 and
PP-04 the browser handoff record ranks first and carries the warning that it is declared for
browser sessions only and is no rule for other modes.

**Why the literal lookup misses.** It needs every word of the query in the listed fields, the
question mark included, so a question as phrased matches nothing. Of the keyword queries,
`hinge admission` returns seven entries with two superseded ones first and the primary record
sixth, and `source authority` does not match `MEM-001`, whose text says "authoritative".

**The ranked miss, PP-01**, "My push hung and never finished. Is it safe to just run it again?":
its informative terms are push, hung, never, finish, safe and run, and its primary record
`MEM-008` ("After an uncertain write or interrupted session, … before retrying. A timeout …")
contains none of them, so `MEM-008` is not even a candidate; three other entries match on single
words. The ranked mode applies no
alias, and no alias table exists. This miss stays in the denominator and is open work: a small
reviewed alias table could map such words, and the brief's condition for a semantic backend
(M4) is important misses after keyword and alias improvements.

## Misleading results

| Mode | Count | What |
| --- | --- | --- |
| Literal | 2 | For KW-01, `MEM-005` and `memory-c265-next-interface`, both superseded and listed among the question's exclusions, are returned first with nothing but their `status` field to tell them from current guidance |
| Ranked | 0 | Superseded records are left out by default and counted among the excluded statuses |

No result of either mode presented a support or applicability verdict that the audit of the same
snapshot does not compute: for the records that the literal mode returned, their stored review
verdicts equal the computed ones at this revision, and the ranked mode shows the computed
assessment.

## Context size and run time

| Mode | Output characters, all 30 questions | Largest output | Lookup time, all 30 | Slowest lookup |
| --- | --- | --- | --- | --- |
| Literal | 33,361 | 13,170 | 3.0 s | 0.11 s |
| Ranked | 484,304 | 25,361 | 29.2 s | 1.55 s |

Characters are those of each command's standard output; no token count was measured. The ranked
output is larger because it returns up to five entries with their full records, assessments,
warnings and diagnostics, while the literal lookup returns nothing for most of these questions; the
smaller literal output reflects missing answers, not efficiency. Each time includes the start of
the interpreter and the validation of the project; the ranked mode also assesses the entries that
it can return. `memory-audit` took 3.6 s on the working tree and 1.5 s with `--ref`. All times are
from the Mac named above.

## Measured again at the candidate's corpus

The scope's own closeout then added one memory record, `memory-routine-driver-partial-copy`
(commit `d7d12f47`), so the candidate's catalogs differ from those measured above. With the ranking
unchanged, the same SHA-256 for both files, both modes ran again on the same fixture at
`d7d12f4719fb089492dc692fca06aa9fd979db1f`
([RETRIEVAL-RESULTS-d7d12f47.json](RETRIEVAL-RESULTS-d7d12f47.json), SHA-256
`fdab7c83001b6f1d9b11f561da963a86b40d89b2fd36ed6da8a65f5b1f447758`):

- **Literal:** every row unchanged.
- **Ranked:** core 12/12, keyword 4/4, paraphrase 5/6, held-back 6/6 and no misleading result, as
  before, and every primary record keeps its rank. The no-match class falls to **1/2**: NM-01,
  "Which GPU drivers power the render farm shaders?", now returns the new record on the single
  term `driver` ("The routine driver runs …"). The question's premise, that none of its informative
  words occurs in the catalogs, was checked at the fixture's corpus revision `47e0194d` and no
  longer holds, and a keyword ranking cannot tell the two senses of the word apart. The miss stays
  in the denominator. Open work: a version 2 of the fixture that replaces NM-01 with a question
  checked against the catalogs of its time. The new record also enters the first five of seven
  other questions without displacing a primary record.
- **Size and time, ranked:** 505,636 output characters in all, the largest 26,967; lookups 30.1 s
  in all, the slowest 1.50 s; `memory-audit` 3.8 s on the working tree and 1.6 s with `--ref`.

## Measured again after the first independent review

The review of `e0a982f1` led to changes of the ranked lookup (`eb35a9dc`): a record with a
successor or with an earlier-context review is now left out by default like its status
counterpart, a compact reference keeps more fields, and new warnings note context-only support and
capability statuses; one record was re-reviewed (`b1466959`). The ranking therefore differs from
the frozen one, and since the held-back entries had been opened at 21:26Z, this measurement does
not present them as unseen. Both modes ran again at `f4a88cf67f48293ec299b1625218bda4f7828f0b`, a
clean tree whose code equals `3b723bd4`
([RETRIEVAL-RESULTS-f4a88cf6.json](RETRIEVAL-RESULTS-f4a88cf6.json), SHA-256
`7e7b2467e3f3f4785f2d5093fb6f93df3b1d18760ae8ca7f27e0364900a4b164`):

- Every class has the same numerator and denominator as at `d7d12f47` in both modes: ranked core
  12/12, keyword 4/4, paraphrase 5/6, no-match 1/2, held-back 6/6, no misleading result; literal
  unchanged. Two ranked rows, PP-01 and HB-01, order two non-primary entries differently, because
  the re-reviewed record now wins its ties.
- Ranked output: 510,226 characters in all, the largest 26,588. Lookups took 33.2 s in all and at
  most 1.80 s, and `memory-audit` 4.2 s and 2.0 s. These times are higher than above because the
  routine driver ran in another worktree at the same time.

After the owner-approved edit of `GOAL.md` and the re-review of the four entries bound to changed
sources, both modes ran once more at the final corpus `3bec31dc7b4ba37fa44f304afef673dae233e9c8`,
from a clean worktree ([RETRIEVAL-RESULTS-3bec31dc.json](RETRIEVAL-RESULTS-3bec31dc.json), SHA-256
`0ee2a3ad49a80c66cb1bdaef6e867c1421311e63e261255e4de88b2e2096c94e`): every scored field of every row
of both modes equals the measurement at `f4a88cf6`. The ranked output sizes differ slightly: 35
characters less per row, the branch name that a detached checkout lacks, and more for EQ-01 and
EQ-02, whose re-reviewed records carry longer rationales.

## Effort of capture and reconciliation, as observed

- The scope's reconciliation of `localized-repair-qualification` after C272 changed two files
  (`docs/workflow/knowledge.json`, `docs/workflow/KNOWLEDGE.md`) through seven helper commands
  after the candidate was written: `memory-apply` twice, `knowledge-summary` three times, `check`
  and `memory-audit` ([CLOSEOUT-EXERCISES.md](CLOSEOUT-EXERCISES.md)).
- The closeout-exercise worker took 65 tool calls and about 16 minutes (239,127 subagent tokens)
  for three closeouts; its fixture commits changed four files and one file.
- The held-back writer took 21 tool calls and about 11 minutes (164,250 subagent tokens).

No recovery run of a fresh agent with and without the ranked recall took place, so no recovery
accuracy is reported.

## What this does not show

- These are 30 questions on one corpus revision of 41 entries. They show the behavior of the two
  modes on these cases, not general retrieval quality, and they show no saving of tokens or time,
  no faster development and no better engineering.
- The Director saw the 24 public questions and ran them during development, before the freeze.
  After seeing those runs three general changes were made: an ID that is a plain word, such as
  `hinge`, no longer counts as named inside a longer query; identifiers stay whole in a query; and
  the default budget became 20,000 characters, from the measured size of the entries. None is a
  rule for one question. Only the six held-back entries were unseen by the implementer until the
  freeze, and six entries are few.
- The expected IDs are the fixture writers' relevance judgments.
- A no-match question holds only for the catalogs against which it was checked; as the corpus
  grows, a word of it can appear in a new record, as NM-01 shows.
- The misleading-result rules catch the stale states they name. Their third rule compares the
  ranked lookup's assessment with the audit's, which is the same computation on the same snapshot,
  so it cannot fail in the ranked mode; and none of the rules would have caught a record with a
  successor or with an earlier-context review returned as current, which the first independent
  review found by counterexample and `eb35a9dc` corrected.
