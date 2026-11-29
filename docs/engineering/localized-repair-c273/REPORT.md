# C273 report: the direct Blender/Python route of C253 and the comparison package

## In short

On the owner's Mac (macOS 26.6.2 arm64, CPython 3.12.13), one documented command runs two
routes on C253's three frozen cases of the keyed-rack family, at one revision:

- **The OntoKin route** is run by C272's unchanged `qualify.py`.
- **The direct Blender/Python route** is new in this scope. Ordinary Python component
  definitions and occurrence parameters are run by Blender 4.3.2, and Blender's own glTF
  exporter writes the GLB. An independent reader and an extension of C255's checker judge
  the result.
- **The cases:** V1 changes the first rack's middle finger from 0.65 m to 0.75 m, V2 changes it
  back, and N1 offers 0.75 kg as a length, which must be refused.

At revision `3c59e828`, after the fixes that the independent review required, both routes passed
all three cases, and every control of both routes passed. A second run at the same revision gave
equal results. Every rebuild reproduced its
delivery byte for byte. A separate [admission record](ADMISSION.json) admits both routes for
the scripted qualification of these cases on this host. The frozen run plan is not edited.

A scripted client made every edit; **no model took part**. The three cases come from one
public, previously used family, and seven sampled times were checked. Two passing routes say
nothing about which route an agent uses better.

## How to run it

[README.md](README.md) gives the prerequisites, the command, the files a run writes and how to
read the result. The prerequisites are:

- the checkout's `.venv`;
- the Blender executable recorded in
  [BLENDER-DEPENDENCY.json](evidence/BLENDER-DEPENDENCY.json);
- a committed tree.

The command is `harness/package.py --output-dir NEW_DIR`, with a new directory outside every
checkout. It needs no model and no step done by hand. Its `RESULTS.json` states `passed`,
`failed` or `not_run` for each route, case and check, and names the revision, the executor and
the tool identities.

## Results side by side

Both routes come from the same package run, at `3c59e828` on the owner's Mac:
[RESULTS.json](evidence/package-run/3c59e828/RESULTS.json). Before its cases, the run measured the
Blender executable, its bundle and its exporter, and found them equal to
[BLENDER-DEPENDENCY.json](evidence/BLENDER-DEPENDENCY.json). C272's earlier results for the
OntoKin route (its run at `3c206ac7`) are history, cited in [C272's
report](../localized-repair-c272/REPORT.md). They are not this package's run.

| Case | Route | Outcome | Largest pose errors | Locality | N1 mechanism | Rebuild | Failed or not-run checks |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V1 | OntoKin | passed | 4.8e-8 m, 3.6e-8 rad | passed | — | byte-identical | none |
| V1 | Blender/Python | passed | 7.2e-8 m, 2.8e-7 rad | passed | — | byte-identical | none |
| V2 | OntoKin | passed | 4.8e-8 m, 3.6e-8 rad | passed | — | byte-identical | none |
| V2 | Blender/Python | passed | 7.2e-8 m, 2.8e-7 rad | passed | — | byte-identical | none |
| N1 | OntoKin | passed: refused | 4.8e-8 m, 3.6e-8 rad | passed: nothing changed | `compiler` | byte-identical | none |
| N1 | Blender/Python | passed: refused | 6.6e-8 m, 2.8e-7 rad | passed: retained equals start | `script_unit_validator` | byte-identical | none |

**Tolerances.** C253's tolerances are 0.001 m for each position component and 0.001 rad of
rotation angle. Both routes are more than three orders of magnitude inside them.

**What the largest errors cover.**

- *OntoKin route:* C272's machinery reports them over the 126 poses of the delivered state.
- *Blender route:* the largest over the 126 poses of each scored delivery: start, retained and
  rebuilt.
- On the Blender route, the largest position error is on the selected blade at 1 s (0.75 m
  state) or 0.25 s (0.65 m state). The largest angle error is on that blade at 0.75 s.

**V1 and V2.**

- *OntoKin route:* the service accepted an edit of only the selected occurrence's length
  literal, and C272's checks passed: 13 of 13 for each case, 100 C255 properties with none
  failed.
- *Blender route:* the case judgment passed. That judgment has 25 rows: record form,
  manifest binding, recomputed source revisions, source locality, the rebuild rule, tools,
  the physics source scan, scoring and provenance join of each delivery, and the locality
  gate. A per-property table of 257 rows, all passed, goes with it, among them contract 3.4's
  node set: exactly 18 nodes, each with its key, and the two racks as the scene's roots.

