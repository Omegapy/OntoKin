# The development round of C286

TASK-018; REQ-012; the plan's DEC-012. The round ran the ten practice cases once on the OntoKin route through
`ontokin.author/0.3`, read the records, repaired what they showed, and ran again only the practice cases that a
repair concerned. The figures for each attempt, the SHA-256 of each attempt's raw files and the medians by kind are in
[evidence/DEVELOPMENT.json](evidence/DEVELOPMENT.json). That record is written by
[checks/development_record.py](checks/development_record.py) from the ledger and the scope's breakdown
(`breakdown-development-2.json`, run on the same attempts).

**Every figure here is a development figure.** The practice cases are development fixtures, the interface was tuned
on them, and no figure in this record enters an exit figure. The after-measurement runs on the ten spent variants
(A01 to A30), which no attempt of this round touched. Both sets are development fixtures of C284, a known limit that
the decision record repeats.

## What ran

Every attempt used the kept client 2.1.332 (SHA-256 `5b8214f8…700f`) with `claude-opus-5-5` at effort `medium`, with
C285's limits of an attempt, under the owner's authorization ([OWNER-DECISIONS.md](OWNER-DECISIONS.md)). Each of the three
runs was announced in a message of its own before it started: at 13:53:22, 14:18:58 and 14:24:13 UTC, as read back
from the session record. The sequence script's preflight found no tracked change before each launch,
and each attempt's own record says the same.

| Attempts | Code | Started (UTC, 2026-12-07) | What it ran |
| --- | --- | --- | --- |
| D01 to D10 | `539dd832` | 13:53:26 to 13:55:12 | the round: the ten practice cases once |
| D11, D12 | `5f1cc404` | 14:19:02 to 14:19:27 | WB-P4 and LP-P4 again, after the repairs of D11 (specification `05f87b80`) |
| D13, D14 | `7ecd03ab` | 14:24:16 to 14:24:35 | WB-P4 and LP-P4 again, after D11's amendment (specification `a115132e`) |

The round started 14 of the 20 development attempts that were authorized and left 6 unused. It counted 403,077
tokens against the scope's ceiling of 12,000,000. No stop occurred, no resume was needed, no further launch was used,
every launch started an attempt, and every attempt left its records. Each attempt's second copy agrees with its
first. The ledger's fourteen attempts match the fourteen attempt directories one for one. The raw records lie
unchanged beside the clone under `OntoKin-local/c286/attempts/`, and their second copies are on the internal disk.

## Each attempt

Success means success by the frozen scorer. Requests are model requests; calls are tool calls. All 14 attempts ended
with the model's own end (`model_ended`), and all 14 succeeded.

| Attempt | Case | Kind | Code | Requests | Calls | Refusals | Errors | Counted tokens |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D01 | WB-P1 | construction | `539dd832` | 5 | 6 | 0 | 0 | 32,630 |
| D02 | WB-P2 | local-edit | `539dd832` | 3 | 3 | 0 | 0 | 16,282 |
| D03 | WB-P3 | dependent-change | `539dd832` | 3 | 3 | 0 | 0 | 16,715 |
| D04 | WB-P4 | replacement | `539dd832` | 5 | 6 | 2 | 0 | 40,857 |
| D05 | WB-P5 | recovery | `539dd832` | 4 | 4 | 1 | 0 | 24,033 |
| D06 | LP-P1 | construction | `539dd832` | 5 | 6 | 0 | 0 | 32,079 |
| D07 | LP-P2 | local-edit | `539dd832` | 3 | 3 | 0 | 0 | 14,783 |
| D08 | LP-P3 | dependent-change | `539dd832` | 3 | 3 | 0 | 0 | 15,132 |
| D09 | LP-P4 | replacement | `539dd832` | 6 | 7 | 0 | 1 (`service_error`) | 49,198 |
| D10 | LP-P5 | recovery | `539dd832` | 4 | 4 | 1 | 0 | 22,170 |
| D11 | WB-P4 | replacement | `5f1cc404` | 5 | 5 | 0 | 0 | 36,327 |
| D12 | LP-P4 | replacement | `5f1cc404` | 6 | 7 | 0 | 1 (`invalid_arguments`) | 48,705 |
| D13 | WB-P4 | replacement | `7ecd03ab` | 4 | 5 | 0 | 0 | 28,788 |
| D14 | LP-P4 | replacement | `7ecd03ab` | 4 | 5 | 0 | 0 | 25,378 |
| D15 | WB-P1 | construction | `de223570` | 3 | 4 | 0 | 0 | 20,719 |
| D16 | LP-P1 | construction | `de223570` | 3 | 4 | 0 | 0 | 20,884 |

D15 and D16 ran after the round, in TASK-021, after the repairs of D12 (below). The table's first sentence
covers them too: both ended with the model's own end and both succeeded.

## What was read, and the repair

- **D01, D06 (construction).**
  - Read: card, design, components, help on parametric components and on construction, then one `instantiate` of
    every part, accepted at once. The two help reads come before the change.
  - Repair: none. The construction came in one change, and its figure stood below the limit of its kind.
- **D02, D07, D03, D08 (local edit, dependent change).**
  - Read: card, design, one `edit`, accepted.
  - Repair: none. Three calls.
- **D05, D10 (recovery).**
  - Read: card, design, the statement's preferred value refused (`invalid_candidate`) as the case intends, then its
    fallback value, accepted.
  - Repair: none. The one refusal is the case's own.
