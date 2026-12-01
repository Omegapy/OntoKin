# C277 review 2: the Director's response

To [REVIEW.md](REVIEW.md) (reviewer commit `00f5514c` on `work/c277-review`, copied here
unchanged), which did not accept the completion candidate `cd14b57c` because of three mandatory
findings. The fixes and records are in the commit that carries this file; the checks after them
are in [CHECKS.json](../CHECKS.json). The re-review judges them.

## Mandatory findings

| Finding | Disposition |
| --- | --- |
| **M1.** An edit or a construction of the 103-part static assembly fails at the 100,000-operation ceiling, and no record said so. | **Recorded; not changed in this scope.** Reproduced and counted: when the ceiling stopped an edit, the service's identity gate (a second inspection of the whole candidate revision with a JSON size measure of every record, whose parametric geometry values are large) had used at least 54,670 checks, after 20,454 for preparing the candidate and 16,937 for compiling it. The gate is shared machinery of every route of the agent service; changing it would put every historical route at risk, which this scope does not take on. REQ-027 concerns the export, which is met; no requirement of this document asks for editing the assembly. It is now in the interface's known failures (registry, card, interface specification), the parametric specification §11, the report's limits and as the first finding for stage 3, and in STATIC-GATE.json (`editing`). |
| **M2.** The interface specification's change entry for the completion called the operations unchanged and omitted `construction`, the normal check's new failure and the tessellation budget. | **Fixed.** The entry lists every change of the completion as additive, says why the identifier stays 0.2, and says that it replaces the wording of `cd14b57c`. |
| **M3.** The housing shell, a declared open surface, was delivered single-sided, against §8. | **Fixed** in `ontokin/parametric/backend.py`: every region of a declared open surface, caps included, is double-sided; a revolution and a loft decide it by the declared kind. `OpenSurfaceSides` in `tests/test_parametric_instrument_housing.py`. The housing's outputs are rebuilt and the manifest's current entries follow. |

## Optional findings

| Finding | Disposition |
| --- | --- |
| **O1.** The report's sentence on reuse alone. | **Corrected:** reuse alone fitted at the checkpoint's quality (5.85 mm) and at 16 by 16 and 10 by 10 (1.17 mm), but at no quality where every bound holds. |
| **O2.** Session 4's refused `inspect` call. | **Added** to the account and SESSIONS.json: the model's own invalid request, followed by the help and a valid inspection. |
| **O3.** Session 2's second edit has no unrelated sibling. | **Stated** in the account already; the line is shown for the material edit and in session 4. Accepted as is. |
| **O4.** Budget tests. | **The output-size case asserts that the failure names `glb_bytes`.** A real cancel and real deadlines are left to the reviewer's executed checks, which the review records; the committed polling test shows the mechanism. |
| **O5.** The structural rule against DEC-012's "the registry lists". | **Disclosed** in the interface specification (the registry states the rule, so no specimen's class is named in code); the construction help says which values stay editable afterwards. Listing placeable classes in discovery is left as an improvement. |
| **O6.** The material set's images are bound to the earlier settings. | **Run again** at the final revision; MATERIAL-SET.json names the new run and says the earlier images were bound to the settings before `normal_check`. |
| **O7.** CHECKS.json lacked the completion's driver. | **Added**: the run at `12a412b7` (known baseline only; routes unchanged) and the run at the final code commit. |
| **O8.** The second copy's location label. | **Kept** as "Mac internal disk": a more specific label would name a home directory, which the records do not publish; the archive's SHA-256 is given for both copies. |
| **O9.** Comment markers in `instantiate` values. | **Refused** before submission (`invalid_arguments`), with a test; the specification says so. |
| **O10.** `recipe_key` and `default=repr`. | **A test** shows that the recipes of every specimen, the material set and the static assembly hold only JSON values and that no key holds an address. |

## Round 2

The reviewer accepted `69469cd9` ([REVIEW-2.md](REVIEW-2.md), reviewer commit `51dd9be0`, copied
unchanged): M1 closed as recorded, M2 and M3 fixed, O1 to O10 accepted. The two new optional
findings are taken: **P1**, the note on session 4's refused `inspect` now sits in session 4's list
of the account; **P2**, the audit names M1 and its disposition for REQ-004 (5), REQ-006 (5) and
REQ-039, and the closing report carries the same statement. The routine driver at `71fab1c8`, pending
during the round, ended with main's known baseline only and every historical route unchanged
(CHECKS.json `classification_71fab1c8`).
