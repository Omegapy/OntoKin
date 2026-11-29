# Independent review of the C273 candidate (REQ-027), review 1

## Reviewer, revision and criteria

- **Reviewer.** A fresh Claude Code subagent (type general-purpose) launched with the Agent tool
  by the Director's session (Director `c273-619c8efe6a1c`). Its model is the one the tool gave it
  (it reports itself as Claude Opus 5.5); no setting was changed. It built no part of the
  candidate, and it holds no other role in C273. It edited no file in any checkout, made no
  commit, changed no ref and touched nothing on GitHub.
- **Assignment.** `docs/engineering/localized-repair-c273/evidence/review-1/ASSIGNMENT.md` at
  `1de41836`; its SHA-256 `ba7bac75c230094a0ea44f9436814d97e416364b104185cefda8f9a82ee7db41`
  was verified. The two commits after the candidate (`a0171e61`, `1de41836`) add only that file.
- **Inspected revision.** `0a0dbf49e870d3cef00446491760d0113fa26964` (tree `58bbe14c…`) on
  `work/c273-blender-python-route`, in the detached worktree
  `<parent>/OntoKin-worktrees/c273-review`. Base: main `9b8a7427ce2fbaa64ed85a3d991b10c4bce89059`.
- **Criteria.** TRD-20261128-8B357632 revision 2 (SHA-256 `73957068…edd351`, verified),
  section "Task requirements", REQ-001 to REQ-032, and in particular REQ-027's items, REQ-015 and
  REQ-021; the assignment's ten items; AGENTS.md, ROLE.md and PROTOCOL sections 5 to 7; C253's
  SCORING.md and C255's contract as the frozen sources those requirements cite.
- **Classification.** *Mandatory*: a requirement not met, a claim the evidence does not support,
  or a defect in a check; it must be resolved, and the affected change reviewed again, before
  integration. *Optional*: an improvement that does not block integration.

## Verdicts

| # | Item | Verdict | Mandatory findings |
| --- | --- | --- | --- |
| 1 | Common data contract (REQ-004) | accept | none (optional O4) |
| 2 | Applicability record (REQ-006) | accept | none (optional O5) |
| 3 | Reader with its controls (REQ-014) | changes required | M1, M2 |
| 4 | **Extension, separate item (REQ-015)** | accept | none (optional O6) |
| 5 | Scoring and case judgment (REQ-016) | changes required | M1 |
| 6 | Fairness of the Blender design; unit check within REQ-012 | accept | none |
| 7 | Harness and end-to-end controls (REQ-013, REQ-017, REQ-018) | changes required | M2, M3 |
| 8 | Admission record (REQ-021) | changes required | M3, M4 |
| 9 | Checks of the candidate (REQ-026) | accept | none |
| 10 | Evidence for every requirement; report within REQ-029 | changes required | M1 to M4 (records to update) |

**Overall: changes required.** The candidate is a working package: at the inspected revision my
own run of the package passed both routes, every case and every control, and an independent
decoder of my own reproduces the Blender route's measurements. Four mandatory findings remain.
One is a defect in a check that makes a rule easier for the Blender route (M1); one is a coverage
claim that no executed control supports (M2); one is a tool identity that the runs record but
never observe (M3); one is the binding of the admission records to the reviewed revision (M4).
M1 and M3 change code, so the package, the controls and the candidate's checks must run again,
and the affected change must be reviewed again (REQ-027).

## Mandatory findings

### M1. An extra object that carries no extras passes the Blender route's judgment

- **Where.** `checks/score_route.py`: `profile_checks` (lines 717 to 762) judges no node count, no
  requirement that every node carry an `extras.assembly` key, and no root set. `_geometry`
  (line 404) and `_pose_rows` (line 416) skip nodes without a key. `cross_checks` iterates only
  nodes that have a record (line 631). `checks/judge.py` `locality` (lines 151 to 164) compares
  only keyed objects. Yet contract 3.4 says "Its root nodes are exactly the two racks" and
  "Exactly 18 nodes, one for each object … There is no other node" (CONTRACT.md lines 207 to
  211), and line 240 lists "the number of nodes and their keys, roots and hierarchy" among what
  the reader reports "for the shared checks to judge". Nothing judges them.
