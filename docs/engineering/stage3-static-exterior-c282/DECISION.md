# C282 decision: stage 3's gate is not passed

The one decision record of C282 (TASK-043; REQ-035, REQ-036, REQ-020, REQ-022, REQ-028, REQ-013). It was written
on 2026-12-04 (America/Denver) by the scope's Director, a Claude Code session (`claude-opus-5-5`). It rests on
the result table ([RESULTS.md](RESULTS.md)), the report ([REPORT.md](REPORT.md)), the requirements audit
([REQUIREMENTS-AUDIT.md](REQUIREMENTS-AUDIT.md)), the required checks
([evidence/CHECKS.json](evidence/CHECKS.json)) and the independent review
([evidence/review/](evidence/review/)).

## The decision

**Stage 3's gate is not passed, and comparison readiness is not reached.** Two of the eight areas fail, and the
non-car task fails:

- **Exterior completeness**, on the views: the closing ends show a faint line, C280's floor-centre slit;
- **Geometry**: SL's control did not fail as declared in both framings, and several rows have no record at some
  revisions and configurations;
- **the non-car task**: its deliveries fail T2 on the prepared case.

The review passes and has accepted the records:

- the first reading found R1 and R2;
- the second ([evidence/review/REVIEW-2.md](evidence/review/REVIEW-2.md)) closed them and found R3;
- the third ([evidence/review/REVIEW-3.md](evidence/review/REVIEW-3.md)) closed R3 and found R4 in this record;
- the fourth ([evidence/review/REVIEW-4.md](evidence/review/REVIEW-4.md)) closed R4 and accepts, with no mandatory
  finding open.

Acceptance means that the records state the result faithfully. It does not mean that the gate passes.

The model's part held: it built the exterior and edited it through the
public interface, with three structural successes and every exercise passing.

Under REQ-036 the scope closes with this result and its blockers. It is not extended, and no check is weakened. What
follows is the owner's new decision.

## The eight areas

The Director's and the reviewer's verdicts, each with its evidence. The reviewer's are from
[evidence/review/REVIEW.md](evidence/review/REVIEW.md), confirmed in each later reading (REVIEW-2.md to REVIEW-4.md).

