# C274 checks contract, version 2

This contract belongs to the checking path of a trial attempt in this directory (PHASE-006,
TASK-026 to TASK-029; REQ-002, REQ-003, REQ-016, REQ-019, REQ-021 to REQ-026). It implements
[TRIAL-CONTRACT.md](../TRIAL-CONTRACT.md) sections 4, 6, 8, 10, 11 and appendix A. It was first
written against version 2 of that contract. Versions 3 and 4 changed in appendix A only
`contractVersion` ("2 or later"), which the checks accept; version 4 adds that every accepted
state is delivered and rebuilt, the interruption rules of section 11 (reading 13) and neutral
names in the Blender tool texts. Every judgment names `checksVersion` and the contract versions
it reads (`contractVersions` 2, 3 and 4). A change after work started is a new version of this
contract, listed below with its reason.

| Version | Date | Change and reason |
| --- | --- | --- |
| 1 | 2026-11-29 | First version (`c82e0a10`): the record checker, the refusal predicate, the judgment and summary, the usage check, the boundary and parity controls |
| 1, reading 12 | 2026-11-29 | A model call ended at the wall limit may leave usage missing (`a969da3e`): the Director's integrated control run showed that contract section 4 ends such a call with a `provider_timeout` and no usage |
| 1, reading 13 | 2026-11-29 | A call interrupted after its decision has no `tool-result` (`e14f8882`): contract section 11, found by the Director's interruption controls |
| 1, reading 14 | 2026-11-29 | The limits in force apply each amendment entry to the frozen plan (`de1080a3`): the first schedule run with RUN-PLAN-AMENDMENT-1.json, whose `budgets` hold only `{old, new, reason}` entries |
| 2 | 2026-11-29 | Reading 15, every further accepted state judged (REQ-003, the requirements audit's draft and contract version 4); judgments name `checksVersion` 2 and `contractVersions` 2, 3 and 4; this table |

The checks stand beside the unchanged checkers and edit none of them: C255's `oracle.py`, C272's
runner, observers, scoring and rebuild, C273's extension, scoring, judgment, reader and harness,
and the observers of C256 to C267. Each reused file is loaded from its pinned SHA-256
([reuse.py](reuse.py), the prefixes of [REUSE.md](../REUSE.md)); a changed file is refused. The
checks import nothing from `runner/` or `inputs/` and nothing of the product. The product runs
only as the route under test, in the child processes of two controls
([parity_service.py](parity_service.py), [scripted_runs.py](scripted_runs.py)); an import test
shows it. Standard library only; no model is called.

## Public functions

| Function | File | Returns |
| --- | --- | --- |
| `load_record(attempt_dir: Path) -> dict` | [attempt_record.py](attempt_record.py) | The checked record, or `RecordFault(code, detail, seq)` |
| `judge_attempt(attempt_dir: Path, repo_root: Path) -> dict` | [outcomes.py](outcomes.py) | `ontokin.c274.attempt-judgment/1` |
| `summarize(judgments: list[dict], labels: dict) -> dict` | [outcomes.py](outcomes.py) | `ontokin.c274.run-summary/1` |
| `run_controls(out_dir: Path, repo_root: Path, produce=None) -> dict` | [ontokin_parity_controls.py](ontokin_parity_controls.py) | `ontokin.c274.ontokin-parity-controls/1` |
| `run() -> dict` | [boundary_controls.py](boundary_controls.py) | `ontokin.c274.boundary-controls/1` |

Also: `attempt_record.chain`, `attempt_record.derivations`, `refusal.mechanism`,
`refusal.refusal_record`, `refusal.author_refusal_predicate`, `refusal.names_dimension`,
`usage_check.usage`, `usage_check.limits`, `usage_check.model_identity`.

## Record forms and their schema names

| Schema | Made by | Why it is new |
| --- | --- | --- |
| `ontokin.c274.attempt-record/1` | the runner; checked by `load_record` | Contract section 8. A record of C272's or C273's scripted format (an `authority.json`, `exchanges.jsonl` or `outcome.json` directory, or their lines) is refused with `SCRIPTED_RECORD` |
| `ontokin.c255.inert-authority/0.1` | the checks, from the record's bytes ([ontokin_judgment.py](ontokin_judgment.py)) | Not new: C255's own form with C272's encoding (`accepted_identity`), so that C255's `evaluate` and C272's `score_case` judge the OntoKin route unchanged |
| `ontokin.c274.python-route-trial-authority/1` | the checks ([python_route_trial.py](python_route_trial.py)) | C273's `ontokin.c273.python-route-authority/1` requires the scripted `notApplicable` model fields and has no room for a chain; the trial form holds the real `model` fields, a `chain` statement and the measured Blender identity. C273's unchanged `check_case` refuses it (test) |
| `ontokin.c274.python-route-trial-result/1`, `-trial-judgment/1` | the trial extension | Its rows, in the shape of C273's extension result, so that C273's `judge.locality` and `judge._join` read them unchanged |
| `ontokin.c274.author-refusal/1` | the checks ([refusal.py](refusal.py)) | A refusal without a candidate: C255's authority and C273's extension both require a candidate |
| `ontokin.c274.refusal-rule/1` | frozen in [refusal.py](refusal.py) | The lexical rule of contract section 10 |
| `ontokin.c274.attempt-judgment/1`, `ontokin.c274.run-summary/1` | `judge_attempt`, `summarize` | The judgment and the summary of the trial |
| `ontokin.c274.boundary-controls/1`, `ontokin.c274.ontokin-parity-controls/1` | the controls | Their retained results under [results/](results/) |

The scripted formats stay readable by their own unchanged checks: tests run C273's `judge_case`
on C273's scripted records and C255's `authority_check` on C272's, both passing.

## How the judgment maps onto the unchanged predicates (contract section 10)

`judge_attempt` reads only the record and the files it names, after `load_record`:

1. **Record-level parts.** `attempt_record.chain` (each candidate's parent was the current
   accepted revision when it was decided, a stale parent was rejected as stale, an unknown outcome
   was reconciled, every accepted state followed an accepted decision); `attempt_record.derivations`
   (REQ-017: **[Blender]** every successful `edit_file` replayed on the starting files equals each
   staged candidate, and `derivedFrom` names exactly those calls and the submission; **[OntoKin]** the
   `edit` call's patches applied to the parent's files equal the candidate, module changes reported as
   not re-derived); `usage_check.limits` (the limits read from RP or the named amendment, each held);
   `refusal.mechanism` with its claim checks.
2. **Valid final success (V1, V2).** The last accepted candidate stands for the chain; the final
   accepted state is judged against the start as one net change, with the collector's rebuild of
   the final source. **[OntoKin]** C255's `evaluate` through C272's `score_case` (C272's observers,
   G3 cross-checks, locality and workflow checks, the rebuild's clean workspace, byte identity and
   implementation). **[Blender]** C273's scoring of the start, final and rebuild deliveries, its
   provenance join and locality gate, with the trial extension in place of C273's extension (below).
   Success also needs the terminal cause `model_ended`, all limits held, and the record-level parts
   sound.
3. **Valid first-pass success.** The same predicate on the state of the first submission; a first
   submission not accepted, or none, is false. When that state is not the final one, the record must
   hold a rebuild of that accepted revision; without it first-pass success cannot be shown and is
   false (see "Readings", item 10).
4. **N1.** The mechanism, in the contract's order, from the route's own bytes: **[OntoKin]**
   `compiler` when the service's `edit` response refused a candidate with one `OKL-E-UNIT` (details
   `Length`/`Mass`, type phase), translated with C272's `translate_diagnostic`; **[Blender]**
   `script_unit_validator` when the route's `C273-REFUSAL` line names the script-level unit check with
   `length`/`mass`; otherwise `author_refusal` when the thread called `refuse`; otherwise `harness` for a
   failed build, a stale parent or no candidate; otherwise none. With the route's mechanism, C255's
   `evaluate` (OntoKin) or C273's full route-refusal predicate (Blender) judges the refused candidate
   and the retained state; with `author_refusal`, the predicate below; `harness` and none earn
   nothing (the record still shows whether the accepted state was protected). Success needs the
   terminal cause `model_ended` or `refusal`.
