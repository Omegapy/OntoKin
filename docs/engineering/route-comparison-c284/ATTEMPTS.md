# C284 practice attempts

TASK-021; REQ-019, REQ-020, REQ-031. The account of the 20 planned practice attempts, run on 2026-12-06 from
04:05:23Z to 04:16:15Z under notices N010 to N014 (`evidence/NOTICES.json`), as `MODEL-ATTEMPTS.md` set them out.
The account is `evidence/ATTEMPTS.json`, computed again from the attempts' raw records by `checks/account.py`; the
ledger is `evidence/LEDGER.json`.

## The attempts

Each attempt ran through the documented command (`runner/run_attempt.py`, at `88ebd745`) with Claude Code 2.1.332,
`claude-opus-5-5` at effort `medium`, on the owner's subscription, with only the route's tools. The order is the
manifest's, the route that goes first alternating from case to case, OntoKin first on WB-P1. Every case's scripted
reference had passed on both routes before (`evidence/REFERENCES.json`, `431564c1`).

| Attempt | Case | Kind | Route | End | Successful | Seconds | Tool calls | Tool errors | Counted tokens | Output tokens | Accepted states |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| P01 | WB-P1 | construction | OntoKin | model_ended | yes | 169.19 | 36 | 2 | 937,721 | 9,414 | 9 |
| P02 | WB-P1 | construction | Blender/Python | model_ended | yes | 11.55 | 6 | 0 | 23,724 | 969 | 2 |
| P03 | WB-P2 | local edit | Blender/Python | model_ended | yes | 6.48 | 5 | 0 | 18,525 | 420 | 2 |
| P04 | WB-P2 | local edit | OntoKin | model_ended | yes | 20.3 | 13 | 3 | 147,865 | 1,661 | 2 |
| P05 | WB-P3 | dependent change | OntoKin | model_ended | yes | 23.07 | 15 | 2 | 174,844 | 1,909 | 3 |
| P06 | WB-P3 | dependent change | Blender/Python | model_ended | yes | 6.7 | 4 | 0 | 10,796 | 463 | 2 |
| P07 | WB-P4 | replacement | Blender/Python | model_ended | yes | 9.94 | 5 | 0 | 19,032 | 697 | 2 |
| P08 | WB-P4 | replacement | OntoKin | model_ended | yes | 28.53 | 14 | 3 | 197,049 | 2,834 | 2 |
| P09 | WB-P5 | recovery | OntoKin | model_ended | yes | 18.95 | 11 | 1 | 119,335 | 1,374 | 2 |
| P10 | WB-P5 | recovery | Blender/Python | model_ended | yes | 8.4 | 6 | 1 | 15,257 | 504 | 2 |
| P11 | LP-P1 | construction | Blender/Python | model_ended | yes | 10.13 | 6 | 0 | 17,724 | 913 | 2 |
| P12 | LP-P1 | construction | OntoKin | model_ended | yes | 100.13 | 21 | 1 | 474,626 | 6,873 | 5 |
| P13 | LP-P2 | local edit | OntoKin | model_ended | yes | 15.82 | 10 | 0 | 96,990 | 1,203 | 2 |
| P14 | LP-P2 | local edit | Blender/Python | model_ended | yes | 5.62 | 4 | 0 | 9,822 | 370 | 2 |
| P15 | LP-P3 | dependent change | Blender/Python | model_ended | yes | 7.35 | 4 | 0 | 10,060 | 523 | 2 |
| P16 | LP-P3 | dependent change | OntoKin | model_ended | yes | 12.84 | 8 | 1 | 76,580 | 964 | 2 |
| P17 | LP-P4 | replacement | OntoKin | model_ended | yes | 68.62 | 13 | 1 | 153,507 | 3,297 | 2 |
| P18 | LP-P4 | replacement | Blender/Python | model_ended | yes | 9.1 | 5 | 0 | 17,022 | 578 | 2 |
| P19 | LP-P5 | recovery | Blender/Python | model_ended | yes | 9.66 | 6 | 1 | 16,979 | 624 | 2 |
| P20 | LP-P5 | recovery | OntoKin | model_ended | yes | 17.2 | 11 | 0 | 112,313 | 1,393 | 2 |

