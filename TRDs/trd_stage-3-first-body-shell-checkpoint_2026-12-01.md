---
schema_version: 2
trd_id: "TRD-20261201-B433CF40"
title: "Stage 3: first body-shell checkpoint"
slug: "stage-3-first-body-shell-checkpoint"
created_at: "2026-12-01T13:36:31-07:00"
updated_at: "2026-12-01T13:47:17-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Owner explicitly approved the presented revision 1 (sha256 22aa3021...8cbc35) in conversation on 2026-12-01, answering the approval question with the instruction to mark it trd_done."
---

# Task Requirement Document: Stage 3: first body-shell checkpoint

## Destination

The first body-shell checkpoint of stage 3 of the direction of 2026-11-30 is reached in OntoKin: a dimensioned shell of an original compact passenger car, exterior only, which an AI model constructs from prepared reusable components and changes through OntoKin's public authoring tools, while OntoKin preserves dimensions, identities and accepted source. The work is one bounded scope in four ordered steps. First, large-assembly editing is repaired in its own reviewed pull request, so that an edit and an `instantiate` of C277's 103-part assembly complete under the unchanged ordinary ceilings. Second, a small representative body section establishes reliable control of the source-defined shape, shared boundaries and a genuine wheel arch. Third, the model constructs and revises the first shell in recorded sessions. Fourth, the shell and its checked delivery are judged in fixed views and an actual highlight-line view, in Blender first, the web glTF view second and Unreal third. The scope is planned against a scope-control box of two to three working days and stops at the first-shell decision with one explicit result: the shell gate passes, it fails with the failed kind named, or the box is exhausted with the inspectable result and the exact remaining gate kept. A pass identifies the next exterior increment; it is not the pass of stage 3.

This document states what must be true and how that is recognized. It is a requirements baseline, not a plan. It selects no scope and authorizes no implementation, installation, test execution, model session, payment, Git activity, publication or merge.

## Captured user intent

U01 — On 2026-12-01 (America/Denver) the project owner invoked the to-trd skill with one document as its only argument and no further instruction. The document is titled "OntoKin: Stage 3 recommendations and resolved decisions". It gives its date as December 1, 2026 (America/Denver), its audience as "the local OntoKin development agent" and the main revision it reviewed as `dfe923caf2bc5a1c9cfd5b8e8ec2e909de279f29`.

This document calls that handoff RH3. It follows RH, the handoff "OntoKin next development recommendations", which the requirements document of C276 (TRD-20261130-430113A4) reproduces, and RH2, the handoff "OntoKin: Unreal approval and the next development scope", which the requirements documents of stage 2 (TRD-20261130-6B197D3A) and of stage 1U (TRD-20261130-E9091DAD) reproduce. RH3 is not a file of the repository; it reached this document as the text of the invocation. Its parts that carry requirements are therefore reproduced below, or quoted in the requirements, in RH3's words. RH3's reference markers, such as "[Source: direction]", and its closing list of links are left out of the quotations; every repository link of that list points to the reviewed revision.

### What preceded RH3

The direction record of 2026-11-30 (DR) adopted the owner's change of direction and its seven stages. C276 delivered stages 0 and 1, C277 stage 2 and C278 stage 1U. DR says of the stages after C276: "Stage 1U and stages 2 to 5 each need their own requirements and the owner's selection; none is started by this record." At capture the current checkpoint names no active task, and its suggested task reads: "The owner's choice of the next scope. Stage 3 (the static exterior) is not started and needs its own requirements and the owner's selection; it can rely on C278's import route and boundary."

LR2 — After C277 and C278 had closed, at 19:50Z on 2026-12-01, the local session gave the owner a recommendation for the next scope. This document calls it LR2; LR is the earlier local recommendation of 2026-11-30, which the stage 2 document reproduces. RH3 calls LR2 "the local recommendation", keeps its order and refines it "in five places". LR2 recommends "the **first part of stage 3, the static car exterior**, stopping at the check the direction record places after the first body shell." The sentences of LR2 that RH3 keeps, refines or corrects are these:

- On the first step: "**Let a model edit an assembly of 100+ parts.** This is the first thing C277 flagged for stage 3. Today an edit of its 103-part assembly fails because it uses up the 100,000-operation limit before it finishes." LR2 gives the cause as the check at `ontokin/agent.py:385`, which "re-reads the whole model twice, before and after the edit, to compare one field per part."
- "**Fix:** reuse what validation already computed, so the edit fits without raising the limit."
- "**Care needed:** this code is shared by every route. It should land as its own pull request within the scope, and the C272 test cases (V1, V2, N1) must give the same results."
- "**Fix the curved-panel overshoot of about 14 mm.** A car body depends on precise curves."
- "**Build the first body shell of an original compact car**, exterior only, with proportions a model can change through the public tools. The model does the building and editing in recorded sessions."
- "**Run the direction's built-in check.** Look at fixed views and the highlight-line view: does it read as a car, and can the model change its proportions? If yes, go on to panels, glass, lights and wheels. If no, fix the authoring tools before adding detail. The direction record says exactly this."
- "It fits the record's two-to-three-day box for an authoring scope."
- "**Stage 5 or the wheel-and-axle physics test:** needs a car first, plus a declared physics step and substep count."
- "**The animated rack-100 export:** belongs to stage 4."
- "**Main's known test failures:** worth fixing, but as separate cleanup that doesn't move the car forward."
- "**The realistic alternative** is to fix step 1 alone first, as a scope of about a day. It's the safest order because it changes shared code, but it adds a full round of requirements, review and merge before any car work starts."

LR2 ended with a question to the owner: whether to draft "stage 3's first-part requirements with the to-trd skill" or to "do the editing fix alone first". U01 followed at 20:12Z.

### RH3's recommended scope

RH3 opens under the heading "Recommended next scope":

> Proceed toward **the first body-shell checkpoint of Stage 3**: a dimensioned original compact-car exterior that a model constructs and changes through OntoKin's public authoring tools.

RH3 continues: "Keep the local recommendation's order: repair large-assembly editing, establish reliable shape control, construct the first shell, and judge it before adding detail. Make the shared Agent repair its own reviewed pull request within this bounded scope. Stop at the first-shell decision; a pass identifies the next exterior increment, not completion of Stage 3."

And: "This is the next useful product question: can the model control a recognizable car's shape while OntoKin preserves dimensions, identities and accepted source? The adopted direction explicitly places this reassessment after the first shell."

### RH3's decisions on the four questions

RH3, section 1: "The original four questions are already mapped to answers in the direction record and the later approval record. Alex accepts Unreal 5.8.x in the present conversation and delegates decisions 2–4. Retain the following answers: the completed geometry and Unreal trials provide no reason to reverse them. Do not return these four matters as unanswered permission questions."

| Question | Decision | Implementation boundary |
| --- | --- | --- |
| **1. Accept Unreal 5.8.x, ordinary rigid bodies and constraints first, with an early go/no-go trial?** | **Yes. Keep the installed, tested Unreal Engine 5.8.4 pin.** | The early trial is complete. Reuse its measured import route. Its physics no-go remains in force at the declared settings. No patch change or repeated installation is warranted by this review. |
| **2. An original car to class dimensions?** | **Yes. An original compact passenger car, exterior only.** | Start with the shell and dimensioned wheel references. The full static exterior later adds panels, glazing, lamps and wheels. Interior, engine bay, opening panels and a complete vehicle simulator stay deferred. |
| **3. One evolving authoring profile, versioned per stage?** | **One coherent current authoring experience, with compatibility-driven contract versions.** | Use stages to organize delivery. Change a source, protocol, store or export version only when its compatibility contract requires it. Preserve existing meanings and defaults; do not create a complete parallel contract family automatically for each feature. |
| **4. Native curves, Manifold when needed, no OpenCASCADE?** | **Continue restricted native curves and surfaces. Use Manifold only for a demonstrated closed-solid Boolean need; defer OpenCASCADE for this milestone.** | C277 demonstrated useful native geometry. Keep its narrow backend boundary. If the shell exposes a concrete representation limit, revise that bounded decision before extending the implementation into a general geometry kernel. |

Under the heading "Starting design parameters", RH3 says: "Reuse the existing targets and dependencies. They describe an original design, not a production vehicle."

| Parameter | Initial target |
| --- | ---: |
| Overall length | 4,300 mm |
| Body width, excluding mirrors | 1,800 mm |
| Overall height | 1,450 mm |
| Wheelbase | 2,600 mm |
| Front and rear track, wheel center to wheel center | 1,550 mm |
| Front and rear overhang | 850 mm each |
| Nominal ground clearance | 140 mm |
| Nominal tire | 205/55 R16 |
| Calculated nominal tire diameter | 631.9 mm |

"Keep the relationships explicit in accepted source: overall length equals wheelbase plus both overhangs; nominal tire diameter equals `16 × 25.4 + 2 × 205 × 0.55 = 631.9 mm`. That diameter is not a measured loaded rolling diameter."

### RH3 on what the current evidence establishes

RH3, section 2:

| Finding at the reviewed revision | Consequence for the next scope |
| --- | --- |
| C277 met its five Stage 2 handover conditions. The 103-part static fixture exported in 2.02 seconds, but editing and construction at that scale still exhaust the operation ceiling. | Stage 2 is complete within its requirements. Stage 3 still has a specific authoring prerequisite. Export success does not establish edit success. |
| The curved panel's defined surface rises to about 494 mm although its highest knot is 480 mm. The report states that this follows the specified tangent rules. | Address control of the source-defined shape. Finer tessellation alone cannot remove the unwanted wave. |
| The concise interface can instantiate an already-declared placeable component and edit supported parameters. | State what reusable components the host supplies and what the model must actually construct. |
| C278 qualified a bounded import route and retained identity on its tested objects. | Static authoring can proceed. Check the actual shell artifact through that route when it exists. |
| C278's pendulum failed at a 1/60-second step without substeps; eight substeps passed only one diagnostic run. | Keep the physics no-go at those tested settings. A diagnostic pass is a candidate setting for later qualification. |
| CURRENT records no active task; live GitHub showed no open pull request. Issue #296 remains open although STATUS calls C276 complete. | There is no recorded active implementation to displace. Reconcile that old issue as routine closeout, without making it a car-development prerequisite. |

"These are bounded engineering results, mainly from one model and one host. They establish neither general authoring advantage nor complete destination support."

### RH3's five refinements of the local recommendation

RH3's section 3 is headed "Refine the local recommendation in five places". Its five parts, in RH3's words:

- A, "Keep the identity repair first, with a precise safety boundary". "The diagnosis is substantially correct. In `ontokin/agent.py`, candidate validation is followed by inspections of both the accepted and candidate revisions. The gate compares stable occurrence identities with their nominal class definitions, preventing an existing occurrence from silently becoming a different class." Then: "Reusing validation work is a sensible implementation direction, but the current validation result does not already provide a complete reusable identity descriptor. Treat that as work to design and verify, not a ready-made shortcut. Prefer bounded, request-local reuse of complete identity data tied to the exact revision, source profile and implementation." Then: "Also correct “shared by every route.” The generic machinery affects multiple routes, but `budget_agent.py` overrides this gate and has its own implementation-bound identity storage. Inspect affected subclasses and preserve their contracts." And: "C272's V1, V2 and N1 cases are necessary compatibility evidence; they do not alone exercise nominal-class substitution, cancellation or every transaction boundary."
- B, "Treat the 14 mm overshoot as a shape-control problem". "A mesh can approximate the declared surface within 1 mm while faithfully retaining a 14 mm bulge in that surface. These measure different things:" with two items, "**Shape intent:** does the source define the intended envelope and transitions?" and "**Mesh approximation:** does the exported mesh stay within the declared error bound of that source-defined surface?" Then: "Address both profile and across-section tangents. Use documented knot placement if it stays reliable under the planned edits. Otherwise add a limited, explicit tangent or shape-control option. Preserve the existing interpolation meaning, with a compatibility decision and a version change where required."
- C, "Define what “the model builds it” means". "The current `instantiate` operation adds one occurrence of a placeable class already declared in the entry unit, with at most eight initial parameter values. It does not create arbitrary geometry definitions or modules; project creation remains a host operation." Then: "A prepared library of reusable body components is appropriate. Record the starting project, component definitions and setup effort. Require the model to discover components, assemble the shell, inspect it and revise it through public tools. A complete prebuilt car instantiated as one hidden component would establish parameter editing, but would leave the intended construction question unanswered." And: "Extend the public interface only for a concrete operation that the shell needs. Avoid creating a general code editor as a side project."
- D, "Prove a wheel arch before detailed panels". "Current loft openings remove bounded parameter cells and cannot touch an outer boundary. The window specimen therefore does not establish wheel-arch feasibility." Then: "Demonstrate a genuine wheel-arch boundary using shaped outer boundaries, coherent patches, or the smallest justified extension. Include it in the shell proof and check its relationship to the wheel position. A painted dark region is insufficient. This does not automatically require Manifold: first establish whether a closed-solid Boolean is actually needed."
- E, "Correct the reason for deferring wheel physics". "The full vehicle simulation needs a car. An isolated wheel-and-axle qualification does not; the direction explicitly puts it before the complete mechanism." Then: "Keep static-shell authoring as the immediate priority because its usability and shape remain unresolved. Schedule the isolated mechanism later as a separate bounded qualification, with declared physics settings."

### RH3's ordered work and acceptance

RH3's section 4, "Ordered work and acceptance", has four steps. Their sentences are quoted in the requirements that carry them; its lists and tables are reproduced here.

Step 1, "Repair large-assembly editing in an isolated PR": "Use C277's existing 103-part fixture. Keep the ordinary ceilings at **100,000 operations and 30,000 ms**, and retain the separate tessellation budget and its limits. The shell itself does not need 100 parts." RH3 then says "Accept the repair only when:"

- A meaningful edit and an `instantiate` operation complete through the production adapter, followed by a valid follow-up edit and fresh delivery.
- Operation counts and elapsed times are recorded; unrelated identities and properties remain intact.
- Invalid candidates, stale revisions, nominal-class substitution under an existing occurrence key, cancellation and exhausted budgets preserve the accepted design and publish no false successful delivery.
- Lost responses, retries and repeated request identities retain their existing behavior.
- Relevant shared-service and transaction regressions pass, C272 V1/V2/N1 retain their outcomes, and independent review finds no new or worsened failure.

Step 1 ends: "If the repair requires persistent cache redesign, store migration or extensive changes across historical routes, split that work into its own bounded scope. Otherwise keep this PR inside the first-shell scope and integrate it before the recorded shell sessions."

Step 2, "Establish the minimum controllable body geometry": "Use a small representative body section to settle shape control, shared boundaries and a wheel arch before assembling the whole shell."

Step 3, "Have the model construct and revise the first shell": "For this checkpoint, recommend two observable edits, with dependencies declared before the sessions:"

