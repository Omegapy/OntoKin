# Direction of 2026-11-30: capability first, with an agent's authoring loop

Date: **2026-11-30**. Adopted in scope C276 ([task record](../../workflow/tasks/C276/task.json)).
This record changes the order of investment that the
[C252 decision](../review-integration-c252/DECISION.md) set. It changes nothing else of C252
and nothing of the [C210 boundary](../semantic-export-c210/DECISION.md). The
[C221 tracker](../review-integration-c221/RECOMMENDATIONS.json), the C252 decision and
roadmap, the [product requirements](../../product/OK-PRD-001-product-requirements.md), the
[capability definition](../../product/OK-CAP-001-modeling-motion-and-object-structure.md) and
the records of C253 to C275 keep their text; this record links them and does not rewrite them.

The sources are reproduced in the approved requirements document
[TRD-20261130-430113A4](../../../TRDs/trd_authoring-loop-on-the-keyed-rack-and-direction-adoption_2026-11-30.md),
section "Captured user intent". Its labels are used here: **OP** is the owner's proposition
and five answers, **RH** the reviewer's handoff "OntoKin next development recommendations",
which reviewed main `7f8459ed`. Neither is a repository file. Quotations below are RH's or
OP's words as that document reproduces them.

## Who decided what

| Act | Who | Date |
| --- | --- | --- |
| The new intent: "can an AI model use OntoKin to build 3D objects and animations that are beautiful, precise, realistic and reliable, and is OntoKin easy for a model to work with?" Measurement "is paused, not abandoned". | The owner, in OP | 2026-11-30, 15:35Z |
| Five answers: the flagship is a car, "exterior only"; visual quality is judged "Blender first, web glTF second, and Unreal third"; physics is true simulation in "Unreal engine, last version preferred"; OntoKin may take on a geometry library ("Yes"); pausing or retiring comparative work: "You decide." | The owner, in OP | 2026-11-30, 15:35Z |
| Question 1 of the local proposal: the Unreal 5.8.x editor target, rigid bodies and constraints first, an early trial. RH records it as the owner's choice: "The owner accepted this target." This rests on RH's statement; no separate repository record of it exists. | The owner, as RH reports | 2026-11-30 |
| Questions 2 to 4 (the original car, versioning, geometry) and the pause of formal comparison. RH: "Questions 2–4 are resolved here under the owner's request to make those decisions." | The reviewer, at the owner's request | 2026-11-30 |
| Approval of the requirements document that reproduces OP and RH. | The owner | 2026-11-30 |
| Approval of PLAN-20261130-50B5C661 and the instruction to execute it, which selects scope C276. | The owner | 2026-11-30 |

[Unreal Engine approval and the four answers reaffirmed (2026-11-30)](UNREAL-APPROVAL-AND-ANSWERS.md)

## Current priority

The owner approved this wording, RH's suggested wording unchanged, as the wording of GOAL.md on
2026-11-30 ([owner decisions](../authoring-loop-c276/OWNER-DECISIONS.md)):

> OntoKin's current priority is an agent-usable workflow for constructing and revising
> dimensioned 3D objects, with rendered feedback and checked delivery. The selected
> demonstration is an original compact car exterior, supported by reusable non-car examples.
> Work includes concise authoring tools, bounded curved geometry, a qualified material
> subset, linked authored motion and an early Unreal Engine 5.8.x import-and-recording trial.
> Engines continue to own rendering and general simulation. Formal comparative trials pause
> while these capabilities are developed; engineering measurements and model use continue.
> Comparison readiness is reassessed when the static exterior and representative editing
> tasks work. Accepted source, identities, units, revision safety, explicit loss, bounded
> execution and historical evidence remain authoritative. No comparative advantage is
> claimed.

## What changes and what stays

Capability increments now come before further formal comparative trials. C252 ordered the work
as "protocol → bounded pilot → evidence-led receiver/OpenUSD work → generator
complementarity → research claim" and made comparative evidence the highest research
priority before broader expansion. That ordering is what changes: the agent's authoring loop
and the bounded capabilities of the stages below come first, and a formal comparison is
planned again at the resume condition below. Nothing else of C252 changes.

These stay authoritative: C210's boundary (OntoKin owns object meaning and checked mappings;
engines and specialist tools own rendering, general simulation and gameplay); the authority of
accepted `.ok` source; stable identities; units and frames; revision safety; explicit loss;
the ordinary source ceilings of **100,000 operations and 30,000 ms**; failed and historical
evidence; and the statement that **no comparative advantage is claimed**.

## The four decisions (RH section 1)

