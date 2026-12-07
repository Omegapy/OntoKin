# Before and after: `ontokin.author/0.2` and `0.3` on C284's spent variants

TASK-021; REQ-012, REQ-013, REQ-009 and REQ-010; the plan's DEC-013. The figures come from
[records/before_after.py](records/before_after.py), which reads the raw records beside the clone. They are written
to [evidence/AFTER.json](evidence/AFTER.json) and [evidence/EXIT-MEASURE.json](evidence/EXIT-MEASURE.json), and for
the first round to [evidence/AFTER-FIRST.json](evidence/AFTER-FIRST.json) and
[evidence/EXIT-MEASURE-FIRST.json](evidence/EXIT-MEASURE-FIRST.json).

**Every figure here is an engineering measurement on development cases that the interface was tuned on.** The ten
spent variants of C284 were run before by C285, and this scope's repairs were read from attempts on the same
assemblies. The figures state no advantage of either route and no outcome of C284's frozen rule. They are not a
result of the comparison.

## What is compared

| Measurement | Attempts | Interface and code | Role here |
| --- | --- | --- | --- |
| Before | C285's 30 OntoKin measured attempts (M…), from [evidence/BEFORE.json](evidence/BEFORE.json) | `ontokin.author/0.2`, `ontokin/authoring` tree `2337f018` | the before side |
| First after | A01 to A30, 2026-12-07 15:32 to 15:37 UTC | `ontokin.author/0.3` at `edc05a91`, code identity `sha256:bb285a6f…059f` | a development measurement (DEC-013): `ontokin/authoring` changed after it |
| After | B01 to B30, 2026-12-07 16:48 to 16:53 UTC | `ontokin.author/0.3` at `39f57ea6`, code identity `sha256:310720c0…3da7` | the measurement of the exit measure |

Every measurement ran the ten spent variants three times each, on the OntoKin route only, with `claude-opus-5-5` at
effort `medium` through the kept client 2.1.332 and C285's limits of an attempt. Each attempt was scored by C284's
frozen scorer. The attempts are listed in [AFTER-ATTEMPTS.md](AFTER-ATTEMPTS.md). The Blender/Python medians are
C285's, as [evidence/BEFORE.json](evidence/BEFORE.json) gives them; no attempt of that route was started.

## The exit measure

The exit measure was fixed in advance (DEC-013; REQ-013). It is met when, on every one of the five kinds of task,
the OntoKin median of counted tokens is at most twice the Blender/Python median of C285. The factor is fixed, no
kind and no attempt is left out, and an unsuccessful attempt stays in its median. **The second after-measurement
meets it on all five kinds.**

| Kind | OntoKin median, after (6 attempts) | Blender/Python median, C285 | Ratio | At most 2 | Limit | Success, after |
| --- | --- | --- | --- | --- | --- | --- |
| construction | 25,822.5 | 20,329.5 | 1.2702 | yes | 40,659 | 6/6 |
| local-edit | 15,999 | 10,263.5 | 1.5588 | yes | 20,527 | 6/6 |
| dependent-change | 16,317 | 13,061 | 1.2493 | yes | 26,122 | 6/6 |
| replacement | 25,187 | 19,003 | 1.3254 | yes | 38,006 | 6/6 |
| recovery | 23,766 | 14,825.5 | 1.6030 | yes | 29,651 | 6/6 |

No attempt of the after-measurement was unsuccessful, and no count is a lower bound: the client reported every
attempt's final usage.