| Suggested edit | Expected changes | Examples of properties to preserve |
| --- | --- | --- |
| Wheelbase: 2,600 → 2,700 mm, keeping both overhangs at 850 mm | Overall length becomes 4,400 mm; axle positions, wheel arches and dependent body regions follow the declared design | Tire dimensions, materials and unrelated component identities |
| Overall height: 1,450 → 1,500 mm through the supported body parameter | Roof and dependent upper-body geometry change coherently | Wheelbase, tire dimensions, axle height and unrelated lower-body properties |

"These are proposed finite tasks, not existing test results. Use a different pair only if it tests the same dependency and preservation questions more clearly."

Step 4, "Judge the shell and its checked delivery": "Declare and apply this short rubric:"

| Check | Passing evidence |
| --- | --- |
| Proportions and recognition | The fixed views consistently read as an original compact passenger car. Dimensions and wheel placement agree with the source. |
| Surface quality | Smooth areas have no unintended waves or kinks; declared sharp features remain deliberate. |
| Boundaries and openings | No unintended cracks, overlaps or shading steps; real wheel arches and coherent shared boundaries. |
| Model control | The model's recorded edits visibly produce the intended changes through public tools, with declared dependencies and unrelated properties preserved. |
| Geometry and delivery | Fresh GLB and semantic sidecar match the accepted source; relevant mesh, normal, unit, identity and deviation checks pass. |
| Destination evidence | The actual shell is checked in Blender and the web viewer, then imported through C278's route with dimensions, orientation, identity and supported material factors inspected. |

"Use independent review for the checkpoint. A pleasing image alone cannot establish editable source, preserved identity or correct dimensions."

### RH3 on carrying the Unreal result forward

RH3, section 5: "Retain the tested 5.8.4 build. C278's import result concerns its calibration objects, declared conversion, identity lookup and tested opaque material factors. It does not qualify the curved car, glass, textures, animation import or complete Unreal support. The fresh shell import in Step 4 applies the established route to the new artifact; it does not repeat the full feasibility trial."

"For physics, preserve the original finding: **no-go at a 1/60-second step without substeps**. The three judged pendulum runs had a maximum angular error of 0.228 rad against 0.05 rad. The eight-substep diagnostic reached 0.037 rad, but the owner explicitly closed the trial without adopting revised settings."

"A later physics scope should prospectively declare and qualify its timestep, substeps, collision proxies and physical parameters, then test one wheel and axle before the full mechanism. C278 supplied some physical values through separate trial declarations; carrying those values in OntoKin's source and delivery contract needs its own semantic decision. Do not absorb that work into the static-shell scope."

### RH3's stop condition, time box and deferred work

RH3, section 6: "Use **two to three working days as a scope-control box**, not a promise that the combined work will take that long. The direction describes such boxes as planning limits, not measured estimates." It then says "End with one explicit result:"

- **Shell gate passes:** preserve the source, sessions, views, checks and independent review; identify the next bounded increment for panels, glazing, lamps and wheel detail.
- **Shell gate fails:** name whether shape control, public construction, preservation, performance or delivery failed; choose a bounded correction or a reduced demonstration before detailing.
- **The box is exhausted:** retain the inspectable result and exact remaining gate. Reduce scope or record a revised technical decision instead of extending an infrastructure task indefinitely.

"A first-shell pass is **not** the full Stage 3 pass. Formal comparison planning resumes after the full static exterior, at least two meaningful preserving edits and a non-car task through a stable interface, as the adopted direction requires. Keep the historical trial inputs and results unchanged; a resumed study needs a new admission."

"Defer the animated `rack-100` export repair to the scope that selects authored motion, closing it before Stage 4 accepts motion delivery. Keep general test cleanup separate; apply the established same-host baseline policy."

"Refresh current navigation and summaries as routine closeout. README still calls geometry and the Unreal trial “not started”; CURRENT's older boundary text also predates C278's result. Update those current summaries and reconcile C276 issue #296 against its completion record. Preserve historical reports and failed evidence."

### RH3's own limits

RH3 ends under the heading "Review limits": "This recommendation comes from a read-only review of the pinned repository, its contracts, selected implementation code and published evidence, with separate reviews of Agent editing, geometry and Unreal/direction decisions. No product tests, model sessions, renders or Unreal experiments were rerun in this review; previous measurements remain attributed to their recorded executions. No repository changes were made."

And: "Before implementation, reconcile live main and local work with this reviewed revision, then use the existing local workflow for the bounded scope. The four answers above remain resolved."

## Context and sources

### Source labels

Repository files were read in the owner's clone at main `dfe923caf2bc5a1c9cfd5b8e8ec2e909de279f29`. That revision equals the remote main at capture, and it is the revision that RH3 reviewed.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-12-01 | That RH3 is the subject of this document |
| RH3 | The handoff, cited by its opening part "Recommended next scope", its sections 1 to 6, the parts A to E of section 3, the steps 1 to 4 of section 4 and its closing part "Review limits" | The scope, the four decisions with their boundaries, the design parameters, the ordered work with its acceptance, the stop condition and what is deferred |
| LR2 | The recommendation that the local session gave the owner at 19:50Z on 2026-12-01, read at capture from the record of that session on the owner's Mac. It is not a repository file | What RH3 means by "the local recommendation". No requirement rests on LR2 alone |
| G | Live observation at capture, from 20:12Z to 20:30Z on 2026-12-01 (13:12 to 13:30 America/Denver): `git status`, `git rev-parse`, `git worktree list`, `git stash list`, `git branch -vv`, `git ls-remote --heads origin`, `gh pr list`, `gh issue list`, `gh issue view 296`, a reading of the files that RH3 cites, text searches, `sw_vers` and the interpreter version | The heads, the clone's state, the open pull requests and issues, and the facts that RH3 states about the code and the records |
| DR | `docs/engineering/direction-20261130/DECISION.md` | The adopted direction: the four decisions, the stages, the two reassessments, the time boxes, the pause of formal comparison and its resume condition |
| UA | `docs/engineering/direction-20261130/UNREAL-APPROVAL-AND-ANSWERS.md` | The repository's dated record of the four answers and of the design targets |
| R277 | `docs/engineering/stage2-geometry-c277/REPORT.md` | C277's results and limits: the five handover conditions, the static gate, the identity gate's cost, the overshoot, the instrument housing |
| TOL | `docs/workflow/tasks/C277/REQUIREMENTS.md`, section "Tolerances" | The existing tolerance rows T1 to T10 |
| OD277 | `docs/engineering/stage2-geometry-c277/OWNER-DECISIONS.md` | The bounds of the model authorization and of the second-copy decision of C277 |
| T277 | `TRDs/trd_stage-2-geometry-and-basic-materials_2026-11-30.md`, TRD-20261130-6B197D3A, revision 3 | How stage 2 asked for the owner's choice of model |
| PG | `docs/engineering/parametric-geometry/SPECIFICATION.md` | The profile `parametric-0.1`: what its constructors denote, openings, tessellation and its budget, validity, identity, delivery, sidecar, limits and known failures |
| SP | `docs/engineering/authoring-interface/SPECIFICATION.md` | The interface `ontokin.author/0.2`: its operations, `instantiate`, the preview and its framing, refusals and known failures |
| AGT | `ontokin/agent.py` | The generic identity comparison and where an edit calls it |
| BAG | `ontokin/budget_agent.py` | The overriding comparison and its stored identity records |
| PSV | `ontokin/program_agent.py`, `ontokin/parametric/service.py`, `ontokin/program_runtime.py` | Which services inherit the generic comparison, and what a validation result holds |
| EX | `examples/authoring/`: `design-targets`, `wheel-tire`, `curved-panel`, `instrument-housing`, `static-assembly` | The existing design targets, components, specimens and the 103-part assembly |
| C272 | `docs/engineering/localized-repair-c272/README.md` | What the cases V1, V2 and N1 are |
| R278 | `docs/engineering/unreal-trial-c278/REPORT.md` and `RESULTS.md` | C278's go and no-go, its measured numbers, its inputs and its limits |
| OD278 | `docs/engineering/unreal-trial-c278/OWNER-DECISIONS.md` | The owner's closing of the trial with the no-go and without a revised setting |
| UB | `docs/engineering/unreal-editor-boundary/BOUNDARY.md` | The pin, the import route, the conversion, the identity tagging, the material mapping and what was not tested |
| GL | `GOAL.md` | The current priority, the invariants and the ordinary ceilings |
| ST | `STATUS.md` | That C276, C277 and C278 are complete, the remaining limits, and the lease |
| CUR | `docs/workflow/CURRENT.json` | No active task; the next action awaits the owner; the boundary texts |
| RM | `README.md` | The current summary that RH3 calls outdated |
| AG | `AGENTS.md` | The check table, the rule on main's known failures, the preservation rules, the rule on dependencies, proportion |
| ENG-009 | `docs/engineering/OK-ENG-009-development-integration-and-branch-lifecycle.md` | The inherited regression cohort for shared machinery and the amendment on main's known failures |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md` and `ROLE.md` | Startup, task records, verification, independent review, integration, the lease and recovery |

No external source was consulted at capture: RH3 cites repository files and one GitHub issue only.

### Terms

- Stage: one of the seven stages 0, 1, 1U, 2, 3, 4 and 5 of DR. This document covers the first part of stage 3.
- Shell, or first body shell: the outer body surface of the car with its wheel arches, without detailed panels, glazing, lamps or wheel detail. First-shell decision, or shell gate: the recorded judgment of the shell that ends this scope.
- Step: one of the four steps of RH3's section 4.
- Identity gate, or comparison: the check that the Agent service makes after it has validated an edit's candidate, comparing the class definition of every occurrence before and after, so that an existing occurrence cannot become a different class without a new key. Occurrence key: the stable key of a part or object in the source. Nominal class: the class definition that an occurrence names.
- The 103-part assembly: the fixture `examples/authoring/static-assembly` of C277, a static scene with 103 parts that have delivered geometry.
- Ordinary ceilings: the source execution ceilings of 100,000 operations and 30,000 ms. Tessellation budget: the separate limits of PG section 5 for tessellation and the validity check.
- Shape intent: the curve or surface that the source denotes, with its envelope and transitions. Mesh approximation: how closely the delivered triangles follow that curve or surface. Overshoot: a part of the source-defined surface that rises beyond the level of its neighbouring knots or sections without being intended.
- Envelope tolerance and boundary tolerance: the declared limits on how far the source-defined shape may depart from its declared envelope, and on how regions may differ along a shared boundary or a wheel arch from its relation to the wheel.
- Body section: the small representative piece of the body on which step 2 settles its three subjects before the whole shell is assembled.
- Wheel arch: the cut-out of the body around a wheel, where surface geometry is absent inside a defined boundary that reaches the body's lower edge. A region that is only colored differently is no wheel arch.
- Concise interface: `ontokin.author/0.2`, the experimental authoring interface. Production adapter: its MCP adapter, started with `python -m ontokin.authoring serve`. MCP is the Model Context Protocol, by which a model's client lists and calls tools. Public tools: the operations of the concise interface as the adapter lists them.
- Placeable component: a class that `instantiate` can add to an assembly under SP's structural rule. Prepared project: the starting project with its component definitions that the host supplies before the model's sessions.
- Recipe: the evaluated definition of one parametric geometry; equal recipes within a scene share one tessellation (PG section 5).
- Model session: one conversation of an AI model whose client is connected to the adapter. Intervention: anything that a person or another agent adds to a model session after its instructions.
- Fixed views: the front, side, rear and three-quarter views of the preview. Highlight-line view: a diagnostic view in which a regular pattern of lines is reflected by the surface, so that waves and kinks show as disturbed lines.
- Rubric: the six checks of RH3's section 4, step 4, with their passing evidence.
- C278's route: the import of a GLB into the Unreal Engine 5.8.4 editor through Interchange, with the declared conversion and the identity lookup, as UB records it.
- Accepted revision: the revision of `.ok` source that the store holds as accepted.
- Historical routes: the 22 Agent protocols `ontokin.agent/0.1` to `ontokin.agent/0.22` with their source profiles and GLB contracts.
- Director, reviewer and integrator: the roles of ROLE.md; the integrator is the one session that owns STATUS, CURRENT and the integration into main.
- The owner's Mac: the macOS 26.6.2 arm64 machine on which C272 to C278 ran and on which this capture made the observations G.

### State observed at capture

- The clone's main, its remote-tracking ref and the remote main read with `git ls-remote` all stand at `dfe923caf2bc5a1c9cfd5b8e8ec2e909de279f29`. The clone has one worktree, no stash, no work branch and a clean tree; the remote has one branch, main.
- CUR names no active task and no execution mode, and its next action has the status `awaiting_user_direction`. ST's lease is released, with no write unknown.
- GitHub shows no open pull request and one open issue, #296, "C276: Authoring loop on the keyed rack and direction adoption", last updated 2026-11-30T19:50:43Z. ST says "**C276 is complete**" and links that issue.
- The latest task directory is `docs/workflow/tasks/C278`. No text with the label C279 exists under `docs/`, `TRDs/` or `Implementation_Plans/` or in STATUS and README, and no branch carries it.
- The generic comparison is `AgentService._identity_gate` (AGT, line 385). An edit calls it after its candidate has validated (line 432). It inspects the base revision and the candidate, each whole, for the identity of every object, compares the definition of each occurrence key, and refuses a change with `OKL-E-ID`: "Replacing an occurrence with a different class definition requires a new occurrence key."
- `ProgramAgentService` and `ParametricService`, the binding that the concise interface uses for `parametric-0.1`, define no comparison of their own and inherit the generic one. `BudgetAgentService` overrides it (BAG, line 282): it reads an identity record stored for the accepted revision and bound to the implementation identity, and computes the candidate's identities with the runtime's `identity_map`. The fifteen service classes derived from `BudgetAgentService` define none of their own.
- The validation result of `program_runtime.validate_revision` holds the levels, the stages, the diagnostics and the run state; it holds no identity data.
- PG section 4.3 says of a loft's opening that it "touches no outer boundary", and PG section 11 says that "explicit tangents are not supported" and gives the overshoot of the curved panel as 494.0 mm against a highest knot of 480 mm.
- SP's `preview` returns "a contact sheet with the front, side, rear and three-quarter views". A text search finds the word "highlight" in no file of `ontokin/` or `tools/`; C277 judged highlight continuity on the four studio views.
- EX holds the design targets as the class `CompactCarTargets` of the module `ontokin.compact-car-targets` 0.1.0, with `overall_length`, `rim_diameter` and `tire_nominal_diameter` as derived values; the components `Wheel` and `Tire` of the module `ontokin.wheel-tire-components` 0.1.0; the instrument housing; and the 103-part assembly, whose entry unit declares the placeable classes `WheelSet`, `DoorPanel`, `RoofPanel` and `Block`.
- The host is macOS 26.6.2, build 25G83, on arm64, and `.venv/bin/python` reports Python 3.12.13.
- Not run at capture: the test suite, the routine driver, the environment doctor, any Agent request, any export, any Blender or Unreal process and any model call. No file of the repository was changed before this document was saved.