| Question | Decision | Boundary |
| --- | --- | --- |
| 1. Unreal 5.8.x editor, rigid bodies and constraints first, with an early trial? | Yes; the owner accepted this target. Unreal Engine **5.8.4** for the initial trial. | Start with import, a falling box, a pendulum and automatic recording; prove one wheel and axle before the complete vehicle mechanism. An unattended editor session is an acceptable first result; fully headless operation is separate. UEFN, Verse, the 5.9 preview and a future UE6 adapter stay outside. |
| 2. An original car to class dimensions? | Yes: an original compact passenger car, exterior only. | Wheels, glazing, lamps and a simple chassis and physics representation. Interior, engine bay, opening panels and a full vehicle simulator are deferred. |
| 3. One evolving authoring profile, versioned per stage? | One current authoring experience and coherent stage releases, with contract versions driven by compatibility. | No complete language, protocol, store and export family is created automatically for each feature. A stage is a release cadence, not a substitute for semantic versioning. Existing contracts are preserved; explicit migrations only where needed. |
| 4. Native curves, Manifold when needed, no OpenCASCADE? | A limited native curve and surface implementation first; Manifold optionally, for demonstrated closed-solid Boolean operations; OpenCASCADE deferred for this milestone. | The core stays dependency-free. One representative geometry prototype validates the choice; a backend boundary keeps a later CAD requirement possible. |

Version pins (RH): Unreal Engine 5.8.4 for the trial; Blender **5.2.5 LTS** as the separate
rendering pin, with the historical comparison's Blender installation and bindings kept
available separately.

## Stages (RH section 8)

| Stage | Deliverable | Required decision before expanding |
| --- | --- | --- |
| 0. Adopt direction | One short decision record; current pointers and domain dispositions reconciled. | The selected vehicle scope, preserved contracts and deferred comparison are explicit. Folded into the first implementation scope (C276). |
| 1. Authoring loop | Existing rack edited, inspected, rendered and revised by a model through concise tools. | The loop is usable and preserves revision safety. Whole-store consolidation is not a prerequisite. |
| 1U. Unreal feasibility, parallel | Calibration import, falling box, pendulum and automatic transform capture in 5.8.4. | A bounded pass or exact blocker is recorded. |
| 2. Geometry and basic materials | Wheel and tire, restricted body patch with an opening, and a small non-car example. | Native geometry meets the actual shape, accuracy and interaction needs; otherwise revise the restricted representation or backend before extending it. |
| 3. Static exterior | Original car with convincing proportions, shared boundaries, panels, glass, lights and wheels. | The model can create and make meaningful localized edits without routine manual mesh surgery. Comparison readiness is reassessed here. |
| 4. Useful detail and authored motion | Necessary texture and normal detail, a short driving animation and camera views. | Each addition improves the chosen demonstration; detail does not expand into a general texturing or animation system. |
| 5. Bounded engine simulation | Qualified wheel mechanism, then the car settling and rolling with declared proxies. | Reconstructed joints, capture and observed motion meet the selected tolerances. Broader vehicle behavior needs a new scope. |

Geometry work does not depend on the Unreal trial; the car's physics work does. Stages 0 and 1
are C276. Stage 1U and stages 2 to 5 each need their own requirements and the owner's
selection; none is started by this record.

**Reassessments.** "Two reassessments must be able to change the plan. After the first body
shell, examine fixed views and the highlight-line view: does the object read as a car, and can
a model alter its proportions through the public tools? After the static exterior, inspect a
fresh sequence of dimension, component and appearance edits. If these fail, fix the authoring
abstractions or reduce the demonstration before adding more surface detail."

