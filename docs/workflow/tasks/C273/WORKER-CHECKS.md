# C273 worker assignment: the independent checks

## Identity and objective

- Task and requirement IDs: C273; PHASE-004 (TASK-015 to TASK-018); REQ-014, REQ-015, REQ-016, REQ-017 (the reader's controls and the extension's controls).
- Assigning Director and actual worker identity: Director `c273-619c8efe6a1c`. The worker is an actual subagent of the Director's Claude Code session, started with the Agent tool; its identity is the agent ID that the tool returns, recorded in [task.json](task.json) and in the session checkpoint when it is launched.
- Role and required role/procedure paths: Implementer of the evaluator parts under [ROLE](../../../../ROLE.md) and [PROTOCOL section 4](../../PROTOCOL.md#4-implement-delegate-and-bound-the-session); this worker writes no part of the design and never sees it.
- One bounded objective: write, without the design's code, the reader of the Blender route's GLB, its corruption controls, the separately reviewed extension for the Python route's source and revision checks with its own contract and controls, and the scoring step that judges the Blender route's observation with C255's unchanged expectations and predicates, as the [common data contract](../../../engineering/localized-repair-c273/CONTRACT.md) version 3 defines.
- Session phase, completion criteria and stopping condition: two rounds. Round 1 reads the contract, the applicability record and C255, and returns agreement or objections, writing no code. Round 2, after the Director's answer, builds the checks and stops when the acceptance criteria below hold or a blocker is reached; then it returns.
- Actual subagent capability and launch receipt: the Agent tool; the receipt is the agent ID and its returned messages.
- Model/settings inheritance evidence: the subagent inherits the Director's model by the tool's default; no setting is changed.
- Context mode and actual independence: fresh context, with no history of the Director's conversation. The application may also supply the project's instruction files and the owner's private memory index (memory record `memory-subagent-private-memory`); the work is therefore not described as isolated or repository-only.
- Applicable current user instructions supplied explicitly: the owner approved PLAN-20261129-53596DA6 with DEC-001 to DEC-013 and instructed its execution. Nothing may be installed, published to main or deleted by the worker.
- Full governing instructions to read: [AGENTS](../../../../AGENTS.md), [ROLE](../../../../ROLE.md), this assignment, the contract, the [applicability record](../../../engineering/localized-repair-c273/APPLICABILITY.md), C255's [contract](../../../engineering/localized-repair-c255/CONTRACT.md) and `oracle.py`, C253's SCORING.

## Inputs and ownership

- Repository and observed base: Omegapy/OntoKin; the worker's branch `work/c273-checks` was fast-forwarded before round 2 to the commit of `work/c273-blender-python-route` that adds contract version 3; the Director records its SHA in the task record.
- Worktree: `../OntoKin-worktrees/c273-checks` with its own `.venv`, created in place; the doctor reports `python-verification` ready.
- Allowed reads: the contract, the applicability record, `evidence/BLENDER-DEPENDENCY.json`, `evidence/exporter-probe/PROBE.json`, `harness/blender_env.py`, `harness/exporter_probe.py`, C255's files, C253's files, C272's files (for example `observe.pinned`, the way C272 loads C255 from its pinned bytes, and its controls as practice), C256's reader for reference only, OK-ENG-002.
- **Forbidden**: reading the branch `work/c273-design` or any `blender_route/` directory, and importing the design's code; importing any module of the OntoKin product; editing any existing file outside `checks/`, in particular C255's, C256's and C272's files.
- Exclusive allowed writes: `docs/engineering/localized-repair-c273/checks/` only, in this worktree, on this branch. Working output goes to `../OntoKin-local/c273/checks/` beside the clone.
- Protected files and shared state: everything outside `checks/`, every frozen file, C255's `oracle.py` and its tests (they must keep their bytes and still pass).
- Dependencies and other workers' ownership: the design worker owns `blender_route/` on `work/c273-design`; the Director owns everything else, including the harness that writes `authority.json`.
- Branch arrangement: commit on `work/c273-checks` and push that branch; the Director merges it into `work/c273-blender-python-route` without a forced update.
- Integration owner: the Director; the worker has no integration authority.
- Available tools: Bash, file tools, the recorded Blender executable through `harness/blender_env.py` for the worker's own probe scenes. Missing: none known.

## What to build

Standard library only; C255 loaded from its file with its SHA-256 pin `b7275bd4…f593`, registered
in `sys.modules` before it executes, as C272's `observe.pinned` does. No component takes a
tolerance from a caller; the only limits are C255's constants.

1. `checks/glb_reader.py` (TASK-015, REQ-014): from the GLB's bytes alone, the identities (from
   `extras.assembly.key`), names, hierarchy, local geometry, the composed local-to-world transform
   of every node at the seven times (raw row-major matrix and decomposition, rotation W, X, Y, Z),
   materials, extras and the animation, each field with the artifact's SHA-256 and a concrete
   node, accessor, buffer view or JSON-pointer reference, in the frame contract 3.4 fixes. It
   refuses a malformed, truncated or oversized file and any structure outside contract 3.4 with a
   typed fault, and normalizes nothing invalid into something valid.