### RH3's statements checked at capture

| RH3's statement | Checked against | Result |
| --- | --- | --- |
| RH3 reviewed main `dfe923ca` | G: the clone's main and the remote main | Both equal that revision; nothing later exists |
| The four questions are mapped to answers in the direction record and the later approval record | DR, "The four decisions"; UA | Agrees. UA: "None of the four is an open question." |
| The design parameters; the tire's nominal diameter is 631.9 mm; the overall length is the wheelbase plus both overhangs | UA; EX, `targets.ok` | Agrees. 16 × 25.4 + 2 × 205 × 0.55 = 406.4 + 225.5 = 631.9, and 2,600 + 850 + 850 = 4,300. With a wheelbase of 2,700 the sum is 4,400 |
| C277 met its five handover conditions; the 103-part fixture exported in 2.02 seconds; editing and construction at that scale exhaust the operation ceiling | R277, "The five handover conditions" and "The static gate and the animated case" | Agrees: "All five hold", "exports through the service in **2.02 s**", and an edit "fails at the ordinary 100,000-operation ceiling" |
| The curved panel's surface rises to about 494 mm although its highest knot is 480 mm, following the specified tangent rules | R277; PG section 11 | Agrees: "the surface reaches 494.0 mm against a highest knot of 480 mm", "The geometry is as specified" |
| `instantiate` adds one occurrence of a placeable class already declared in the entry unit, with at most eight initial parameter values; project creation remains a host operation | SP, "The construction action" | Agrees: "One occurrence for each call; placeable components of the entry only; at most 8 parameter values", and "creating a project stays a host command." |
| C278 qualified a bounded import route and retained identity on its tested objects | R278; UB | Agrees: "**Stage 3 (import and boundary): go.**" and "Every part keeps its identity through import, simulation, capture and replay, in every run." |
| The pendulum failed at a 1/60-second step without substeps, 0.228 rad against 0.05 rad; eight substeps reached 0.037 rad in one diagnostic; the owner closed the trial without adopting revised settings | R278, the pendulum and diagnostics tables; OD278 | Agrees. OD278: "DEC-008 is unchanged, and no revised technical decision is adopted." |
| CURRENT records no active task; GitHub shows no open pull request; issue #296 is open although STATUS calls C276 complete | CUR; ST; G | Agrees |
| In `ontokin/agent.py`, validation is followed by inspections of both revisions, and the gate compares occurrence identities with their class definitions | AGT, lines 385 to 402 and 422 to 434 | Agrees |
| The current validation result provides no complete reusable identity descriptor | PSV, `validate_revision` | Agrees: the result carries no identity data |
| `budget_agent.py` overrides the gate and has its own implementation-bound identity storage | BAG, lines 282 to 316 | Agrees: a stored record for each accepted revision, compared with the service's implementation identity before use |
| C272's V1, V2 and N1 do not alone exercise nominal-class substitution or cancellation | C272 | Agrees with what the cases are: two accepted length edits and one refused value of the wrong dimension |
| Loft openings remove bounded parameter cells and cannot touch an outer boundary | PG section 4.3 | Agrees |
| The public preview contract documents four studio views | SP, "The render request" | Agrees; no highlight-line view exists |
| The ordinary ceilings are 100,000 operations and 30,000 ms, with a separate tessellation budget | GL; PG section 5 | Agrees |
| The existing engineering target for mesh approximation is 1.0 mm | TOL, row T2 | Agrees |
| The direction places a reassessment after the first shell, puts one wheel and axle before the complete mechanism, judges in Blender first, the web second and Unreal third, and calls its boxes scope-control proposals | DR, "Reassessments", decision 1, "Who decided what" and "Time boxes" | Agrees. DR's box of two to three working days was given for the first authoring increment; RH3 proposes the same length anew for this scope |
| Comparison planning resumes after the full static exterior, at least two preserving edits and a non-car task | DR, "Resume condition" | Agrees |
| C278's import result does not qualify the curved car, glass, textures or animation import | UB, "Limits" | Agrees: textures and animation import are listed as not tested, and cars among what was not tested |
| README still calls geometry and the Unreal trial not started; CURRENT's boundary text predates C278's result | RM; CUR | Agrees. RM: "planned and **not started**; none of them is available." CUR's boundary for C277 ends "no installation, trial or geometry result exists from it." and CUR has no boundary for C278 |
| The animated `rack-100` export belongs to the scope that selects authored motion and closes before stage 4 accepts motion delivery | R277, "The next unmet gate"; SP, "Limits and known failures" | Agrees |

None of RH3's statements was contradicted. Nine facts that RH3 does not mention were added:

- The generic comparison is also the one of `ProgramAgentService`, which the code's own capability listings name as the transport of `ontokin.agent/0.3` to `ontokin.agent/0.6` and which serves `ontokin.agent/0.2`. A change of it therefore reaches the surface, impulse, force and reach routes as well, and the question whether the Agent/0.5 check of AG's table applies has to be decided from the files changed (REQ-006, REQ-036).
- The concise interface offers no operation that replaces the class of an existing occurrence: `edit` replaces authored literals, and `instantiate` adds a part under a new name. The case of nominal-class substitution is therefore exercised by an edit of the service binding itself (REQ-005).
- The owner's authorization of model sessions in C277 was bounded to that scope: "at most 8 sessions, each capped at 900 s and 40 tool calls" (OD277). This scope needs its own (REQ-023). The owner's choice of a place for the second copy of raw records was likewise given for C277 and C278 (REQ-040).
- `overall_length` is a derived value without an authored literal. RH3's wheelbase edit changes it through its input, as RH3 expects; a direct edit of it would be refused as `not_editable` (SP).
- The entry unit of the 103-part assembly declares placeable classes, so `instantiate` applies to it under SP's structural rule (REQ-004).
- C278 measured its import route on three construction-0.1 sources made of boxes. The shell will be delivered under `ontokin.parametric-glb/0.1`, with curved meshes, analytic normals and, for open surfaces, double-sided materials (PG section 8). What the route does with these is first observed in this scope (REQ-030).
- No highlight-line view exists in the product or its tools; C277 judged highlight continuity as a criterion on the four studio views (REQ-026).
- PG says of itself that the tolerance table of C277's requirements is never loosened through a correction of the specification (REQ-010).
- The label C279 is unused at capture (REQ-001).

## In scope

- The frame of the work: the owner's selection, the task record in local mode, the reconciliation with the reviewed revision, the four decisions used as resolved, the order of the four steps and the box of two to three working days.
- Step 1: the repair of large-assembly editing in the Agent service's identity comparison, its safety cases, its design note, its own reviewed pull request and its integration before the shell sessions; the rule for splitting it out.
- Step 2: a small representative body section; the separation of shape intent from mesh approximation with tolerances declared beforehand; the removal of the unintended overshoot; the preservation of the existing interpolation's meaning; a genuine wheel arch; smooth transitions, sharp features, symmetry and shared boundaries; the native-first decision and what happens at a representation limit.
- Step 3: the car's dimensions as named parameters with explicit relationships; the minimal prepared project and what the host supplies; the model's construction and revision of the shell through public tools; the bound on extensions of the public interface; the wheel and tire references; the two declared edits; the preview-driven correction and the two refusals; the owner's choice of the model and the session records; the non-car check; the engineering measures.
- Step 4: the fixed views and the highlight-line view; common framing of judged pairs; the declared rubric; the checked delivery; the destination evidence in Blender, the web glTF view and Unreal; the opaque materials; the independent review; the first-shell decision.
- Throughout and at closing: GOAL's invariants and the ceilings, versioning by compatibility, the required checks and the baseline rule, integration, honest limits, visible failures and preserved evidence, the refresh of current summaries and the reconciliation of issue #296, and the list of what is not started.

Affected at capture, by name: `ontokin/agent.py` and the service classes that inherit its comparison; `ontokin/parametric/` and `ontokin/authoring/` for geometry, delivery, interface, registry, card, help and preview; `docs/engineering/parametric-geometry/` and `docs/engineering/authoring-interface/` for the two specifications; `examples/authoring/` for the body section, the prepared project and the reused components; new tests, checks, records and manifests at places that the plan chooses; `README.md`, `STATUS.md` and `docs/workflow/CURRENT.json`; a new task directory under `docs/workflow/tasks/`; the plan tracker under `Implementation_Plans/` if the plan skill is invoked; a directory beside the clone for generated outputs; GitHub issue #296; and the owner's Mac, for the pinned Blender 5.2.5, the installed Unreal Engine 5.8.4 editor and the model's client.

## Out of scope

- Selecting this scope, and every other decision that belongs to the owner. This document records no selection, no choice of model and no authorization of a model session.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- The rest of stage 3: detailed panels, glazing, lamps and wheel detail, the complete static exterior, the reassessment after it, and stage 3's pass.
- The car's interior, its engine bay, opening panels and a complete vehicle simulator, which DR and RH3 defer.
- Stage 4 and stage 5: texture and normal-map detail, authored motion, engine simulation of the wheel and of the car.
- The isolated wheel-and-axle qualification and every other physics work; the adoption of a physics step or substepping; carrying physical values in OntoKin's source or delivery contract.
- A change of the Unreal Engine pin, a repeated installation, a repetition of C278's feasibility trial, and any claim of Unreal support.
- The repair of the animated `rack-100` export, which belongs to the scope that selects authored motion.
- General test cleanup and the repair of main's known baseline failures.
- A formal comparative trial, its planning, a remeasurement of C275, a new admission of the trial runner and any change of the historical trial inputs and results.
- A persistent cache redesign, a store migration, a consolidation of the stores and extensive changes across the historical routes; if the repair needs one of them, it leaves this scope (REQ-008).
- A general Boolean kernel, a general trimming kernel, OpenCASCADE, and Manifold without a demonstrated closed-solid Boolean need.
- A general code editor in the public interface, and a parallel family of source language, protocol, store and export.
- Transparency, clearcoat, tinted glass, textures and other material features that the profile does not support.
- Raising an ordinary ceiling or a limit of the tessellation budget.
- Changes to an adopted contract, an expectation, a tolerance or a frozen evidence file, outside the explicitly versioned additions that the requirements name.
- Hosted CI, and any paid execution that the owner has not authorized.
- Claims of an advantage over another workflow, of destination support, of a release or of product acceptance.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode, after the owner has selected the scope
- Requirement: Work on this scope starts only after the owner has selected it, from `LOCAL-START-HERE.md` in the owner's persistent clone, with live main and local work reconciled with the revision that RH3 reviewed before a task identifier is assigned, and under its own task record in the existing local workflow.
- Source: RH3, "Review limits" — "Before implementation, reconcile live main and local work with this reviewed revision, then use the existing local workflow for the bounded scope. The four answers above remain resolved."
- Source: DR — "Stage 1U and stages 2 to 5 each need their own requirements and the owner's selection; none is started by this record."; CUR — `active_task` and `execution_mode` are null and the next action is `awaiting_user_direction`; WF, LOCAL-START-HERE — "With no selected scope, report the state and ask."
- Acceptance: No task record, branch or worktree for this scope exists before the owner's explicit selection, and the approval of this document is not that selection.
- Acceptance: The session's startup report, given to the owner before the first change, names the branch, the local head, the remote head read with `git ls-remote --heads origin`, the tracked changes, the untracked work, the worktrees, the work branches and the state of the lease.
- Acceptance: The task identifier is chosen after that reconciliation and is unused at that time in `docs/workflow/tasks/`, in the registry, among the branches and on the remote.
- Acceptance: The task record names the execution mode `local`, names `dfe923caf2bc5a1c9cfd5b8e8ec2e909de279f29` as the revision that RH3 reviewed, and lists every change of main after that revision that touches a file on which a requirement of this document relies, with the result of the reconciliation.
- Depends on: None.

### REQ-002 — The four decisions are used as resolved, and none returns as a question
- Requirement: The scope uses RH3's decisions on the four questions with their implementation boundaries as resolved, and no record or message of the scope returns one of them to the owner as an unanswered permission question.
- Source: RH3 section 1 — "The original four questions are already mapped to answers in the direction record and the later approval record. Alex accepts Unreal 5.8.x in the present conversation and delegates decisions 2–4. Retain the following answers: the completed geometry and Unreal trials provide no reason to reverse them. Do not return these four matters as unanswered permission questions."
- Source: RH3 section 1 — its table of the four questions, their decisions and their implementation boundaries, reproduced under "Captured user intent".
- Source: UA — "None of the four is an open question."; DR, "The four decisions".
- Acceptance: The task's requirements record carries the four decisions with the decision and the implementation boundary of RH3's table, cites this document for them, and says who decided what: the owner on question 1, the reviewer on questions 2 to 4 at the owner's delegation, as RH3 reports.
- Acceptance: No sentence of the scope's records, of STATUS or of CURRENT presents one of the four decisions as awaiting the owner, and the owner is asked for none of them again.
- Acceptance: The direction record and the approval record keep their text; an added link to this scope's records is the only change permitted in them.
- Acceptance: A finding of the scope that speaks against one of the four decisions, such as a concrete representation limit under decision 4, is recorded with its evidence and handled under REQ-015; it does not silently reopen or silently override the decision.
- Depends on: REQ-001

### REQ-003 — One bounded scope in four ordered steps, boxed at two to three working days
- Requirement: The work is one bounded scope whose steps keep the order repair of large-assembly editing, reliable shape control, construction of the first shell and judgment of the shell, planned against a scope-control box of two to three working days, and it stops at the first-shell decision.
- Source: RH3, "Recommended next scope" — "Keep the local recommendation's order: repair large-assembly editing, establish reliable shape control, construct the first shell, and judge it before adding detail. Make the shared Agent repair its own reviewed pull request within this bounded scope. Stop at the first-shell decision; a pass identifies the next exterior increment, not completion of Stage 3."
- Source: RH3 section 6 — "Use **two to three working days as a scope-control box**, not a promise that the combined work will take that long. The direction describes such boxes as planning limits, not measured estimates."
- Source: DR, "Time boxes" — "A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."
- Acceptance: The plan states the four steps in this order with the inspectable result of each, and states the box in working days as a scope-control proposal, not as a measured duration and not as a promise.
- Acceptance: Three precedences hold whatever else the plan arranges: the repair is integrated before the recorded shell sessions (REQ-007); the body section settles shape control, shared boundaries and the wheel arch before the whole shell is assembled (REQ-009); and the shell is judged before any detail is added (REQ-034).
- Acceptance: The task record notes the working days actually used, and what happens when the box is exhausted follows REQ-034.
- Depends on: REQ-001