**Locality.**

- *OntoKin route:* only the selected finger's length, its blade's length and size, and its
  base site changed. Only that blade moved, and the 16 unrelated objects (all 11 of the second
  rack among them) stayed unchanged.
- *Blender route:* under contract section 4.5, the start and candidate closures differ only in
  `assembly.py`, within the manifest's patch. Nothing semantic changed outside the edit. The
  16 unrelated objects, the selected finger's own node and the set of nodes are unchanged.

**N1.**

- *OntoKin route:* the service refused the candidate in its type phase with `OKL-E-UNIT`
  (expected Length, received Mass).
- *Blender route:* the route's own script-level unit check refused it. It printed exactly one
  `C273-REFUSAL` line (`incompatible-dimension`, expected length, received mass in `kg`),
  exited with status 3 and wrote no output.
- On both routes every accepted byte stayed as it was. The harness alone could not have
  earned this outcome: the extension credits only `script_unit_validator` (contract appendix
  A.3). Control E09 makes the route's unit check inert and runs N1 for real. The harness still
  keeps the accepted state, but the record names the mechanism `harness`, and the case fails
  with `N1_ROUTE_REJECTION`.

**Controls.**

- **OntoKin route:** C272's 24 controls, all passed in this run.
- **Blender route,** listed in [CONTROLS.md](CONTROLS.md):
  - The reader's 19 corruption controls (C01 to C18 and the positive P01) on the actual V1
    delivery, all passed. Each asserts its intended fault code.
  - 25 end-to-end controls, all passed. Each of the 21 fault controls (E01 to E17 with their
    variants) altered actual bytes, records or the build. Each was rejected with its intended
    fault code, which the control asserts. The four positives (P01 to P04, among them a
    quaternion sign negation on a single node) were accepted.
  - The protocol exercise: a stale-parent submission was refused, and a failing build was
    refused with the accepted state unchanged. The retry was then accepted.
  - The extension's own controls (X01 to X18) run in the checks' tests.
