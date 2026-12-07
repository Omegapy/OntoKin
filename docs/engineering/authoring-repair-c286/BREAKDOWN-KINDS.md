# C286: the kinds of 0.3's tools in the breakdown

The record of TASK-016 (REQ-012; DEC-009), committed before the first attempt of a model in this scope, so that no
kind is chosen after the attempts are seen. The scope's breakdown,
[checks/breakdown.py](checks/breakdown.py), is a copy of C285's
[checks/breakdown.py](../measured-pilot-c285/checks/breakdown.py), which keeps its bytes, and counts each tool call
under the kind of action below. C285's kinds come from C284's
[PROTOCOL.md](../route-comparison-c284/PROTOCOL.md) section 2 and are kept; 0.3 adds two tools, `design` and
`components`, whose kind this record declares.

## The tools that 0.3 lists by default

| Tool | Kind of action | Group | Where the kind comes from |
| --- | --- | --- | --- |
| `card` | reference | calls that read | C285, unchanged |
| `help` | reference | calls that read | C285, unchanged |
| `design` | inspection | calls that read | **declared here**: it reads the revision's design, its values and its parts' bounds, and changes nothing (the specification's section D2); it serves the purpose of `state` and of part of `inspect`, both inspection |
| `components` | inspection | calls that read | **declared here**: it reads the placeable components and their parameters, and changes nothing (section D3); it serves the construction's purpose of `discover`, which is inspection |
| `inspect` | inspection | calls that read | C285, unchanged |
| `edit` | editing | calls that change or submit | C285, unchanged |
| `instantiate` | editing | calls that change or submit | C285, unchanged; one request may now add several parts (section D4) and counts as one call |
| `replace` | editing | calls that change or submit | C285, unchanged |
| `preview` | looking | calls that read | C285, unchanged |

The tools that 0.3 does not list by default keep C285's kinds: `state`, `discover`, `changes` and `reconcile` are
inspection, `artifact` is artifacts and `cancel` is cancelling. A model cannot call them through the adapter's
default listing; a call of an unlisted tool is answered as an unknown tool (`-32602`) and is counted under the
kind of the name it gives, or as `other` for a name that no route has.

## What stays C285's

The groups (calls that read: reference, inspection, looking, artifacts; calls that change or submit: editing,
checking, submission, cancelling), the reading of a refusal and of an error, the model requests and their context,
the counted tokens and their source, the sums and the medians are C285's and are not changed. The Blender/Python
route's kinds are kept, so that the scope's breakdown read on C285's measured attempts gives C285's figures: run on
C285's 60 measured attempts (`--ledger docs/engineering/measured-pilot-c285/evidence/LEDGER.json --use measured`),
its rows, its figures by route and its figures by route and kind of task equal those of C285's breakdown on the same
attempts, which [BEFORE.json](evidence/BEFORE.json) records (`evidence/RUNNER-TESTS.json`, `breakdown_on_c285`).

## Differences from C285's breakdown

1. The kinds of `design` and `components` (inspection), above.
2. The record's schema, `ontokin.c286.breakdown/1` in place of `ontokin.c285.breakdown/1`.
3. The default use read from a ledger, `after` in place of `measured`: the scope's ledger marks each attempt
   `development` (DEC-012) or `after` (DEC-011).
4. The module's description.