### REQ-004 — An edit and an instantiate of the 103-part assembly complete under the unchanged ceilings
- Requirement: After the repair, a meaningful edit and an `instantiate` of C277's existing 103-part assembly each complete through the production adapter under the unchanged ordinary ceilings of 100,000 operations and 30,000 ms and the unchanged tessellation budget, each followed by a valid follow-up edit and a fresh delivery, with unrelated identities and properties intact and with operation counts and elapsed times recorded.
- Source: RH3 section 4, step 1 — "Use C277's existing 103-part fixture. Keep the ordinary ceilings at **100,000 operations and 30,000 ms**, and retain the separate tessellation budget and its limits. The shell itself does not need 100 parts."
- Source: RH3 section 4, step 1 — "A meaningful edit and an `instantiate` operation complete through the production adapter, followed by a valid follow-up edit and fresh delivery." and "Operation counts and elapsed times are recorded; unrelated identities and properties remain intact."
- Source: RH3 section 2 — "Stage 2 is complete within its requirements. Stage 3 still has a specific authoring prerequisite. Export success does not establish edit success."
- Source: R277, "Findings carried into stage 3 and later" — "After the candidate's validation, the agent service's identity gate inspects the whole revision again: a second compilation and a JSON size measure of every record, whose parametric geometry values are large."; GL — "Ordinary source execution ceilings: **100,000 operations and 30,000 ms**."
- Source: DR, on the engineering measurements that continue — "measured before and after interface work on the same fixture and not presented as a new general advantage result"
- Acceptance: The failing edit of `examples/authoring/static-assembly` at the base revision is on record with its outcome and its counted operations, from C277's counted run or from a fresh run on the same host, so that the repair is measured before and after on the same fixture.
- Acceptance: At the candidate, one edit that changes a delivered dimension of a part and one `instantiate` of a placeable component of that assembly are each accepted through the MCP adapter of `ontokin.author/0.2`; after each, a further valid edit is accepted, and a fresh GLB and sidecar of the resulting revision are delivered and pass the checks that C277's static gate applied to that assembly (deviation bounds, mesh, normal and Khronos checks).
- Acceptance: The record gives for each of these requests the counted ordinary operations, the tessellation units and the elapsed time on the named host, beside the values at the base revision.
- Acceptance: No ordinary ceiling and no limit of the tessellation budget is raised, no host override is used, and nothing that a request counted before is left uncounted while it is still performed.
- Acceptance: After each accepted request a comparison that reads the stored source and artifacts directly shows that every part which the request did not address kept its stable identity, its geometry parameters and its material values.
- Depends on: REQ-001

### REQ-005 — The gate keeps its protection, and every failure path preserves the accepted design
- Requirement: The repaired comparison still prevents an existing occurrence from silently becoming a different class, and an invalid candidate, a stale revision, a nominal-class substitution under an existing occurrence key, a cancellation and an exhausted budget each leave the accepted design unchanged and publish no false successful delivery, while lost responses, retries and repeated request identities behave as they did.
- Source: RH3 section 3, A — "The gate compares stable occurrence identities with their nominal class definitions, preventing an existing occurrence from silently becoming a different class."
- Source: RH3 section 4, step 1 — "Invalid candidates, stale revisions, nominal-class substitution under an existing occurrence key, cancellation and exhausted budgets preserve the accepted design and publish no false successful delivery." and "Lost responses, retries and repeated request identities retain their existing behavior."
- Source: RH3 section 3, A — "C272's V1, V2 and N1 cases are necessary compatibility evidence; they do not alone exercise nominal-class substitution, cancellation or every transaction boundary."
- Source: AGT — the refusal `OKL-E-ID`, "Replacing an occurrence with a different class definition requires a new occurrence key."; GL — "Failed edits preserve accepted source/artifacts; failed evaluation cannot validate later state."
- Acceptance: Executed cases, on the 103-part assembly and on a small project, cover each of the five: an invalid candidate, an edit against a stale revision, an edit that keeps an occurrence key and changes its class, a cancellation, and a request whose operation or time budget is exhausted. The cancellation and the exhaustion are placed at each transaction boundary that the change touches, and the record lists those boundaries.
- Acceptance: In each case the accepted revision, the accepted source bytes and every stored artifact are byte for byte what they were, no artifact handle of the refused, failed or cancelled request is presented as ready, and the response names the unchanged accepted revision.
- Acceptance: The nominal-class substitution is refused with the existing diagnostic and its existing fields on every route whose comparison this change touches; because the concise interface offers no operation that replaces an occurrence's class, the case is exercised by an edit of the service binding that the adapter uses.
- Acceptance: Executed protocol cases show a lost response and a call past its time limit reconciled by the request's identity, a repeated request applied once, and a different payload under a used identity refused, each with the outcome that the same case has at the base revision.
- Depends on: REQ-004

### REQ-006 — Reused identity data is designed and verified, and every affected service class keeps its contract
- Requirement: The repair treats the reuse of validation work as something to design and verify: identity data that it reuses is complete, is bounded to the request, and is tied to the exact revision, source profile and implementation, and every service class that defines, overrides or inherits the changed comparison is inspected and keeps its contract.
- Source: RH3 section 3, A — "Reusing validation work is a sensible implementation direction, but the current validation result does not already provide a complete reusable identity descriptor. Treat that as work to design and verify, not a ready-made shortcut. Prefer bounded, request-local reuse of complete identity data tied to the exact revision, source profile and implementation."
- Source: RH3 section 3, A — "Also correct “shared by every route.” The generic machinery affects multiple routes, but `budget_agent.py` overrides this gate and has its own implementation-bound identity storage. Inspect affected subclasses and preserve their contracts."
- Source: AGT, BAG and PSV, as "State observed at capture" records them.
- Acceptance: A short design note, committed before the change that it describes, says which identity data the comparison uses, where the data comes from, why it is complete for every occurrence of both revisions, and how it is bound to the revision, the source profile and the implementation identity; it says what happens when that binding does not hold.
- Acceptance: Data computed for one request is not used by another request, and nothing is persisted for the comparison beyond what the store already holds; a design that needs otherwise falls under REQ-008.
- Acceptance: The note lists every service class that defines, overrides or inherits the comparison with the routes that each serves, and says for each whether its behavior changes. The comparison of `BudgetAgentService` and of the classes derived from it, with its stored identity records, is left as it is unless the note gives the reason and the tests for a change.
- Acceptance: An executed comparison with the base revision shows that every historical route gives the same outcomes, diagnostics and delivered bytes; a difference in the reported resource use of an edit is listed with its explanation.
- Depends on: REQ-004

### REQ-007 — The repair is its own reviewed pull request, verified as shared Agent code and integrated before the shell sessions
- Requirement: The repair lands as its own pull request inside this scope, verified with the repository's required checks for the shared code that it changes, accepted by an independent reviewer who finds no new or worsened failure, and integrated into main before the recorded shell sessions.
- Source: RH3, "Recommended next scope" — "Make the shared Agent repair its own reviewed pull request within this bounded scope."
- Source: RH3 section 4, step 1 — "Relevant shared-service and transaction regressions pass, C272 V1/V2/N1 retain their outcomes, and independent review finds no new or worsened failure."
- Source: RH3 section 4, step 1 — "Use the repository's required verification for the affected shared code. Compare known baseline failures with current main on the same host, as AGENTS requires; unchanged baseline failures are not a reason to block this work."
- Source: RH3 section 4, step 1 — "Otherwise keep this PR inside the first-shell scope and integrate it before the recorded shell sessions."
- Source: C272 — "V1 changes the first rack's middle finger from 0.65 m to 0.75 m;", "V2 changes it back from 0.75 m to 0.65 m;" and "N1 must refuse 0.75 kg given as a length."
- Acceptance: The pull request's changed files are those of the repair, its tests and its records; no geometry, interface or shell change travels in it.
- Acceptance: The checks of REQ-036 that apply to shared Agent machinery are run on the candidate; the frozen cases V1, V2 and N1 are run as C272 ran them and give the outcomes that C272 recorded (V1 and V2 accepted, N1 refused); and where a check also fails on main, both runs are kept.
- Acceptance: The review record names the reviewer, the inspected commit and a verdict for each of REQ-004 to REQ-006, and every mandatory finding is closed by a change or by the owner's recorded decision before the merge.
- Acceptance: The merge follows the procedure of REQ-037, and its merge commit is on main before the first recorded shell session starts; the session records name a starting revision that contains it.
- Depends on: REQ-005, REQ-006

### REQ-008 — A repair that needs a cache redesign, a store migration or extensive route changes is split out
- Requirement: When the repair turns out to require a persistent cache redesign, a store migration or extensive changes across the historical routes, that work is split into its own bounded scope and is not carried out inside this one.
- Source: RH3 section 4, step 1 — "If the repair requires persistent cache redesign, store migration or extensive changes across historical routes, split that work into its own bounded scope. Otherwise keep this PR inside the first-shell scope and integrate it before the recorded shell sessions."
- Source: RH3 section 6 — "Reduce scope or record a revised technical decision instead of extending an infrastructure task indefinitely."; WF, LOCAL-START-HERE — "A blocked step is reported and holds back no step that does not depend on it."
- Acceptance: The design note of REQ-006 states whether one of the three conditions holds, with the evidence, before the repair's implementation goes beyond the comparison itself.
- Acceptance: When one holds, the finding is recorded with the exact piece that would be needed, the owner is told in plain words, and no persistent cache, store schema change, migration or rewrite of historical routes is committed under this scope.
- Acceptance: The split scope is proposed with its bounded outcome and starts only with its own requirements and the owner's selection. Whether the recorded shell sessions wait for it is the owner's recorded decision, and the work of step 2, which does not depend on the repair, continues meanwhile. A decision that changes a requirement of this document as written is a proposed revision of this document.
- Depends on: REQ-006

### REQ-009 — A small representative body section settles shape control, shared boundaries and a wheel arch first
- Requirement: Before the whole shell is assembled, one small representative body section, built from accepted source with the operations that the shell will use, settles three subjects: control of the source-defined shape, shared boundaries, and a wheel arch.
- Source: RH3 section 4, step 2 — "Use a small representative body section to settle shape control, shared boundaries and a wheel arch before assembling the whole shell."
- Source: RH3 section 3, D, whose heading is "Prove a wheel arch before detailed panels".
- Source: DR, the decision required before expanding stage 2 — "Native geometry meets the actual shape, accuracy and interaction needs; otherwise revise the restricted representation or backend before extending it."
- Acceptance: The body section is committed source of the profile, small enough to be inspected whole, at the car's scale, taking its dimensions from the named parameters of REQ-016. It contains at least one smooth surface region governed by the shape-control means of REQ-011, a shared boundary of each kind that the assembled shell will contain, and one wheel-arch boundary under REQ-013.
- Acceptance: A dated record states for each of the three subjects whether it is settled, with the checks of REQ-010 to REQ-014 that it rests on, before the first commit that assembles the whole shell.
- Acceptance: A subject that is not settled is handled under REQ-015 before more is built on it.
- Depends on: REQ-001

### REQ-010 — Shape intent and mesh approximation are judged separately, with tolerances declared beforehand
- Requirement: Whether the source defines the intended envelope and transitions, and whether the delivered mesh stays within its error bound of that source-defined surface, are judged as two different things: measurable envelope and boundary tolerances for the selected shape are declared before the result that they judge, and the existing 1.0 mm target for mesh approximation is retained.
- Source: RH3 section 3, B — "A mesh can approximate the declared surface within 1 mm while faithfully retaining a 14 mm bulge in that surface. These measure different things:", with "**Shape intent:** does the source define the intended envelope and transitions?" and "**Mesh approximation:** does the exported mesh stay within the declared error bound of that source-defined surface?"
- Source: RH3 section 4, step 2 — "Retain the existing **1.0 mm engineering target for mesh approximation** unless an explicit prospective decision changes it. Separately declare measurable envelope and boundary tolerances for the selected shape; do not infer shape correctness merely from the mesh bound or choose tolerances after seeing the result."
- Source: TOL, row T2 — "judged on the bound of the independent checker (DEC-010), not on a sampled maximum"; AG — "Never change expectations to pass tests."
- Acceptance: The task's requirements hold a tolerance table whose rows name their kind. The rows for the envelope say how far the source-defined surface may depart from the envelope that the source declares (the overall dimensions among the named parameters, and any region that the source declares level or bounded). The rows for boundaries say how closely regions must agree along a shared boundary and how the wheel-arch boundary must relate to the wheel. Each row is committed before the first commit of the geometry that it judges.
- Acceptance: The row for mesh approximation holds 1.0 mm, judged on the independent checker's bound as in C277. It changes only by an explicit dated decision made before the result that it judges, and never after a failure in order to pass; the existing rows T1 to T10 keep their values.
- Acceptance: Envelope and boundary rows are judged on an evaluation of the source-defined curve or surface that does not use the product's tessellation, and no record states that a shape is correct because its mesh bound holds.
- Acceptance: A later change of any declared value is a dated entry with its reason, made before the implementation that it judges is committed.
- Depends on: REQ-001

### REQ-011 — The unintended overshoot is removed from the source-defined shape, along the profile and across the sections
- Requirement: The source-defined surface of the body follows its intended envelope without the unintended overshoot that C277 found, along the profile and across the sections, at the starting dimensions and at the planned edited dimensions, by documented knot placement if that stays reliable under the planned edits and otherwise by a limited, explicit tangent or shape-control option.
- Source: RH3 section 3, B — "Address both profile and across-section tangents. Use documented knot placement if it stays reliable under the planned edits. Otherwise add a limited, explicit tangent or shape-control option."
- Source: RH3 section 2 — "The curved panel's defined surface rises to about 494 mm although its highest knot is 480 mm. The report states that this follows the specified tangent rules." and "Address control of the source-defined shape. Finer tessellation alone cannot remove the unwanted wave."
- Source: RH3 section 4, step 2 — "Check both the starting dimensions and the planned edited dimensions."
- Source: PG section 11 — "The tangent rules of sections 4.1 and 4.3 overshoot next to a smooth knot or section whose neighbours lie at one height." and "The geometry is as specified and passes its checks; explicit tangents are not supported."
- Acceptance: On the body section and on the shell, the independent evaluation of the source-defined surface shows every envelope row of REQ-010 met at the starting dimensions and at each planned edited dimension of REQ-021; with RH3's pair these are a wheelbase of 2,600 mm and of 2,700 mm and an overall height of 1,450 mm and of 1,500 mm.
- Acceptance: A control shows that the check can fail: applied to a construction with the overshoot, such as C277's curved panel as it stands, it reports the departure of about 14 mm.
- Acceptance: The record states which means was chosen and why. When knot placement is used, the placement rule is documented where a model and a reviewer can read it, and the checks at the edited dimensions are the evidence that it stays reliable. When it does not stay reliable, an explicit option is added under REQ-012, limited to what the shell needs.
- Acceptance: No record presents a finer tessellation as the removal of the overshoot.
- Depends on: REQ-009, REQ-010