2. `checks/corruption_controls.py` (TASK-016): controls that alter actual GLB bytes before the
   reader runs (a moved pose sample, a changed vertex, a renamed object, a duplicated object, a
   removed time, a nonfinite value, a scaled transform, a reflected transform, a truncated file),
   each with its clean twin accepted; one control that negates the stored rotation keyframes of a
   **single** node and is judged end to end as the same motion; one that turns a single node's
   stored rotation by more than C255's limit and is rejected (memory record
   `memory-c272-sign-equivalence-control`). They are evaluator controls and never case outcomes.
3. `checks/route_extension.py` with `checks/EXTENSION-CONTRACT.md` (TASK-017, REQ-015): the Python
   route's source and revision checks beside the unchanged C255 checker, on the formats of contract
   appendix A: the candidate closure bound to the route manifest (exactly the frozen endpoint or
   candidate, the start patched by the manifest's patch), the definitions unchanged, no undeclared
   file, retained bytes equal accepted bytes, N1 retaining every starting byte with an explicit
   incompatible-dimension refusal from a mechanism of C255's distinct set and never crediting a
   refusal that only the harness produced, the rebuild record under the declared byte-identity
   rule, and a locality check that the start and accepted entries differ in exactly one value with
   its unit unchanged (for example by comparing `tokenize` tokens; never by executing the entry).
   Its controls show that it rejects a changed definition, a changed sibling parameter, an
   undeclared file, a stale accepted revision, a self-asserted acceptance and a promoted invalid
   candidate, and accepts each clean twin. Its contract states what it establishes and what not,
   and every rule that differs from C255's for the OntoKin closure, with the reason.
4. `checks/score_route.py` and `checks/judge.py` (TASK-018, REQ-016): from the reader's output, C255's observation
   shapes by the rules of contract 4.2 exactly; C255's `semantic_check`, `geometry_check` and
   `pose_check` (layer `delivery`) against C255's expectations for the case and phase; the
   cross-checks of contract 4.3; and the per-property table of contract 4.4. It never fills a
   property from an expected value; a property without a trustworthy observation is listed as
   incomplete with the reason.

Interfaces the Director's harness will call (document the exact return shapes in
`checks/README.md`):
- `glb_reader.read_glb(raw: bytes, artifact_name: str = "assembly.glb") -> dict`, raising a typed `ReaderFault(code, detail)`;
- `score_route.score_delivery(raw: bytes, case_id: str, phase: str, source_revision: str, artifact_name: str = "assembly.glb") -> dict` with at least `pass`, `faults`, `table`, `largestErrors`: an aid for tests and controls, never a case result (contract 4.1);
- `route_extension.load_authority(path) -> dict`, decoding the hex transport;
- `judge.judge_case(authority: dict, manifest: dict, manifest_raw: bytes, case_id: str, dependency: dict) -> dict`: **the case judgment of contract 4.1** (the extension's checks of the record, the recomputed source revisions, the scoring of the GLB bytes found in the record for start, retained and rebuild, the provenance join, and the locality gate of 4.5), with at least `pass`, `faults`, `rows`, `table`, `largestErrors` and `locality`; `dependency` is the parsed `evidence/BLENDER-DEPENDENCY.json`;
- `corruption_controls.run_controls(raw: bytes, case_id: str, phase: str, source_revision: str) -> dict`.

Test fixtures: the worker may build its own probe scenes with Blender (they are not the
assembly and no part of the design) and may generate synthetic GLB files or records in test code;
both are labelled test fixtures and are never route evidence. Every module that computes or
compares expected values gets a test of its imports showing that it imports nothing from the
design and nothing from the OntoKin product.

## Delivery and checks

- Required artifact paths: those above, their focused tests (`checks/test_*.py`, runnable with
  `.venv/bin/python -I -B -m unittest discover -s docs/engineering/localized-repair-c273/checks`),
  `checks/README.md`, and the retained result of the corruption controls on the worker's probe GLBs
  under `checks/results/`.
- Commands and acceptance evidence: the focused tests; C255's own tests unchanged
  (`python3 -IB docs/engineering/localized-repair-c255/test_oracle.py`) and the SHA-256 of C255's
  files equal to the base revision; the reader on a Blender-exported probe GLB compared with the
  probe's authored values; the scoring step on a probe delivery, reading its failed and incomplete rows.
- One way the Director can inspect the result: call the four interfaces on a GLB and records.
- Mandatory review: the independent review of REQ-027 reports on the extension as a separate item.
- Known limitations: the reader is developed on probe and synthetic files; PHASE-006 runs it on the
  design's actual deliveries, and a fix found then is a recorded change by this worker.

## Worker return

At most about 250 words, with the detail in files under `checks/` or the working output: changed
paths and the commit identity; executed checks with their outcomes; open points and assumptions,
including every difference from a C255 rule written into the extension's contract; anything
incomplete. Do not update the task record, CURRENT, STATUS, the catalogs or another branch; launch
no further worker.

## Round 1 (agreement), as returned

- Started 2026-11-29T04:11Z; returned after the design worker. Usage reported by the application: 289,737 tokens, 35 tool uses, 1,063,203 ms. Wrote no file and made no commit.
- Context it reports receiving besides this assignment: the project's CLAUDE.md and AGENTS.md and the owner's MEMORY.md index, which it did not use for task state. Besides its allowed reads it saw, through a search for a memory record, one line each of the TRD and the session checkpoint.
- Verdict: agreement with contract version 2 provided nine points were settled: reader faults versus observations and the scale of pose rows; no replacement for C255's provenance check; decoded placement in an exact sign-sensitive comparison; cross-checks weaker than C272's G3; no locality gate for the Blender route; four rows that could not fail; three mapping gaps; open record formats for the extension; and the permitted test fixtures.
- Resolution: contract version 3 (`5218c840`) settles each point; round 2 was sent after version 3 was committed, before any code.

## Round 2 (build), as returned

- Returned at 2026-11-29T05:19:29Z. Usage reported by the application at the end of round 2: 635,398 tokens, 77 tool uses, 2,541,272 ms.
- Commit `cdba46f28eda8002eef6b384f9625542f54d741b` on `work/c273-checks`, pushed; the worker read the remote head back with `git ls-remote`. All 30 new files are under `checks/`, and nothing outside it changed.
- Paths:
  - `glb_reader.py`, `score_route.py` and `judge.py` (`judge_case`, the case judgment);
  - `route_extension.py` with `EXTENSION-CONTRACT.md`;
  - `corruption_controls.py` and `extension_controls.py`;
  - the fixtures: a Blender probe GLB of its own and a synthetic 18-node GLB;
  - the tests, `README.md` (exact return shapes) and `results/`.
- Checks it reports:
  - All 68 focused tests pass.
  - C255's 31 tests pass unchanged, and every C255 file equals the base (recorded in `results/RUN.json`).
  - On the probe, two exports are identical. World matrices match the authored ones within 1.1e-7, and vertices, float32 colors, records and stored times match exactly. The scoring fails the probe, as a non-assembly must, and gives a reason for every failed or incomplete row.
  - The synthetic V1, V2 and N1 pass `judge_case`. The locality gate fails an unrelated change of 1e-4 m that C255 itself accepts.
  - The controls C01 to C10, P01 and X01 to X18 pass, and so does the documentation check.
- Open points it reports:
  - Every difference from C255 is tabled with its reason in `EXTENSION-CONTRACT.md`: the A.3 fields, recomputed source revisions, a closure bound to the manifest with patch and token locality, N1 credit for `script_unit_validator` only, the 12-field rebuild record, the tools, the source scans and the provenance join without `semanticOrigin`.
  - It asks for review of these choices:
    - contract 3.4's profile statements are judged as failing rows;
    - changed tokens need only overlap the patch;
    - its own lists of matter keys, physics-extension names and unit spellings, and the reader's size bounds;
    - when a node has several animated properties, its pose time is the stored time farthest from the requested one.
  - On the probe, the controls that depend on the assembly's identities show the alteration only in the reader's output, and are labelled so.
  - One test imports the harness's `records`, `staging` and `rebuild`, to confirm that the extension accepts the record they write.
  - It had not done the runs on actual deliveries (PHASE-006) or the independent review.
  - It never read the design branch or `blender_route/`.
- Context: its round-2 report names nothing beyond what round 1 reported.
- Director's inspection: the commit adds files under `checks/` only. It was merged without a forced update (`a7db3505`), and the checks were then run on the actual deliveries (`c75c71e4`).

## Round 3 (review 1's findings), as returned

- **The message.** It was sent at 2026-11-29T06:52:58Z and continued the worker's own context. Both of its parts are retained verbatim below.
  - It gave review 1's findings M1 and M2 and observations O2 and O3 in the Director's words: the defect, the reviewer's evidence (a 19th node without extras passes), and the rows and controls to add.
  - An addendum asked for asserted fault codes in every control and for the reflection control C18.
  - It did not contain review 1 in full, in particular not review 1's item 6, which describes the design.
  - It forbade `blender_route/`, the design branch, the package runs' record directories (which hold the design's closure) and the reviewer's probes. It allowed the worker's own fixtures and the delivered GLB artifacts.