- **D04 (WB-P4, replacement).**
  - Read: card, design, components, then three `replace` requests. The first was refused `invalid_arguments` (the
    new name equal to the part), the second `not_instantiable` (`offset` in `set`), and the third was accepted. Two
    requests went to rules that the card did not state and that each refusal named one at a time.
  - Repair: D11.1, the purpose of `replace` states its rules; D11.2, one refusal names every problem of the arguments
    and every parameter that cannot be set.
- **D09 (LP-P4, replacement).**
  - Read: card, design, components, help on `replace`, then `replace` with `detail: true`, accepted. Its next step
    pointed to `inspect`. `inspect` with fields `['bindings']` was answered `service_error` with the service's
    message, which names no field group. A second `inspect` with fields `['values']` (12,681 bytes) then read the
    new part's values.
  - Repair: D11.3, `inspect` refuses a field group it does not know, or one named twice, as `invalid_arguments`
    naming the groups; D11.4, the default listing's next step of an accepted change with detail points to
    `changed_parts`.
- **D11 (WB-P4 again).**
  - Read: card, design, components, then one `replace` with `detail: true`, accepted at once. The two extra
    requests of D04 are gone. The next step, as D11.4 first worded it, also pointed to `design` for every part's
    bindings. The model then read `inspect` with fields `['parameters']` (2,253 bytes) for the new part's values.
  - Repair: D11.5 below.
- **D12 (LP-P4 again).**
  - Read: card, design, components, then one `replace`, accepted at once. `inspect` with fields `['bindings']` was
    refused `invalid_arguments` naming the groups, so D11.3 was seen to work. Then came `inspect` with fields
    `['source']`, then `design`, which the next step had pointed to. Three reads followed the change, to verify the
    new part's values.
  - Repair: D11's amendment. Item 5 gives the new part's bindings in the replacement's result, in `design`'s form
    with `offset` first, and item 4 no longer points to `design`.
- **D13, D14 (WB-P4, LP-P4 after the amendment).**
  - Read: card, design, components, help on `replace`, then one `replace` with `detail: true`, accepted at once with
    `replacement.bindings`. No read followed the change.
  - Repair: none. This was the last repair of the round.

Only the two replacement cases ran again. Every repair concerns `replace`, `inspect`, or the next step of an accepted
change with `detail: true`, and in this round only the replacement attempts called them. No other practice attempt
asked for detail or called `replace` or `inspect`.

Each repair corrected the specification first, then the code and its tests:

| Repair | Specification | Code and tests |
| --- | --- | --- |
| D11, items 1 to 4 | `05f87b80` | `5f1cc404` |
| D11's amendment, items 4 and 5 | `a115132e` | `7ecd03ab` |

The help of `replace` names `replacement.bindings`, and the card stays below its bound. The one changed expectation
of an existing test (the construction test of `replace`) is named by D11 item 5 in
[checks/focused_record.py](checks/focused_record.py).

## After the first after-measurement: D15 and D16

The first after-measurement (A01 to A30, [AFTER-ATTEMPTS.md](AFTER-ATTEMPTS.md)) missed the exit measure on
construction. Its construction attempts read help after `components`, and most of them read `design` or `inspect`
after the change. The specification's section D12 (`e0a8da8d`) and its code (`de223570`) changed three things:

- `components` gives the request form of `instantiate` and the rule that a value names the assembly's value by its
  path;
- each derived value in `design` has its path;
- each part that `instantiate` adds carries its bindings in the change result.

Under DEC-013 that first after-measurement became a development measurement. Before the new candidate was fixed,
the two practice construction cases ran once more. A notice to the owner in a message of its own came just before
the run, whose call the session record shows at 16:02:04 UTC. The run took 16:02:05 to 16:02:32 UTC at `de223570`,
and the preflight found no tracked change.

- **D15 (WB-P1).** Card, design and components came in the first request, then one `instantiate` of the top and
  four legs, accepted at once with each added part's bindings. No help was read and nothing was read after the
  change. It made three model requests, where D01 made five.
- **D16 (LP-P1).** Card, design with `detail: true` and components came in the first request, then one
  `instantiate` of four parts with `detail: true`, accepted at once. Its next step named the added parts' bindings
  (D12.4). It made three requests, where D06 made five.

With them, 16 of the 20 authorized development attempts have started and 4 are unused. The 16 counted 444,680 tokens
in all.

## Where the round stood, by kind

The medians below take each practice case's last attempt, on the code the round ended with, two attempts per kind.
The exit limits stand beside them only for reference. These are development figures, not a measurement of the
candidate.

| Kind | Last attempts | Median requests | Median counted tokens | Exit limit (reference) |
| --- | --- | --- | --- | --- |
| construction | D15, D16 | 3 | 20,801.5 | 40,659 |
| local-edit | D02, D07 | 3 | 15,532.5 | 20,527 |
| dependent-change | D03, D08 | 3 | 15,923.5 | 26,122 |
| replacement | D13, D14 | 4 | 27,083 | 38,006 |
| recovery | D05, D10 | 4 | 23,101.5 | 29,651 |

Over every attempt of the round, across the revisions of the code, the replacement median is 38,592 (D04, D09,
D11 to D14). The record gives that figure too, under `by_kind`. Before D12, the construction cases' last attempts
were D01 and D06, with five requests and a median of 32,354.5.

## The focused tests after the last repair

The focused subset (`tools/check_authoring.py`) ran at `7ecd03ab`. Its result is in
[evidence/FOCUSED-AFTER-REPAIRS.json](evidence/FOCUSED-AFTER-REPAIRS.json) and its log is `OntoKin-local/c286/runs/focused-7ecd03ab.log`.

The run at `5f1cc404` passed in 1,461 s, but it is not counted for the amendment. Its render steps were still running
while the amendment's code was being written in the same checkout.