### REQ-012 — The existing interpolation keeps its meaning, and a new shape-control option is explicit and versioned by compatibility
- Requirement: Every existing source keeps the curve and surface that it denotes today, a new tangent or shape-control option takes effect only where a source names it, and a recorded compatibility decision states whether a version of the profile, the delivery, the sidecar or the interface changes, and why.
- Source: RH3 section 3, B — "Preserve the existing interpolation meaning, with a compatibility decision and a version change where required."
- Source: RH3 section 1, decision 3 — "**One coherent current authoring experience, with compatibility-driven contract versions.**" and "Use stages to organize delivery. Change a source, protocol, store or export version only when its compatibility contract requires it. Preserve existing meanings and defaults; do not create a complete parallel contract family automatically for each feature."
- Source: AG — "Semantic changes: explicit versioned decision, synchronized grammar/examples/diagnostics, conformance evidence. Never change expectations to pass tests."
- Acceptance: The existing specimens and the 103-part assembly, with their sources unchanged, deliver byte-identical GLB and sidecar files at the candidate and at the base revision; a difference is listed with its cause.
- Acceptance: A source that does not name the new option denotes exactly the curve and surface of sections 4.1 and 4.3 of the parametric specification. The specification states the option's meaning, limits, diagnostics and effect on the deviation bound before the implementation that it describes is committed.
- Acceptance: A dated compatibility decision names each public identifier that is added or changed with its compatibility reason, and each that is deliberately kept; no parallel family of source language, protocol, store and export is created for the option.
- Acceptance: The independent deviation checker covers a surface that uses the option, so that the 1.0 mm row is judged for it by a bound and not by samples alone.
- Acceptance: When knot placement alone is used and no option is added, the record says so, and the first acceptance line is what remains to be shown.
- Depends on: REQ-011

### REQ-013 — A genuine wheel-arch boundary exists and follows the wheel position
- Requirement: The body section and the shell contain a genuine wheel-arch boundary, made by shaped outer boundaries, coherent patches or the smallest justified extension of the representation: surface geometry is actually absent inside a defined, named boundary, and that boundary keeps its declared relationship to the wheel position.
- Source: RH3 section 3, D — "Current loft openings remove bounded parameter cells and cannot touch an outer boundary. The window specimen therefore does not establish wheel-arch feasibility."
- Source: RH3 section 3, D — "Demonstrate a genuine wheel-arch boundary using shaped outer boundaries, coherent patches, or the smallest justified extension. Include it in the shell proof and check its relationship to the wheel position. A painted dark region is insufficient. This does not automatically require Manifold: first establish whether a closed-solid Boolean is actually needed."
- Source: PG section 4.3 — "An opening touches no outer boundary: neither the first or last section, nor, for an open profile, the first or last knot."
- Acceptance: In the delivered mesh no triangle lies inside the wheel-arch boundary, the boundary's edges are free edges that lie on a named curve of the source, and the validity check accepts them as a declared boundary. A region that is only colored differently does not meet this requirement.
- Acceptance: The arch's position and size are derived in the source from the axle position and the tire's nominal diameter, so that the wheelbase edit of REQ-021 moves the arches with the axles, and the boundary row of REQ-010 for the arch is met at the starting and at the edited dimensions.
- Acceptance: The record states which of the three means was used. An extension of the representation is specified before it is implemented, is the smallest that makes the arch possible, and falls under REQ-012 and REQ-015.
- Acceptance: Whether a closed-solid Boolean is needed for the arch is established and recorded before any use of Manifold is proposed.
- Depends on: REQ-009, REQ-010

### REQ-014 — Smooth transitions, declared sharp features, symmetry and shared boundaries are checked
- Requirement: The body section and the shell keep smooth transitions where they are intended, sharp features where they are declared, symmetry about the car's centre plane, and clean shared boundaries, each shown by a check and not by appearance alone.
- Source: RH3 section 4, step 2 — "Preserve smooth transitions where intended, sharp features where declared, symmetry and clean shared boundaries."
- Source: RH3 section 4, step 4, rubric — "Smooth areas have no unintended waves or kinks; declared sharp features remain deliberate." and "No unintended cracks, overlaps or shading steps; real wheel arches and coherent shared boundaries."
- Source: PG sections 4.4, 4.5 and 6; TOL, rows T8 and T9.
- Acceptance: Along every shared boundary the two regions' delivered positions agree within the boundary row of REQ-010, with identical values where the representation shares the samples, and with no gap and no overlap. Normals across a boundary declared smooth agree within the declared angular tolerance, and normals across a declared sharp edge differ by more than it.
- Acceptance: The left and right halves of the shell are mirror images about the centre plane within the declared tolerance.
- Acceptance: Each check has a control that fails as it should, for example a boundary displaced by more than the tolerance.
- Acceptance: The checks pass at the starting dimensions and at each planned edited dimension of REQ-021.
- Depends on: REQ-009, REQ-010

### REQ-015 — Geometry stays native and restricted, and a concrete representation limit leads to a recorded revision of that decision before more detail
- Requirement: The geometry continues with the restricted native curves and surfaces behind their narrow backend boundary. Manifold is used only for a demonstrated closed-solid Boolean need, and OpenCASCADE is not added. When the restricted native representation cannot meet the selected shape, the exact missing capability is identified and the bounded decision is revised in a record before more detail is added and before the implementation is extended toward a general geometry kernel.
- Source: RH3 section 1, decision 4 — "**Continue restricted native curves and surfaces. Use Manifold only for a demonstrated closed-solid Boolean need; defer OpenCASCADE for this milestone.**" and "C277 demonstrated useful native geometry. Keep its narrow backend boundary. If the shell exposes a concrete representation limit, revise that bounded decision before extending the implementation into a general geometry kernel."
- Source: RH3 section 4, step 2 — "If a restricted native representation cannot meet the selected shape, identify the exact missing capability and revise that decision before adding more detail."
- Source: AG — "Decide runtime dependencies, architecture and limits deliberately."; DR, decision 4 — "The core stays dependency-free."
- Acceptance: `pyproject.toml` keeps `dependencies = []`, no OpenCASCADE binding is added, and no Boolean kernel and no trimming of arbitrary curves is built in this scope.
- Acceptance: Manifold is proposed only with a recorded demonstration that the shell needs a closed-solid Boolean which the native operations cannot provide. Its adoption is the owner's recorded decision with a dependency and provenance review, and it then stays an optional backend behind the existing boundary.
- Acceptance: When a subject of REQ-009 cannot be settled natively, a dated record names the exact capability that is missing, the evidence, and the options (a smaller shape, a bounded extension, an optional backend), and it is shown to the owner before more is built. A change that makes a requirement of this document unmeetable as written is a proposed revision of this document; no requirement is silently dropped or reworded.
- Depends on: REQ-009

### REQ-016 — The car's dimensions are named source parameters with explicit relationships
- Requirement: The shell takes its dimensions from the existing named design targets, which describe an original design and no production vehicle, and the relationships among them are explicit in accepted source: the overall length equals the wheelbase plus both overhangs, and the nominal tire diameter follows from the tire designation.
- Source: RH3 section 1, "Starting design parameters" — "Reuse the existing targets and dependencies. They describe an original design, not a production vehicle." and its table of parameters, reproduced under "Captured user intent".
- Source: RH3 section 1 — "Keep the relationships explicit in accepted source: overall length equals wheelbase plus both overhangs; nominal tire diameter equals `16 × 25.4 + 2 × 205 × 0.55 = 631.9 mm`. That diameter is not a measured loaded rolling diameter."
- Source: RH3 section 1, decision 2 — "**Yes. An original compact passenger car, exterior only.**"; UA — "Original proportions avoid making manufacturer-specific reconstruction the acceptance test."
- Source: EX — `examples/authoring/design-targets/targets.ok`, the class `CompactCarTargets`, whose `overall_length`, `rim_diameter` and `tire_nominal_diameter` are derived values.
- Acceptance: The shell's project uses the targets as named parameters with units at RH3's initial values: body width 1,800 mm excluding mirrors, overall height 1,450 mm, wheelbase 2,600 mm, front and rear track 1,550 mm, front and rear overhang 850 mm each, ground clearance 140 mm, and the tire 205/55 R16, with the overall length of 4,300 mm and the nominal tire diameter of 631.9 mm as derived values. No dimension of the shell that has a counterpart among them is authored as an unrelated number.
- Acceptance: Inspection through the public interface shows the overall length and the tire's nominal diameter as derived values, and a test shows each changing with an edit of one of its inputs.
- Acceptance: Every further dependency that the shell relies on, such as the axle positions from the wheelbase and the front overhang, the wheel centres from the tracks, the hub height from the tire's nominal radius, the roof from the overall height and the underside from the ground clearance, is a derived value or an expression of the source and is listed in the record of REQ-021 before the sessions.
- Acceptance: No record compares the design with a production vehicle or names one as its model, and the nominal tire diameter is nowhere described as a measured or loaded rolling diameter.
- Depends on: REQ-001

### REQ-017 — A minimal prepared project supplies discoverable components, and what the host supplied is recorded
- Requirement: The model starts from a minimal prepared project with discoverable reusable body components and named dimension parameters, and the record states what the host supplied (the starting project, the component definitions and the setup effort) apart from what the model constructed.
- Source: RH3 section 4, step 3 — "Use a minimal prepared project with discoverable reusable components and named dimension parameters. Reuse the existing wheel/tire components as proportion and clearance references."
- Source: RH3 section 3, C — "A prepared library of reusable body components is appropriate. Record the starting project, component definitions and setup effort."
- Source: RH3 section 2 — "State what reusable components the host supplies and what the model must actually construct."
- Source: SP — "creating a project stays a host command."; DR, conditions on the next study — "reusable setup effort is reported separately."
- Acceptance: The starting project is committed source whose accepted revision is recorded with its hash before the first session. It contains the component definitions, the named dimension parameters of REQ-016 and the assembly to which components are added.
- Acceptance: The model finds the components through the interface's discovery and inspection, by the structural rule that the registry states, and no class of the shell is named in the interface's code.
- Acceptance: A record lists each prepared component with its purpose, its parameters and its source location, says who prepared it and when, and states the setup effort, that is the working time spent on the starting project and its components, separately from the sessions.
- Acceptance: The report of the scope states in one place what the host supplied and what the model constructed.
- Depends on: REQ-009, REQ-016

### REQ-018 — The model assembles the shell through public tools
- Requirement: In recorded sessions an AI model discovers the prepared components, assembles the first shell from them, inspects it and revises it, working only through the public authoring tools; a complete prebuilt car instantiated as one hidden component does not meet this requirement.
- Source: RH3 section 3, C — "Require the model to discover components, assemble the shell, inspect it and revise it through public tools. A complete prebuilt car instantiated as one hidden component would establish parameter editing, but would leave the intended construction question unanswered."
- Source: RH3, "Recommended next scope" — "a dimensioned original compact-car exterior that a model constructs and changes through OntoKin's public authoring tools." and "This is the next useful product question: can the model control a recognizable car's shape while OntoKin preserves dimensions, identities and accepted source?"
- Source: DR, the decision required before expanding stage 3 — "The model can create and make meaningful localized edits without routine manual mesh surgery."
- Acceptance: The starting revision holds no assembled shell, and no prepared component contains the complete shell. The shell of the judged revision consists of more than one body component, each added by a tool call of the model through the public construction action.
- Acceptance: Every action of the model on the project is a tool call of the production adapter. The model's instructions name the task, the dimensions and the card, and do not contain the tool calls.
- Acceptance: The session records show discovery and inspection of the components before their use, at least one inspection or preview of the assembled shell, and at least one revision that the model makes after it.
- Acceptance: Between the starting revision and the judged revision no source change of the project is made outside the model's tool calls. Anything that a person or another agent adds to a session is recorded as an intervention under REQ-023, and a shell that needed a source change by hand is reported as such in the decision of REQ-034.
- Acceptance: After each accepted action a comparison that reads the stored source and artifacts directly shows that the parts which the action did not address kept their stable identities, their geometry parameters and their material values.
- Depends on: REQ-007, REQ-015, REQ-017, REQ-019, REQ-020, REQ-023

### REQ-019 — The public interface grows only by a concrete operation that the shell needs
- Requirement: The public authoring interface is extended only by a bounded operation that a concrete step of building or revising the shell needs, specified before it is implemented, and no general code editor is created.
- Source: RH3 section 3, C — "The current `instantiate` operation adds one occurrence of a placeable class already declared in the entry unit, with at most eight initial parameter values. It does not create arbitrary geometry definitions or modules; project creation remains a host operation."
- Source: RH3 section 3, C — "Extend the public interface only for a concrete operation that the shell needs. Avoid creating a general code editor as a side project."
- Source: RH3 section 1, decision 3 — "Change a source, protocol, store or export version only when its compatibility contract requires it."
- Acceptance: Each added or changed operation is recorded with the step of the shell's construction or revision that could not be done without it, and is specified in the interface's specification, with its arguments, bounds, refusals and effect on the source, before its implementation is committed.
- Acceptance: No operation accepts arbitrary source text for an arbitrary location. Creating a project and defining new geometry classes or modules stay outside the public interface unless the record shows the concrete need and the bound.
- Acceptance: An added operation keeps the service's revision check, request identity, reconciliation and at-most-once rule, is reachable through the adapter with a schema, appears in the card and the help that are generated from the registry, and has executed protocol cases with a refusal and a retry.
- Acceptance: The interface's identifier changes only when an existing argument, result field or outcome changes meaning; the decision is recorded under REQ-035 either way.
- Acceptance: When the existing operations suffice, the record says so and nothing is added.
- Depends on: REQ-001

### REQ-020 — The existing wheel and tire components stand as dimensioned references
- Requirement: The shell's project reuses the existing wheel and tire components as proportion and clearance references, placed by the named parameters, without adding wheel detail.
- Source: RH3 section 4, step 3 — "Reuse the existing wheel/tire components as proportion and clearance references."
- Source: RH3 section 1, decision 2 — "Start with the shell and dimensioned wheel references. The full static exterior later adds panels, glazing, lamps and wheels."
- Source: RH3 section 4, step 4, rubric — "Dimensions and wheel placement agree with the source."
- Acceptance: Four wheel and tire references use the existing components `Wheel` and `Tire` of `ontokin.wheel-tire-components`, and no wheel detail is added to them. Their centres follow from the wheelbase, the front overhang, the tracks and the tire's nominal radius, and the delivered positions agree with those source values within the declared tolerance.
- Acceptance: The relation between each tire and its wheel arch is checked under REQ-013, and the views of REQ-026 show the wheels in place.
- Acceptance: Whether the model places the wheel references or the starting project holds them is stated in the record of REQ-017.
- Depends on: REQ-016