- **Return.** Between 2026-11-29T07:07:41Z (its commit) and 07:08:41Z (the merge). Usage reported by the application for this round: 753,142 tokens, 62 tool uses, 916,272 ms. Whether the token count includes earlier rounds is not stated.
- **Commit.** `205c09c0` on `work/c273-checks`, fast-forwarded from `cdba46f2` and pushed; the worker read the remote head back with `git ls-remote`.
- **Changes.**
  - `score_route.py`: the rows `NODE_COUNT`, `NODE_UNKEYED` and `SCENE_ROOTS`, then `INPUT_TIMES` and `ROTATION_NORM`. A failing profile row raises its own code.
  - `judge.py`: the locality gate compares the node sets.
  - `corruption_controls.py`: C11 to C18, and every control asserts its intended code.
  - `glb_edit.py`: node deletion with index re-mapping.
  - Also `run_checks.py` (`--delivery`), three test files, `README.md` and `results/`, with controls on both delivered GLBs.
  - `EXTENSION-CONTRACT.md` is unchanged, because the extension did not change.
- **Checks it reports.**
  - 83 focused tests pass, and C255's 31 tests pass with its files equal to the base.
  - Every control passes on the synthetic fixture and on both delivered GLBs of the run at `2533f581`, artifact bytes only.
  - The documentation check passes.