**Every attempt ended with the model** (`model_ended`), within every ceiling, and **every one succeeded**: the
scorer's verdicts (correctness, geometry and identity preservation, and recovery on the four recovery cases) all
pass. On each recovery case the route itself refused the preferred value (mechanism `route`), and the model then
gave the fallback, which was accepted. For each route, each of the five kinds has two attempts, one on each assembly.

The client reported `claude-opus-5-5` at its start and in every message. No attempt saw a tool or a server besides
its route's. Every call was answered.

## Ledger and allowance

| | Attempts |
| --- | ---: |
| Authorized (DEC-014) | 30 |
| Started: planned | 20 |
| Started: reviewer | 0 |
| Started: contingency | 0 |
| Remaining | 10 (4 for the reviewer, 6 contingency) |

No launch was refused and no attempt was interrupted. No contingency attempt was needed, because no attempt failed,
was interrupted or reached a ceiling. Nothing of an earlier scope's allowance was counted.

## The tool errors

The tool errors are answers of the routes, not faults. On the Blender/Python route both are the recovery cases'
refusals: the submit of the 0 mm shelf on WB-P5, and the build of the refused value on LP-P5. On the OntoKin route
they are answers of the frozen interface (`ontokin.author/0.2`), each naming what to do next:

- `result_too_large`: an `inspect` whose result would exceed the 16,384-byte bound (in P01, P04, P05, P08, P09);
- `invalid_arguments`: the field group `parameters` combined with fields other than `identity` (in P01, P08, P17);
- `service_error`: a cursor reused after the accepted revision changed (in P12).

The model recovered from each with a narrower or corrected call. These answers belong to the interface that C283
froze and C284 keeps (`FROZEN_SERVED_SHA256`); they are not changed here.

## What the practice shows, and what it does not

On these practice cases, one attempt on each route, both routes succeeded on every kind. The OntoKin route took more
calls, more time and many more tokens on every kind: in all, 2,490,830 counted tokens over its ten attempts against
158,941 on the Blender/Python route. The Blender/Python route's prepared design (`assembly.py` with its named
dimensions, and `route/parts.py` with one function for each part class) let each case be done with one or two edits
and a submit. `WORKLOAD.md` gives the figures by route and kind.

This is practice and not a measurement. Each case ran once on each route, on practice variants only. No scored
variant was given to a model, and no result here answers the comparison's question; the pilot (`PILOT-PLAN.json`)
does that under the decision rule.

## The records

- Each attempt's directory, under `../OntoKin-local/c284/attempts/`, holds what the runner gave, the client's stream
  and standard error, the server's log, every call with its error state, the usage, the times, the cause of the end,
  every accepted state with its GLB and identity carrier, and the scorer's verdicts (`VERDICTS.json`).
- The runner copied each directory to the Mac internal disk (`OntoKin-c284-attempt-records`), and every second copy
  agrees file by file.
- The archive of the 20 directories, `c284-practice-attempts-20.tar` (68,782,080 bytes, SHA-256
  `c986b899df041ee74a3a78bea7f48618faa676de7b1488c773d06f8fc8155b68`), lies in `../OntoKin-local/c284/archive` and on
  the Mac internal disk (`OntoKin-c284-attempt-archive`), with the same SHA-256 in both places.

`checks/account.py` reads every raw record again and judges each attempt again. Its findings:

- the verdicts and the successes equal those the runner wrote;
- the ledger's rows equal the records;
- each first message is its practice case's statement, byte for byte, and no scored variant's statement appears in
  any file of any attempt;
- the scope's committed files (133 when it ran) hold no email address and none of this machine's paths or names.