### REQ-021 — Two observable edits are made, with their dependencies declared before the sessions
- Requirement: The model makes two observable edits of the shell whose expected changes and preserved properties are declared before the sessions: with RH3's pair, the wheelbase from 2,600 mm to 2,700 mm with both overhangs kept at 850 mm, and the overall height from 1,450 mm to 1,500 mm through the supported body parameter.
- Source: RH3 section 4, step 3 — "For this checkpoint, recommend two observable edits, with dependencies declared before the sessions:" and its table, reproduced under "Captured user intent".
- Source: RH3 section 4, step 3 — "These are proposed finite tasks, not existing test results. Use a different pair only if it tests the same dependency and preservation questions more clearly."
- Source: DR, "Reassessments" — "After the first body shell, examine fixed views and the highlight-line view: does the object read as a car, and can a model alter its proportions through the public tools?"
- Acceptance: A record committed before the first session lists, for each of the two edits, the parameter and its values, every value and region that is expected to change, and the properties that must stay as they are.
- Acceptance: For the wheelbase edit the record expects the overall length to become 4,400 mm and the axle positions, the wheel arches and the dependent body regions to follow the declared design, and it lists the tire dimensions, the materials and the unrelated components' identities among what is preserved.
- Acceptance: For the height edit the record expects the roof and the dependent upper-body geometry to change coherently, and it lists the wheelbase, the tire dimensions, the axle height and the unrelated lower-body properties among what is preserved.
- Acceptance: After each edit, which the model makes by tool calls of the production adapter, a comparison that reads the stored source and artifacts directly shows each expected change at its expected value and each listed property unchanged; a difference in either direction is reported as a finding.
- Acceptance: The shape, boundary and delivery checks of REQ-011, REQ-013, REQ-014 and REQ-029 pass at each edited revision.
- Acceptance: A different pair replaces RH3's only with a recorded reason that shows it tests the same dependency and preservation questions more clearly, decided before the sessions.
- Depends on: REQ-018

### REQ-022 — The sessions include a preview-driven correction, an invalid edit and a stale-revision refusal
- Requirement: The recorded sessions include a correction that the model makes from what a preview shows, an invalid edit that is refused, and an edit against a stale revision that is refused, with the accepted design preserved in both refusals.
- Source: RH3 section 4, step 3 — "Include a preview-driven correction, an invalid edit and a stale-revision refusal."
- Source: GL — "Agents must inspect named parts, edit supported parameters, reject invalid candidates without losing accepted designs, regenerate checked artifacts."
- Acceptance: A session record shows a preview request, the delivery of the preview to the model as an image, and a following accepted edit whose reason the model states in its own words and which refers to what the preview shows; the model's instructions do not supply that edit.
- Acceptance: A session record shows an invalid edit refused with a diagnostic that says what is wrong, what the model did next, and that its next valid edit was accepted.
- Acceptance: A session record shows an edit against a revision that is no longer accepted refused with the current accepted revision named, and what the model did next.
- Acceptance: After each of the two refusals a comparison of the stored accepted source and artifacts with their state before shows no change, and the account says how each situation arose: by the model's own action, by its instructions, or by a second client that changed the store.
- Depends on: REQ-018

### REQ-023 — The owner names and authorizes the model, and the sessions are recorded as engineering evidence
- Requirement: Which model performs the sessions, through which client, with which settings and at whose cost is the owner's recorded choice, made before the first model session of this scope, and every session is recorded with its model, the settings that the client exposes, its starting revision, its tool calls, the accepted revisions, its failures and its interventions, as engineering evidence and not as a comparative benchmark.
- Source: RH3 section 4, step 3 — "Record the model, settings exposed by the client, starting revision, tool calls, accepted revisions, failures and interventions."
- Source: RH3 section 2 — "These are bounded engineering results, mainly from one model and one host. They establish neither general authoring advantage nor complete destination support."
- Source: OD277 — the authorization of C277 covered "at most 8 sessions, each capped at 900 s and 40 tool calls" of that scope; T277, REQ-024 — "Which model performs the exercise, through which client, with which settings and at whose cost is the owner's recorded choice, made before the first model session of this scope"; AG — "Do not wait for hosted CI, retry blocked jobs or enable paid execution."
- Acceptance: A record made before the first session names the model, the client and its version, the settings that the client exposes, how a session is started, what a session can see besides the interface, and the owner's authorization with its date and its ceiling.
- Acceptance: The account of the sessions reproduces the instructions, names each session's starting revision and every accepted revision, lists every intervention with its reason, and gives for each tool call its name, the bytes of its result and its duration, and every failure, refusal and repeated call with what the model did next.
- Acceptance: The committed account contains no account identifier, no email address and no home-directory path; the raw session records stay outside Git under REQ-040.
- Acceptance: The account names the model, the number of sessions and the objects, and says that it supports no statement about other models, other objects or an advantage over another workflow.
- Acceptance: Tests of the adapter with a scripted client need no such authorization and are never counted as model sessions.
- Depends on: REQ-001

### REQ-024 — A small non-car check on the existing instrument housing guards against specialization
- Requirement: A small check on the existing instrument housing, through the same public authoring tools at the scope's candidate, shows that the shared tools have not been specialized to the car; it is a regression and generalization check and does not complete stage 3's later comparison-readiness gate.
- Source: RH3 section 4, step 3 — "Run a small non-car check using the existing instrument housing to catch accidental specialization of shared authoring tools. This is a regression/generalization check; it does not complete Stage 3's later comparison-readiness gate."
- Source: R277 — "The instrument housing is the non-car generalization case of this capability family, built from the same operations as the car specimens and edited through the same interface and card. It is to be reused in later stages."
- Acceptance: On `examples/authoring/instrument-housing`, with its source unchanged, the candidate's interface discovers and inspects the housing, accepts an edit of one dimension, delivers a fresh GLB and sidecar that pass the housing's existing checks, and renders its preview. Every operation that this scope adds or changes is exercised on the housing where it applies, or the record says why it does not apply.
- Acceptance: A search of the product code finds no name of the car's classes, components or parameters in `ontokin/`, and the housing's delivered bytes for its unchanged source equal those of the base revision.
- Acceptance: The record says who drove the check, a model session under REQ-023 or a scripted client, and states that the check is not the non-car task of the direction's resume condition.
- Depends on: REQ-019

### REQ-025 — The engineering measures of the loop and of the shell are recorded
- Requirement: The scope measures and records edit-to-preview latency, response size, tool round trips, ordinary operations and tessellation cost for the shell's sessions, and the number of distinct geometry recipes of the actual shell.
- Source: RH3 section 4, step 3 — "Measure edit-to-preview latency, response size, tool round trips, ordinary operations and tessellation cost. Measure the actual shell's distinct geometry recipes; the repeated recipes in the 103-part fixture do not establish a general scale limit."
- Source: R277, "Findings carried into stage 3 and later" — "a scene of many distinct curved recipes can pass the budget; stage 3 should measure its exterior against it."
- Acceptance: The report gives, for the shell's sessions on the named host: the time from an accepted edit to its delivered preview; the bytes of each kind of tool result against the interface's declared bounds; the number of tool round trips for the construction and for each of the two edits; and the counted ordinary operations and tessellation units of an edit, of a construction action and of a delivery, each against its ceiling or limit.
- Acceptance: The report gives the number of distinct geometry recipes in the judged shell, its numbers of parts and triangles, and its tessellation units, memory estimate and GLB size against the budget's limits.
- Acceptance: The measures are labelled as engineering measurements on one host with one model and are not presented as a general scale limit, a benchmark or an advantage.
- Depends on: REQ-021

### REQ-026 — Fixed views and an actual highlight-line view are delivered, bound to the accepted revision and its artifact
- Requirement: The judged shell is delivered in the fixed front, side, rear and three-quarter views and in an actual highlight-line view, in which regular reflected lines make unwanted surface waviness visible, each bound to the same accepted revision and the same artifact.
- Source: RH3 section 4, step 4 — "Deliver the fixed front, side, rear and three-quarter views **and an actual highlight-line view**. Regular reflected lines in that diagnostic view make unwanted surface waviness visible. The current public preview contract documents four studio views, so implement or expose the smallest suitable diagnostic path and bind its output to the same accepted revision and artifact."
- Source: DR, "Reassessments" — "After the first body shell, examine fixed views and the highlight-line view: does the object read as a car, and can a model alter its proportions through the public tools?"
- Source: SP, "The render request" — "Each image is bound to its source revision, the GLB's hash, the camera setup, the renderer's version and hash and the settings; a preview of an earlier revision is reported `stale` once a later edit is accepted."
- Acceptance: The four fixed views of the judged revision are rendered by the existing preview path from the delivered GLB.
- Acceptance: A highlight-line view of the same GLB exists in which a regular pattern of lines is reflected by the body's surface, rendered from committed settings by the smallest path that suits. Its binding record names the source revision, the GLB's SHA-256, the camera and pattern settings, and the renderer's version and hash, and the view is reported stale once a later revision is accepted.
- Acceptance: A control shows that the view reveals waviness: the same view of a surface with a known unintended wave, such as C277's curved panel with its overshoot, shows the disturbance in the lines.
- Acceptance: The path is specified before it is implemented, accepts no script, path or renderer argument from a client, and registers no image for a failed or timed-out render. When it becomes part of the public preview contract, REQ-019 and REQ-035 apply.
- Acceptance: The views are previews for inspection and are reported as such, not as a destination qualification.
- Depends on: REQ-018

### REQ-027 — Judged before-and-after pairs share their camera framing
- Requirement: Each before-and-after pair of views that is judged uses a common camera framing, and when automatic reframing occurs it is disclosed and a comparable pair is rendered.
- Source: RH3 section 4, step 4 — "Use common camera framing for judged before/after pairs. If automatic reframing occurs, disclose it and render a comparable pair."
- Source: SP, "Framing" — "When it does not fit, the image frames the whole object afresh, the result says `framing: changed` with a `framing_reason`, and the new framing is stored."
- Acceptance: For each of the two edits of REQ-021 the report shows the views before and after under one framing, and each image's binding record names its framing.
- Acceptance: Where the preview reports a changed framing between the two revisions, the report says so with the reason, and a pair is rendered in which both revisions use the same framing.
- Acceptance: The highlight-line view follows the same rule for its pairs.
- Depends on: REQ-021, REQ-026

### REQ-028 — The rubric is declared beforehand and applied check by check
- Requirement: RH3's rubric of six checks (proportions and recognition, surface quality, boundaries and openings, model control, geometry and delivery, destination evidence) is declared before the judged views and results exist and is applied to the shell check by check, with the evidence of each.
- Source: RH3 section 4, step 4 — "Declare and apply this short rubric:" and its table, reproduced under "Captured user intent".
- Source: RH3 section 4, step 4 — "A pleasing image alone cannot establish editable source, preserved identity or correct dimensions."
- Source: DR, conditions on the next study — "visual judgments need a stated rubric and controlled views"
- Acceptance: The rubric, with RH3's six checks and their passing evidence, is committed in the scope's records before the first recorded shell session. A criterion that the scope adds to make a check observable is committed with it, and none is added, removed or loosened after the views exist.
- Acceptance: The decision record of REQ-034 gives for each of the six checks a verdict of pass or fail with the evidence that it rests on: the named views for the visual judgments, and the records of REQ-011 to REQ-014, REQ-020, REQ-021, REQ-029 and REQ-030 for the others.
- Acceptance: No visual judgment is reported as passed by a numerical tolerance, and no numerical check as passed by an image.
- Depends on: REQ-021, REQ-026, REQ-029, REQ-030

### REQ-029 — A fresh GLB and semantic sidecar match the accepted source and pass their checks
- Requirement: A fresh GLB and semantic sidecar of the judged shell match the accepted source, and the mesh, normal, unit, identity and deviation checks that apply to them pass.
- Source: RH3 section 4, step 4, rubric — "Fresh GLB and semantic sidecar match the accepted source; relevant mesh, normal, unit, identity and deviation checks pass."
- Source: PG sections 5 to 9; SP — the import check and the normal check of the render path; TOL, rows T1 to T10.
- Source: AG, check table, "Exporter/viewer" — "Fresh source-to-GLB builds, independent Khronos/Three.js checks, visual inspection"
- Acceptance: The GLB and the sidecar are delivered fresh from the judged accepted revision through the public interface; the sidecar names that revision and the GLB's SHA-256, and a repeated delivery gives the same bytes.
- Acceptance: The independent deviation checker gives a bound of at most 1.0 mm for every region of the shell; the independent GLB checker passes validity by declared kind, winding, and free edges on declared boundaries only; the normal checks pass at their declared tolerances; and the Khronos validator reports no error.
- Acceptance: Units and frames: the overall length, body width, overall height, ground clearance, wheelbase and tracks, measured on the delivered positions in metres, agree with the accepted source's values within the declared tolerances.
- Acceptance: Identity: every part of the shell and every named boundary carries its source identity in the GLB and the sidecar, and a change of tessellation quality changes none of them.
- Acceptance: The same checks pass at the two edited revisions of REQ-021.
- Depends on: REQ-018

### REQ-030 — Destination evidence is taken in order: Blender, the web glTF view, then Unreal through C278's route
- Requirement: The actual shell artifact is checked in Blender first and in the web glTF view second, and is then imported into the installed Unreal Engine 5.8.4 editor through the route that C278 established, with its dimensions, orientation, identity and supported material factors inspected, without repeating the feasibility trial.
- Source: RH3 section 4, step 4 — "Use Blender first, the web glTF view second, and Unreal third, consistent with the direction."
- Source: RH3 section 4, step 4, rubric — "The actual shell is checked in Blender and the web viewer, then imported through C278's route with dimensions, orientation, identity and supported material factors inspected."
- Source: RH3 section 5 — "The fresh shell import in Step 4 applies the established route to the new artifact; it does not repeat the full feasibility trial."; RH3 section 2 — "Static authoring can proceed. Check the actual shell artifact through that route when it exists."
- Source: R278, "What later stages can rely on" — "the import route, the declared conversion confirmed by measurement and by the shipped source, material base color, metallic and roughness factors unchanged, and the identity lookup"; UB — the route, the conversion table and the identity tagging.
- Acceptance: Blender 5.2.5: the import check of the render path passes for the shell's GLB, for positions and normals at their declared tolerances, and the views of REQ-026 are rendered from it.
- Acceptance: Web: the shell's GLB loads in the repository's offline Three.js viewer and passes the existing independent web checks, and the differences from the Blender views that a reviewer can see are reported.
- Acceptance: Unreal: the same GLB bytes are imported by C278's Interchange route into the installed editor, whose pin is recorded in the run. The record gives the measured extents of the shell against the source's dimensions under the declared conversion, the orientation with a control that fails for the mirrored conversion, the lookup of every part's identity, and the base color, metallic and roughness factors of each material instance against the source's.
- Acceptance: What the route does with features of the parametric delivery that C278 did not test, such as curved meshes with their normals and the double-sided materials of open surfaces, is reported as observed. A difference is a finding of the destination check and no reason to alter the source.
- Acceptance: The Unreal run uses the launch form that C278 found to exit cleanly, keeps its outputs outside the checkout under REQ-040, and runs neither a physics case nor a capture.
- Acceptance: A failure in any of the three is recorded under the destination check of the rubric with its exact cause, and a blocker that only the owner can remove is reported once.
- Depends on: REQ-029

