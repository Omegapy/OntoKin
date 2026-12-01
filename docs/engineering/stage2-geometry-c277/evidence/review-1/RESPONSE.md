# C277 review 1: the Director's response

To [REVIEW.md](REVIEW.md) (reviewer commit `b173e6ab` on `work/c277-review`, copied here
unchanged), which did not accept the checkpoint candidate `6433a50c` because of two mandatory
findings. The fixes are in `6d63953f`; the records that follow them are in the commit that carries
this file. The re-review judges both.

## Mandatory findings

| Finding | Disposition | Where |
| --- | --- | --- |
| **M1.** The delivered normals were not checked on the decoded GLB, and SPECIMEN-CHECKS and the audit presented the product's own pre-encoding self-check as such a check. | **Fixed.** `tools/verify_parametric_glb.py` gains `check_normals`, standard library only. It decodes NORMAL and POSITION itself and groups corners by the bits of their position. Inside a smooth region the normals must agree within T8; at a declared sharp edge (a `sharp_edge` curve, or a shared boundary that is a crease, such as a cap's) they must differ by more than T9. Every corner normal must lie on its triangle's front side, and, given the sidecar, the declared sharp-edge curves must be exactly the recipe's sharp knots. Four controls fail, as they should: a seam normal turned by 1°, a sharp edge whose normals were made equal, a normal on the back side, and a sidecar with one more sharp knot (`tests/test_verify_parametric_glb.py`, `NormalChecker`). `build_specimens.py` records the result under `normals` and keeps the product's check only under `product_self_check`; `test_specimens.py` asserts the new check. SPECIMEN-CHECKS' reading and the audit's line for REQ-011 now say what was checked. | `6d63953f`; [SPECIMEN-CHECKS.json](../SPECIMEN-CHECKS.json) `normals_review_1`; [REQUIREMENTS-AUDIT](../../REQUIREMENTS-AUDIT.md) |
| **M2.** The interface chose the service binding with a regex that disagrees with the parser, so a construction-0.1 source with `profile "parametric-0.1";` on a line of a block comment was refused at project creation. | **Fixed.** `interface.source_profile` lexes the source with the 0.2 lexer and reads the declared version and `parametric.entry.declared_profile`, as `ontokin/syntax02.py` does; the regex is gone. `tests/test_authoring_parametric.py` (`ProfileDetection`) covers a block comment and a line comment, project creation and reopening a store; both tests fail on the candidate's code and pass on the fix. | `6d63953f` |

## Optional findings

| Finding | Disposition |
| --- | --- |
| **O1.** The focused subset stopped counting C276's render checks. | **Done.** They decide the verdict again; the test now shows that a failing C276 render step fails the subset. |
| **O2.** The overshoot is about 14 mm in both directions, not about 5 mm. | **Done.** Measured again with the independent checker's evaluation: 494.0 mm against the highest knot of 480 mm (485.3 mm at the window sections, 493.9 mm halfway between them). Corrected by dated entries in the [specification](../../../parametric-geometry/SPECIFICATION.md) §11 and in [EXIT-DECISION](../../EXIT-DECISION.md); the card lists it. The decision does not change. |
| **O3.** The wheel and tire follow the assembly's frame, not the named axle site, whose local pose is the identity. | **Stated, changed at completion.** The report states the coupling. The specimen is regenerated in the completion for the materials (TASK-036); then the components are bound to the site's frame. |
| **O4.** The test's "wheel radius" edit is the flange height. | **Stated.** The audit's evidence for REQ-008 line 5 says so: the wheel's outer radius changes through the flange height, and its rim radius only through `rim_diameter_inches`, which by design also moves the tire's inner radius. |
| **O5.** The placement height 315.95 mm is authored, not derived. | **Stated, changed at completion** with O3: the placement is derived from the targets then. |
| **O6.** The card did not mark the profile experimental and lacked the overshoot. | **Done** in the registry and the regenerated card (2,540 bytes, inside its bound). |
| **O7.** Partial committed checks for REQ-016 (sidecar only) and REQ-031 (camera hash only). | **Completion.** The reviewer's checks 9 and 10 cover both now; committed equivalents (identities in inspection, GLB metadata and sidecar across a quality change; the length change measured in pixels) are added with the completion's checks (PHASE-009, PHASE-012). |
| **O8.** The free-edge check looked at end vertices only; the ring-thickness refusal names no source parameter. | **Free edges done:** both ends of a free edge must lie on one and the same declared curve, with a control. **The refusal's parameter: completion**, where REQ-022's refusals in the model's sessions need it. |

## A finding of the Director's own visual inspection

**V1. The housing's `belly` is a diagonal offset, not a bulge.** In `examples/authoring/instrument-housing/main.ok`
the two middle sections add `belly` to the x and the y of every knot, so the middle of the shell
is shifted 6 mm diagonally instead of swelling outward. The front and rear views show it as
diagonal steps at two opposite corners, and the side view as a bottom edge bent upward. The
geometry is what the source says and every check passes; the specimen's authoring is wrong. It is
recorded in the report and corrected when the specimens are regenerated in the completion
(TASK-036, judged in TASK-039). The reviewer read the same side view as the intended belly.

## Checks after the fixes

The routine driver with `--full --force-agent`, the specimens built from source, the protocol
cases and the focused subset are run again at the commit that carries this file and recorded in
[CHECKS.json](../CHECKS.json).

## Round 2

The reviewer accepted `96c6c342` ([REVIEW-2.md](REVIEW-2.md), reviewer commit `b8c9cb3e`, copied
unchanged): M1 and M2 closed, the optional dispositions and V1's deferral accepted. Its one new
optional finding, **P1** (the audit said that the ring refusals name the parameter; they name the
geometry and the separation), is corrected in the audit's line for REQ-015.