- **Evidence.** `review-1/probes/extra_node_probe.py`: the review run's actual V1 record, with a
  19th node (a blade's mesh, a translation, no `extras`) placed consistently in the candidate,
  retained and rebuild artifacts. `judge_case` returns `pass = true`, both with the node under the
  second rack and as a third scene root; `score_delivery` also passes, with 19 nodes read
  (`extra_node_probe.out`). `extra_node_variants.py`: without a mesh the profile row fails, with
  `extras: {}` the extras row fails, but a node with a mesh and no `extras` passes.
- **Why it is mandatory.**
  - REQ-016 asks that no rule be easier for either route. The OntoKin route's reader refuses
    anything but 18 object nodes that are all roots (`localized-repair-c256/reader.py` lines 194
    to 200).
  - SCORING requires "exactly the 18 admitted identities, with no duplicate, missing or extra
    object", and REQ-010 asks for "no object missing, extra or duplicated". The actual
    deliveries do have exactly 18 nodes (my decoder), but the check would not notice an extra
    object.
  - A stray visible object is the kind of collateral change that REQ-011 and REQ-017 must catch.
- **Resolution.**
  - Judge contract 3.4's node statements as failing rows: exactly 18 nodes, each with an
    `extras.assembly` key, and scene 0's roots exactly the two racks.
  - Add controls with clean twins: an extra object without extras (as a child and as a root) and
    a removed object.
  - Record the defect as REQ-031 asks, mark the results it affected, and judge the Blender route
    again. Correct REPORT.md line 167 ("No defect was found in a shared check during the package
    runs").

### M2. The controls table credits executed controls that do not present the listed faults

- **Where.** CONTROLS.md line 81 covers "Missing, extra or duplicate identity" with "reader C03
  (renamed), C04 (duplicated)". Line 83 covers "Omitted … object" with "C03 and C04 (object
  identity)".
- **Evidence.**
  - C03 changes only a node's display `name` (`corruption_controls.py`, `rename`); the identity
    key is untouched, and the fault it raises is the `path` mismatch.
  - C04 duplicates a keyed node.
  - No executed control removes an object, renames an identity key or adds an extra object, and
    the checks' tests have no such case either (searched `test_*.py`).
  - My probes show that a removed node, a renamed key and an extra keyed node are detected
    (`identity_probes.out`), and an extra unkeyed node is not (M1).
- **Why it is mandatory.** REQ-017 asks the report to state, for each fault that SCORING lists,
  whether an executed control covers it on each route, "none is assumed covered". The table
  claims executed coverage that does not exist.
- **Resolution.**
  - Either add executed controls with clean twins (a removed object, a renamed identity key, an
    extra keyed object, and the extra unkeyed object of M1) or mark these faults as open or
    test-level on the Blender route.
  - Update REPORT.md and REQUIREMENTS-AUDIT.md (REQ-017) to match.

### M3. The Blender tool identity in every record is copied, not observed by the run

- **Where.**
  - `harness/records.py` `tools_record` (line 30) copies BLENDER-DEPENDENCY.json into
    RESULTS.json and each `authority.json`.
  - `harness/blender_env.py` `run` (lines 106 to 111) checks only that the executable is a file.
  - `harness/package.py` accepts `--blender PATH` (line 166) and still records the committed
    identity (line 183).
  - `harness/admission.py` (line 111) takes ADMISSION.json's Blender `toolsAndDependencyClosure`
    from BLENDER-DEPENDENCY.json.
  - No package run hashes the executable, the bundle or the exporter directory.
- **Why it is mandatory.**
  - REQ-021 asks for the identity of each route's tools and dependency closure "taken from this
    package's runs".
  - RUN-PLAN `routeInputs.required` says "historical identities alone are insufficient".
  - REQ-013 asks the record to hold the tool identities of REQ-007.
  - The OntoKin route's record carries the interpreter's binary SHA-256 that its run measured
    (`rebuild_environment.interpreter_binary_sha256`). The Blender route's carries the identity
    recorded at TASK-006, even when another executable is passed.
- **Observation.** At review time the executable at the default path is 160,875,696 bytes,
  SHA-256 `308713d5…a753`, equal to the record. There is no known mismatch; the runs simply do
  not establish the claim.
- **Resolution.**
  - Before the cases run, hash the executable the package will use, and preferably the bundle
    manifest or at least the exporter directory, and compare them with BLENDER-DEPENDENCY.json.
  - Stop on a mismatch, including a `--blender` override.
  - Record the observed values in RESULTS.json and have `admission.py` take them from there.

### M4. The admission records name 2533f581 and leave the reviewed revision as a placeholder

- **Where.**
  - ADMISSION.json has `revision` `2533f581…`, and its `reviewedRevision` (line 15) is the text
    "the revision that the independent review of REQ-027 inspects; see evidence/review-1/REVIEW.md".
  - REMAINING-TRIAL-REQUIREMENTS.md (line 6) and EXPOSURE-MANIFEST.json (`revision`) name
    `2533f581`, and so does REPORT.md (lines 16 and 42).
  - The code-identity argument appears only in REQUIREMENTS-AUDIT.md and CHECKS.json: since
    `2533f581` only `harness/admission.py` and `harness/publish_evidence.py` changed, and the
    package runs neither.
  - ADMISSION.json's OntoKin `rebuildEnvironment.wheel` (`95c1bd62…`) belongs to `2533f581`'s
    commit time. At `0a0dbf49` the same product builds the wheel `9127bb43…` (review run), so
    that pin cannot describe any other revision.
- **Why it is mandatory.**
  - REQ-020: "Both routes' results in the report come from runs at the same reviewed revision".
  - REQ-021: a route is admitted only when everything "passed at the reviewed revision".
  - REQ-022: the list "names that revision".
  - A placeholder is not a revision, and the equivalence that would carry the run's results to
    the reviewed revision is not in the admission record.
- **What I verified.** The argument does hold for `0a0dbf49`.
  - `git diff 2533f581 0a0dbf49` over `ontokin/`, the C253, C255, C256, C272 and C210 inputs,
    the keyed-rack fixture, `pyproject.toml`, `harness/`, `checks/`, `blender_route/` and
    BLENDER-DEPENDENCY.json lists only those two files, and no module that `package.py` imports
    imports them.
  - My package run at `0a0dbf49` compares equal with `run-2533f581-first` in every field that
    `harness/compare_runs.py` compares, except the revision.
- **Resolution.** With the re-run that M1 and M3 require, regenerate ADMISSION.json,
  REMAINING-TRIAL-REQUIREMENTS.md and EXPOSURE-MANIFEST.json so that each:
  - names the run revision and the reviewed revision exactly, with no placeholder;
  - states the tree comparison showing that their executed inputs are equal;
  - notes that the OntoKin wheel identity is specific to the run's revision.

## Item by item

### 1. The common data contract (REQ-004): accept

- **History.** Version 1 is `bf5af364`. It precedes the design (`25b68154`) and the checks
  (`cdba46f2`); both branch from version 3 (`5218c840`), committed before either worker wrote
  code. Versions 2 and 3 carry their reasons (section 6), and every result names version 3:
  RESULTS.json, each judgment, each rebuild record and the extension's results.
- **What each route hands over and what the harness records.**
  - Delivered files: section 2 [OntoKin] and 3.1 to 3.4 [Blender].
  - Key mapping onto the 18 identities: 3.5, 4.2.
  - Units and frame: 1, 3.3, 3.4, 4.2.
  - Relationship meanings: 3.5's object and scene records, as producer claims cross-checked in
    4.3.
  - Accepted-state, decision and rebuild records: 5.1, 5.2, A.3.
  - The rebuild rule: 3.6, byte identity, declared in version 1.
- **Record shapes.** C255's shapes are reused: the authority record mirrors C255's with marked
  additions, and section 4.2 builds C255's own `semantic`, `geometry` and `poses` shapes. The
  route-specific sections are marked [OntoKin] and [Blender].
- **The axis rule is right.** Blender `(x, y, z)` → `(x, z, −y)`, sizes `(x, z, y)`, rotations
  `(w, x, z, −y)`. It matches the exporter and the delivered data (my decoder, item 3).
- Optional O4 applies.

### 2. The applicability record (REQ-006): accept

- **Coverage.** Every property that REQ-006 lists is covered, by rows 1 to 28 of
  APPLICABILITY.md:
  - the 18 identities with definition and occurrence identity (1, 3);
  - dimensions and units (4, 10, 12), the frame (5) and ownership (9);
  - the eight follows (20) and the eight hinges with axes, limits and initial angles (21);
  - the 34 sites, 16 authored and 18 origins (18, 19);
  - the two actions (22, 23), the event block (24) and the appearances (14);
  - zero matter (16, 17) and the duration (7).
- **Nothing removed.** Every row names its carrier and the place the reader takes it from. No
  property is marked unsupported, and none was removed.
- **Timing.** It was committed at `800e9706`, before the first route build (`9bc5899e`).
- Optional O5 applies.

### 3. The reader with its controls (REQ-014): changes required (M1, M2)

- **Actual bytes.** The reader (`checks/glb_reader.py`) reads the actual bytes: header, chunks,
  strict JSON, accessors from the BIN chunk. It carries the artifact's SHA-256 and a concrete
  node, accessor, buffer view or JSON pointer for every field it reports, and it reports raw
  composed matrices beside decomposed values. It imports neither the design nor the product
  (AST inspection; its import test).
- **Frame rule.** It is stated in contract 3.4 and the reader's docstring, and it is correct:
  glTF 2.0's frame is the shared frame (right-handed, +Y up, metres, seconds), so the GLB needs no
  conversion, and the extras records are converted by contract 4.2's rule.
- **Independent check of the frame and the reader.** My own decoder
  (`review-1/probes/independent_glb_check.py`) shares no code with the checks. On the two
  delivered GLBs it finds 18 nodes with unique keys and composes the 126 poses. It compares them
  with SCORING's equations, implemented separately:
  - 0.75 m state `98aa6d82…`: largest errors 7.16e-8 m and 2.83e-7 rad;
  - 0.65 m state `2570fd5d…`: 6.63e-8 m and 2.83e-7 rad;
  - meshes: within 2.4e-8 m of the box corners and the 0.06 m sphere (482 positions).
  These equal the report's largest errors.
- **Corruption controls.** Each is detected, and its twin is judged as the unaltered file, in
  the published runs and in my run (C01 to C10, positive P01):
  - C01 moved pose sample, C02 changed vertex, C03 renamed object, C04 duplicated object, C05
    removed time, C06 nonfinite value, C07 scale, C08 reflection, C09 truncated file;
  - C10 turns every stored rotation keyframe of one node by 0.002 rad, through the reader and the
    scoring, and is rejected;
  - P01 negates one node's rotation keyframes and is judged as the unaltered file.
  The rotation control is a single-node change of stored keyframes in the actual bytes, judged
  end to end; so is the end-to-end positive control P03.
- **C256.** C256's reader is unchanged.
- **Why changes are required.**
  - The reader reports the node set, but no check judges it (M1).
  - The control set has no missing or extra object, while the coverage table says it has (M2).
  - The reader itself needs no change if M1's rows are added in the scoring step.
- **Optional.** O2 and O3 apply.

### 4. The extension, as a separate item (REQ-015): accept

- **The checks REQ-015 lists.** `checks/route_extension.py` with `EXTENSION-CONTRACT.md` makes
  each of them:
  - candidate closure bound to the manifest: exactly the frozen endpoint or candidate, and equal
    to the start with the manifest's patch;
  - definitions unchanged in all four closures;
  - no undeclared source or dependency file in any closure or the rebuild workspace, no `.ok`
    file, no OntoKin import;
  - retained bytes equal accepted bytes;
  - N1 retains every starting byte, its candidate has no artifact, and the route-refusal
    predicate binds the mechanism to the observed exit status 3, the single refusal line and the
    empty output;
  - the rebuild record meets REQ-018: byte identity, a clean workspace outside every checkout,
    exactly the declared inputs, contract version 3.
- **Tolerances and expectations.** No function takes a tolerance (`check_case`, `score`,
  `judge_case`, `run_controls`; inspected). The geometry, pose and semantic expectations are
  C255's own `expected_state`, loaded by pin, the same that judge the OntoKin route. The
  extension itself computes none.
- **Differences from C255.** Each is tabled with a sound reason: the schema and the eleven
  fields, recomputed source revisions, manifest binding with patch and token locality, exactly
  `assembly.glb`, the ten-field decision, `script_unit_validator` only, the twelve-field rebuild
  record, tools, the source scan, and the provenance join without `semanticOrigin`. Restricting
  N1 to `script_unit_validator` is right for a scripted run with no compiler and no author (see
  O6 for a trial). The token rule is never weaker than C255's fixed-offset locality: the
  candidate must also be the manifest's frozen entry byte for byte.
- **X01 to X18 test what they claim.** In the retained `checks/results/extension-controls.json`
  each faulty record fails its named check and each twin passes:
  - X03 fails only the token rule;
  - X06 to X08 cover staleness and self-asserted acceptance;
  - X09 and X10 cover a promoted invalid candidate;
  - X11 to X13 cover N1 credit.
  The six rejections that REQ-015 names are covered by X01, X02 and X03, X04 and X05, X06 and
  X07, X08, and X09.
- **C255 unchanged.** `oracle.py` keeps SHA-256 `b7275bd4…f593`, and C255's directory has no
  diff against the base. Its 31 tests pass (my run). C255's verdict on the OntoKin route comes
  from the unchanged `evaluate` inside C272's `qualify.py`.
- The checking worker's four questions, answered:
  - **Profile statements as failing rows:** right, and the missing node-set rows are M1.
  - **Changed tokens need only overlap the patch:** sufficient, because the candidate must
    also equal the start with the exact patch applied.
  - **Its own lists:** the matter keys, physics names, unit spellings and size bounds are
    heuristic but harmless; Blender's exporter cannot write a body.
  - **Pose time:** reporting the stored time farthest from the requested one is conservative.

### 5. The scoring and the case judgment (REQ-016): changes required (M1)

- **C255 unchanged, loaded by pin.** `checks/c255.py` hashes the file, compares the pin,
  registers the module and only then executes the hashed bytes.
- **Predicates.** C255's `semantic_check`, `geometry_check` and `pose_check` (layer
  `delivery`) give the verdicts, with C255's constants only. `_pose_row_check` replicates C255's
  per-row predicates only to localize a failure, and the table must agree with the verdict.
- **Poses and geometry.**
  - The 126 poses are measured from the delivered artifact, with a sign-invariant quaternion
    comparison after the norm check and the raw-matrix checks.
  - Boxes are established from the eight expected corners and spheres from the radius and the
    envelope (C255's `geometry_check`); a bounding box or a claim alone establishes neither.
  - A position-neutral reflection is rejected with `RAW_REFLECTION` (my probe).
- **Locality of V1 and V2.** The gate of contract 4.5 masks exactly the four edit fields, and
  compares the 16 unrelated objects and the selected finger's node exactly, rotations up to
  sign. It is as strict as C272's locality, which also compares exactly.
- **Producer claims.** The claims are cross-checked against decoded motion: follows, pivot and
  base sites, hinges, the tween, the move, placement, lengths, primitives, appearances, the
  duration, the generator and stray extras.
- **Per-property table.** It has 252 rows per case, each with an observation, an origin
  (SHA-256 and pointer), an independent derivation and an outcome; none is incomplete.
- **Why changes are required.** The rule set is easier for the Blender route in one place: an
  extra unidentified object passes (M1). I found no other asymmetry. Exact locality,
  sign-invariant rotations, C255's limits and the claim treatment under option A all match the
  OntoKin route.

### 6. The fairness of the Blender design; its unit check: accept

**The design is ordinary, neither weakened nor fitted to OntoKin's internals.**

- **What a competent author would write.** A Blender/Python author could have written this
  design for the task:
  - reusable `Rack`, `Finger` and `Blade` classes;
  - an entry of plain data with `(value, "unit")` pairs;
  - parenting for the follows;
  - the hinge as a rotation about the pivot that keeps the blade's base on it;
  - keyed animation with linear interpolation.
- **The edit.** It is the same one-occurrence override as in `before.main.ok`
  (`fingers["middle"].length`), with the rack's `finger_length` as the shared default.
- **Not weakened.** The design checks limits, stray mounts and Blender's own renames, and it
  builds every object from its definitions. Its explicit vertex and face lists, in place of
  `bmesh.ops.create_uvsphere`, answer the probe's observation that the sphere's face order
  varies; this serves byte-identical rebuilds and weakens nothing.
- **Not fitted.** It uses no OntoKin syntax, API or module, and its build reads only its
  closure:
  - its imports are `bpy`, `mathutils`, the standard library and its own modules;
  - the keys, display paths, sites and relationship names are the requested meaning of contract
    section 1;
  - OntoKin's definition identities are applied by the checker's mapping, not by the design.

**The unit check stays within REQ-012.**

- `route/unit_check.py` walks only the length parameters that the definitions take and refuses
  the first one with a non-length unit.
- It is backed by a seven-unit table (`route/quantities.py`) with no unit algebra.
- It runs before any scene is built, and it is recorded as `script_unit_validator`, never as
  type checking.

**Observations for the later trial (not findings).**

- The table includes `kg` so that the check can name "mass". `quantities.magnitude` is a second
  dimension check in `read()`. It ends the build with an entry error (exit status 2), which the
  record rightly credits to the harness: E09 shows that with the unit check inert, N1 still fails
  to build, recorded as harness protection.
- With the check in the starting design, N1 distinguishes the routes less. The trial must name
  every refusal's mechanism, as D07 says.

### 7. The harness and the end-to-end controls (REQ-013, REQ-017, REQ-018): changes required (M2, M3)

- **Staging and promotion.** `harness/staging.py`:
  - a fresh store outside the client's directory for each case;
  - a stale parent is refused before anything is built;
  - the candidate is staged apart;
  - only `built` (exit status 0, no refusal line, exactly `assembly.glb`) is promoted, by atomic
    replacement;
  - a refused or failed build keeps every accepted byte;
  - exchanges are appended and synced as they happen.
- **Attribution.** `decidedBy` separates the route's status from the harness's rule; the
  harness reads no unit, and `records.diagnostic` takes the mechanism from the route's own
  refusal line. For the OntoKin route the contract (sections 2, 5.1) names the service's type
  phase and store; see O4.
- **The protocol exercise** refuses a stale candidate, keeps the accepted state on a failed
  build, and accepts the retry.
- **The end-to-end controls.** E01 to E14 with variants (18) are each rejected and their clean
  twins accepted, and P01 to P04 are accepted. The observed fault codes match the intended
  reasons in my run and in the published one, for example:
  - E04 `TOLERANCE`;
  - E05a and E05b source and accepted bytes;
  - E08a `REBUILD_BYTES`, E08b `REBUILD_PLACED`;
  - E09 `N1_ROUTE_REJECTION` with mechanism `harness` and no route credit;
  - E14 `RETAINED_STATE`.
  The controls assert only pass or fail, not the reason (O3).
- **The rebuild.** It runs in a new empty workspace outside every checkout, with exactly the
  declared closure. The listing before and after, the labelled invocation and the environment
  are retained, and the rebuilt artifact is byte-identical in all three cases, in two runs at
  `2533f581` and in mine.
- **Why changes are required.** The coverage table over-claims (M2), and the tool identity is
  not observed (M3).
- **Optional.** O1, O3 and O7 apply.

### 8. The admission record (REQ-021): changes required (M3, M4)

- **What is right.**
  - The scope statement is exact: scripted qualification of V1, V2 and N1 on one public family
    and one host. It admits no route for a trial and points to the remaining requirements.
  - The run plan's model, task-sheet and reference-pack bindings stay null and are named as
    open, as are the OpenUSD-native fields.
  - `RUN-PLAN.json` keeps SHA-256 `f0338df8…` (C255's pin, checked by every corpus load).
  - The starting sources, the manifest digest and the reader identities are right.
- **What must change.** The Blender tool identity is not taken from the runs (M3), and the
  record is not bound to a reviewed revision (M4).

### 9. The checks of the candidate (REQ-026): accept

- **Selection.** It follows AGENTS' table and DEC-011:
  - the routine driver at `0152fc8f` with the resolved temporary directory;
  - the focused tests of the checks, the harness and the design;
  - C255's tests and C272's observer regression;
  - the documentation verifier, the workflow check and the summary's drift check.
  Each row not applied has its reason; `--full`, `--force-agent`, a separate conformance run and
  hosted CI are listed as not run, with reasons.
- **Classification.** It is correct. I compared the unit logs of the driver at `0152fc8f` and
  main's recorded run at `3b723bd4`:
  - the same single failure,
    `test_force_contract…test_original_corpus_and_author_remain_byte_identical`, with the same
    assertion text;
  - the same three skips.
  `git diff 3b723bd4 9b8a7427` is empty for `ontokin/`, `tools/`, `tests/`, `examples/` and
  `pyproject.toml`, so main's recorded run is valid for this base.
- **Code identity.** Only `harness/publish_evidence.py` and records changed between `0152fc8f`
  and the candidate. I ran the focused tests and C272's observer regression again at `0a0dbf49`
  (below).
- After M1 and M3 the code changes, so the driver and the focused checks must run again at the
  new code-final revision.

### 10. The evidence for every requirement; the report within REQ-029: changes required

REQUIREMENTS-AUDIT.md matches the files for REQ-001 to REQ-009, REQ-011, REQ-012, REQ-018,
REQ-019, REQ-023 to REQ-026 and REQ-029 to REQ-032, with these checks of mine:

- **REQ-002.** C253, C255, C272, the C210 proof and the keyed-rack fixture have no diff against
  the base, and the 14 corpus files are verified before each run.
- **REQ-005.** In my AST inspection the checks import only the standard library, their own
  modules and the pinned C255; `probe_scene.py` uses `bpy` for the worker's own probe scene. The
  design imports only `bpy`, `mathutils`, the standard library and its own modules.
- **REQ-009.** The manifest digests match the files.
- **REQ-012.** N1's exchanges show one accepted revision throughout and the baseline retrieved
  again.
- **REQ-019.** Validator reports: 0 errors and 0 warnings for both files, and the truncated copy
  refused. I looked at the 1 s frame: the left rack at Y 0.200, its middle blade at 45°.
- **REQ-020.** The receipts match all 31 and 27 published files, and the index digests match.

These rows must change after the mandatory findings:

| Requirement | Audit says | Why it must change |
| --- | --- | --- |
| REQ-016 | met | Not met while M1 holds: one rule is easier for the Blender route |
| REQ-017 | met | The coverage claims for missing or extra identity and an omitted object are not supported (M2) |
| REQ-014, REQ-010, REQ-011 | met | Met on the actual deliveries, which have 18 nodes. The audit's evidence should name the node-set check once M1 adds it |
| REQ-013, REQ-021 | met; partly met | The tool identities are copied, not observed (M3) |
| REQ-020, REQ-021, REQ-022 | met; partly met; met | The records are bound to `2533f581`, with a placeholder for the reviewed revision (M4) |

**REPORT.md.** Its statements agree with the evidence except in three places:

- line 167 ("No defect was found in a shared check during the package runs") must record M1;
- line 105 says each fault control "was rejected for its intended reason", which the controls do
  not assert (O3), although the observed reasons agree;
- the controls paragraph inherits M2.

Its limits meet REQ-029: no model, one public and previously used family, seven times, no agent
verdict, a direct authoring route, nothing about Blender receiving OntoKin's output, no claim of
A1, C260, product or advantage, producer claims, and one playback.

## Optional observations

- **O1. The evidence publisher corrupts a label.** `harness/publish_evidence.py`'s
  `PATH_PATTERN` (line 30) also matches the label `<isolation>/tmp/`, so the published records
  read `"TMPDIR": "<isolation><path>"` (25 times in `evidence/package-run/2533f581/`). The raw
  record has `<isolation>/tmp/`. Apply the pattern only to real absolute paths.
- **O2. The reader accepts some invalid animation data.** It accepts non-increasing sampler
  input times, and it checks no stored rotation keyframe's norm away from the seven times.
  C256's reader refuses both (`ANIMATION_TIME`, the per-keyframe unit check), and glTF forbids
  both. The validator found neither in the two delivered files. In my probe, swapping two
  keyframes at frames 1 and 2 of the first rack passes the scoring; only the locality gate
  notices, because the start is unaltered. Consider refusing these as profile faults, for parity.
- **O3. The controls do not assert their reasons.** Each control asserts only "the fault fails
  and the twin passes", not the intended reason.
  - E09's faulty record also fails `SOURCE_BYTES` and `SOURCE_REVISION`, because the inert unit
    check is not the manifest's file. So E09 would fail even if the route-refusal predicate were
    broken; `N1_ROUTE_REJECTION` is present in this run.
  - C08 is caught by the position tolerance of the second rack's blades, not by
    `RAW_REFLECTION`. A reflection that moves no observed position (`[1, 1, -1]` on the second
    rack) is caught by `RAW_REFLECTION` (`reflection_probe.out`).
  - Assert the expected fault code of each control, and add that reflection.
  - Contract 4.2's remark that a non-unit scale "then fail[s] C255's exact comparison" does not
    hold for a pure reflection, whose column norms are 1.
- **O4. Route marking in the contract.** CONTRACT.md 5.1 lists `decidedBy` and the route's own
  diagnostic under "Decision (both routes)". Only the Blender record carries them: C272's
  decision has C255's seven keys. Mark them [Blender] and point to where the OntoKin route's
  split is stated.
- **O5. The applicability record is not updated for version 3.** APPLICABILITY.md was written
  under contract version 1. Its row 15 takes placement from root nodes' poses ("Decoded
  directly"), while version 3 takes it from the `placement` claim and cross-checks it. Rows 16
  and 17 omit version 3's source scan. Add a dated note.
- **O6. A trial needs an author-refusal path.** The extension credits only
  `script_unit_validator`, and the harness has no record form for an author's own refusal. In a
  trial, an agent that refuses N1 itself, a mechanism SCORING admits, would be failed with
  `N1_ROUTE_REJECTION`. REMAINING-TRIAL-REQUIREMENTS.md should list the needed amendment.
- **O7. A write inside the checkout is not documented.** C272's package-smoke setup tool writes
  a report into the checkout's ignored `build/local-environment/` during every package run, as
  C272's README says (lines 52 to 53). The C273 README's "What a run writes" omits it (REQ-020:
  the files a run writes).
- **O8. Mixed sources in `admission.py`.** `harness/admission.py` reads MANIFEST.json from the
  working tree but takes its digest from the revision's blob. Read both from the revision, or
  refuse a dirty tree.

## What I ran, with outcomes

All commands ran from the review worktree with `.venv/bin/python -I -B` (CPython 3.12.13, macOS
26.6.2 arm64). `TMPDIR` was a resolved directory under `review-1/`, and all output went under
`<parent>/OntoKin-local/c273/review-1/`.

| What | Outcome |
| --- | --- |
| SHA-256 of the assignment and of the TRD; `git log`, `git diff` against the base, `2533f581`, `0152fc8f` and `3b723bd4` | As stated above |
| `harness/package.py --output-dir review-1/package-run` at `0a0dbf49` (06:25:37Z to 06:29:30Z, 232.4 s; package index read once by C272's rebuild preparation) | Exit status 0. Both routes and all three cases passed on each; 24 of 24 C272 controls, 11 of 11 reader controls and 22 of 22 end-to-end controls passed. Blender GLB `98aa6d82…` and `2570fd5d…`; OntoKin GLB `05ebe856…` and `d009d9db…`; all equal to the published files. `RESULTS.json` SHA-256 `4e5b6f80…` |
| `harness/compare_runs.py` on the Director's `run-2533f581-first` and the review run | The only difference is the revision (`compare-2533f581-first-vs-review.json`) |
| Focused tests at `0a0dbf49` | checks 68 OK, harness 13 OK, design 16 OK, C255 31 OK (`focused/*.log`) |
| `localized-repair-c272/run_observer_regression.py --with-c272` | Passed, 309 methods, clean before and after (`focused/observer-regression/`) |
| `shasum` of the Blender executable | 160,875,696 bytes, `308713d5…a753`, equal to BLENDER-DEPENDENCY.json |
| Independent decoder on both delivered GLBs | 18 nodes, unique keys, 126 poses. Largest errors 7.16e-8 m and 2.83e-7 rad (0.75 m state), 6.63e-8 m and 2.83e-7 rad (0.65 m state); meshes within 2.4e-8 m |
| Probes on actual bytes (`probes/*.py`, outputs `*.out`) | Extra object without extras: passes (M1). Removed object, renamed key, extra keyed object: rejected. Non-increasing times: only the locality gate notices. Reflection `[1, 1, -1]`: `RAW_REFLECTION` |
| The driver's unit log compared with main's recorded run | The same failing test ID, the same assertion text, the same three skips |
| Published receipts and the run index | All 58 published files and both index digests match |
| Exporter settings in the design, the harness and the extension | Identical (16 keys) |

**Side effects in the review worktree.** `git status` shows no tracked or untracked change, but
my runs left ignored files there:

- `build/local-environment/run-20261129T062632573710Z.json`, written by C272's package-smoke
  setup tool during the package run (O7);
- `__pycache__/*.pyc` under `docs/engineering/localized-repair-c256`, `-c257`, `-c258`, `-c267`
  and `-c272`, written by the observer regression's subprocesses.

I did not delete them, because the assignment forbids deleting files in a checkout. They can be
removed with the review worktree.

## Context I actually received

- The Director's assignment message: the text of ASSIGNMENT.md with practical notes. I had no
  history of the Director's conversation.
- Claude Code's system instructions for a subagent: tool use and safety rules.
- The project's CLAUDE.md, which imports AGENTS.md, and AGENTS.md itself, which the application
  supplied.
- **The owner's private memory index (MEMORY.md, two entries:** "Downloads reads can stall" and
  "Proportionate merges"). It was supplied by the application. I used neither entry as an
  instruction or as task state.
- A git-status snapshot of the main checkout at launch, and lists of available skills, tools and
  agent types, none of which I used.

Because the application supplied the instruction files and the private memory index, this review
is **not** a repository-only or clean independent test. Besides the repository and the working
evidence, I read, without changing anything:

- the untracked approved plan in the main checkout, for DEC-001 to DEC-013;
- main's recorded driver run beside the clone (`<parent>/OntoKin-local/memory-m2/checks/driver-3b723bd4`),
  for the classification.