| Area | Director | Reviewer | Evidence |
| --- | --- | --- | --- |
| Exterior completeness | **fail** | **fail** | Every selected component exists in the judged revision as a part the model added (31 nodes, identities equal to the sidecar's). The rubric's Openings criterion fails: a light line shows on each closing end's lower rounding in every revision, under both framings. It is C280's floor-centre slit, 0.6 mm narrowing to 0.25 mm (review finding R1; [evidence/VISUAL-ASSESSMENT.md](evidence/VISUAL-ASSESSMENT.md), "After the review"). The other eight criteria pass for both |
| Geometry | **fail** | **fail** | Every row passes at the nine whole revisions and the ten readiness configurations; the largest deviation bound is 0.8933 mm. SL's control fails in the judged framing only (0.257 against noise 0.091; fresh 0.10 against 0.136), and the declared rule asks for both ([evidence/CONTROLS.json](evidence/CONTROLS.json)). The audit finds no record of GZ, LP, T3 and B2 at the partial revisions, or of SL at four configurations and at 60 mm crown clearance (REQ-005, REQ-008, REQ-009, REQ-026) |
| Preservation | pass | pass | Row PR after each exercise against its declaration, on the stored source and the delivered GLB ([evidence/EXERCISES.json](evidence/EXERCISES.json)); rerun by the reviewer with the same outcomes |
| Agent control | pass | pass | 159 tool calls in five sessions, every one an adapter call, no intervention or manual repair ([evidence/SESSIONS.json](evidence/SESSIONS.json); the reviewer's own count agrees) |
| Delivery | pass | pass | Each car revision delivered twice byte-identically and equal to the store's GLB; the reviewer's rebuild reproduces all 28 revisions. Blender, the web viewer and Unreal 5.8.4 record what they show and lose ([evidence/DESTINATIONS.json](evidence/DESTINATIONS.json)). Not every destination line has its record (REQ-031: identities and factors in Blender and the web viewer) |
| Resources | pass | pass | Every replayed request within the unchanged limits: largest 95,176 operations against 100,000 and 4,681.1 ms against 30,000 ([evidence/MEASURES.json](evidence/MEASURES.json)); RS at every revision and configuration |
| Evidence | pass | pass | The account lists every session, call, error, refusal, retry and the rejected candidate; the result table regenerates byte for byte from the evidence |
| Review | pass | pass | A fresh-context reviewer in its own worktree rebuilt 28 of 28 revisions and reran the decisive checks. Its first record did not accept (R1, R2 mandatory). The second reading closed both and found R3, four unsupported sentences. The third closed R3 and found R4, four statements of this record. The fourth closed R4 and accepts (REVIEW-4-RESULTS.json `accepts` true, no mandatory finding open) |

## The resume condition

| Part | Verdict | Evidence |
| --- | --- | --- |
| The model constructs the static car | **held, with the exterior failing one criterion** | The model added every panel, glazing, lamp and wheel component with `instantiate` from a car holding none (PREPARED-PROJECT.md; ACCOUNT.md). The line that fails Openings comes from the floor of the prepared components' sections (C280's construction), which the model placed but did not design |
| At least two meaningful edits preserving unrelated parts | **held** | Three structural successes, exercises 1, 2 and 4 (below) |
| The non-car task | **not held** | The model built the enclosure and both changes passed in the store. Its fresh deliveries fail T2 on the prepared case (3.2822 mm, 4.3239 mm after the width edit, against 1.0 mm) ([NONCAR.md](NONCAR.md)) |
| A stable interface | **held** | One interface, `ontokin.author/0.2`, in all five sessions: served hash `sha256:f3172cca…1f86` and code hash `sha256:4ff2b7fd…` equal in each ([evidence/SESSIONS.json](evidence/SESSIONS.json)) |

Comparison readiness needs the gate and all four parts. It is **not reached**.

## The edits of the sequence

From [evidence/EXERCISES.json](evidence/EXERCISES.json), judged from the store and the delivered GLBs:

| # | Edit | Revisions | Outcome | Counts toward the two |
| --- | --- | --- | --- | --- |
| 1 | Dependent dimension change: `wheelbase` 2.6 → 2.7 m | `3afc59c6` → `f47e99b7` | passed; eight declared dependents follow, six must-stay parts move 0.0 m | yes: a declared dependency |
| 2 | Component replacement: the four wheel sets by `WheelSetDished` | `f47e99b7` → `331906fb` | passed; each old key ends and each successor has its own identity | yes: component structure |
| 3 | Localized appearance change: the paint to red | `331906fb` → `3dc401e0` | passed; every vertex and identity stays | no: one value, no dependent change |
| 4 | Invalid edit and recovery: a unitless height refused (`OKL-E-UNIT`), then 1,500 mm | `3dc401e0` → `b6669f75` | passed; the refusal left the accepted revision unchanged; the height's dependents follow | yes: a declared dependency |
| 5 | Stale revision and recovery: refused (`OKL-E-REVISION`), then the clearance against the named revision | `b6669f75` → `dd3e1ff9` | passed; one `inspect` between the refusal and the recovery (review finding R2) | no: the declaration names its path, not a structure |

Three successful edits exercised a declared dependency or component structure: 1, 2 and 4. Each has its
preservation evidence under REQ-014.

## The criteria and the interface, unchanged

| File of the criteria record | SHA-256 in MODEL-SESSIONS.md, before session 1 | At this decision |
| --- | --- | --- |
| CRITERIA.md | `3b8d9294…17e8` | equal |
| NONCAR-TASK.md | `09bbe8ec…22cd` | equal |
| evidence/EXERCISE-DECLARATIONS.json | `1210bf31…e649` | equal |
| CONFIGURATIONS.md | `79689761…e3f9` | equal |

After the first judged session started, no criterion, tolerance, threshold or rule was added, removed or
loosened. Three judges were corrected after their first runs, and each first run is kept:

- the views' framing (VIEWS-RUN-1.json);
- the non-car class key (NONCAR-RUN-1.json);
- the exercise judge's list of calls (EXERCISES-RUN-1.json).

`checks/controls.py` gained `--bundle`, so that it runs on the judged revision; its declared rule is unchanged. The
owner's two decisions on SL's measure were made before session 1 (OWNER-DECISIONS.md). The interface's hashes are
the same in every judged session, so no interface change arises.

## Repairs for one object or task

| Repair | Object | Cause | Where |
| --- | --- | --- | --- |
| The cabin's section divisions 29 → 37 | the car's prepared generator | the cabin's deviation bound over 1.0 mm | EXTERIOR-DESIGN.md, "Repairs after the first readiness run" |
| Rounding sections at the nose and tail; equal x at the closing knots | the car's prepared generator | O2's sag at the closing ends; a first attempt failed Blender's 0.1° import check | the same |
| Eleven side-glazing points; the rear glazing starting past the opening's edge | the car's prepared generator | GZ: the glazing cut into the panel or left edge vertices uncovered | the same |
| The tail lamps 30 mm inside the tail | the car's prepared generator | the lamps' rims outside the car's length; SL's renders | READINESS.md |
| `knotwise` joints at the case's uneven stations; the case's profile starting at its back | the enclosure's prepared generator | folded triangles past the first section; `OKA-E-INTERNAL` at a closed profile's seam (a product defect, not repaired) | NONCAR-TASK.md, "Preparation notes" |
| SL's window inside the face; SL over all window rows | row SL's measure, for the car's nose | the face's top edge in the window; the control's weakness at `ex1` | OWNER-DECISIONS.md |
| DEC-016's narrow repair: the candidate's compilation handed to the identity comparison | the product (`ontokin/parametric/service.py`), general | the wheelbase edit counted 113,186 operations against 100,000 | COMPILE-HANDOVER.md |

What they mean for the representation:

- **No object-specific code in the product.** The product holds no code path for this car or this enclosure. The
  review's search found none (REQ-027).
- **DEC-016's repair is general.** It removes a second compilation from every edit.
- **The other repairs are construction expertise.** Each is the preparer's work on one object's surfaces:
  tessellation divisions, rounding sections, joints, glazing points, and a profile start that avoids a product
  defect. Both objects needed it, and each failure was found by a check, not by the preparer. RH5 warns that if
  success repeatedly needs special-purpose repairs for each object, the representation needs reassessment.
- **This record does not decide that.** These repairs are not special code paths. But they show that a host
  needs surface-level expertise, and repeated runs of the checks, to prepare an object that passes them. Two of
  the four blockers below come from it: the first (the floor slit) and the third (the enclosure's tessellation).

## The blockers

1. **The floor-centre slit at the closing ends.** The construct is C280's floor, kept unchanged by this scope's
   generator: the `floor-centre` knot stands 0.3 mm from the centre line, leaving a 0.6 mm gap. At the closing
   ends it narrows to 0.25 mm below the closure strip and faces the camera. The front and rear views show it as a
   light line in every revision. Evidence:
   - review finding R1 and its controlled renders, where the line's brightness follows the gap's width
     (`OntoKin-local/c282/review/floorslit/`);
   - VISUAL-ASSESSMENT.md, "After the review".

   Row SL does not see it: SL reads one window on the nose's face and detects dark lines only.
2. **SL's control at the judged dimensions.** At the judged revision (2,700 mm wheelbase, red paint) the open slot
   barely shows under the fresh framing, so the control does not fail there and the row cannot show that it
   discriminates. At the wheelbase revision, also 2,700 mm, the control shows the slot in the fresh framing only;
   at the replaced revision it shows it in neither
   ([evidence/CONTROLS.json](evidence/CONTROLS.json); [evidence/SLOT-VISIBILITY.json](evidence/SLOT-VISIBILITY.json)).
3. **The enclosure's tessellation.** The prepared case is a `section_loft` with the generator's divisions
   (6 and 6). Its independent deviation bound is 3.2822 mm, and 4.3239 mm after the width edit, against 1.0 mm.
   The preparation's assembly ran the GLB verifier but not the deviation bound
   ([evidence/NONCAR-CHECKS.json](evidence/NONCAR-CHECKS.json); [NONCAR.md](NONCAR.md)).
4. **Missing records.** No committed record covers several requirement lines (REQUIREMENTS-AUDIT.md). They are not
   filled in after the fact:
   - GZ, LP, T3 and B2 at the partial revisions;
   - SL at four configurations and at 60 mm crown clearance;
   - the inspection sizes;
   - the preparation times;
   - the ceilings' derivation;
   - the destinations' identities and factors in Blender and the web viewer;
   - the notices before the Unreal editor and the `--full` run.

## Unmet requirements

| Requirement | Why |
| --- | --- |
| REQ-004 | the views fail the Openings criterion |
| REQ-027 | T2 fails on the enclosure's deliveries |
| REQ-029 | SL's control does not fail as declared |
| REQ-005, REQ-008, REQ-009, REQ-012, REQ-021, REQ-024, REQ-026, REQ-031 | no record covers a line (REQUIREMENTS-AUDIT.md) |
| REQ-038 | its notice line is not met |

The scope's closing records name them again.

## RH5's three choices, with the author's recommendation (a proposal)

RH5 section 5: "decide whether to change the representation, change a narrowly scoped backend capability, or
reduce the demonstration through an explicit new decision."

| Choice | What it would mean here | The author's view |
| --- | --- | --- |
| Change the representation | Change how objects, surfaces or boundaries are represented | Not indicated by these blockers. None lies in the language or the interface, and the model's construction and edits held. The construction expertise that both objects needed is a reason to watch, not yet a reason to change |
| Change a narrowly scoped backend capability | A bounded change to the backend, then the judgment repeated | **Recommended, in a narrow form.** Each blocker has a small, local cause: (a) close the floor-centre slit at the closing ends in the prepared construction, and show by a controlled render that the line is gone; (b) prepare the enclosure with divisions that meet T2, and run the deviation bound in the preparation's own assembly; (c) the owner decides how SL's control is judged where the open slot does not show in a fresh framing, or which configuration SL is decided at, before any session; (d) produce the missing records at readiness. Then a fresh judged run under a new box and session ceiling. The seam defect (`OKA-E-INTERNAL`) is a candidate for a narrow backend fix in the same scope |
| Reduce the demonstration | Accept a smaller exterior or drop the non-car condition | Not recommended. The shortfalls are local, and a smaller demonstration would not test RH5's proposition better |

This is a proposal. The choice is the owner's explicit new decision. No further session or working day is used
without it.

## What follows

The owner selects what comes next, with its own requirements. Nothing here starts that work. The formal
comparison stays paused: RH5's section 6 makes it the scope after a pass, and the pass did not come. The next
unmet gate is **stage 3's gate**. REPORT.md states this result and that gate. STATUS and CURRENT state them in
the scope's closing records, after the integration (PHASE-009).