- **Open points it reports.**
  - The older profile, cross-check and derived rows still raise `CHECK_FAILED`.
  - On its probe, which is not the assembly, most controls cannot raise their intended codes. They pass on reader-level evidence, labelled as such.
- **Context.** Its round-3 report names no further context and does not restate that it read no design file. It reports using only its own fixtures and the delivered GLB artifacts.
- **Director's inspection.** The commit changes 17 files, all under `checks/` (2 added, 15 modified), with C255 unchanged. It was merged at `1343526b`. Review 2 found the checks' imports unchanged: the standard library, their own modules, and C255 by pin.

## Round 3 messages, as sent

The two messages the Director sent for round 3, copied from the session's transcript; the review asked that their content be checkable.

**Sent at 2026-11-29T06:52:58Z.**

```text
C273 checking worker, round 3: the independent review found a defect in the checks (M1) and a coverage gap (M2); please fix both in checks/ on work/c273-checks.

This is the Director, continuing your assignment (WORKER-CHECKS.md). Your branch work/c273-checks is still at your commit cdba46f2. Your worktree ../OntoKin-worktrees/c273-checks is clean. No one else has changed checks/ since the merge.

**M1 (mandatory, a defect in a check).**
- The defect: `score_route.py` `profile_checks` judges none of contract 3.4's node statements (CONTRACT.md lines 207 to 211; line 240 says the reader reports the node count, keys, roots and hierarchy "for the shared checks to judge"):
  - `scene` 0 is the only scene;
  - its root nodes are exactly the two racks;
  - there are exactly 18 nodes, each with the object record in `extras.assembly`, and no other node.
- The reviewer's evidence: an actual V1 delivery with a 19th node added (a mesh and a translation, no `extras`) passes `score_delivery` and `judge_case`, both as a child of the second rack and as a third scene root. `_geometry`, `_pose_rows`, `cross_checks` and the locality gate skip unkeyed nodes. If the node has no mesh, the profile row fails, and with `extras: {}` the extras row fails; only a node with a mesh and no `extras` passes.
- Why it matters: C256's reader refuses anything but its 18 object nodes, so this rule is easier for the Blender route (REQ-016).
- Please add failing rows, each with its reason, for:
  - a node count other than 18;
  - any node without an `extras.assembly` key;
  - scene 0's roots not exactly the two rack keys;
  - more than one scene, if your profile does not already refuse it.

**M2 (mandatory, coverage).** The controls table claimed that executed controls cover missing, extra or duplicate identity and an omitted object, but C03 changes only a node's display `name`. Please add corruption controls on actual bytes. Judge each through the reader and the scoring, as C01 to C10 are, and give each a clean twin that must pass:
- (a) an extra object with a mesh and no `extras`, as a child of a rack;
- (b) the same as a third scene root;
- (c) a removed object: an unrelated leaf node deleted, with every node index re-mapped;
- (d) a renamed identity key: one node's `extras.assembly.key` changed to a key outside the 18;
- (e) an extra keyed object: a 19th node with a new key.

The reviewer found that (c) to (e) are already rejected by existing rows, but no control executes them. (a) and (b) can only fail after M1. Keep the existing controls and ids, number the new ones C11 onward, and state each one's expected fault.

**O2 (optional, recommended for parity with C256).** Refuse non-increasing sampler input times. Check the norm of every stored rotation keyframe, not only at the seven times, as profile faults with a control each. Glossing over these was optional in the review; do it if it stays small.

**Constraints, as before.**
- Own only checks/.
- Do not read `blender_route/`, the design branch, the package runs' record directories under OntoKin-local (their `authority.json` and `files/` hold the design's closure) or the reviewer's probes under OntoKin-local/c273/review-1/ (they load those records).
- You may use your own fixtures. You may also use the delivered GLB artifacts in `docs/engineering/localized-repair-c273/evidence/package-run/2533f581/blender/deliveries/` (artifact bytes only).
- C255 stays pinned and unchanged, and no function takes a tolerance from a caller.
- Apply memory-c272-sign-equivalence-control's lesson: alter the actual bytes and judge end to end.

**Then:**
- Run all your focused tests (`.venv/bin/python -I -B -m unittest discover -s docs/engineering/localized-repair-c273/checks`) and C255's tests. Update README.md, EXTENSION-CONTRACT.md if needed, and your `results/`.
- Commit on work/c273-checks from cdba46f2, push, and read the head back with `git ls-remote`.
- Return at most about 250 words: the commit, the changed files, each new row and control with its fault code, the tests and their outcomes, and anything left open.

Do not update the task record, CURRENT, STATUS, the catalogs or another branch, and launch no further worker.
```

**Sent at 2026-11-29T07:01:01Z.**

```text
Addendum to round 3: also assert each corruption control's intended fault code, and add one reflection control (review 1, observation O3).

**Assert the intended fault.** Your controls assert only "the fault fails and the twin passes". Please also assert each control's intended fault code: C01 to C10, P01 and your new ones. A control should pass only when that code is among the faults it raises.

**Why C08 needs a companion.** The reviewer found C08 (reflection) is caught by the position tolerance of the second rack's blades, not by `RAW_REFLECTION`.

**The new control.** A reflection that moves no observed position: scale `[1, 1, -1]` on the second rack's node. The reviewer saw it caught by `RAW_REFLECTION`. Add it as a control with its own clean twin, expecting `RAW_REFLECTION`.

For information: my end-to-end controls in harness/ now assert their intended codes too. They add E15 and E16 (the extra unkeyed object as a child and as a root) and E17 (a removed object, which C255's `IDENTITY_SET` rejects). So please tell me, in your return, the exact fault code and detail your new node-set rows raise for an extra unkeyed node. My E15 and E16 will expect that code.
```