The first after-measurement missed the measure on construction alone. Its median there was 46,402, a ratio of
2.2825 against the limit of 40,659. Its other four kinds were within their limits. It is kept as a development
measurement. What it showed and how the design was revised is in [the section below](#the-first-round-and-the-revision).

## By kind of task, before and after

Medians are over the six attempts of a kind, or the thirty of a measurement. Sums are given for calls, refusals and
errors. A request is a model request; its context is the tokens it sent (input, cache creation and cache read).

| Kind | Measurement | Success | Median requests | Median context, first request | Median context, last request | Calls that read | Calls that change | Refusals | Errors by code | Median counted tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| construction | before (0.2, C285) | 5/6 | 26.5 | 4,666.5 | 56,420 | 157 | 55 | 4 | invalid_arguments 2, service_error 11 | 896,548.5 |
| construction | first after (development) | 6/6 | 6 | 3,102 | 11,144 | 38 | 7 | 1 | 0 | 46,402 |
| construction | after | 6/6 | 4 | 3,118 | 9,549.5 | 24 | 6 | 0 | 0 | 25,822.5 |
| local-edit | before (0.2, C285) | 6/6 | 7.5 | 4,511.5 | 17,408.5 | 46 | 9 | 3 | result_too_large 4 | 83,807.5 |
| local-edit | first after (development) | 6/6 | 3 | 2,946 | 6,550.5 | 12 | 6 | 0 | 0 | 15,823.5 |
| local-edit | after | 6/6 | 3 | 2,963 | 6,603.5 | 12 | 6 | 0 | 0 | 15,999 |
| dependent-change | before (0.2, C285) | 6/6 | 9 | 4,523.5 | 19,621 | 55 | 7 | 1 | result_too_large 11, service_error 1 | 99,525 |
| dependent-change | first after (development) | 6/6 | 3 | 2,956.5 | 6,708 | 12 | 6 | 0 | 0 | 16,171 |
| dependent-change | after | 6/6 | 3 | 2,975 | 6,808 | 12 | 6 | 0 | 0 | 16,317 |
| replacement | before (0.2, C285) | 6/6 | 10.5 | 4,536.5 | 25,536.5 | 72 | 7 | 1 | invalid_arguments 6, result_too_large 8 | 145,689.5 |
| replacement | first after (development) | 6/6 | 4 | 2,970.5 | 9,063 | 21 | 6 | 0 | 0 | 24,781.5 |
| replacement | after | 6/6 | 4 | 2,988.5 | 9,245.5 | 18 | 7 | 0 | invalid_arguments 1 | 25,187 |
| recovery | before (0.2, C285) | 6/6 | 10 | 4,522.5 | 18,639 | 52 | 15 | 9 | result_too_large 10, service_error 1 | 117,674 |
| recovery | first after (development) | 6/6 | 4 | 2,956.5 | 7,289.5 | 12 | 12 | 6 | 0 | 23,566.5 |
| recovery | after | 6/6 | 4 | 2,974 | 7,367 | 12 | 12 | 6 | 0 | 23,766 |
| all | before (0.2, C285) | 29/30 | 10 | 4,523.5 | 20,163.5 | 382 | 93 | 18 | invalid_arguments 8, result_too_large 33, service_error 13 | 127,266 |
| all | first after (development) | 30/30 | 4 | 2,956.5 | 7,492.5 | 95 | 37 | 7 | 0 | 22,299 |
| all | after | 30/30 | 4 | 2,975 | 7,578 | 78 | 37 | 6 | invalid_arguments 1 | 22,494.5 |

The before side's one unsuccessful attempt, M01 (construction), ended at the tool-call limit without a result event.
Its 1,618,382 counted tokens are a lower bound, so every sum of the before side that includes it is a lower bound
too. It is the largest of its groups, so their medians do not change (C285's report, section 11). The counted tokens
of the thirty attempts were at least 9,059,018 before and 649,218 after. The first after-measurement counted 747,076.

## The spelling of a literal, previews, tool definitions and the first request

| Item | Before (0.2, C285) | First after (development) | After |
| --- | --- | --- | --- |
| Refusals and errors whose result names `found 'mm'` (the spelling of a literal) | 8, in 8 of 30 attempts (M04, M20, M23, M27, M34, M39, M56, M60) | 0 | 0 |
| Preview calls | 15, in 9 of 30 attempts | 0 | 0 |
| Tool definitions of the model's listing | 13 tools, 6,578 characters of compact JSON | 9 tools, 3,788 characters | 9 tools, 3,860 characters |
| Median context at the first request | 4,523.5 | 2,956.5 | 2,975 |

The tool definitions were computed in the checkout from `registry.tool_definitions('model')`, whose code identity
equals the candidate's. The first request's context holds the system text, the tool definitions and the statement.
D12 added 72 characters to two purposes, which is why the first request's context grew by about 18 tokens between
the two rounds.

## What the breakdown shows

- **Construction (B01, B06, B11, B16, B21, B26).** Each attempt made four requests:
  1. the card;
  2. `design`, `components` and help on `parametric`, together;
  3. one `instantiate` of all the parts, accepted at once;
  4. the answer.

  No attempt read help on `construction` or read anything after the change. Each request's context was 3,107 to
  10,163 tokens.
- **Replacement.** B19 (LP-S4) sent `part` as `lamp_post.lantern_middle`, the part's path, where `replace` takes
  the part's name. The interface refused it as `invalid_arguments`, naming the pattern. The next request, with
  `lantern_middle`, was accepted. That one extra request is why B19 counted 33,424 tokens. The five other
  replacement attempts made three or four requests and counted 21,342 to 26,307 tokens. This is recorded as
  observed and not repaired: a change of `ontokin/authoring/` now would make this measurement a development
  measurement as well (DEC-013).
- **Recovery.** The six refusals are the cases' own. Each statement's preferred value is refused, as the case
  intends, and its fallback is then accepted.
- **Local edit and dependent change.** Eleven of the twelve attempts made three requests: the card with
  `design`, then one `edit`, then the answer, as in the first round. B02 read the card and `design` in two requests.
  D12 added a path to each derived value in `design`, which made the design view 90 to 136 bytes longer in these
  cases. Their medians moved by 1.1% (local edit) and 0.9% (dependent change) between the two rounds.

## The first round and the revision

The first after-measurement, A01 to A30 on `edc05a91`, missed the measure on construction. Its six construction
attempts made five to seven requests. Two causes were found in them:

- **Help after `components`.** Every attempt read help after `components`, in a request of its own. `components`
  gave neither the request form of `instantiate` nor the rule that a part's value names the assembly's value by its
  path. One attempt wrote `self.pole_radius`, the form in which `design` showed derived values, and was refused.
- **A read after the change.** Five of the six read `design` or `inspect` after an accepted `instantiate`, to see
  the new parts' bindings, which the change result did not give.

The design was revised first in the specification's section D12 (`e0a8da8d`), then in code (`de223570`), within the
scope's box and its ceiling:

- `components` gives the request form of `instantiate` and the binding rule;
- each derived value in `design` has its path;
- each part that `instantiate` adds carries its bindings in the change result.

No bound, refusal or outcome changed. Two practice construction attempts confirmed the repair before the new
candidate was fixed: D15 and D16, three requests each, development figures. The new candidate's required checks
showed no new or worsened failure ([evidence/CHECKS-MEASURED.json](evidence/CHECKS-MEASURED.json)). The measured candidate is
`39f57ea6`. The reviewed revision `1e2e711e` and the final candidate `d93b9638` have the same `ontokin/authoring` tree,
`8063d6fc`, and so the same code identity. `d93b9638` adds two test files after the review
([evidence/review/RESPONSE.md](evidence/review/RESPONSE.md)).

## Limits of this measurement

- The cases are development fixtures: C284's spent variants. C285 ran them before, and this scope tuned the
  interface on the same two assemblies. A figure here says nothing about fresh assemblies, reserved tasks, a larger
  assembly or another model.
- One model at one effort, through one client, ran each case three times. No figure is a statistical estimate.
- The Blender/Python side was not run again; its medians are C285's.
- The before side ran `ontokin.author/0.2`, so the difference between the sides is the difference between the
  interfaces under the same model, client and limits. It is not a comparison of routes.
- The second measurement of the comparison, with a new freeze, new admissions and fresh tasks, is outside this
  scope. The decision record carries it forward only as a proposal.

## How to recompute

From a checkout at a revision whose `ontokin/authoring` is the candidate's, with the raw records beside the clone.
The paths `../OntoKin-local/...` hold from the main clone. From a worktree under `OntoKin-worktrees`, write
`../../OntoKin-local/...` instead, or give absolute paths:

```bash
.venv/bin/python -I -B docs/engineering/authoring-repair-c286/checks/breakdown.py --ledger ../OntoKin-local/c286/run/LEDGER.json --attempts ../OntoKin-local/c286/attempts --use second --output ../OntoKin-local/c286/checks/breakdown-second.json
```

```bash
.venv/bin/python -B docs/engineering/authoring-repair-c286/records/before_after.py --ledger ../OntoKin-local/c286/run/LEDGER.json --attempts ../OntoKin-local/c286/attempts --breakdown ../OntoKin-local/c286/checks/breakdown-second.json --use second --candidate docs/engineering/authoring-repair-c286/evidence/CANDIDATE.json --after ../OntoKin-local/c286/checks/AFTER-recomputed.json --exit ../OntoKin-local/c286/checks/EXIT-MEASURE-recomputed.json
```

For the first round, use `--use after` with `breakdown-after.json` and `--candidate
docs/engineering/authoring-repair-c286/evidence/CANDIDATE-FIRST.json`, in a checkout whose `ontokin/authoring` is
`edc05a91`'s. The tool definitions are counted in the checkout, and the script names a mismatch as a problem.

Two fields differ from the committed files unless they are given:

- **`measurement`** is the sentence passed with `--measurement`. Without it the field is `null`. The committed
  AFTER.json and EXIT-MEASURE.json carry their sentence, and so do AFTER-FIRST.json and EXIT-MEASURE-FIRST.json.
- **`ledger_counts`** is read from the ledger given. AFTER-FIRST.json was written when the ledger held 44
  attempts, and `evidence/LEDGER-FIRST.json` is the byte copy of the ledger at that point. With the live ledger of
  76 attempts, these counts differ.

The separate review computed both rounds again in these two ways, and with code of its own. It found no other
difference ([evidence/review/REVIEW.md](evidence/review/REVIEW.md)).
