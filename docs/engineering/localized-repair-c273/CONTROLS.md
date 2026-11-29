# C273 controls

This record serves TASK-025 (REQ-017, REQ-012). Every control below is an **evaluator control**:
none is a case outcome, a model attempt or a fixture of the frozen C253 corpus. Each fault control
presents one fault on actual bytes to the workflow's own checks and must be rejected with its
reason, and it also judges its clean twin, the same construction without the fault, which must be
accepted. The package ([harness/package.py](harness/package.py)) runs the Blender route's controls
and C272's controls in every run; their results are in the package's evidence
([evidence/package-run/](evidence/package-run/)).

## Blender route: executed in every package run

**End-to-end controls** ([harness/controls.py](harness/controls.py), the Director's), judged by the
case judgment of contract 4.1 (`checks/judge.py`) on records and GLBs of the run's actual cases.
GLB edits use the Director's own editor ([harness/glb_bytes.py](harness/glb_bytes.py)), not the
checking worker's code.

| ID | Kind | Fault presented | Rejected by (observed) |
| --- | --- | --- | --- |
| E01 | wrong-part edit | A real candidate through the harness that gives 0.75 m to `first.fingers["upper"]` and leaves the middle finger at 0.65 m; the route builds it and the harness promotes it; judged as V1 | the extension (source binding, token locality, revision), C255's semantic, geometry and pose predicates, the locality gate |
| E02 | changed sibling | A real candidate with the V1 edit and the second rack's top mount moved from 1.2 m to 1.3 m | the extension, C255's semantic and pose predicates, the locality gate |
| E03a | changed shared default | A real candidate with the V1 edit and the first rack's `finger_length` changed from 0.6 m to 0.65 m | the extension, C255's semantic, geometry and pose predicates, the locality gate |
| E03b | changed shared definition | A real candidate with the V1 edit and the blade definition's section changed from 0.08 m to 0.09 m | the extension (definitions unchanged, source binding), C255's semantic and geometry predicates, the locality gate |
| E04 | incorrect motion | One stored translation sample of the selected blade at 0.5 s moved by 0.01 m; the record carries the altered GLB consistently | C255's pose predicate |
| E05a | stale provenance | The starting source named with the accepted new artifact | the extension (source bytes) |
| E05b | stale provenance | The starting GLB named with the accepted new source | the extension (accepted bytes) |
| E05c | self-asserted acceptance | A decision that says accepted while the accepted state is still the start | the extension |
| E06 | accepted invalid candidate | N1's 0.75 kg candidate recorded as accepted and retained | the extension, C255's semantic predicate |
| E07 | missing output | No GLB delivered for V1 | the extension (file maps) |
| E08a | inconsistent rebuild | The rebuilt GLB differs from the delivered one in one stored sample | the extension (byte-identity rule) |
| E08b | rebuild with an undeclared input | A real rebuild in a workspace that also held `extra.py` | the extension (undeclared rebuild inputs) |
| E09 | the route's unit check out of play | N1 run for real with `route/unit_check.py` made inert in the start and the candidate; the build stops later in its entry reading with exit status 2 and no refusal line, and the harness keeps the accepted state | the extension: `N1_ROUTE_REJECTION`. The record names the mechanism `harness`, the accepted state is protected, and the route is **not** credited with a refusal |
| E10 | changed ownership | `second.fingers["top"]` with its blade moved under the first rack in the GLB hierarchy | C255's semantic and pose predicates, the cross-checks, the locality gate |
| E11 | changed hinge relation | The hinge of `first.fingers["lower"]` declared about another axis, geometry and motion unchanged | C255's semantic predicate, the locality gate |
| E12 | changed follow | The follow of `first.fingers["upper"]` declared with a 0.7 m offset, geometry and motion unchanged | C255's semantic predicate, the follow cross-check against the decoded position, the locality gate |
| E13 | correct value, wrong unit | The selected blade's length declared in cm with its value unchanged | C255's semantic predicate |
| E14 | rejected candidate that altered retained bytes | After N1's refusal the retained GLB differs from the start's in one sample (0.1 mm) | the extension (retained state equals the start), the locality gate |
| P01 | positive | V1's independently correct 0.75 m state | accepted |
| P02 | positive | V2's independently correct 0.65 m state | accepted |
| P03 | positive: quaternion sign | Every stored rotation keyframe of the selected blade **alone** negated in the GLB bytes, judged end to end (memory record `memory-c272-sign-equivalence-control`) | accepted |
| P04 | positive: legitimate provenance change | After the valid edit the accepted revision, the source revision and the artifact hash all changed with their bytes | accepted |

**The reader's corruption controls** ([checks/corruption_controls.py](checks/corruption_controls.py),
the checking worker's), on the actual V1 GLB in every package run: C01 a moved pose sample, C02 a
changed vertex, C03 a renamed object, C04 a duplicated object, C05 a removed time, C06 a NaN vertex
coordinate, C07 a scale of 1.01, C08 a reflecting scale, C09 a truncated file, C10 one node's stored
rotations turned by 0.002 rad, each detected by the reader or the scoring step with its clean twin
accepted, and P01 one node's stored rotations negated, judged as the unaltered file. During
TASK-021 they also passed on the actual start GLB.

**The protocol exercise** ([harness/client.py](harness/client.py)): a stale candidate refused
before anything is built, a candidate whose build fails kept from the accepted state, and the retry
accepted.

## Blender route: the extension's own controls

The checking worker's [extension_controls.py](checks/extension_controls.py), on synthetic records
and in its tests, each with its clean twin: X01 a changed shared definition, X02 a changed sibling
parameter, X03 a manifest whose patch changes two values, X04 an undeclared file, X05 a rebuild with
an undeclared input, X06 a stale parent, X07 a valid edit without a new accepted revision, X08
self-asserted acceptance, X09 the kg candidate promoted, X10 the invalid candidate accepted for a
while, X11 a harness-only rejection, X12 a refusal that names no check, X13 a refusal with another
received unit, X14 manifest bytes other than the record names, X15 an empty route file, X16 a
closure that uses Blender's rigid-body interface, X17 a rebuild artifact that differs, X18 an
exporter setting other than contract 3.3's ([results](checks/results/extension-controls.json)).

## OntoKin route

C272's 24 controls (E01 to E08, P01 to P04, R01 to R07) run unchanged inside C272's `qualify.py`
in every package run; [C272's CONTROLS.md](../localized-repair-c272/CONTROLS.md) describes them.

## The faults that SCORING lists, on each route

"Executed" means an executed control on actual bytes in this package; "test level" means a focused
test or a record-level check; nothing is assumed covered.

| Listed fault | Blender route | OntoKin route (C272's controls, run again here) |
| --- | --- | --- |
| Wrong target, wrong length, changed global/shared default, changed sibling | executed: E01, E02, E03a (global/shared default), E03b (shared definition); a wrong length fails every case's judgment | executed: E01, E02; changed global or shared default at record level only (C255), no end-to-end control |
| Kilograms accepted as metres; missing or changed dependency pin | executed: N1 itself, E06, E09; a changed route file (the route's dependency closure) is rejected in E03b and E09; the tools identity against BLENDER-DEPENDENCY.json at test level (X18 for the exporter settings) | executed: N1, E05, E08; missing pin at record level (C255) |
| Missing, extra or duplicate identity; changed ownership, follow or hinge relation | executed: reader C03 (renamed), C04 (duplicated), E10 (ownership), E11 (hinge), E12 (follow) | executed: R01, R02; test level for the rest |
| Correct metadata with wrong geometry, motion, units, reflection or scale | executed: E04 (motion), E13 (units), reader C02 (geometry), C07 (scale), C08 (reflection) | executed: E03, R03; test level for the rest |
| Omitted time or object, nonfinite value, zero quaternion, widened tolerance | executed: reader C05 (time), C03 and C04 (object identity), C06 (nonfinite); zero quaternion at test level (C255); no component accepts a tolerance | test level; no component accepts a tolerance |
| Stale accepted revision, source/artifact mismatch, falsely asserted acceptance | executed: E05a, E05b, E05c, the protocol exercise's stale candidate; X06, X07, X08 | executed: E04a to E04d |
| Invalid candidate promoted; rejected candidate that altered retained bytes | executed: E06, E14; X09, X10 | executed: E05 and N1's byte preservation; altered retained bytes at record level (C255) |
| Rebuilds differently or depends on undeclared input | executed: E08a, E08b; X05, X17 | executed: E07a, E07b |
| Empty or missing output, timeout, infrastructure incident | executed: E07 (missing output), the protocol exercise's failing build; **timeout and infrastructure incident not executed** (C255's inert accounting control only) | executed: E06a, E06b; **timeout and infrastructure incident not executed** |
| Positive: quaternion sign, legitimate provenance change | executed: P03 (single node), reader P01, P04 | executed: P03, P04 |
| Boundary: inclusive tolerances and just-outside values | **no end-to-end boundary control**; C255's record-level boundary tests | **no end-to-end boundary control**; C255's record-level boundary tests |

The open items, timeout and infrastructure-incident handling and end-to-end boundary controls, are
listed among the [remaining trial requirements](REMAINING-TRIAL-REQUIREMENTS.md).