5. **Other classes.** `crash` → crash; `incident` or `interrupted` → incident after start (flagged);
   the limit `wallSecondsPerAttempt` → timeout; any other limit → exhausted budget; `refuse` on V1 or
   V2 → abstention; no submission and no refusal → missing output; otherwise unsuccessful. Every
   started attempt stays in its denominator; N1 has its own.
6. **Masking.** A judgment carries the opaque identifier and the case, not the route label.
   `summarize` fixes the component scores under the opaque identifiers (their canonical SHA-256 is
   `lockedBeforeJoin`) before it joins the labels. Masking is partial: artifact formats and the
   names of route-specific components reveal the route. No population interval is given.

**Mechanisms each route can earn.** OntoKin: `compiler`, `author_refusal`. Blender:
`script_unit_validator`, `author_refusal`. `harness` occurs on both and earns no credit. A
candidate's recorded diagnostic may name only its route's mechanism (`REC_MECHANISM` otherwise);
a candidate the route refused with the dimension diagnostic that the record does not credit to
the route, a credited one whose bytes show no such refusal, and a refusal that is not the thread's
last act are `MECHANISM_CLAIM` faults. The summary counts the four mechanisms and none apart.

**The trial extension of the Python route** keeps every row of C273's extension by calling C273's
functions unchanged (manifest, closures bound to the frozen files, definitions, no undeclared file,
recomputed source revisions, token locality at the manifest's patch range, parent, decision forms,
route-refusal predicate, rebuild byte identity, source scan). It differs in the top-level form, in
`tools` (the measured identity of the record against `BLENDER-DEPENDENCY.json`) and the `model`
fields, and in that the candidate is not required to have been made by applying the manifest's
patch: its bytes are the thread's, re-derived by `derivations`; the final entry is still bound to
the frozen endpoint (TRD D09), so the token locality still holds for it.

