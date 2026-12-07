# The after-measurement attempts of C286

TASK-020; REQ-012; the plan's DEC-011 and DEC-013. This record lists what ran in each after-measurement, on which
candidate, and where the raw records are kept. The figures and the exit measure are in the before-and-after record
(TASK-021).

**Every figure here is an engineering measurement on development cases that the interface was tuned on.** The ten
spent variants of C284 were run before by C285. The figures state no advantage of either route and no outcome of
C284's frozen rule.

## The first after-measurement, A01 to A30: a development measurement

| Item | Value |
| --- | --- |
| Candidate | `edc05a91`, `ontokin/authoring` tree `1edf6dd1`, interface `ontokin.author/0.3`, code identity `sha256:bb285a6f…059f` ([evidence/CANDIDATE-FIRST.json](evidence/CANDIDATE-FIRST.json); its checks: [evidence/CHECKS-FIRST.json](evidence/CHECKS-FIRST.json)) |
| Notice to the owner | 2026-12-07 15:32:03 UTC, in a message of its own |
| Start and end | 15:32:09 to 15:37:27 UTC (the sequence script's preflight at 15:32:10 found no tracked change and the authorized client) |
| Attempts | 30 started, the ten spent variants three times each, in the order of DEC-011, on the OntoKin route only |
| Model, effort, client | `claude-opus-5-5`, `medium`, the kept client 2.1.332 (SHA-256 `5b8214f8…700f`), with C285's limits of an attempt |
| End | all 30 ended by the model; 30 of 30 successful by C284's frozen scorer |
| Counted tokens | 747,076 for the 30 attempts, each reported by the client (no lower bound) |
| Identities | each attempt's record agrees with the candidate's record (interface, code identity), the authorization (model, effort, client version) and the ledger (success, counted tokens); each attempt's second copy agrees |
| Stops and launches | no stop; no launch without an attempt; no further launch used |

No baseline attempt was run again and no attempt of the Blender/Python route was started. Every started attempt
stays in the ledger.

**What followed.** The exit measure was missed on construction: the median of the six construction attempts was
46,402 counted tokens, against a limit of 40,659 (ratio 2.2825; the factor 2 is fixed). The other four kinds were
within their limits. The figures are in [evidence/AFTER-FIRST.json](evidence/AFTER-FIRST.json) and
[evidence/EXIT-MEASURE-FIRST.json](evidence/EXIT-MEASURE-FIRST.json), written by
[records/before_after.py](records/before_after.py) with `--use after --candidate evidence/CANDIDATE-FIRST.json`. The
box and the ceiling allowed a second round, so the design was revised first in the specification (section D12), then
in code, on a new candidate. Under DEC-013 this first round is therefore a **development measurement**. The exit
measure is applied to the second after-measurement on the new candidate.

### The archive after the first round

All 44 attempt directories that the ledger named then (D01 to D14 and A01 to A30), with the sequence script's two
logs of each launch, are packed in one deterministic archive. It uses C285's method: sorted entries, and no times,
owners or groups.

| Item | Value |
| --- | --- |
| Name | `c286-attempts-44.tar` |
| Bytes | 150,865,920 |
| SHA-256 | `87b26fac9151b378231a85a768b92e0382d8f86b5f431469f6b14c6db116d1f8` |
| Places | `OntoKin-local/c286/archive`, beside the clone on the external disk; and a directory on the internal disk. The same SHA-256 was read back from each. |
| Record | [evidence/ARCHIVE-FIRST.json](evidence/ARCHIVE-FIRST.json): each directory's files, bytes and the SHA-256 of its list of (path, SHA-256) pairs |
| Ledger | [evidence/LEDGER-FIRST.json](evidence/LEDGER-FIRST.json), a byte copy of the ledger at that point: 44 attempts, 1,150,153 counted tokens of the ceiling of 12,000,000 |

The raw records stay unchanged beside the clone, outside every checkout (`OntoKin-local/c286/attempts`). No binary
output is committed.

## The second after-measurement, B01 to B30: the measurement of the exit measure

Between the two rounds, the design was revised (the specification's section D12, `e0a8da8d`, then its code
`de223570`). The two practice construction cases were run again (D15 and D16, development figures,
[DEVELOPMENT-ROUND.md](DEVELOPMENT-ROUND.md)). A new candidate was then fixed and its required checks ran, after a
notice to the owner.

| Item | Value |
| --- | --- |
| Candidate | `39f57ea6`, `ontokin/authoring` tree `8063d6fc`, interface `ontokin.author/0.3`, code identity `sha256:310720c0…3da7` ([evidence/CANDIDATE.json](evidence/CANDIDATE.json); its checks: [evidence/CHECKS-MEASURED.json](evidence/CHECKS-MEASURED.json) and [evidence/FOCUSED-CANDIDATE.json](evidence/FOCUSED-CANDIDATE.json)) |
| Checkout of the run | `de3a2c94`, which adds only the candidate's records under `docs/` to `39f57ea6`; the sequence script's preflight at 16:48:16 found no tracked change and the authorized client |
| Notice to the owner | in a message of its own, just before the run; the session record shows the run's call at 16:48:15 UTC |
| Start and end | 2026-12-07 16:48:15 to 16:53:18 UTC |
| Attempts | 30 started (`--second`), the ten spent variants three times each, in the order of DEC-011, on the OntoKin route only |
| Model, effort, client | as in the first round: `claude-opus-5-5`, `medium`, the kept client 2.1.332 (SHA-256 `5b8214f8…700f`), with C285's limits |
| End | all 30 ended by the model; 30 of 30 successful by C284's frozen scorer |
| Counted tokens | 649,218 for the 30 attempts, each reported by the client (no lower bound) |
| Identities | each attempt's record agrees with [evidence/CANDIDATE.json](evidence/CANDIDATE.json) (interface, code identity), the authorization and the ledger, and each second copy agrees |
| Stops and launches | no stop; no launch without an attempt; no further launch used |

No baseline attempt was run again, no attempt of the first round was run again, and no attempt of the Blender/Python
route was started. The figures and the exit measure, which this round meets on all five kinds, are in
[BEFORE-AND-AFTER.md](BEFORE-AND-AFTER.md), [evidence/AFTER.json](evidence/AFTER.json) and
[evidence/EXIT-MEASURE.json](evidence/EXIT-MEASURE.json).

### The archive after the second round

All 76 attempt directories that the ledger names are packed again into one deterministic archive by the same method,
with the sequence script's logs of each launch. These are D01 to D16, A01 to A30 and B01 to B30. The first archive
stays in both places beside this one.

| Item | Value |
| --- | --- |
| Name | `c286-attempts-76.tar` |
| Bytes | 255,447,040 |
| SHA-256 | `30b84d146c583736826aaf37d0e8816b01047dfb772275c56e2cf64ed590fdd6` |
| Places | the same two places as the first archive; the same SHA-256 was read back from each |
| Record | [evidence/ARCHIVE.json](evidence/ARCHIVE.json) |
| Ledger | [evidence/LEDGER.json](evidence/LEDGER.json), a byte copy of the ledger: 76 attempts and 1,840,974 counted tokens of the ceiling of 12,000,000. 4 development attempts and 6 further launches stay unused. |