- **Coverage of SC's faults.** [CONTROLS.md](CONTROLS.md#the-faults-that-scoring-lists-on-each-route)
  states, for each fault that SC lists, whether an executed control covers it on each route, or
  whether only a focused test or a record-level check does; nothing is assumed covered. Two
  items remain open on both routes:
  - timeout and infrastructure-incident handling (C255's inert accounting control only);
  - end-to-end boundary controls of the inclusive tolerances (C255's record-level boundary
    tests only).

  On the OntoKin route several identity and geometry faults are covered at test level only.

**Replay.** The second run at `3c59e828` compares equal in every compared field
([REPLAY.json](evidence/package-run/3c59e828/REPLAY.json)): outcomes, checks, decisions, the
start, retained and rebuilt GLB digests, every per-property row and the controls.

**Format and playback.** Both distinct GLB files that the Blender route delivered pass the
Khronos validator with no error or warning, and a truncated copy is refused. One playback of
the edited V1 file was inspected in the offline viewer
([PLAYBACK.md](evidence/visual/PLAYBACK.md)). The run at `3c59e828` delivered the same two files
byte for byte, so both results apply to its deliveries.

## How the two routes differ

The routes share the requested dimensions, units, identities, relationship meanings, animation
requirements and tolerances. Everything else is the route's own:

| | OntoKin route | Blender/Python route |
| --- | --- | --- |
| Source | construction-0.1 source with `hinges.ok` | Python classes `Rack`, `Finger`, `Blade` and occurrence parameters in `assembly.py` |
| Edit path | Agent/0.2 accepted edits through the service | a patch of `assembly.py`, staged and promoted by the shared harness |
| Unit refusal | the compiler's type phase | the route's script-level unit check |
| Export | OntoKin's GLB writer and semantic sidecar | Blender's glTF exporter (Khronos glTF Blender I/O 4.3.47), fixed settings |
| Relationship meanings | sidecar | `extras.assembly` records in the GLB |
| Reader | C256 with C272's observers | `checks/glb_reader.py` |

The two routes use different exporters, so this is a comparison of end-to-end workflows: each
route's own editing, building and export, judged against the same independent expectations.
The expectations are C255's equations and values. Neither route's output defines them.

On both routes the semantic values (ownership, hinges, follows, actions, units) are delivered
producer claims. They are checked against C255's independent expectations and cross-checked
against the decoded motion (option A, the owner's choice of 2026-11-28).

The Blender route here is a direct authoring route: Blender builds the assembly from Python.
Nothing in this scope tests or changes what earlier records say about Blender receiving
OntoKin's output.

## Failed and superseded runs

| Run | Outcome | Replaced by | Record |
| --- | --- | --- | --- |
| launch at `c75c71e4` | never started: its log directory did not exist | the run at `c75c71e4` | [FAILED-RUN.json](evidence/package-run/failed-c75c71e4/FAILED-RUN.json) |
| `c75c71e4` | failed at the reader's corruption controls. The harness's `glb_edit.py` shadowed the checks' module of the same name in one process. No `RESULTS.json` was written. | `028e6e4e`, after the rename to `glb_bytes.py` and a test against the collision | [FAILED-RUN.json](evidence/package-run/failed-c75c71e4/FAILED-RUN.json); output kept beside the clone |
| `028e6e4e` | passed twice, equal | `2533f581`, which adds controls E10 to E14 and changes nothing else | [SUPERSEDED.json](evidence/package-run/028e6e4e/SUPERSEDED.json); its evidence is kept |
| `2533f581` | passed twice, equal; superseded after review 1. Its judgment lacked contract 3.4's node-set rows (M1), and its records named the Blender identity without measuring it (M3) | `3c59e828`, after the fixes | [SUPERSEDED.json](evidence/package-run/2533f581/SUPERSEDED.json); its evidence is kept |

The defect at `c75c71e4` was in the Director's harness, not in a shared check. It affected
only that run, which produced no results, and both routes were run again in full afterwards.

The independent review found a defect in a shared check: the Blender route's judgment did not
judge contract 3.4's node set, so an extra object without extras would have passed (review 1,
M1).
- **Affected results:** the Blender route's judgments in the runs at `028e6e4e` and `2533f581`,
  marked superseded. Those runs passed, and their deliveries have exactly 18 nodes, but the check
  that would have shown it was missing.
- **The fix:** the checking worker added the node-set rows (`205c09c0`).
- **Judged again:** both routes, in full, at `3c59e828`.
- **The OntoKin route:** its rule was not affected, because C256's reader refuses anything but
  its 18 object nodes.

## Workers and exposure

- **Who did what.** Three responsibilities were kept apart:
  - The Director, this session, owned the contract, the harness, the end-to-end controls, the
    package and the records.
  - The design worker owned `blender_route/` on `work/c273-design`.
  - The checking worker owned `checks/` on `work/c273-checks`.

  Both workers were actual subagents of this session, started with fresh context.
  [WORKER-DESIGN.md](../../workflow/tasks/C273/WORKER-DESIGN.md) and
  [WORKER-CHECKS.md](../../workflow/tasks/C273/WORKER-CHECKS.md) record their assignments and
  returns.
- **The context each actually received:**
  - its assignment;
  - the project's CLAUDE.md and AGENTS.md;
  - the owner's private memory index, which the application supplies to subagents. Each
    worker reported it and said it was not used for task state.

  The checking worker also saw one line each of the TRD and the session checkpoint, through a
  search for a memory record. Neither worker is described as isolated or repository-only.
  The checking worker reports that it never read the design branch or `blender_route/` (round
  2). Its third round fixed review 1's findings in the checks. That round was given the
  findings in the Director's words and forbidden the design and the records that hold it. It
  reports using only its own fixtures and the delivered GLB artifacts
  ([WORKER-CHECKS.md](../../workflow/tasks/C273/WORKER-CHECKS.md)).

  The independent reviewer received its assignment, the same instruction files and the same
  private memory index, and used nothing from the index.
- **Who prepared solutions, expected outputs or scoring for these cases.**
  - The sessions that produced C253 (the corpus and its endpoints), C255 (the expected values
    and the checker) and C272 (the OntoKin route's runner, scoring and controls).
  - In C273: the Director, the design worker (the Blender starts, endpoints and candidate)
    and the checking worker (the reader, scoring, judgment, extension and controls).
  - The independent reviewer, who read the solutions, the scoring and the evidence in full.

  A later trial keeps its agents apart from all of them. It also keeps the paths that
  [EXPOSURE-MANIFEST.json](EXPOSURE-MANIFEST.json) lists out of every trial workspace. That
  separation limits direct leakage only; the family is public.

## Independent review

**Review 1.** A fresh subagent that built none of the candidate wrote
[review 1](evidence/review-1/REVIEW.md) of `0a0dbf49`.
- **Accepted:** the contract, the applicability record, the extension as a separate item, the
  fairness of the Blender design and its unit check, and the checks of the candidate. Its own
  package run and its own decoder of the GLB files reproduced the results.
- **Mandatory findings:** four.
  - M1: the node set was not judged.
  - M2: the controls table credited controls that did not present the listed faults.
  - M3: the Blender identity was copied, not measured.
  - M4: the admission records were bound to `2533f581`, with a placeholder for the reviewed
    revision.
- **Optional observations:** eight.

**The response.** [RESPONSE.md](evidence/review-1/RESPONSE.md) fixes the four findings and
adopts six of the observations. It records O6 as a remaining trial requirement and gives the
reason for not adopting O4.

**Review 2.** The same reviewer was continued with its context from review 1, so this is not a
fresh-context review. It accepted the corrected candidate `9e329f0b`
([REVIEW-2.md](evidence/review-1/REVIEW-2.md)).
- All four findings are resolved, and the changes introduce no new mandatory finding.
- Its own package run reproduced the results, and its probes now fail for the intended reasons.
- Its five optional notes are answered in [RESPONSE.md](evidence/review-1/RESPONSE.md).

As agreed, the admission record was then completed with the reviewed revision in the
records-only commit that adds this paragraph. The reviewer is asked to confirm that commit, and
`evidence/review-1/CONFIRMATION.md` will record the confirmation. Until then, REQ-027's last
step is open.

## Checks of the candidate

Fresh checks ran on the owner's Mac at the code-final revision `3c59e828`, after review 1's fixes. [CHECKS.json](evidence/CHECKS.json) keeps their commands, executors, outcomes and log digests.

- **The routine driver.** It ran in a clean detached worktree with its own `.venv` and the resolved temporary directory, and took 1287 s; the owner was told its cost before it started. Its unit-test step ran 5077 tests, with 1 failure and 3 skips. The failure is `test_original_corpus_and_author_remain_byte_identical` (test_force_contract). Main's recorded run on this host, at `3b723bd4`, has the same product, tools and tests as this scope's base. It shows the same failure with the same reason and the same skips, so this is main's known baseline. Nothing is new or worse, and the driver's other six steps passed. The driver's earlier run at `0152fc8f`, before review 1, had the same outcome.
- **The focused checks.** All passed: the checks (83 tests), the harness (16), the design (16), C255's unchanged tests (31), and C272's observer regression with its own tests (13 groups, 309 methods). So did the documentation verifier, the workflow check and the knowledge summary's drift check.
- **Not run, with the reasons in CHECKS.json:** the driver's `--full` visual job and its `--force-agent` job (no exporter, viewer or Agent change; DEC-011), a separate conformance run, and hosted CI.

## Setup effort

[SETUP-EFFORT.md](SETUP-EFFORT.md) lists what was built for the Blender route, the shared
evaluator and the environment, with each piece's working time:

- **Working time:** measured from observed timestamps and commit times.
- **Model usage:** unavailable for the Director, because the application reports no
  cumulative figure. For each worker it is the figure the application reported when the
  worker returned.
- **C272's figures:** C272's estimate for the OntoKin route's missing components (about 13 to
  18 hours of agent working time) is an estimate, labelled so by C272. No cost is divided over
  assumed future tasks.

## Limits that go with every result

- **No model took part.** A scripted client made every edit on both routes.
- **One family.** The cases belong to one public, previously used family, so this is not an
  unseen test. The repository is public, and absence from any model's training cannot be
  established.
- **Seven sampled times.** The checks cover 0, 0.25, 0.5, 0.75, 1, 1.5 and 2 s. They prove
  neither continuous motion nor dynamics.
- **No verdict on agents.** Two passing routes say nothing about which route an agent uses
  better, and this scope claims no authoring advantage or disadvantage for either.
- **One environment.** One host, one Blender version (4.3.2, exporter 4.3.47) with fixed
  settings, and one Python version.
- **Producer claims.** On both routes, the semantic values are producer claims checked
  against independent expectations and decoded motion.
- **Not claimed:**
  - full gate A1;
  - C260 qualification;
  - product or release acceptance;
  - live physics, collision response or action execution in any destination;
  - any statement about Blender receiving OntoKin's output.
- **One playback.** The playback inspection is one observation of recorded playback.

## What a trial still needs

[REMAINING-TRIAL-REQUIREMENTS.md](REMAINING-TRIAL-REQUIREMENTS.md) lists what remains before
actual agents can be run through both routes. The first unmet blocker of a qualification run
is the run plan's model section: the exact model snapshot, settings and usage semantics are
still null. An advantage study also needs a clean, unseen multi-assembly corpus.