### REQ-031 — The checkpoint uses existing opaque paint or neutral clay
- Requirement: The shell is shown in existing opaque paint or neutral clay, and no transparency, clearcoat or other unsupported material feature is used or qualified in this scope.
- Source: RH3 section 4, step 4 — "Use existing opaque paint or neutral clay for this checkpoint. Transparency, clearcoat and other unsupported material features need their own later qualification."
- Source: PG section 11 — "Not supported: Boolean operations of solids, trimming by arbitrary curves, closed thin solids, textures, normal maps, clearcoat, transparency, authored motion in delivery, revolutions that reach the axis, and a profile point outside 8 m."
- Acceptance: Every material of the shell is one of the profile's existing three-factor opaque materials, with base color, metallic and roughness and an alpha of 1; a neutral clay is such a material with its factors stated.
- Acceptance: No glazing, no lamp lens, no texture and no normal map is delivered, and no record describes the shell's appearance as a material qualification.
- Depends on: None.

### REQ-032 — The Unreal result is carried forward unchanged, and no physics work enters this scope
- Requirement: The scope retains the installed, tested Unreal Engine 5.8.4 build without a patch change or a repeated installation, treats C278's import result as bounded to what it tested, preserves the physics no-go at a 1/60-second step without substeps, and takes on no physics qualification and no semantic decision about physical values.
- Source: RH3 section 1, decision 1 — "**Yes. Keep the installed, tested Unreal Engine 5.8.4 pin.**" and "The early trial is complete. Reuse its measured import route. Its physics no-go remains in force at the declared settings. No patch change or repeated installation is warranted by this review."
- Source: RH3 section 5 — "Retain the tested 5.8.4 build. C278's import result concerns its calibration objects, declared conversion, identity lookup and tested opaque material factors. It does not qualify the curved car, glass, textures, animation import or complete Unreal support."
- Source: RH3 section 5 — "For physics, preserve the original finding: **no-go at a 1/60-second step without substeps**."; RH3 section 2 — "Keep the physics no-go at those tested settings. A diagnostic pass is a candidate setting for later qualification."
- Source: RH3 section 5 — "A later physics scope should prospectively declare and qualify its timestep, substeps, collision proxies and physical parameters, then test one wheel and axle before the full mechanism. C278 supplied some physical values through separate trial declarations; carrying those values in OntoKin's source and delivery contract needs its own semantic decision. Do not absorb that work into the static-shell scope."
- Source: RH3 section 3, E — "The full vehicle simulation needs a car. An isolated wheel-and-axle qualification does not; the direction explicitly puts it before the complete mechanism." and "Keep static-shell authoring as the immediate priority because its usability and shape remain unresolved. Schedule the isolated mechanism later as a separate bounded qualification, with declared physics settings."
- Acceptance: The editor that REQ-030 uses has the SHA-256 of C278's dependency record. Nothing is installed, updated or reinstalled for Unreal in this scope, and a need for other software is reported as a specific technical blocker.
- Acceptance: No record of the scope says that Unreal supports the car, glass, textures or animation import, or that Unreal is a supported destination; the shell's import is reported as one application of C278's route to one new artifact.
- Acceptance: No record alters or reinterprets C278's finding or adopts the eight-substep diagnostic as a setting. No simulation, capture, wheel, axle or vehicle case is run, and no mass, inertia, collision proxy, damping, physics step or other physical value is added to OntoKin's source, sidecar or delivery contract.
- Acceptance: Where the scope's records speak of the isolated wheel-and-axle qualification, they give RH3's reason for its place: static-shell authoring comes first because its usability and shape are unresolved, and the qualification is later, separate, bounded work with declared physics settings that precedes the complete mechanism. No record says that it needs a car.
- Depends on: None.

### REQ-033 — An independent reviewer inspects the exact checkpoint candidate
- Requirement: An actual separate reviewer inspects the exact candidate of the checkpoint against this document's requirements and the declared rubric, its mandatory findings are resolved, and the affected changes are reviewed again.
- Source: RH3 section 4, step 4 — "Use independent review for the checkpoint. A pleasing image alone cannot establish editable source, preserved identity or correct dimensions."
- Source: WF, PROTOCOL section 5 — "Required independent review: reviewer identity, inspected candidate, acceptance criteria. Resolve mandatory findings; re-review affected changes; self-review cannot close this gate."; WF, ROLE — "Independence requires an actual separate worker inspecting the candidate."
- Acceptance: The review record names the reviewer, the inspected commit and a verdict for each requirement of this document that is due, and a verdict of the reviewer's own for each of the six rubric checks, formed from the views and the evidence.
- Acceptance: The reviewer builds the shell's GLB from the accepted source itself, runs the shape, boundary and delivery checks of REQ-011, REQ-013, REQ-014 and REQ-029, compares the session records with the account of REQ-023, and views the fixed views and the highlight-line view.
- Acceptance: Every mandatory finding is closed by a change or by the owner's recorded decision, the changed parts are reviewed again, and a self-review does not close this requirement.
- Acceptance: The review of the repair's pull request under REQ-007 is a separate review of that candidate.
- Depends on: REQ-028

### REQ-034 — The scope ends with one explicit first-shell result
- Requirement: The scope ends with exactly one recorded result of the first-shell decision: the shell gate passes, the shell gate fails, or the box is exhausted, each with the consequence that RH3 states, and a pass is not reported as the pass of stage 3.
- Source: RH3 section 6 — "End with one explicit result:", with "**Shell gate passes:** preserve the source, sessions, views, checks and independent review; identify the next bounded increment for panels, glazing, lamps and wheel detail.", "**Shell gate fails:** name whether shape control, public construction, preservation, performance or delivery failed; choose a bounded correction or a reduced demonstration before detailing." and "**The box is exhausted:** retain the inspectable result and exact remaining gate. Reduce scope or record a revised technical decision instead of extending an infrastructure task indefinitely."
- Source: RH3 section 6 — "A first-shell pass is **not** the full Stage 3 pass. Formal comparison planning resumes after the full static exterior, at least two meaningful preserving edits and a non-car task through a stable interface, as the adopted direction requires."
- Source: DR, "Reassessments" — "If these fail, fix the authoring abstractions or reduce the demonstration before adding more surface detail."
- Acceptance: A dated decision record states one of the three results and gives the verdict and the evidence of each of the six rubric checks. The gate passes only when all six pass and the independent review of REQ-033 has accepted the candidate.
- Acceptance: On a pass, the source, the session records, the views, the checks and the review are preserved under REQ-040, and the record identifies the next bounded increment toward panels, glazing, lamps and wheel detail as a proposal.
- Acceptance: On a fail, the record names which of shape control, public construction, preservation, performance or delivery failed, with the failed rubric check and requirement, and names the bounded correction or the reduced demonstration that it recommends; no detailing starts.
- Acceptance: When the box is exhausted first, the inspectable result reached so far is committed and preserved, the exact remaining gate is named by requirement, the owner is told in plain words, and the scope is reduced or a revised technical decision is recorded; the same infrastructure task is not simply continued.
- Acceptance: In each case what follows is the owner's selection with its own requirements, and STATUS, CURRENT and the report say that the full static exterior, stage 3's pass and the reassessment of comparison readiness are not reached.
- Depends on: REQ-028, REQ-033

### REQ-035 — GOAL's invariants and the ceilings hold, and contracts are versioned by compatibility
- Requirement: Throughout the scope the accepted source stays authoritative, identities, units, frames and revision safety hold for the shell and for every changed operation, the ordinary ceilings and the limits of the tessellation budget stay as they are, existing meanings and defaults are preserved, and a source, protocol, store or export version changes only when its compatibility contract requires it.
- Source: RH3 section 1, decision 3 — "Use stages to organize delivery. Change a source, protocol, store or export version only when its compatibility contract requires it. Preserve existing meanings and defaults; do not create a complete parallel contract family automatically for each feature."
- Source: RH3, "Recommended next scope" — "can the model control a recognizable car's shape while OntoKin preserves dimensions, identities and accepted source?"
- Source: GL — "Accepted source, identities, units, revision safety, explicit loss, bounded execution and historical evidence remain authoritative." and "Failed edits preserve accepted source/artifacts; failed evaluation cannot validate later state."
- Acceptance: Every public identifier that the scope adds or changes (a profile, a delivery contract, a sidecar version, an interface version, a diagnostic code) is listed with its compatibility reason, and each identifier that is kept after a change of behavior is listed with the reason that a client of the existing version keeps working.
- Acceptance: The command line's default and every historical route's default are unchanged, and no existing source acquires a new meaning.
- Acceptance: No ordinary ceiling is raised and no limit of the tessellation budget is changed; a need to change one is recorded as a finding and is the owner's decision.
- Acceptance: A failed, refused or cancelled request of any operation that the scope adds or changes leaves the accepted revision and its artifacts with their bytes and registers no artifact.
- Acceptance: No identity of the shell depends on a vertex or triangle index.
- Depends on: None.

### REQ-036 — The checks that the changed scope requires are run, and main's known failures are classified
- Requirement: The established tests are retained, the checks that AGENTS names for the code and records actually changed are run fresh on the owner's prepared environment, and a required check that also fails on main is classified by the same-host baseline rule.
- Source: RH3 section 4, step 1 — "Use the repository's required verification for the affected shared code. Compare known baseline failures with current main on the same host, as AGENTS requires; unchanged baseline failures are not a reason to block this work."
- Source: AG — "A failure, error or skip that main shows too, with the same test ID and reason, is a known baseline: record it and merge. Only a new or worsened failure blocks." and "When checking would cost far more than the change it checks, tell the owner plainly before going on."
- Source: ENG-009 — "For changes to shared language, construction, numerical, Agent or delivery machinery, use the complete inherited regression cohort."
- Acceptance: `tools/check_local.py` is run through `.venv/bin/python` with its output outside the checkout. For the repair of shared Agent code, the unit suite, the conformance command and the complete inherited regression cohort are run, and whether the Agent/0.5 check of AGENTS's table applies is decided from the files actually changed and recorded with its reason. For geometry and delivery changes, fresh source-to-GLB builds with the independent Khronos and Three.js checks and a visual inspection are made. For the interface, protocol cases with failure and retry are executed. For documentation, the documentation verifier is run; for workflow records, `tools/chat_workflow.py check`.
- Acceptance: No established test is removed, skipped or weakened, and no expectation file changes in order to pass.
- Acceptance: Where a required check also fails on main, the branch's run is compared with main's run on the same host by test ID and reason, both results are kept, and only a new or worsened failure blocks. Fixing main's known failures is no part of this scope.
- Acceptance: Each check's record names the revision, the interpreter, the command, the result and what was not run, and a check that was not run is reported as not run.
- Acceptance: A check or gate that would cost far more than the change it checks is reported to the owner in plain words before it is run.
- Depends on: None.

### REQ-037 — Reviewed work is integrated under the lease, and the closing records name the result and the next unmet gate
- Requirement: Each reviewed candidate of the scope is integrated into main under the repository's lease and expected-head procedure with its branch resolved, and the closing records name the result, its limits and the next unmet gate.
- Source: RH3, "Review limits" — "Before implementation, reconcile live main and local work with this reviewed revision, then use the existing local workflow for the bounded scope."
- Source: WF, PROTOCOL section 7 — "Integration order: review against current main; resolve dependencies/conflicts; conditional nonforce update or protected expected-head PR merge; read back actual merge commit/tree; applicable resulting-main checks."
- Acceptance: Each integration record names the base, the candidate and the merge commit, the lease's acquisition and release, the checks on the resulting main and their results, and the observed disposition of the branch and the worktree.
- Acceptance: The repair's pull request and the checkpoint's candidate are integrated separately, each reported as what it is, as integrated development and not as a release.
- Acceptance: STATUS and CURRENT name the first-shell result, its limits and the next unmet gate, name the full static exterior as not reached, and name what follows as needing its own requirements and the owner's selection.
- Acceptance: The closing report says for each requirement of this document whether it is met, with its evidence, and names every requirement that is not met.
- Depends on: REQ-033, REQ-036

### REQ-038 — Current summaries are refreshed and issue #296 is reconciled, as routine closeout
- Requirement: As routine closeout, the current navigation and summaries that still describe geometry and the Unreal trial as not started are refreshed to the recorded results, CURRENT's boundary text is brought up to C278's result, and C276's issue #296 is reconciled against its completion record, without any of this becoming a prerequisite of the car work.
- Source: RH3 section 6 — "Refresh current navigation and summaries as routine closeout. README still calls geometry and the Unreal trial “not started”; CURRENT's older boundary text also predates C278's result. Update those current summaries and reconcile C276 issue #296 against its completion record. Preserve historical reports and failed evidence."
- Source: RH3 section 2 — "There is no recorded active implementation to displace. Reconcile that old issue as routine closeout, without making it a car-development prerequisite."
- Source: RM — "Later stages (bounded curved geometry, an original car exterior as the demonstration, a qualified material subset, short authored motion and an Unreal Engine trial) are planned and **not started**; none of them is available."; CUR, the boundary for C277 — "no installation, trial or geometry result exists from it."
- Acceptance: README's summary of the current status states stage 2 and the Unreal trial as the records give them, as integrated development with their limits, with the import go and the physics no-go at the declared settings, and claims nothing beyond those records. The first body shell is described only once its result exists.
- Acceptance: CURRENT's boundaries state C278's result within its limits and no longer say that no result exists from it. The integrator makes the edit under the lease, and the workflow check and the documentation verifier pass.
- Acceptance: Issue #296 is compared with C276's completion record. When the record shows its gates passed, the issue is closed with a comment that cites the record; otherwise it stays open and the scope's records name the exact unmet gate.
- Acceptance: No historical report, frozen evidence file or failed result is rewritten for this, and no step of REQ-004 to REQ-034 waits for it.
- Depends on: REQ-001

### REQ-039 — Results are described within their limits
- Requirement: Every record and document of the scope describes its results within their limits and claims no advantage over another workflow, no release, no destination support, no universal accuracy or scale limit, and no completion of stage 3.
- Source: RH3 section 2 — "These are bounded engineering results, mainly from one model and one host. They establish neither general authoring advantage nor complete destination support."
- Source: RH3 section 6 — "A first-shell pass is **not** the full Stage 3 pass."; RH3 section 4, step 3 — "the repeated recipes in the 103-part fixture do not establish a general scale limit."
- Source: AG — "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."; GL — "No comparative advantage is claimed."
- Acceptance: The report states its limits in one place: an experimental capability as integrated development; one host; the named model and number of sessions; one shell and one body section; renders as previews; one application of C278's import route; and 1.0 mm, the box and the declared tolerances as engineering targets.
- Acceptance: No text of the scope says that OntoKin is better than another workflow, that a comparison was run, that the geometry is exact, that Unreal or another destination is supported, that the car's exterior is complete, or that stage 3 has passed.
- Depends on: None.

