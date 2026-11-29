# C273 worker assignment: the Blender design

## Identity and objective

- Task and requirement IDs: C273; PHASE-003 (TASK-011 to TASK-014); REQ-008, REQ-009, REQ-010, REQ-011 (the design's part), REQ-012 (the unit check), REQ-023 (the design's places).
- Assigning Director and actual worker identity: Director `c273-619c8efe6a1c`. The worker is an actual subagent of the Director's Claude Code session, started with the Agent tool; its identity is the agent ID that the tool returns, recorded in [task.json](task.json) and in the session checkpoint when it is launched.
- Role and required role/procedure paths: Implementer under [ROLE](../../../../ROLE.md) and [PROTOCOL section 4](../../PROTOCOL.md#4-implement-delegate-and-bound-the-session).
- One bounded objective: write the ordinary, editable Blender/Python design of the keyed-rack assembly that the [common data contract](../../../engineering/localized-repair-c273/CONTRACT.md) describes, with its unit check, its build command and its frozen starting states, endpoints and invalid candidate, and nothing else.
- Session phase, completion criteria and stopping condition: two rounds. Round 1 reads the contract and the applicability record and returns agreement or objections, writing no code. Round 2, after the Director's answer, builds the design and stops when the acceptance criteria below hold or a blocker is reached; then it returns.
- Actual subagent capability and launch receipt: the Agent tool; the receipt is the agent ID and its returned messages.
- Model/settings inheritance evidence: the subagent inherits the Director's model by the tool's default; no setting is changed.
- Context mode and actual independence: fresh context, with no history of the Director's conversation. The application may also supply the project's instruction files and the owner's private memory index (memory record `memory-subagent-private-memory`); the work is therefore not described as isolated or repository-only.
- Applicable current user instructions supplied explicitly: the owner approved PLAN-20261129-53596DA6 with DEC-001 to DEC-013 and instructed its execution; the owner approved the Blender 4.3.2 installation. Nothing may be installed, published to main or deleted by the worker.
- Full governing instructions to read: [AGENTS](../../../../AGENTS.md), [ROLE](../../../../ROLE.md), this assignment, the contract, the [applicability record](../../../engineering/localized-repair-c273/APPLICABILITY.md).

## Inputs and ownership

- Repository and observed base: Omegapy/OntoKin; the worker's branch `work/c273-design` was fast-forwarded before round 2 to the commit of `work/c273-blender-python-route` that adds contract version 3 (versions 1 and 2 at `bf5af364` and `6b9e4c37`, applicability at `800e9706`); the Director records its SHA in the task record.
- Worktree: `../OntoKin-worktrees/c273-design` with its own `.venv`, created in place; the doctor reports `python-verification` ready.
- Allowed reads: the contract, the applicability record, `evidence/BLENDER-DEPENDENCY.json`, `evidence/exporter-probe/PROBE.json`, `harness/blender_env.py`, `harness/exporter_probe.py`, C253's [PROTOCOL](../../../engineering/localized-repair-c253/PROTOCOL.md), the repository's general instructions, Blender's bundled Python API.
- **Forbidden reads**: `docs/engineering/localized-repair-c255/` (the checker and its tests: expected values); the equation and tolerance sections of C253's `SCORING.md`; C253's `corpus.json` and `RUN-PLAN.json`; the OntoKin keyed-rack source and its outputs (`docs/language-design/construction-v0.1/01-keyed-rack/`, `docs/engineering/semantic-export-c210/`); the product package `ontokin/`; the observers and tools of C256 to C272; any `checks/` directory; the branch `work/c273-checks`.
- Exclusive allowed writes: `docs/engineering/localized-repair-c273/blender_route/` only, in this worktree, on this branch. Working output (builds, logs) goes to `../OntoKin-local/c273/design/` beside the clone.
- Protected files and shared state: everything outside `blender_route/`, in particular the contract, the harness, the task record, STATUS, CURRENT, the catalogs and every frozen file.
- Dependencies and other workers' ownership: the checking worker owns `checks/` on `work/c273-checks`; the Director owns everything else.
- Branch arrangement: commit on `work/c273-design` and push that branch; the Director merges it into `work/c273-blender-python-route` without a forced update.
- Integration owner: the Director; the worker has no integration authority.
- Available tools: Bash, file tools, the recorded Blender executable through `harness/blender_env.py`. Missing: none known.

## What to build

The contract's section 1 states the requested meaning and section 3 the delivery; build exactly
that, in the style of an ordinary Blender/Python script written for this assembly:

1. `route/definitions.py`: one reusable rack definition, one finger definition and one blade
   definition, in a file of their own. No occurrence parameter lives here.
2. `start/start-065/assembly.py` and `start/start-075/assembly.py`: the entry with the
   occurrence parameters of both racks, every length with its unit written explicitly in the
   source; the selected length is a parameter of the occurrence `first.fingers["middle"]`, apart
   from the rack's `finger_length` default and the definitions. The two entries differ in exactly
   that one value.
3. `route/unit_check.py`: the route's own script-level unit check, pure Python, run by the build
   before any scene is built; it refuses a length whose unit is not a length unit with the
   `C273-REFUSAL` line of contract 3.2 and covers nothing more.
4. `route/build.py`: the build command of contract 3.2, with the exporter and scene settings of
   3.3, producing the GLB profile of 3.4 with the records of 3.5. Build mesh data in a fixed order
   (contract 3.6: `bmesh.ops.create_uvsphere` gave a varying face order on the probe).
5. `answers/endpoint-075/assembly.py`, `answers/endpoint-065/assembly.py`,
   `answers/candidate-075kg/assembly.py`: the frozen endpoints of V1 and V2 and N1's candidate,
   each differing from its case's start only in the selected value (and, for the candidate, its
   unit).
