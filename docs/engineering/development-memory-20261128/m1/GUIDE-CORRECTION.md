# Correction of the guide's hinge guidance (TASK-015)

Task [MEMORY-M1-20261128](../../../workflow/tasks/MEMORY-M1-20261128/REQUIREMENTS.md), REQ-027.

## What changed

The paragraph on hinge records in [KNOWLEDGE.md](../../../workflow/KNOWLEDGE.md#read-the-records) said
that C261 and C265 are distinguished "from the unfinished source/artifact comparison and historical
admission interfaces". It now says that C267 supports finite declaration comparison after C266's input
binding and C268 exact historical input admission, which supplies the original recorded bytes to that
comparison, and that neither establishes general physical behavior, authentic accepted revisions, full
qualification or a comparative authoring advantage. The earlier non-claims stay for every component:
site poses remain unevaluated, and no component establishes physical, native-engine or model-trial
validity. No other part of the guide changed.

The first form of this correction (commit `c495094e`) kept the physical-validity non-claim only for
C267 and C268 and so dropped it for C261 and C265, although their own sources state it (the C261
README: no call verifies physical validity; the C265 README: it evaluates no site poses or physics).
The independent review of `a048bb3e` found this (finding M6), and the sentence was restored for
every component.

## Sources read and confirmed before the edit

Read at the task's base `816a668bd0288b0f841c903c3e62ec3592dad562` with `git show`; SHA-256 of the Git blobs:

| Source | SHA-256 |
| --- | --- |
| `docs/engineering/localized-repair-c267/README.md` | `e79b94a2e41578be86c76f5416489b59a4dfc913e05fa43d03ac245604e06c9e` |
| `docs/engineering/localized-repair-c267/CONTROL-COVERAGE.md` | `cbd858047e31970eb5b891e622f362ac18586b0aded5a1f19a54175dc4ad47bf` |
| `docs/engineering/localized-repair-c268/README.md` | `8a9f4a0c780d0d4f19de5621544bdbfdf6b4e51f0ebbca5e810969d2ffcdc9c9` |
| `docs/engineering/localized-repair-c268/RESULTS.md` | `1fcdb1168d984e524b8ff1c5b99105696eeafb9d0a6bba86e0e898dbc75aae35` |
| `docs/engineering/localized-repair-c268/INTEGRATION.json` | `fbf9c5c858e3ad6f56c905b0857ab88ea51f666ccd3210af516f4768ec4bafe8` |
| `docs/engineering/localized-repair-c260/CONTRACT.md` | `39bf90c51256cb392b0b639c36f3325c76f8919bbea4e3e572937e9834f8cd6c` |
| `docs/workflow/knowledge.json` | `b785e168ccafcf5887b5eb83e0b6a92f701151f2ec39b41ce3cd3835a807c2bf` |
| `docs/workflow/CURRENT.json` | `b1f32ab51ebf83e7465f044b11b73b147b328a8d9f71b9ae2a498c603337741b` |
| `STATUS.md` | `67203d2aac800b6408bab7c3f12d4c925d8cc753e7e10a45b80a0d42747effe0` |
| `docs/workflow/KNOWLEDGE.md` | `4babcb2e2d751919502adc8ef2ca2153ddf2c432aa7696482c2ddd7a5fd7a474` |

- The C267 README defines the comparison of hinge fields, the one-to-one occurrence set and ordered
  endpoints after the pinned C266 binding, and says that agreement establishes no world alignment,
  physical validity, complete validity or accepted revisions.
- The C268 README says that historical admission means only that the original recorded bytes were read
  and their finite hinge declarations compared; accepted source revisions, edit atomicity, clean rebuilds,
  site poses and world behavior, full validity, native or model trial success and comparative benefit
  remain unqualified. Its INTEGRATION.json records the integration through PR266.
- The capabilities `hinge-source-artifact-comparison` and `hinge-historical-admission` of the knowledge
  catalog, both `partial`, state the same limits; CURRENT's boundaries and STATUS say that C267 and C268
  are integrated within their finite scopes.

## What did not change

No file of the evidence directories of C261, C265, C267 or C268 and no other earlier evidence file
changed. The superseded memory records `MEM-005` and `memory-c265-next-interface`, which describe the
earlier unfinished state, stay in the catalog with their status. The phrase on historical input
admission in GOAL.md is not part of this correction; it is reviewed in M2 (TASK-029, DEC-012).
