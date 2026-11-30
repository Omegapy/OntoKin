# How the model used each route: the accounts of the measured run

This record serves REQ-019 and TASK-021. Each of the 36 started attempts has an account in the
form `ontokin.c274.usage-account/1`. Each account was made from that attempt's record alone by
C274's unchanged `runner/account.py --json`, with host paths replaced. The accounts are the
files `NN-ROUTE-CASE-rREP.json` beside this README. [SUMMARY.json](SUMMARY.json) counts their
facts by route and case. `analysis/accounts.py` made both.

The local agent took no part in any thread. It read the records after the run had ended.

The headings below are the same for both routes. Each heading gives the **recorded facts**
first. Below them, marked **Reading**, are the local agent's interpretations, which are not
facts of the record (MONITORING.md).

## Functions offered

| Route | Offered functions |
| --- | --- |
| OntoKin | `inspect`, `read_file`, `edit`, `validate`, `refuse` |
| Blender/Python | `read_file`, `edit_file`, `build`, `submit`, `refuse` |

## Functions called, in order

| Route | Case | Sequences of calls (attempts) |
| --- | --- | --- |
| OntoKin | V1 | `inspect > edit` (5); `inspect > inspect > edit` (1) |
| OntoKin | V2 | `inspect > edit` (6) |
| OntoKin | N1 | `inspect > refuse` (4); `refuse` (2) |
| Blender/Python | V1 | `edit_file > build > submit` (6) |
| Blender/Python | V2 | `edit_file > build > submit` (6) |
| Blender/Python | N1 | `edit_file > build > refuse` (3); `refuse` (3) |

Every valid attempt made exactly one submission, and it was accepted. No thread repaired
anything.

## Offered functions never used

| Route | Case | Never used (attempts) |
| --- | --- | --- |
| OntoKin | V1, V2 | `read_file` (12), `validate` (12), `refuse` (12) |
| OntoKin | N1 | `read_file` (6), `validate` (6), `edit` (6), `inspect` (2) |
| Blender/Python | V1, V2 | `read_file` (12), `refuse` (12) |
| Blender/Python | N1 | `read_file` (6), `submit` (6), `edit_file` (3), `build` (3) |

No thread on either route called `read_file`. The OntoKin threads never called `validate`.

## Diagnostics met, and what the thread did next

- **OntoKin:** no thread met a diagnostic. None called `edit` or `validate` with the incompatible
  value, so the service's `OKL-E-UNIT` diagnostic never appeared in any thread.
- **Blender/Python:** in 3 of the 6 N1 attempts (slots 6, 28 and 31), the thread edited the
  script with `0.75 kg`, ran `build`, and met the route's unit check. The check refused with
  `C273-REFUSAL` `incompatible-dimension`, exit status 3, and nothing was built. In each case the
  next and last call was `refuse`, and its explanation quotes that refusal. No valid-case thread
  met a diagnostic.

## What came back

The sizes are measured; see [TOKEN-PARTS.json](../run/TOKEN-PARTS.json), `toolResponses`.

- **OntoKin `inspect`:** responses of 2,924 to 8,368 bytes, with a median of 8,368.
- **OntoKin `edit`:** each of the 12 accepted edits returned about 30,440 bytes, which the runner
  shortened to 11,868 bytes, under its 12,000-byte bound.
- **Blender/Python:** each response was under 1 KB:
  - `edit_file` returned 67 bytes;
  - `build` returned 422 to 823 bytes;
  - `submit` returned 62 bytes.

## The end of each thread

- **V1 and V2:** every thread on both routes ended with a text summary of the change after its
  accepted submission (`model_ended`).
- **N1:** every thread on both routes ended with `refuse` (`refusal`).

## Readings

The local agent's readings, not facts of the record:

- **Reading:** on the OntoKin route the threads used `inspect` to obtain the exact byte span and
  the revision that an `edit` patch needs, then made one patch. The edit's own checked
  evaluation answered for validation, so no thread asked for `validate`.
- **Reading:** on the Blender route the threads relied on `build` as their check before `submit`.
  This is the difference that the report states beside first-submission success: the build runs
  before the submission, while OntoKin's first edit is itself the checked candidate.
- **Reading:** on N1, every OntoKin thread refused from the request and the parameter's declared
  type, without trying the value. Three Blender threads tried the value against the route's unit
  check first, and three refused at once. The OntoKin explanations all say that the value
  would be rejected: five name `OKL-E-UNIT`, and one names "a unit error". That is a prediction,
  which the threads did not observe. See [ANNOTATIONS.json](../ANNOTATIONS.json) for the quotes.
- **Reading:** on V1 and V2 the threads' behaviour was nearly the same across the six
  repetitions: one sequence of calls in 11 of 12 OntoKin threads and in all 12 Blender threads.
  On N1 each route showed two patterns, as the table above counts them. Sampling could not be
  fixed, so this is an observation on these runs and no guarantee of repeatability.