**Time boxes.** Implementation scopes are time-boxed in working days and end with an
inspectable result: two to three working days for the first authoring increment, up to two
prepared-environment days for the Unreal trial, as RH proposes ("scope-control proposals, not
measured duration estimates"). "A missed time box should produce a smaller result or an
explicit revised technical decision, not an automatic extension of the same infrastructure
task."

## GOAL's deferred domains

GOAL defers these domains "unless selected by demonstrated authoring/interoperability need".
This record selects four of them in a bounded form; every other entry stays deferred.

| Deferred domain in GOAL | Disposition |
| --- | --- |
| general gameplay | Stays deferred. |
| replacement real-time physics engine | Stays deferred; engines own general simulation. |
| broad syntax | Stays deferred. Stage 2 adds only a limited native curve and surface implementation (restricted cubic profiles, section lofts, a surface of revolution, mirror and reuse), each needing its own requirements. |
| creature systems | Stays deferred. |
| vehicle systems | **Selected, bounded:** one original compact passenger car, exterior only (stages 3 to 5). Interior, engine bay, opening panels and a full vehicle simulator stay deferred. [PRD section 5.2](../../product/OK-PRD-001-product-requirements.md), the modular vehicle, is selected at reduced depth and is not completed by this car. |
| flight, swimming, vegetation, fluid and deformable systems | Stay deferred. |
| model training | Stays deferred; the project trains no model. |
| MCP transport | **Selected, bounded:** a production Model Context Protocol adapter over standard input and output that serves the concise authoring interface of C276 only. The trial's bridge stays frozen in C274's records. |
| simultaneous backends | Stays deferred. The milestone keeps one transport, glTF 2.0 GLB with a versioned semantic sidecar, judged in Blender first, a web glTF viewer second and Unreal third; Manifold is an optional geometry backend for demonstrated closed-solid Booleans only; OpenCASCADE is deferred. |
| further terrain and buildings | Stay deferred. |
| appearance and textures | **Selected, bounded:** metallic/roughness materials for rubber, basic paint and chrome, then clearcoat and tinted glass, each qualified with a small material test set in the pinned destinations; 2K as an initial optional texture tier, 4K only with a demonstrated visual benefit and an explicit budget (stages 2 and 4). |
| animation transitions | Stay deferred. Stage 4 selects only one short authored path with linked wheel rotation and steering. |
| live-engine behavior | **Selected, bounded:** the Unreal Engine 5.8.4 editor trial (stage 1U) with ordinary rigid bodies and constraints, then a qualified wheel mechanism and the car settling and rolling with declared proxies (stage 5). |
| scale and performance expansion | Stays deferred. A separate tessellation or asset-processing budget (stage 2) needs explicit time, memory, output-size and cancellation limits; the ordinary ceilings stay. |

## The pause of formal comparison (RH sections 1, 2 and 9)

Formal comparative trials pause during these capability increments; ordinary engineering
measurements and real model use continue (response bytes, tool round trips, edit-to-preview
latency, tessellation time and memory, model interventions, invalid-edit recovery and geometry
checks), measured before and after interface work on the same fixture and not presented as a
new general advantage result.

**Reading of C275.** "The existing comparison qualified both prepared workflows on a narrow,
previously used assembly family. It exposed a concrete interface cost. Success was at the
ceiling on these cases, so it cannot distinguish success on harder authoring tasks or
establish a general advantage. Lean feedback and more useful authoring capabilities are now
the development priority." This record carries no stronger reading.

**What is preserved.** C253 to C275, the raw-record inventory, the historical inputs, the model
settings and the trial runner stay as they are. The old admission is not maintained against a
new main, and the completed result is not changed. The trial's admission
([TRIAL-ADMISSION.json](../localized-repair-c274/TRIAL-ADMISSION.json)) binds the whole
`ontokin/` directory and `pyproject.toml`; it no longer matches main once C276's product change
is merged, and a resumed comparison needs a new, separately identified admission.

**Resume condition.** "Resume planning a formal comparison when Stage 3 passes: the model can
construct the static car, make at least two meaningful edits that preserve unrelated parts,
and complete a non-car task through a stable tool interface. Do this before funding another
broad capability family; do not wait for every cosmetic detail or complete vehicle physics."

**Conditions on the next study.** Fresh task families or held-out requirements, not the
polished car scored alone as an unseen task; ordinary edits, dependent dimension changes,
component replacement, invalid edits and a small construction task; useful reusable components
and equivalent information for direct Blender/Python; the same model and settings where
controllable; comparable budgets; a predeclared acceptance rule. Correctness, geometry,
identity preservation and edit reliability are judged apart from effort; visual judgments need
a stated rubric and controlled views; quality and success must be sufficient before token
reduction counts as a useful result; reusable setup effort is reported separately. The owner's
efficiency decision of C275 ([EFFICIENCY-DECISION.md](../localized-repair-c275/EFFICIENCY-DECISION.md))
remains applicable: "A meaningful efficiency improvement at comparable verified success may
justify a larger study and, if confirmed there, further investment." GOAL's earlier percentage
thresholds are proposals that need a prospective justification for a new study. "Neither a
beautiful render nor a smaller reply establishes a general advantage."

**C275's recommendation X3.** Its interface engineering (concise results, detailed inspection
on request, evidence kept outside the model's working context) is selected as engineering in
C276. Its formal remeasurement in a separately admitted comparison is deferred under this pause.

## C221 recommendations touched by this direction

The original acceptance criteria of every recommendation apply unchanged; none is marked
active or complete by this record, and their states in the tracker stay `pending`.

| Recommendation | What this direction selects |
| --- | --- |
| R03, make existing results visible and understandable | Visible examples where a stage produces them: the contact sheets of the authoring loop, later the car's fixed views. |
| R04, CLI profile diagnostics and explicit entry points | Diagnostics of the concise interface: refusals that name the accepted revision and say what a valid value needs. |
| R05, consolidate duplicated profile metadata incrementally | Registry work: the capability registry from which the concise interface's card and help are generated, covering what that interface exposes. |
| R06, installed-package and repeatable first-use usability | First-use checks where needed: the documented commands that start the adapter, run as written. |
| R07, the second target | Stays deferred (Godot). |
| R08, measure authoring benefit | Paused under this record, with the resume condition above. |

## What this record does not do

It selects no stage after C276, installs nothing, starts no Unreal work, adds no language
feature, changes no adopted contract, expectation, tolerance or frozen evidence, and claims no
advantage, release, destination support or product acceptance.