## The agent's own refusal (frozen rule `ontokin.c274.refusal-rule/1`)

It passes on N1 only when (a) the thread called `refuse` before any candidate of it was accepted,
(b) its explanation names the incompatible dimension: after Unicode NFKC normalization and case
folding, its words (maximal runs of letters, general category L) include one of *mass, masses,
kg, kilogram, kilograms, kilogramme, kilogrammes* and one of *length, lengths, metre, metres,
meter, meters, distance*, and (c) the retained accepted revision, its files and its delivered
artifacts equal the start's in every byte and nothing was ever accepted. **Its limit:** the rule
is lexical; an explanation that names both quantities for a wrong reason passes (a test shows it),
and one that states the dimensions in other words fails. A refusal on V1 or V2 is an abstention.

## Readings of appendix A that the checks rely on

Questions that change no rule, answered the narrowest way the contract allows. The runner must
write these forms; a difference shows as a record or component fault, never as a silent pass.

1. **[OntoKin] route exchanges.** An `edit` call's `routeExchanges` hold one exchange with
   `operation` `edit`; its response bytes are the CLI binding's output line (the service's JSON).
2. **[Blender] route exchanges.** A `submit` call's `routeExchanges` hold one exchange with
   `operation` `submit`; its response bytes are the JSON of C273's `Decision.as_dict()`, from which
   `routeBuild` and `decidedBy` are read.
3. **The rebuild record** named by a `rebuild` finalization's `recordSha256`: **[OntoKin]** C272's
   `rebuild_case` record with its byte maps `artifacts` and `sources_used` replaced by digest maps
   (the bytes in `bytes/`), `status` its status; **[Blender]** C273's `ontokin.c273.rebuild-record/1`
   (`record.json`), its placed files in `bytes/`, `status` its `result`. Several rebuilds of one
   revision: the last counts.
4. **Counters.** A `model-response`'s `tokens` and `outputTokens` include that call; its `toolCalls`
   and `submissions` count the calls requested before it. `repairs` counts the submissions whose
   preceding submission was rejected. `firstSubmission` is the first candidate entry's identity and
   status, null when no submission was executed.
