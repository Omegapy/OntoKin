# C284 account of the practice attempts by REQ-020

TASK-021; REQ-020. The requirements map names this record for REQ-020's five lines. The attempts
themselves are set out in [ATTEMPTS.md](ATTEMPTS.md) and computed from their raw records in
[evidence/ATTEMPTS.json](evidence/ATTEMPTS.json). This record points to the evidence for each line and adds
nothing to it.

**Line 1: each practice case's scripted reference passed on both routes before the model attempted it.**
`evidence/REFERENCES.json` was committed in `431564c1` at 03:42:55Z with all ten practice cases passed on
both routes. The first practice attempt, P01, was launched at 04:05:23Z.
[evidence/ORDER.json](evidence/ORDER.json) shows the order from Git and the ledger (its `REQ-020 line 1` row).

**Line 2: at least one practice attempt for each route and each of the five kinds.** There are two for
each route and kind, one on each assembly. That makes 20 started, all ending as `model_ended`
(`evidence/ATTEMPTS.json`, `by_route_and_kind`). Every limit in the frozen plan therefore stands beside a
measured practice attempt of its kind ([WORKLOAD.md](WORKLOAD.md)).

**Line 3: what each attempt's record holds.** Each attempt's directory under
`../OntoKin-local/c284/attempts/` holds, among other files:

- what was sent: `given.json`, with the system text, the first message, the settings and the identities;
- what came back: `stream.jsonl`, the client's event stream, and `ATTEMPT-RECORD.json`, with the turns, the texts and the final text;
- every tool call and its result: `calls.json`, with each call's error state, and the server's log;
- the usage as the client reported it, the times, and the cause of the end (`ATTEMPT-RECORD.json`);
- the scorer's verdicts (`VERDICTS.json`).

`checks/account.py` reads these files for every started attempt and judges each attempt again. All 20
agree (`all_agree`). The raw records are archived in two places under one SHA-256
([evidence/ARCHIVE.json](evidence/ARCHIVE.json)).

**Line 4: failed, interrupted and capped attempts stay in the record.** No attempt failed, was
interrupted or reached a ceiling. The ledger lists no refused launch and no interruption. Its counts
(`started` 20, `by_use` planned 20) include every attempt the runner launched. A repeated attempt would
be a new row; none was needed. The separate reviewer's two attempts (R01, R02; TASK-030) are rows of the same ledger, with the use
`reviewer`; neither failed, was interrupted or reached a ceiling.

**Line 5: every practice attempt is presented as practice.** Every table in the analysis is labelled
`practice` ([evidence/ANALYSIS-PRACTICE.json](evidence/ANALYSIS-PRACTICE.json)). Under that label the
analysis states no judgement: no efficiency verdict, no cheaper route, no Q1 or Q2, and no outcome
(repair R006, [REPAIRS.md](REPAIRS.md)). The figures appear only where they set the pilot's budgets
([WORKLOAD.md](WORKLOAD.md)) and its precision (DECISION-RULE.md section 10, which says "The practice is
no measurement").
[evidence/CLAIM-SEARCH.json](evidence/CLAIM-SEARCH.json) records the search of the scope's records for a
statement that one route performs better, costs less or is more reliable than the other.