6. `MANIFEST.json`: path, size and SHA-256 of every file of `route/`, the two starts, the two
   endpoints and the candidate; for each case its start, its endpoint or candidate and the byte
   patch; the closure layout of contract 3.1.
7. `tests/`: focused tests, at least of the unit check (valid entries pass; the candidate is
   refused with the dimensions length and mass), runnable with `.venv/bin/python -I -B -m unittest`.
8. `README.md`: how the design is organized and the one build command.

The build path imports no module of the OntoKin package and reads no `.ok` file, GLB, sidecar
or other output of the OntoKin route. It is no general Blender integration layer, exporter or
converter. Never write expected poses, a reader, a checker or a scoring step.

## Delivery and checks

- Required artifact paths: those above, under `docs/engineering/localized-repair-c273/blender_route/`.
- Commands and acceptance evidence: the focused tests; the build of both starting states twice
  into new directories under `../OntoKin-local/c273/design/` with the SHA-256 of each GLB (the two
  builds of one state must be byte-identical); the refused build of the candidate with an empty
  output directory; a listing of the 18 nodes of each GLB with their keys (read from the GLB's JSON
  chunk only); the manifest's digests recomputed.
- One way the Director can inspect the result: run the documented build command on each closure.
- Mandatory review: the independent review of REQ-027 judges whether the design is an ordinary
  design that a competent Blender/Python author could have written for this task, neither weakened
  nor fitted to OntoKin's internals.
- Known limitations: the contract fixes the delivery format; the inner structure of the design is
  the worker's choice.

## Worker return

At most about 250 words, with the detail in files under `blender_route/` or the working output:
changed paths and the commit identity; executed checks with their outcomes; open points and
assumptions; anything incomplete. Do not update the task record, CURRENT, STATUS, the catalogs or
another branch; launch no further worker.

## Round 1 (agreement), as returned

- Started 2026-11-29T04:11Z; returned before 04:29:53Z. Usage reported by the application: 239,196 tokens, 33 tool uses, 1,003,468 ms. Wrote no file and made no commit; the worktree stayed clean at `6b9e4c37`.
- Context it reports receiving besides this assignment: the project's CLAUDE.md and AGENTS.md and the owner's private memory index, which it did not use for task state.
- Verdict: agreement with contract version 2, with one objection (3.5's "no velocity anywhere" contradicted the move action's velocity), three questions (where a rack's box size lives; the manifest's closure layout; the entry holding the whole assembly) and four assumptions about the build command. It read nothing forbidden.
- Resolution: contract version 3 (`5218c840`) accepts the objection and answers each question and assumption; the Director checked nested string lists and exit status 3 in Blender. Round 2 was sent after version 3 was committed, before any code.

## Round 2 (build), as returned

- Returned at 2026-11-29T04:55:18Z. Usage reported by the application at the end of round 2: 404,279 tokens, 45 tool uses, 1,108,096 ms; whether the count includes round 1 is not stated.
- Commit `25b68154497dff86eff426cf3ff032a4f19ce03c` on `work/c273-design`, pushed; the worker read the remote head back with `git ls-remote`.
- Paths, all under `blender_route/`, and nothing outside it changed:
  - `route/definitions.py`, `route/build.py`, `route/unit_check.py`;
  - `route/quantities.py`, an extra file with role `support` that holds the unit table and conversions;
  - `start/start-065/assembly.py` and `start/start-075/assembly.py`;
  - `answers/endpoint-075/`, `answers/endpoint-065/` and `answers/candidate-075kg/`, each with its `assembly.py`;
  - three test files, `MANIFEST.json` (SHA-256 `edb680fd…`) and `README.md`.
- Checks it reports:
  - All 16 tests pass with `-I -B`, run from the repository root and from the folder, and no bytecode is written.
  - Each start was built twice into new directories. `start-065` gave `2570fd5d…` (131,468 bytes) both times and `start-075` gave `98aa6d82…` (131,428 bytes) both times, and `cmp` found each pair identical.
  - The candidate exits with status 3, prints exactly one `C273-REFUSAL` line with the values A.3 requires and leaves the output directory empty. A missing or non-empty output directory gives exit status 2, and nothing is written.
  - Each GLB has 18 nodes carrying the 18 keys, with roots `first` and `second`. Only the two `assembly` records carry extras, and there are no extensions. The one animation has three linear channels of 49 keys each over 0 to 2 s, and each sphere has 482 positions and 960 triangles.
  - The manifest's digests, recomputed from the files and from the committed blobs, show no mismatch.
- Open points it reports:
  - The tween keys the blade's location and rotation at every frame, so its center follows the arc about the pivot. The move uses linear keys at frames 0 and 48.
  - An unknown unit or a bare number is an entry error (exit status 2), not a refusal.
  - It wrote no reader or checker into the design. Its development scripts and run summary are working output beside the clone.
  - The independent review was not yet done.
- Context: its round-2 report names nothing beyond what round 1 reported.
- Director's inspection: the commit changes only `blender_route/`. It was merged into the scope branch without a forced update (`cb0251e5`), and the design was then exercised through the harness (`9bc5899e`).