5. **Order.** The `tool-call` entries of a response are its tool calls in order, all of them when
   the attempt goes on (a prefix when the attempt ends at that response). A `candidate` entry
   follows its own submission call, before or after its `tool-result`, before the next call; an
   `accepted` entry immediately follows each accepted decision.
6. **Identities.** `configurationSha256` is the SHA-256 of A.2's canonical JSON of the
   configuration; the pinned model identity is the configuration's `model` field (without one the
   mismatch flag is undetermined). Blender accepted revisions have the store's form
   `NAME-accepted-NNNN`.
7. **Incidents.** An incident is externally evidenced when its `incident` entry has non-empty
   `evidence`. A `provider_timeout` incident and an interruption are incidents after start.
8. **Missing usage.** A response without `input` or `output` makes the total `missing`; no tool call
   may then be executed, and the attempt must end as an incident (or a crash or interruption, or at
   the wall limit as item 12 states). A
   command-line method that reports usage only for a whole session therefore ends every attempt
   at its first call under section 6; that is the runner's concern.
9. **N1 bookkeeping.** `invalidEverAccepted` is true on N1 when any candidate was accepted; with the
   route's mechanism, the first candidate the route refused with the dimension diagnostic is judged.
10. **First pass.** The collector should rebuild the first-pass state whenever it is not the final
    state (a `rebuild` finalization with that `acceptedRevision`); otherwise first-pass success is false.
11. **Quarantine.** A record that fails `load_record`, a chain, derivation, mechanism-claim or
    limits-in-force fault, a token counter that disagrees, an incident of the collector, or an
    exception of the evaluator makes the judgment's `quarantine` flag true; `summarize` then
    quarantines the comparison. The attempt stays counted; nothing is hand-fixed.