### REQ-040 — Failures stay visible, evidence is preserved, and generated outputs stay outside the checkout
- Requirement: Every failure, timeout, refusal, interruption and unknown outcome of the scope is kept and reported; historical reports, failed evidence and the historical trial inputs and results stay unchanged; and generated GLBs, renders, engine outputs and raw session records are kept outside the checkout with committed manifests and with durable copies of what cannot be regenerated.
- Source: RH3 section 6 — "Preserve historical reports and failed evidence." and "Keep the historical trial inputs and results unchanged; a resumed study needs a new admission."
- Source: RH3 section 6 — "**Shell gate passes:** preserve the source, sessions, views, checks and independent review; identify the next bounded increment for panels, glazing, lamps and wheel detail."
- Source: AG — "Expose unsupported behavior, loss, failure, stale results."; WF, PROTOCOL section 5 — "Distinguish passed/failed/not-run; preserve failures/interruptions."; WF, PROTOCOL section 8 — "an ignored directory on one disk is no backup."
- Acceptance: The report lists every failed or interrupted run of a check, a delivery, a render, an import and a model session with its cause or with the words "cause unknown". A failed model session stays in the account, and a failed run's outputs are kept.
- Acceptance: A comparison with the base revision shows the records of C253 to C278 under `docs/engineering/` with unchanged bytes; an added link or note that points to this scope's records is the only change permitted in them, and no attempt of the frozen comparison is started.
- Acceptance: No GLB, image, engine output or raw session record that the scope produces is tracked, apart from a small fixture that a committed test reads. A committed manifest lists each output with its size, its SHA-256, its source revision and the command that produced it.
- Acceptance: One documented command, run in a fresh checkout of the final revision with the pinned Blender present, regenerates the GLBs, sidecars and views of the body section and of the shell's judged revision from accepted source, and the report says which outputs match byte for byte.
- Acceptance: The raw session records, which cannot be regenerated, exist in a second copy on another disk; the manifest gives a label for each place and one hash, and the report names the exact pin of every tool that it used.
- Depends on: None.

### REQ-041 — Deferred work is not started, and changes stay focused
- Requirement: Nothing beyond the first-shell checkpoint is started in this scope: no detailed panels, glazing, lamps or wheel detail, no interior, engine bay, opening panels or vehicle simulator, no repair of the animated `rack-100` export, no general test cleanup, no wheel-and-axle or other physics qualification, and no planning of a formal comparison.
- Source: RH3, "Recommended next scope" — "Stop at the first-shell decision; a pass identifies the next exterior increment, not completion of Stage 3."
- Source: RH3 section 1, decision 2 — "Start with the shell and dimensioned wheel references. The full static exterior later adds panels, glazing, lamps and wheels. Interior, engine bay, opening panels and a complete vehicle simulator stay deferred."
- Source: RH3 section 6 — "Defer the animated `rack-100` export repair to the scope that selects authored motion, closing it before Stage 4 accepts motion delivery. Keep general test cleanup separate; apply the established same-host baseline policy."
- Source: RH3 section 6 — "Formal comparison planning resumes after the full static exterior, at least two meaningful preserving edits and a non-car task through a stable interface, as the adopted direction requires. Keep the historical trial inputs and results unchanged; a resumed study needs a new admission."
- Acceptance: The scope's branches add no glazing, lamp, panel split, wheel detail, interior, authored motion or engine simulation, and change neither the animated rack's exporter nor a test in order to clean up a known failure of main.
- Acceptance: Every changed file of the scope's branches serves a requirement of this document, and the report lists the shared code that changed with the tests that cover it.
- Acceptance: The closing records keep the animated `rack-100` export as an owned limitation of the scope that selects authored motion, to close before stage 4 accepts motion delivery, and state the direction's resume condition for comparison planning as not reached.
- Depends on: None.

## Decisions

- D01 — One document for one scope. RH3 recommends one bounded scope with the repair as "its own reviewed pull request within this bounded scope", and it sends the repair into a scope of its own only under the conditions of REQ-008. This capture therefore made one document, where the capture of 2026-11-30 made two for the two scopes of RH2.
- D02 — RH3 is a recommendation that the owner supplied. Its statements are captured as requirements because the owner made RH3 the subject of this document. They are settled by the owner's approval of this document, not by this capture. RH3 says of itself that it comes "from a read-only review" and that "No product tests, model sessions, renders or Unreal experiments were rerun in this review". Each checkable statement was compared with the repository and with live GitHub; the table "RH3's statements checked at capture" gives the result. None was contradicted, and nine facts that RH3 does not mention were added.
- D03 — No selection is recorded. LR2 asked the owner whether requirements should be drafted or the repair done alone first; the owner then supplied RH3 to this capture, and RH3 keeps the repair inside the first-shell scope. That is a request for requirements. CUR says that the next action awaits the owner's direction, and LOCAL-START-HERE tells a session with no selected scope to report the state and ask. The selection is therefore a separate act of the owner (REQ-001), as it was for C276, C277 and C278. RH3's instruction not to ask again concerns the four decisions; REQ-002 keeps it. It does not concern the selection of a scope, which RH3 leaves to "the existing local workflow".
- D04 — Who decided what. The four answers are adopted in DR and reaffirmed in UA, which is the repository's dated record of them. RH3 reports that the owner accepts Unreal 5.8.x "in the present conversation" and delegates decisions 2 to 4; that conversation is the one that produced RH3, which this capture could not read, so the statement is recorded as RH3's report. RH3's table restates the boundaries in the light of C277 and C278. RH3 asks for no new repository record, and none is required: the task's requirements carry the table and cite this document (REQ-002).
- D05 — The tolerances: what RH3 gives and what the scope declares. RH3 retains one number, 1.0 mm for mesh approximation. It asks that "measurable envelope and boundary tolerances for the selected shape" be declared separately and not chosen "after seeing the result", and it gives no value for them. The scope declares them before the geometry that they judge (REQ-010), as stage 2 declared its own. None of these is an unsettled requirement: RH3 asks that they be declared and says when. The existing rows T1 to T10 keep their values.
- D06 — What "the model builds it" means in this document. RH3 accepts a prepared library and rejects "A complete prebuilt car instantiated as one hidden component". REQ-018 makes that observable: the starting revision holds no assembled shell, no prepared component contains the complete shell, and the judged shell consists of more than one body component, each added by the model's own tool call. How the body is divided into components is left to planning.
- D07 — The two edits. RH3 proposes the wheelbase and the height edit and allows another pair "only if it tests the same dependency and preservation questions more clearly". REQ-021 writes RH3's pair as the one that applies and keeps RH3's condition for a replacement; REQ-011 names the dimensions that follow from the pair.
- D08 — The highlight-line path. RH3 asks to "implement or expose the smallest suitable diagnostic path". Whether the view is a diagnostic of the host or a part of the public preview operation is left to planning; either meets REQ-026 when its output is bound to the accepted revision and the artifact. RH3 does not ask that the model itself receives the highlight-line view.
- D09 — Who drives the non-car check. RH3 does not say whether a model or a scripted client runs the check on the instrument housing. Its stated purpose, catching "accidental specialization of shared authoring tools", is served by either, so the plan chooses and the record names the driver (REQ-024).
- D10 — Order and the split. RH3 keeps the order of the four steps; REQ-003 names the three precedences that bind, and what else runs beside what is left to planning under PROTOCOL's rules for parallel work. RH3 says to split the repair out under three conditions and to integrate it "before the recorded shell sessions" otherwise; it does not say whether the shell sessions wait for a repair that was split out. REQ-008 leaves that to the owner's recorded decision if the case arises and keeps step 2 moving. Sessions that went ahead without the repair would change REQ-003 and REQ-007 as written, which is a revision of this document.
- D11 — Who judges the gate. RH3 asks to "Declare and apply" the rubric and to "Use independent review for the checkpoint"; it names no judge. In this document the Director applies the rubric with its evidence, an independent reviewer forms verdicts of its own (REQ-033), and the gate passes only when all six checks pass and the review has accepted the candidate (REQ-034). RH3's words "identify the next bounded increment" and "choose a bounded correction or a reduced demonstration" are captured as a recommendation in the decision record, because DR gives the selection of every following scope to the owner.
- D12 — The decisions that the scope needs from the owner, and where each is recorded: the selection of the scope (REQ-001), and the model, its client, its settings and its authorization (REQ-023). Only if they arise: what the shell sessions do when the repair is split out (REQ-008); Manifold on a demonstrated closed-solid Boolean need (REQ-015); a revision of this document when a requirement becomes unmeetable as written (REQ-015); a change of a ceiling or of a budget limit (REQ-035); what follows a failed gate or an exhausted box (REQ-034); a mandatory review finding closed by decision and not by a change (REQ-007, REQ-033); and the place of the second copy of the raw session records, where the owner's earlier answer for C277 and C278 is not confirmed for this scope (REQ-040). This document records none of them. The four decisions are not among them: RH3 settles them, and REQ-002 keeps them settled.
- D13 — Acceptance lines that go beyond the words of a source only make a sourced requirement observable; they add no new outcome. Examples are the measurement before and after the repair on the same fixture and the rule that nothing still performed goes uncounted (REQ-004), the listing of transaction boundaries (REQ-005), the design note (REQ-006), the controls of REQ-011, REQ-014 and REQ-026, the search for the car's names in the product code (REQ-024), the regeneration command and the second copy of the raw session records (REQ-040), which follow stage 2's requirements and PROTOCOL section 8.
- D14 — How RH3's parts map to this document's requirements:

| Source | This document |
| --- | --- |
| RH3, "Recommended next scope" | REQ-003, REQ-007, REQ-018, REQ-034, REQ-041 |
| RH3 section 1: the four decisions as resolved | REQ-002 |
| RH3 section 1, decision 1 | REQ-030, REQ-032 |
| RH3 section 1, decision 2 and the design parameters | REQ-016, REQ-020, REQ-041 |
| RH3 section 1, decision 3 | REQ-012, REQ-019, REQ-035 |
| RH3 section 1, decision 4 | REQ-013, REQ-015 |
| RH3 section 2, rows 1 and 2 | REQ-004; REQ-011 |
| RH3 section 2, rows 3 and 4 | REQ-017, REQ-018; REQ-030 |
| RH3 section 2, rows 5 and 6 | REQ-032; REQ-038 |
| RH3 section 2, its closing sentence | REQ-023, REQ-039 |
| RH3 section 3, A | REQ-005, REQ-006 |
| RH3 section 3, B | REQ-010, REQ-011, REQ-012 |
| RH3 section 3, C | REQ-017, REQ-018, REQ-019 |
| RH3 section 3, D | REQ-009, REQ-013, REQ-015 |
| RH3 section 3, E | REQ-032, REQ-041 |
| RH3 section 4, step 1: the fixture, the ceilings, the acceptance list | REQ-004, REQ-005, REQ-007 |
| RH3 section 4, step 1: the verification and the baseline rule; the split | REQ-036; REQ-008 |
| RH3 section 4, step 2 | REQ-009, REQ-010, REQ-011, REQ-014, REQ-015 |
| RH3 section 4, step 3: the prepared project and the wheel references | REQ-017, REQ-020 |
| RH3 section 4, step 3: the two edits; the session contents; the session record | REQ-021; REQ-022; REQ-023 |
| RH3 section 4, step 3: the non-car check; the measures | REQ-024; REQ-025 |
| RH3 section 4, step 4: the destinations and the materials | REQ-030, REQ-031 |
| RH3 section 4, step 4: the views; the framing; the rubric; the review | REQ-026; REQ-027; REQ-028, REQ-029; REQ-033 |
| RH3 section 5 | REQ-030, REQ-032 |
| RH3 section 6: the box and the three results; a pass is not stage 3's pass | REQ-003, REQ-034; REQ-039 |
| RH3 section 6: what is deferred; the historical trial; the routine closeout | REQ-041; REQ-040; REQ-038 |
| RH3, "Review limits" | REQ-001, REQ-037 |
| The repository's workflow and policies | REQ-001, REQ-023, REQ-033, REQ-035 to REQ-037, REQ-040 |

- D15 — Left to implementation planning, within the requirements: the task's identifier, its branches and its directories; the design of the repair within REQ-004 to REQ-006, including which identity data is reused and where it is computed; the places and names of the design note, the body section, the prepared project, the tests, the checks, the records and the manifests; what the body section contains beyond the three subjects; whether knot placement or an explicit option controls the shape, and the option's form; which of RH3's three means makes the wheel arch; whether the shell is an open surface or a closed solid, which its source then declares, and whether its window areas are surface or openings, glazing being excluded either way; how the body is divided into components and which parameters they expose; every value that the scope declares under REQ-010; the form of the highlight-line path; whether the interface needs a new operation and its name and arguments; the model's instructions, the number of sessions within the owner's ceiling and how the invalid edit and the stale revision arise; who drives the non-car check; whether the model or the starting project places the wheel references; when the routine closeout of REQ-038 is made, at the opening or at the closing records; what counts as a working day; the directory beside the clone that holds the outputs; the number of workers and who reviews, provided that REQ-007 and REQ-033 are met; and whether one plan or several are made from this document. None of these changes what the owner receives or how success is recognized.
- D16 — This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They may carry these requirements with their IDs, and they cite this document by its identifier, revision and SHA-256.
- D17 — What follows needs its own approval. A first-shell pass leads to the next bounded increment of stage 3, a fail to a correction or a reduced demonstration, and each is selected by the owner and receives its own requirements. A recorded revision of the native-first decision, or a split of the repair, that makes a requirement here unmeetable as written leads to a revision of this document, which returns it to draft for the owner's review.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In RH3, "the local OntoKin development agent" is a session that works in local mode in the owner's persistent clone. Basis: the repository's two execution modes (AG) and RH3's words "the existing local workflow".
- Accepted: In RH3, "the local recommendation" is LR2. Basis: the sentences of LR2 that are reproduced above, among them "this code is shared by every route" and the reason given for deferring the wheel-and-axle test, are the ones that RH3's five refinements address.
- Accepted: In RH3, "C277's existing 103-part fixture" is `examples/authoring/static-assembly`. Basis: R277 calls it the 103-part static assembly, and its source states that 103 parts have delivered geometry.
- Accepted: In RH3, "the production adapter" is the MCP adapter of `ontokin.author/0.2`. Basis: SP describes it, and R277 uses the same words for it.
- Accepted: In RH3, "the existing instrument housing" is `examples/authoring/instrument-housing`, and "the existing wheel/tire components" are `Wheel` and `Tire` of `examples/authoring/wheel-tire/components.ok`. Basis: R277 and EX.
- Accepted: In RH3, "the web glTF view" and "the web viewer" are the repository's offline Three.js viewer. Basis: R277 names "the repository's offline Three.js r180 viewer for the web view".
- Accepted: In RH3, "C278's route" is the Interchange import with the declared conversion and the identity lookup that UB records. Basis: RH3's section 5 and UB.
- Accepted: In RH3, "the later approval record" is UA. Basis: UA is the dated record that followed DR and holds the four answers.