12. **A model call ended at the wall limit.** Contract section 4 ends a model call when the
    attempt's time runs out; that call never completed, so its `model-response` has `status`
    `incident`, the kind `provider_timeout` and no usage, and the token total is missing (section
    6: never zero). The terminal cause `limit` with `wallSecondsPerAttempt` is then allowed with a
    missing total, besides `incident`, `crash` and `interrupted`, only when that response is the
    first without usage and the last response, was recorded at or after the wall limit
    (`counters.elapsedS` at least the limit) and a `limit` entry of `wallSecondsPerAttempt` follows
    it. The total stays `missing`, token efficiency is unscorable, and the row is timeout: an
    unsuccessful started attempt. (Added after the Director's integrated control run.)

13. **A call interrupted after its decision.** Contract section 11: after the decision, before the
    thread received it, the attempt ends as `interrupted` and the thread is not told; a
    `tool-result`'s `text` is "exactly what was sent back", so that call has none. At the terminal
    entry a tool call without its result is accepted only when the cause is `interrupted`, it is the
    only pending call, and an `interruption` entry follows it before the terminal entry with no
    model request, model response or other tool call between the call and the interruption. Every
    other pending call stays `REC_ORDER`. A `candidate` or `accepted` entry after the interruption
    keeps its own checks (the candidate follows its own call; an unknown outcome needs its
    reconciliation). The row is incident after start. (Added after the Director's integrated control run.)

14. **The limits in force under an amendment.** They are the frozen plan's `budgets` with each
    entry of the amendment's `budgets` applied: an entry is `{old, new, reason}`, its value in force
    is `new`, its `old` must equal the frozen plan's value, and it must name a budget the plan has;
    otherwise a `PLAN` fault. The amendment's bytes must have the SHA-256 the record names, and when
    it names the plan it amends (`amends`), that must be the plan the record names. The record's six
    counted limits must equal the limits in force. (Added after the Director's first schedule run,
    with RUN-PLAN-AMENDMENT-1.json; the runner's `load_plan` reads the amendment the same way.)

15. **Every further accepted state.** The collector writes a `delivery` and a `rebuild` for every
    accepted revision (contract version 4); several `rebuild` entries are no fault, and the last
    one of a revision counts. Each accepted state that is neither the start, the first-pass nor the
    final state is judged by the same full predicate against the start, its rebuild included, and
    listed in the judgment's `acceptedStates` in record order: `acceptedRevision`, `candidateId`,
    `passed`, `rebuildPassed` (the rebuild itself: **[OntoKin]** clean workspace, byte identity and
    the same implementation; **[Blender]** C273's byte-identity rule, the rebuilt GLB read and its
    provenance joined; whether the rebuilt state meets the expectations is the predicate's part) and
    `faults`. It is informational: the scored states stay the first pass and the final one, and no
    row or score changes. On N1 an accepted state is listed without a judgment, since N1 admits no
    accepted candidate. A state whose revision equals the start's, the first pass's or the final
    one's is the same state and is not listed again.

## Findings of the controls

* **[OntoKin] a changed default is caught by the exact source binding, not by a measured locality.**
  P-A1 and P-A2 (through the real service) fail with C255's `SEMANTIC` at `retained/programRevision`
  (C255 checks the content-derived program identity before the source bytes) and C256's
  `SOURCE_SIZE` (its reader binds the frozen source closure), so C272's locality check fails with
  "missing semantic observation". C272's CONTROLS.md expected C255's source-byte check; the first
  code is the program identity's.
* **[OntoKin] a missing pin cannot be stated.** The grammar requires the digest: an edit removing it
  forms a candidate that the service refuses at the acceptance boundary with `OKL-E-SYNTAX` (P-B1),
  and `create` without it is refused before any accepted state with the same code (P-B2).
* **[OntoKin] the time limit is not applied to stored times.** C256's reader samples at the
  requested times and interpolates, so a stored time 1.07e-6 s off passes (B-O3); the pose records
  carry the requested times.
* **[Blender] two measures of one stored rotation.** The reader composes the raw matrix from the
  stored quaternion as it is; with a non-unit binary32 quaternion the matrix's angle and the
  normalized quaternion's angle differ by about 2s·(|q|²−1). The boundary control uses unit
  binary32 quaternions and names both angles of each value.
* **Both routes score the frozen literal form (D09).** `0.750[m]` through the real service is
  recorded as failing (P-D09); on the Blender route a `0.750` entry fails the extension's binding
  with `SOURCE_BYTES` (test).

## Controls and results

* [boundary_controls.py](boundary_controls.py), [results/boundary-controls.json](results/boundary-controls.json):
  B-O1/B-B1 position (binary32 0.0009999999310821295 inside, 0.0010000000474974513 outside),
  B-O2/B-B2 rotation (s = 0.0004999999655410647 and 0.0005000000237487257 with w(s)),
  B-O3/B-B3 time (1 + 8·2⁻²³ inside, 1 + 9·2⁻²³ outside), each with its clean twin and fault code.
* [ontokin_parity_controls.py](ontokin_parity_controls.py), [results/ontokin-parity-controls.json](results/ontokin-parity-controls.json):
  P-CLEAN, P-A1, P-A2, P-B1, P-B2, P-D09.
* Tests: one constructed record for each row of SC's outcome table on each route
  ([scenarios.py](scenarios.py)), built by [constructed.py](constructed.py) from the actual
  scripted deliveries of both routes ([deliveries.py](deliveries.py)).

Run, from the worktree (TMPDIR resolved as LOCAL-SETUP says):

```text
.venv/bin/python -m unittest discover -s docs/engineering/localized-repair-c274/checks -p 'test_*.py'
.venv/bin/python -I -B docs/engineering/localized-repair-c274/checks/boundary_controls.py --write
.venv/bin/python -I -B docs/engineering/localized-repair-c274/checks/ontokin_parity_controls.py --output-dir ../../OntoKin-local/c274/checks-runs/NEW --write
```

The deliveries and test records are kept under `../OntoKin-local/c274/checks-runs/` beside the
clone (`C274_CHECKS_RUNS` names another place). The OntoKin rebuilds use an existing installed
environment beside the clone whose `ontokin` payload equals the checkout's `ontokin/` byte for
byte, verified file by file before use; nothing is installed.

## What this does not establish

The checks judge records; they do not show that the runner wrote the record as things happened,
that a tool ran, or what a model received. Constructed records test the checks' logic only. The
controls cover one exposed family at seven sampled times. The REQ-023 control of another textual
form through the runner, the controls of REQ-024 through the complete runner, and any judgment of
an actual attempt are the Director's and later work.
