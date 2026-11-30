---
schema_version: 2
trd_id: "TRD-20261130-430113A4"
title: "Authoring loop on the keyed rack and direction adoption"
slug: "authoring-loop-on-the-keyed-rack-and-direction-adoption"
created_at: "2026-11-30T11:31:42-07:00"
updated_at: "2026-11-30T11:40:29-07:00"
status: "trd_done"
revision: 2
last_action_id: "TO-TRD-006"
status_reason: "Owner explicitly approved the presented revision 1 (sha256 fee15ef8...231690) in conversation on 2026-11-30 and asked for it to be marked trd_done."
---

# Task Requirement Document: Authoring loop on the keyed rack and direction adoption

## Destination

The owner's change of direction of 2026-11-30 is adopted in the repository, and its first product result exists. An AI model, connected as an ordinary client, inspects the existing keyed rack through a concise authoring interface, makes a valid localized edit, asks for a rendered preview, looks at the image and makes a second edit from what it saw. An invalid edit and a request against a stale revision are refused without touching the accepted design. Ordinary results are small: the routine one-object edit of the rack returns at most 2,048 bytes, where the existing route returns about 30 KB. Every artifact and every image is bound to the source revision that produced it, and the historical interfaces answer exactly as they did before. The scope ends with the working loop, the passed response target, a short decision record with the updated project documents, a short account of how the model used the interface, the applicable checks and an independent review.

This document states what must be true and how that is recognized. It is a requirements baseline, not a plan. It selects no scope and authorizes no implementation, installation, download, test execution, model session, payment, Git activity, publication or merge.

## Captured user intent

U01 — On 2026-11-30 (America/Denver) the project owner invoked the to-trd skill with one document as its only argument and no further instruction. The document is titled "OntoKin next development recommendations". It gives its date as November 30, 2026 (America/Denver), the main revision it reviewed as `7f8459ede6707f3cb44d1aab9eb47e6730988440`, and its purpose in these words: "Resolve the four choices in the local agent's proposal and provide a practical development direction that the local agent can turn into bounded implementation scopes." It says of itself: "This is a recommendation handoff. This review made no repository changes, installed no applications and ran no simulation or full test suite."

This document calls that handoff RH. RH is not a file of the repository; it reached this document as the text of the invocation. The parts of RH that carry requirements for this scope are therefore reproduced below, or quoted in the requirements, in RH's words. The parts that govern later stages are summarized with their section numbers, so that the decision record of this scope and later requirement documents can cite them. RH's reference markers, such as [R6] and [E2], are left out of the quotations.

### What preceded RH

OP — Earlier on the same day, at 15:35Z, the owner gave a local session a proposition and introduced it as "my intent, my new intent for this project". The proposition addresses the owner as "you"; the owner sent it as their own. Its first section reads:

> Today the project's main question is whether OntoKin beats direct Blender/Python, proven by measurement. You want to move away from that. Your question becomes: can an AI model use OntoKin to build 3D objects and animations that are beautiful, precise, realistic and reliable, and is OntoKin easy for a model to work with?
> Measurement is paused, not abandoned. The effort goes into capability: realistic curved shapes, textures, physics and animation. The documentation must say this plainly.

OP ends with five decisions and the owner's answers:

| OP's question | The owner's answer |
| --- | --- |
| "Flagship: is the car right, and how far does it go (exterior only, or also interior and mechanisms)?" | "exterior only" |
| "Where "stunning" is judged: Blender renders, a web glTF viewer, or Unreal?" | "Blender first, web glTF second, and Unreal third." |
| "Physics depth: plausible baked motion, or true simulation in an engine? And which engine?" | "Unreal engine, last version preferred." |
| "Dependencies: may OntoKin take on a geometry library such as OpenCASCADE or Manifold?" | "Yes" |
| "The decision record: should it pause comparative work, with the runner kept, or retire it?" | "You decide." |

OP's roadmap says of its first scope, the direction change: "GOAL's priorities, non-goals, evidence and roadmap sections rewritten; you approve the exact wording."

LP — The local session answered at 16:19Z with its own recommendations. This document calls them LP. LP ends with four questions to the owner: "Unreal: do you accept the 5.8.x editor, plain rigid bodies and constraints first, and an early trial with a go or no-go?", "The car: an original design to class dimensions?", "Versioning: one evolving authoring profile, versioned per stage?" and "Geometry: native curves, Manifold when first needed, no OpenCASCADE?". RH answers these four questions and corrects LP in ten points.

### RH's decision

RH, section 1:

> Prioritize an agent's complete authoring loop: create or edit an object, receive concise feedback, inspect its geometry, request a rendered preview, and revise it safely. Use an original compact car as the substantial demonstration, supported by small non-car examples. Keep OntoKin responsible for source meaning, dimensions, identities, relationships and checked delivery. Use Blender for rendering and Unreal for the selected simulation experiment.

RH continues: "Pause formal comparative trials during these capability increments. Continue ordinary engineering measurements and real model use. Preserve the completed trial and its runner, and define when a new comparison becomes worthwhile."

RH's table "Answers to the four questions":

| Question | Decision | Reason and boundary |
| --- | --- | --- |
| 1. Unreal 5.8.x editor, rigid bodies and constraints first, with an early trial? | **Yes. The owner accepted this target. Use 5.8.4 for the initial trial.** | Start with import, a falling box, a pendulum and automatic recording. Prove one wheel/axle before building the complete vehicle mechanism. An unattended editor session is an acceptable first result; fully headless operation is separate. |
| 2. An original car to class dimensions? | **Yes. Choose an original compact passenger car, exterior only.** | It exercises useful geometry, materials, assemblies, dimensions and motion without requiring fidelity to a particular manufacturer's design. Include wheels, glazing, lamps and a simple chassis/physics representation. Defer interior, engine bay, opening panels and a full vehicle simulator. |
| 3. One evolving authoring profile, versioned per stage? | **One current authoring experience and coherent stage releases, with contract versions driven by compatibility.** | Stop creating a complete language/protocol/store/export family automatically for every feature. A stage is a release cadence, not a substitute for semantic versioning. Preserve existing contracts and introduce explicit migrations only where needed. |
| 4. Native curves, Manifold when needed, no OpenCASCADE? | **Use a limited native curve/surface implementation first; use Manifold optionally for demonstrated closed-solid Boolean operations; defer OpenCASCADE for this milestone.** | This fits the current dependency-free core and the first demonstration. Validate the choice with one representative geometry prototype. Keep a backend boundary so a later CAD requirement can justify a different implementation. |

RH on who decided: "Question 1 records the owner's choice. Questions 2–4 are resolved here under the owner's request to make those decisions. They do not need to be returned as unanswered questions. Implement them through the existing local workflow when this handoff is assigned; this document does not itself change the repository's adopted contracts."

RH adds the two version pins: "Epic's official hotfix notice establishes 5.8.4. Blender's official release listing supports **5.2.5 LTS**, supported through July 2028, as the separate rendering pin. Keep the historical comparison's Blender installation and bindings available separately."

### RH on the completed trial and on LP

RH, section 2, replaces LP's sentence "nothing worth comparing exists yet" with this reading of C275:

> The existing comparison qualified both prepared workflows on a narrow, previously used assembly family. It exposed a concrete interface cost. Success was at the ceiling on these cases, so it cannot distinguish success on harder authoring tasks or establish a general advantage. Lean feedback and more useful authoring capabilities are now the development priority.

RH's table "Corrections that affect implementation", numbered here for citation:

| No. | Local proposal | Revised recommendation |
| --- | --- | --- |
| 1 | Promote the trial MCP bridge to the standard transport. | Reuse its small forwarding design, then implement the missing product behavior outside the frozen trial tree. It is currently tied to trial environment variables, frozen tools and a runner socket. |
| 2 | The newest source profile includes all earlier ones, so one protocol and store follow. | Cumulative feature membership does not prove Agent, storage or artifact compatibility. The capability module explicitly warns against that inference. Consolidate the current interface first. |
| 3 | Keep the runner because Agent/0.2 remains unchanged, so retaining it costs nothing. | Preserve the runner and historical environment. Its admission hashes the whole `ontokin/` directory and other inputs; new capability code invalidates that admission even when Agent/0.2 meaning is preserved. |
| 4 | Make exact curves authoritative and resolution an export setting. | Use that design for the new curve mode. Existing polygon loft contracts make their emitted triangles authoritative; preserve that meaning. |
| 5 | Windows and arches can be surface regions instead of cuts. | Separate material regions from openings. Actual openings need removed faces or restricted trimming and consistent shared boundaries. |
| 6 | Native Python guarantees cross-platform reproducibility. | Specify and test arithmetic, traversal, subdivision and serialization behavior. Python alone supplies no whole-pipeline guarantee. |
| 7 | All listed glTF material extensions work in the three destinations. | Treat them as candidates. Parser recognition or exporter support is insufficient evidence of faithful import. Test a small material set in the exact pinned destinations. |
| 8 | Python cannot run during play, so simulation readback is undocumented. | Python is an editor automation tool, but editor simulation controls and physics recording APIs exist. Test a concrete capture route; permit a small runtime component if necessary. |
| 9 | Decide the geometry library without a prototype. | Make the provisional choice now, then use one short acceptance prototype to test its most difficult required operation. Avoid an open-ended library survey. |
| 10 | Each stage must ship another polished non-car object. | Maintain a small non-car generalization case for each new capability family. Reuse it across stages. |

Corrections 1, 2, 3 and 10 bear on this scope. The others bear on later stages.

### RH's immediate next scope

RH, section 3: "**Deliver a model-driven edit, inspect, render and revise loop on the existing keyed rack.** This is the first useful product result. Do not make a complete profile migration, curved body shell or Unreal installation a prerequisite."

Section 3 has three parts, "Concise authoring interface", "Rendered preview" and "Completion of this first scope". Their sentences are quoted in the requirements that carry them. Its completion condition reads: "The scope is complete when that loop works, the concise response target passes, artifacts are revision-bound, legacy behavior is preserved, and the applicable integration checks and independent review are complete. Do not add a new general workflow system to deliver it."

RH's closing sentence: "The immediate local implementation result should be the working edit-to-preview loop. The original car and bounded Unreal simulation follow through the explicit stages above."

### RH's stages, reassessments and time boxes

RH, section 8:

| Stage | Deliverable | Required decision before expanding |
| --- | --- | --- |
| 0. Adopt direction | One short decision record; current pointers and domain dispositions reconciled. | The selected vehicle scope, preserved contracts and deferred comparison are explicit. Fold this into the first implementation scope. |
| 1. Authoring loop | Existing rack edited, inspected, rendered and revised by a model through concise tools. | The loop is usable and preserves revision safety. Whole-store consolidation is not a prerequisite. |
| 1U. Unreal feasibility, parallel | Calibration import, falling box, pendulum and automatic transform capture in 5.8.4. | A bounded pass or exact blocker is recorded. The car's physics work depends on this result; geometry work does not. |
| 2. Geometry and basic materials | Wheel/tire, restricted body patch with an opening, and a small non-car example. | Native geometry meets the actual shape, accuracy and interaction needs. Otherwise revise the restricted representation or backend before extending it. |
| 3. Static exterior | Original car with convincing proportions, shared boundaries, panels, glass, lights and wheels. | The model can create and make meaningful localized edits without routine manual mesh surgery. Reassess comparison readiness here. |
| 4. Useful detail and authored motion | Necessary texture/normal detail, a short driving animation and camera views. | Each addition improves the chosen demonstration; detail does not expand into a general texturing or animation system. |
| 5. Bounded engine simulation | Qualified wheel mechanism, then the car settling and rolling with declared proxies. | Reconstructed joints, capture and observed motion meet the selected tolerances. Broader vehicle behavior needs a new scope. |

On reassessment: "Two reassessments must be able to change the plan. After the first body shell, examine fixed views and the highlight-line view: does the object read as a car, and can a model alter its proportions through the public tools? After the static exterior, inspect a fresh sequence of dimension, component and appearance edits. If these fail, fix the authoring abstractions or reduce the demonstration before adding more surface detail."

On time boxes: "Time-box implementation scopes in working days and end each with an inspectable result. Suggested planning defaults are two to three working days for the first authoring increment and up to two prepared-environment days for the Unreal feasibility trial. These are scope-control proposals, not measured duration estimates. A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."

### RH on the paused comparison

RH, section 9, in the sentences that the decision record has to carry:

- "Preserve C253–C275, the raw-record inventory, historical inputs, model settings and runner. Do not maintain the old admission against new main or change the completed result. The runner binds more than Agent/0.2, including all of `ontokin/`; resumed work requires an updated, separately identified admission."
- "Continue inexpensive engineering measurements: response bytes, tool round trips, edit-to-preview latency, tessellation time and memory, model interventions, invalid-edit recovery and geometry checks. Measure before and after interface work on the same fixture, without presenting this as a new general advantage result."
- "**Resume planning a formal comparison when Stage 3 passes:** the model can construct the static car, make at least two meaningful edits that preserve unrelated parts, and complete a non-car task through a stable tool interface. Do this before funding another broad capability family; do not wait for every cosmetic detail or complete vehicle physics."
- "The next study must use fresh task families or held-out requirements, not score the polished car alone as an unseen task. Include ordinary edits, dependent dimension changes, component replacement, invalid edits and a small construction task. Give direct Blender/Python useful reusable components and equivalent information. Use the same model and settings where controllable, comparable budgets and a predeclared acceptance rule."
- "Judge correctness, geometry, identity preservation and edit reliability separately from effort. Visual judgments need a stated rubric and controlled views. Quality and success must be sufficient before token reduction counts as a useful result. Report reusable setup effort separately. The owner's existing efficiency decision remains applicable; the earlier percentage thresholds are proposals that need a prospective justification for a new study."
- "The development car is a demonstration and regression asset. A later comparison tests generalization. Neither a beautiful render nor a smaller reply establishes a general advantage."

### RH's documents to update during adoption

RH, section 10:

| Document | Required update |
| --- | --- |
| New decision record | Select the bounded vehicle/appearance/motion/transport work; state what changes in C252's ordering; record the four decisions, stages and reassessment/resume conditions. |
| `GOAL.md` | Update the current priority, selected subset of deferred domains, roadmap and evidence-ordering language. Preserve source authority, budgets, failed evidence and the no-advantage claim. |
| `README.md` | Lead with the current authoring loop and usable outcomes; retain prototype status and exact capability limits. |
| `STATUS.md` and `docs/workflow/CURRENT.json` | Name the first lean-authoring/render scope. Describe formal X3 remeasurement as deferred under the new decision, while its interface engineering is selected. |
| `docs/README.md` and `AGENTS.md` | Link the new decision and current entry point without duplicating its full content. |
| New Unreal editor boundary | Pin 5.8.4, the tested mapping, capture route and limitations. Preserve the old UEFN document as historical context. |
| C221 disposition cross-reference | Select relevant R03 visible examples, R04 diagnostics, R05 registry work and R06 first-use checks as needed. Keep their original acceptance criteria; do not mark all R03–R06 active or complete merely because this plan touches them. R07 Godot remains deferred; R08 formal comparison is paused. |

RH adds: "Preserve the C252 decision/roadmap, C221 tracker and completed trial records as history. Add current supersession/disposition links rather than rewriting what earlier work established. Keep the PRD and capability definition; cite their selected subset instead of rewriting the product's entire ambitions."

RH's "Suggested concise current-priority wording for the new decision and GOAL update":

> OntoKin's current priority is an agent-usable workflow for constructing and revising dimensioned 3D objects, with rendered feedback and checked delivery. The selected demonstration is an original compact car exterior, supported by reusable non-car examples. Work includes concise authoring tools, bounded curved geometry, a qualified material subset, linked authored motion and an early Unreal Engine 5.8.x import-and-recording trial. Engines continue to own rendering and general simulation. Formal comparative trials pause while these capabilities are developed; engineering measurements and model use continue. Comparison readiness is reassessed when the static exterior and representative editing tasks work. Accepted source, identities, units, revision safety, explicit loss, bounded execution and historical evidence remain authoritative. No comparative advantage is claimed.

### RH's later stages, outside this document's requirements

These summaries keep RH's conditions for the stages that this document does not cover. They are not requirements here.

- **Section 4, the Unreal trial (stage 1U).** "Run this as an independent, small scope alongside the authoring loop when the local environment is ready. Use **Unreal Engine 5.8.4 editor**, ordinary rigid bodies and constraints. Keep UEFN, Verse, the 5.9 preview and a future UE6 adapter outside this scope." Its finite chain has five steps: the import of an asymmetric GLB calibration object, with dimensions, axes, handedness, normals, pivots and part correspondence checked; a falling box and a hinged pendulum built from a revision-bound semantic sidecar; the automatic recording of timestamped transforms against stable source part IDs; a replay compared with stated reference conditions and tolerances; and three runs on the same host to observe variability. "Record separate pass/fail results for import, reconstructed physics, capture, identity preservation and replay." "Do not replace the accepted Unreal target with another engine silently, and do not let one unresolved adapter consume repeated feature scopes." "Before full car simulation, test one wheel assembly."
- **Section 5, geometry (stage 2).** "Start with restricted piecewise cubic profiles, section lofts, a surface of revolution and mirror/reuse sufficient for the first body and wheel." The acceptance prototype includes a body patch with a real window or wheel-arch opening, a wheel and tire made from a revolved profile, a small non-car object using the same primitives, and a model-created edit to each relevant dimension through the authoring interface. "Existing loft profiles define admitted visual geometry through emitted triangles. Do not reinterpret old files under the new rule." "Keep the core dependency-free. Manifold is the preferred optional backend when a genuine closed-solid union, difference or intersection is needed." "Defer OpenCASCADE because the first demonstration does not justify a broad CAD integration." "Preserve the ordinary source ceilings of **100,000 operations and 30,000 ms**. A separate tessellation or asset-processing budget must have explicit time, memory, output-size and cancellation limits, and preserve atomic failure."
- **Section 6, appearance and transport.** "Keep **glTF 2.0 GLB plus a versioned semantic sidecar** for this milestone. Keep one authored geometry and material intent across the web viewer, Blender and Unreal. Destination coordinate conversion and declared material realization are allowed; undeclared geometry changes are not." "Start with metallic/roughness materials for rubber, basic paint and chrome, then qualify clearcoat and tinted glass." "Make a tiny material test set and import it in each pinned destination." "Select 2K as an initial optional texture tier and allow 4K only with a demonstrated visual benefit and an explicit budget." The section's rule on generated files applies to every scope; REQ-033 carries it here.
- **Section 7, the car and motion.** RH proposes design dimensions, "not measurements of an existing model": overall length 4,300 mm; body width, excluding mirrors, 1,800 mm; overall height 1,450 mm; wheelbase 2,600 mm; front and rear track, wheel center to wheel center, 1,550 mm; front and rear overhang 850 mm each; nominal ground clearance 140 mm; nominal tire designation 205/55 R16, whose nominal diameter RH computes as 631.9 mm. Completion has three tiers: "first silhouette and proportions; then panels, openings, glass, lamps and wheels; finally only the surface details needed for the demonstration." "A car assembled mostly through hidden, car-specific Blender code would not establish that OntoKin is useful for authoring it." Motion begins with "an authored, short path with linked wheel rotation and steering", and "Unreal simulation is a separate result."

## Context and sources

### Source labels

Repository files were read in the owner's clone at main `7f8459ede6707f3cb44d1aab9eb47e6730988440`. That revision equals the remote main at capture, and it is the revision that RH reviewed.

| Label | Source | What it supports |
| --- | --- | --- |
| U01 | The owner's to-trd invocation of 2026-11-30 | That RH is the subject of this document |
| RH | The handoff, cited by its sections 1 to 10 | The scope, its completion condition, the direction, the stages and the conditions of later stages |
| OP | The owner's proposition and five answers of 2026-11-30, 15:35Z, read at capture from the record of the local session that received it, on the owner's Mac. It is not a repository file | The owner's intent, the five answers, and that the owner approves the exact wording of GOAL |
| LP | The recommendations that the same local session gave the owner at 16:19Z, read from the same record. It is not a repository file | What RH means by "the local agent's proposal" and by its four questions. No requirement rests on LP alone |
| G | Live observation at capture, 2026-11-30 18:00Z to 18:22Z (11:00 to 11:22 America/Denver): `git status`, `git rev-parse`, `git worktree list`, `git stash list`, `git branch -a`, `git ls-remote --heads origin`, `git log` on `ontokin/`, a reading of the files that RH cites, text searches, `sw_vers`, the interpreter and Node versions, and listings of the installed applications and of the tools directory beside the clone | The heads, the clone's state, the facts that RH states about the code, and the host |
| WEB | A web search at capture for three of RH's external statements. Search results only; no page was opened | The table "External statements looked up at capture", and no more |
| CUR | `docs/workflow/CURRENT.json` | No active task; the next action awaits the owner; X3 as the suggested task |
| ST | `STATUS.md` | C275 complete; the X3 recommendation; the state of the visual profile; the strict-normal failure; the lease section |
| AG | `AGENTS.md` | The check table, the rule on main's known failures, the preservation rules, the rule on dependencies, no paid execution, proportion |
| GL | `GOAL.md` | The mission, the deferral list, the evidence ordering, the invariants and the ceilings |
| D252 | `docs/engineering/review-integration-c252/DECISION.md` | The ordering that this direction changes, and what C252 keeps |
| T221 | `README.md` and `RECOMMENDATIONS.json` in `docs/engineering/review-integration-c221/` | The recommendations R03 to R08 with their criteria and states |
| PRD | `docs/product/OK-PRD-001-product-requirements.md`, section 5.2 | The modular vehicle and its wider scope |
| R275 | `docs/engineering/localized-repair-c275/REPORT.md` | The trial's outcomes, the token figures, the size of the `edit` response and the X3 recommendation |
| Q275 | `REMAINING-REQUIREMENTS.md` and `EFFICIENCY-DECISION.md` in the same directory | The owner's efficiency decision, and what a later study requires |
| E9 | `docs/engineering/OK-ENG-009-development-integration-and-branch-lifecycle.md` | Integrated development, the containment of experimental behavior, the integration gates and the amendment on main's known failures |
| E6 | `docs/engineering/OK-ENG-006-local-validation-and-hosted-ci-policy.md` | Local checks and the owner's direction against paid execution |
| LS | `docs/development/LOCAL-SETUP.md` | The profiles, the resolved temporary directory, Node.js 22, and where outputs are written |
| CC | `docs/engineering/local-migration-20261124/CANDIDATE-CHECKS.json` | The 307 path-related failures, and the one remaining failure with its inferred cause |
| UI | `docs/engineering/semantic-export-c210/UNREAL-INTEROP.md` | That the existing Unreal boundary is conceptual and concerns UEFN |
| BR | `docs/engineering/localized-repair-c274/runner/mcp_bridge.py` | What the trial's bridge is tied to |
| QT | `docs/engineering/localized-repair-c274/runner/qualify_trial.py` | What the trial's admission binds |
| PC | `ontokin/profile_capabilities.py` | Profile membership and its caveat |
| AC | `ontokin/agent.py`, `ontokin/agent_cli.py`, `ontokin/agent_protocol.py`, `ontokin/program_agent.py` and `ontokin/program_protocol.py` | The 22 routes, the operations of the existing services, chunked artifact retrieval, filtered discovery, scoped inspection and cursors |
| CP | `docs/engineering/localized-repair-c253/corpus.json` | The keyed-rack family, its 18 objects and its frozen files |
| BD | `docs/engineering/localized-repair-c273/evidence/BLENDER-DEPENDENCY.json` | How the Blender 4.3.2 installation was approved, placed and recorded |
| WF | `LOCAL-START-HERE.md`, `docs/workflow/PROTOCOL.md`, the local section of `docs/workflow/HANDOFF.md` and `ROLE.md` | Startup, task records, verification, independent review, integration, the lease and the closing state |

### Terms

- Stage: one of RH's seven stages 0, 1, 1U, 2, 3, 4 and 5. This document covers stage 0 and stage 1.
- Keyed rack: the assembly of the family `keyed-rack-c210` with 18 source objects, whose frozen files C253's corpus binds and which C272 to C275 used. RH calls it "the existing keyed rack".
- Case V1: the frozen edit that lengthens the first rack's middle finger from 0.65 m to 0.75 m. Case N1: the frozen invalid edit that gives 0.75 kg as that length.
- Accepted revision: the revision of `.ok` source that the store holds as accepted. A candidate is a proposed change that has not been accepted.
- Historical routes: the 22 Agent protocols `ontokin.agent/0.1` to `ontokin.agent/0.22` that `ontokin/agent_cli.py` routes.
- Concise interface: the new, explicitly identified authoring interface or negotiated mode of this scope.
- Adapter: the production Model Context Protocol (MCP) server of this scope. MCP is the protocol by which a model's client lists and calls tools and reads resources; the adapter is how such a client reaches the concise interface.
- Historical bridge: `mcp_bridge.py` of C274, the MCP server of the trial.
- Card: the short description of the concise interface that a model reads first. It lists the operations and says how to ask for help on a topic.
- Registry: the one capability registry from which the card and the help are generated.
- Handle: a small record that names an artifact without carrying its bytes.
- Preview: a rendered image of an accepted revision. A contact sheet is one image that shows the fixed views side by side.
- Model session: one conversation of an AI model whose client is connected to the adapter. An intervention is anything that a person or another agent adds to a model session after its instructions.
- Account: the short record of how the model used the interface.
- Local agent: a session that works in local mode in the owner's persistent clone.
- Experimental lane: the delivery of an increment with a short specification, examples, focused tests, visible output and independent review, as integrated development under OK-ENG-009 and not as a release.

### State observed at capture

- The clone's main and the remote main both stand at `7f8459ede6707f3cb44d1aab9eb47e6730988440`. The clone has one worktree, no stash, no work branch and a clean tree.
- CUR names no active task and no execution mode. Its next action has the status `awaiting_user_direction`, and its suggested task is X3, "measured in a separately admitted, separately versioned comparison that the owner authorizes".
- No decision record of the new direction exists in the repository. GL still opens with "comparative evidence before receiver expansion". It defers, "unless selected by demonstrated authoring/interoperability need", among others "creature/vehicle/flight/swimming/vegetation/fluid/deformable systems", "MCP transport", "appearance/textures", "animation transitions", "live-engine behavior" and "scale/performance expansion".
- The last commit that changed `ontokin/` is `05b00d2d29a5d4bee041ff2d2c07559b92ed71f7`. `pyproject.toml` declares `dependencies = []`.
- The existing services already have a request identity, the operations `status` and `cancel` for a named request, an expected revision on every edit, an `inspect` operation with a selector, fields, a limit and a cursor, and a `discover` operation with a filter, a limit and a cursor (AC).
- The host is macOS 26.6.2, build 25G83, on arm64. `.venv/bin/python` reports Python 3.12.13. The first `node` on `PATH` is `/opt/homebrew/bin/node` and reports v26.13.1.
- No application whose name contains Blender, Unreal or Epic lies in `/Applications`. The tools directory beside the clone holds `blender-4.3.2-macos-arm64`, the installation that BD records. The command line tools are installed, and Xcode is not. The clone's volume has about 2.5 TiB free, and the internal disk about 489 GiB.
- A text search of the repository's Markdown, JSON, Python and `.ok` files found no fixture described as having 100 parts. The search does not exclude such a fixture under another description.
- `.gitattributes` assigns Git LFS only to archive files under `docs/engineering/lfs-archives/`.
- `TRDs/` is tracked by Git. Earlier requirement documents were committed with the declaration of their tasks.
- Not run at capture: the test suite, the routine driver, the environment doctor, any Agent request, any Blender process and any model call.

### RH's statements checked at capture

| RH's statement | Checked against | Result |
| --- | --- | --- |
| RH reviewed `7f8459ed` | G: the clone's main and the remote main | Both equal that revision; nothing later exists |
| "12 successful valid attempts out of 12 per route" and "6 successful invalid-case refusals out of 6 per route" | R275; ST | Agrees |
| The median paired token ratio is 1.98, and about 77.4% of the paired difference lies in tool responses, as an estimate by bytes | R275, sections 7 and 14 | Agrees: "Summed over the 12 pairs, tool responses are 77.4% of the difference", labelled an estimate by bytes |
| The latest commit on `ontokin/` is dated November 12 | G: `git log` | The commit is `05b00d2d`. Its date is 2026-11-11 17:28:33 -0700, which is November 12 in UTC |
| The trial bridge is tied to trial environment variables, frozen tools and a runner socket | BR | Agrees: it reads `C274_BRIDGE`, `C274_TOKEN` and `C274_TOOLS` and forwards every call to the runner over a local socket |
| The capability module warns against inferring compatibility from feature membership | PC | Agrees: "They do not register an Agent service or infer compatibility from a numeric version." |
| The trial's admission hashes the whole `ontokin/` directory and other inputs | QT, the list `CODE` | Agrees: the bound paths include `ontokin` and `pyproject.toml` |
| The existing service returns validation data with accepted edits and base64 chunks for artifact retrieval | AC, `ontokin/agent.py`; R275 | Agrees for the chunks (`data_base64`, `next_offset`). R275 gives the size of the edit response: "`edit` responses of about 30 KB are cut to the 12,000-byte bound". What that response contains was not measured again at capture; LP reports that the evaluated state of all 18 objects makes up most of it |
| Filtered discovery, scoped inspection and cursors exist | AC, the operation tables | Agrees |
| There are 22 routes | AC, `ontokin/agent_cli.py` | Agrees: `ontokin.agent/0.1` to `ontokin.agent/0.22`, with 0.1 as the default |
| The recorded local verification environment uses Python 3.12 | LS; G | Agrees: CPython 3.12.13 |
| 307 path-related failures stand apart from one artifact-byte mismatch, whose floating-point explanation is an inference | LS; CC | Agrees. The remaining test is `test_force_contract.ForceContractReviewTests.test_original_corpus_and_author_remain_byte_identical`. CC says: "That the platform's floating-point results cause it is inferred; it was not shown on a second platform." |
| The recorded Node 25 state may no longer be current | G | Confirmed as a caution: the first `node` on `PATH` now reports v26.13.1 |
| The existing interoperability document is a conceptual UEFN boundary | UI | Agrees: "This is the C210 conceptual boundary; it does not report destination execution." |
| The elliptical loft allows 64 sections and at most 64 facets, at most 8,192 triangles in its closed form | `ontokin/surface.py` | Agrees: `MAX_SECTIONS = 64`, facets from 8 through 64, and 2 × 63 × 64 + 2 × 64 = 8,192 |
| PNG validation charges decoded bytes to the compiler's ledger, and the pixel limit is 256 | `ontokin/texture_png.py`, `ontokin/texture_runtime.py` | Agrees: `MAX_DIMENSION = 256`, charged through the compiler's budget |
| OK-ENG-009 already permits experimental integration | E9, section 1 | Agrees: the state "Integrated development" |
| PRD section 5.2 also covers suspension, trailers and other wheel arrangements | PRD | Agrees |
| The current documents still put comparative evidence before broad expansion | GL; D252 | Agrees |
| C221's R03 to R08 keep their purposes and their incomplete obligations | T221 | Agrees: all six have the status `pending` |

None of RH's statements was contradicted. Seven facts that RH does not mention were added:

- GL's deferral list names "MCP transport". The adapter of section 3 therefore needs the explicit selection that the decision record gives (REQ-002).
- OP says that the owner approves the exact wording of GOAL. RH offers its wording as a suggestion (REQ-004).
- The historical bridge answers `initialize` with whatever protocol version the client names. That is no negotiation of a supported version (REQ-019).
- The existing services already carry a request identity, `status`, `cancel` and an expected revision. The concise interface can build its refusals and its reconciliation on them (REQ-014, REQ-015).
- No 100-part fixture was found. One has to be made (REQ-013).
- Blender 5.2.5 is not on the owner's Mac. BD shows how the earlier installation was approved, placed outside every checkout and recorded (REQ-020).
- The first `node` on `PATH` is neither the recorded Node 25 nor the required Node.js 22 (REQ-035).

### External statements looked up at capture

| RH's statement | What the search results showed | Result |
| --- | --- | --- |
| Epic's hotfix notice establishes 5.8.4 | A forum thread titled "5.8.4 Hotfix Released" at the address that RH cites | The release exists; its date was not confirmed |
| Blender 5.2.5 LTS, supported through July 2028 | The official page of Blender 5.2 LTS: "Initial release: July 14, 2026. Supported until July 2028." A release tracker lists 5.3.0 of 2026-11-09 as the latest release | The LTS line and its support window agree; the patch number 5.2.5 was not confirmed |
| The published `bpy==5.2.0` package targets Python 3.13 | The package index lists `bpy` 5.2.0 and a newer 5.2.1; Blender's notes for 5.1 report the move to Python 3.13 | The package exists; its Python requirement was not read from its own page |

RH's other external sources bear on later stages and were not opened at capture.

## In scope

- The adoption of the direction: one short decision record; the updates of `GOAL.md`, `README.md`, `STATUS.md`, `docs/workflow/CURRENT.json`, `docs/README.md` and `AGENTS.md`; the cross-reference of C221's recommendations; and the preservation of C252, C221, the product documents and the completed comparison.
- The concise authoring interface around the existing services: its identity, the edit result and its size target, scoped and paged results, refusals, timeouts and reconciliation, artifact handles, the card, the help and the capability registry.
- The production MCP adapter and its executed protocol cases.
- The rendered preview: Blender 5.2.5 LTS as a pinned external executable, the procedural studio, the contact sheet, the compact and the larger output, framing, bindings, staleness, the behavior on failure, and the rule that rendering changes nothing of the authored object.
- The demonstration: a model's loop on the keyed rack with an invalid edit and a stale-revision attempt, the same interface on a second small object, the owner's choice and authorization of the model, the account, and the measures before and after.
- The storage of generated outputs and their regeneration.
- Four process items that RH asks for beside the loop: the driver's temporary directory, the visual-verification environment with Node.js 22, a fast focused subset of checks, and the lease history in `STATUS.md`.
- The frame of the work in local mode: the owner's selection, the task record, the experimental lane, the versioning rule, the checks, the independent review, integration, the closing state, the time box and honest limits.

Affected at capture, by name: new files for the decision record, the interface, its specification, the registry, the card, the adapter, the render script and its settings, the 100-part fixture, the second object, the tests and the manifests, at places that the plan chooses; `ontokin/` as the product package that receives the interface; `tools/check_local.py` and `docs/development/LOCAL-SETUP.md` for the driver; `GOAL.md`, `README.md`, `STATUS.md`, `AGENTS.md`, `docs/README.md` and `docs/workflow/CURRENT.json`; a new task directory under `docs/workflow/tasks/`; the plan tracker under `Implementation_Plans/` if the plan skill is invoked; a directory beside the clone for generated outputs; and the owner's Mac, for Blender 5.2.5, Node.js 22 and the model's client.

## Out of scope

- Selecting this scope, and every other decision that belongs to the owner. This document records no selection, no approval of wording, no approval of a download or an installation, no choice of model and no authorization.
- A plan for this work and its execution. Each needs its own instruction from the owner.
- Stage 1U, the Unreal feasibility trial with Unreal Engine 5.8.4, and with it the new Unreal editor boundary document (D07). RH makes the trial "an independent, small scope alongside the authoring loop". It needs its own requirement document.
- Stage 2 to stage 5: curves, section lofts, revolution and mirroring; openings and seams; a tessellation budget; Manifold; the material test set; textures; the car; authored motion; and the engine simulation of the wheel and the car. RH's conditions for them are summarized under "Captured user intent".
- OpenCASCADE, UEFN, Verse, the Unreal 5.9 preview, a future UE6 adapter, the Chaos Vehicles pipeline, MuJoCo, an OpenUSD route and the Godot target of C221's R07. RH defers them all.
- A formal comparative trial, a remeasurement of C275, a new admission of the trial runner and the design of a later study. RH pauses them and gives the resume condition, which the decision record carries (REQ-003).
- A turntable and improvements of the web viewer. RH places both after the still-image loop works, and neither is among RH's completion conditions for this scope (D14).
- Creating a new object through the interface. RH's first scope is to "edit, inspect, render and revise"; the second object of REQ-029 may be prepared as source (D13).
- A migration of profiles, a consolidation of the stores and a rewrite of the 22 routes.
- New language features, and any change to language semantics, to an adopted contract, to an expectation, to a tolerance or to a frozen evidence file.
- Repairing main's known baseline failures, among them the last-digit difference in the force contract's regenerated files; hosted CI; Git LFS or another storage service; and any paid execution that the owner has not authorized.
- Claims of an advantage over another workflow, of model performance beyond the recorded sessions, of destination support, of a release or of product acceptance.
- Committing or publishing this document.

## Task requirements

### REQ-001 — Work starts in local mode, after the owner has selected the scope
- Requirement: Work on this scope starts only after the owner has selected it, from `LOCAL-START-HERE.md` in the owner's persistent clone, with the actual local and remote state reconciled, and under its own task record in the existing repository workflow.
- Source: RH section 1 — "Implement them through the existing local workflow when this handoff is assigned; this document does not itself change the repository's adopted contracts."
- Source: CUR — `active_task` and `execution_mode` are null and the next action is `awaiting_user_direction`; WF, LOCAL-START-HERE — "With no selected scope, report the state and ask."
- Source: WF, PROTOCOL section 3 — "Before substantial implementation, create/resume `docs/workflow/tasks/ID/`: `REQUIREMENTS.md`, `PLAN.md`, `task.json`."
- Acceptance: No task record, branch or worktree for this scope exists before the owner's explicit selection, and the approval of this document is not that selection.
- Acceptance: The session's startup report, given to the owner before the first change, names the branch, the local head, the remote head read with `git ls-remote --heads origin`, the tracked changes, the untracked work, the worktrees, the work branches and the state of the lease.
- Acceptance: The task record names the execution mode `local`, names `7f8459ede6707f3cb44d1aab9eb47e6730988440` as the revision that RH reviewed, and lists the decisions made after that revision on which it relies.
- Depends on: None.

### REQ-002 — One short decision record adopts the direction
- Requirement: One short, dated decision record in the repository adopts the direction: it states the current priority, what changes in C252's ordering of investment, which of GOAL's deferred domains are selected and within which bounds, and what stays authoritative.
- Source: RH section 2 — "The proposed direction fits that boundary, but it changes C252's ordering of investment: the current documents still prioritize comparative evidence before broad expansion. Record that priority change explicitly."
- Source: RH section 8, stage 0 — "One short decision record; current pointers and domain dispositions reconciled." and "The selected vehicle scope, preserved contracts and deferred comparison are explicit. Fold this into the first implementation scope."
- Source: RH section 10, documents table — "Select the bounded vehicle/appearance/motion/transport work; state what changes in C252's ordering; record the four decisions, stages and reassessment/resume conditions."
- Source: OP, section 1 — "Measurement is paused, not abandoned. The effort goes into capability: realistic curved shapes, textures, physics and animation. The documentation must say this plainly."
- Source: GL — the deferral list quoted under "State observed at capture"; D252 — "An implementation may be selected later only to resolve a demonstrated task failure or a necessary, bounded experiment dependency."
- Acceptance: The record is one new file under `docs/engineering/` with its date. It names who decided what: the owner's five answers in OP, the owner's choice on question 1, the reviewer's resolution of questions 2 to 4 at the owner's request, and the owner's acts that adopt them, which are the approval of this document and the selection of the scope, each with its date.
- Acceptance: It states the current priority. RH's suggested wording, quoted under "Captured user intent", is its starting text, and the final wording is the one that the owner approves under REQ-004.
- Acceptance: It says in plain words that capability increments now come before further formal comparative trials, that this changes C252's ordering and nothing else of C252, and that C210's boundary, the authority of accepted `.ok` source, identities, units, revision safety, explicit loss, the ordinary budgets, failed evidence and the statement that no comparative advantage is claimed all stay.
- Acceptance: For each entry of GOAL's deferral list the record says whether it is selected in a bounded form or stays deferred. Among the selected are vehicle systems as the exterior car, appearance and textures, MCP transport as the adapter of this scope, and live-engine behavior as the Unreal trial, each with its bound; every entry that the record does not select stays deferred.
- Acceptance: The commit that adds the record is an ancestor of the first commit of this scope that changes the product package or adds the adapter.
- Depends on: REQ-001

### REQ-003 — The decision record carries the four decisions, the stages and the conditions of the pause
- Requirement: The decision record records RH's four decisions with their boundaries, the seven stages with their deliverables and gates, the two reassessment points, the rule for a missed time box, and the pause of formal comparative trials with its resume condition and the conditions on the next study.
- Source: RH section 10, documents table — "record the four decisions, stages and reassessment/resume conditions."
- Source: RH section 1, the table "Answers to the four questions"; RH section 8, the stage table, "Two reassessments must be able to change the plan." and the paragraph on time boxes; all reproduced under "Captured user intent".
- Source: RH section 9 — "**Resume planning a formal comparison when Stage 3 passes:** the model can construct the static car, make at least two meaningful edits that preserve unrelated parts, and complete a non-car task through a stable tool interface."
- Source: RH section 2 — the reading of C275 that replaces "nothing worth comparing exists yet", reproduced under "Captured user intent".
- Source: Q275 — the owner's efficiency decision: "A meaningful efficiency improvement at comparable verified success may justify a larger study and, if confirmed there, further investment."
- Acceptance: Each of the four decisions appears with its decision and its boundary as RH's table states them, including what is deferred or kept outside: interior, engine bay, opening panels and a full vehicle simulator; OpenCASCADE for this milestone; UEFN, Verse, the 5.9 preview and a future UE6 adapter.
- Acceptance: The stages 0, 1, 1U, 2, 3, 4 and 5 appear with RH's deliverable and RH's required decision before expanding, and the record says that geometry work does not depend on the Unreal trial while the car's physics work does.
- Acceptance: Both reassessment points appear with their questions and with RH's consequence: "If these fail, fix the authoring abstractions or reduce the demonstration before adding more surface detail."
- Acceptance: The record states the pause, its resume condition and RH's conditions on the next study: fresh task families or held-out requirements, useful reusable components and equivalent information for direct Blender/Python, the same model and settings where controllable, comparable budgets, a predeclared acceptance rule, and quality judged apart from effort.
- Acceptance: The record carries RH's reading of C275 and none stronger, names the owner's efficiency decision as still applicable, and calls the earlier percentage thresholds proposals that need a prospective justification for a new study.
- Depends on: REQ-002

### REQ-004 — GOAL.md states the new priority in wording that the owner approved
- Requirement: `GOAL.md` is updated in its current priority, its selection of deferred domains, its roadmap and its evidence-ordering language so that it agrees with the decision record, in wording that the owner has approved, while source authority, the budgets, failed evidence and the statement that no advantage is established are preserved.
- Source: RH section 10, documents table — "Update the current priority, selected subset of deferred domains, roadmap and evidence-ordering language. Preserve source authority, budgets, failed evidence and the no-advantage claim."
- Source: OP, roadmap, scope 1 — "GOAL's priorities, non-goals, evidence and roadmap sections rewritten; you approve the exact wording."
- Source: AG — "Keep `.ok` authoritative and GOAL invariants/budgets/completion intact."
- Acceptance: The exact changed wording of `GOAL.md` is shown to the owner, and the owner's approval is recorded with its date before the change is integrated. Until then RH's suggested wording is a proposal.
- Acceptance: A comparison with the base revision shows the section "Invariants, budgets and completion" and every release section below it with unchanged bytes, and the statement that comparative advantage is unproven still present.
- Acceptance: `GOAL.md` links the decision record beside its links to C210 and C252, and no sentence of its roadmap is left contradicting the new priority without a note that the decision record supersedes it.
- Depends on: REQ-002

### REQ-005 — STATUS.md and CURRENT.json name the scope and describe the remeasurement as deferred
- Requirement: `STATUS.md` and `docs/workflow/CURRENT.json` name this scope as the selected work, and describe the formal remeasurement that C275's recommendation X3 asks for as deferred under the new decision, while its interface engineering is selected.
- Source: RH section 10, documents table — "Name the first lean-authoring/render scope. Describe formal X3 remeasurement as deferred under the new decision, while its interface engineering is selected."
- Source: CUR, `next_action.suggested_task` — X3 "measured in a separately admitted, separately versioned comparison that the owner authorizes. It awaits the owner's selection."
- Source: AG — "STATUS retains GOAL's current/deferred/superseded domains."
- Acceptance: While the scope is open, CURRENT names it as the active task with the execution mode `local` and its checkpoint. At closing, CURRENT and STATUS name the result and the next unmet gate (REQ-043).
- Acceptance: CURRENT no longer presents X3 as a measured comparison that awaits selection. It says that the interface improvement is selected as engineering in this scope and that a formal comparison is paused under the decision record, whose resume condition it links.
- Acceptance: STATUS keeps C275's result and limits, GOAL's current, deferred and superseded domains with their new dispositions, and every unresolved failure that it lists at capture.
- Acceptance: `tools/chat_workflow.py check` passes on the changed records.
- Depends on: REQ-002

### REQ-006 — docs/README.md and AGENTS.md link the decision and the entry point
- Requirement: `docs/README.md` and `AGENTS.md` link the new decision record and the current entry point of the authoring interface without repeating their content.
- Source: RH section 10, documents table — "Link the new decision and current entry point without duplicating its full content."
- Acceptance: Each of the two files has one link to the decision record and one link to the interface's entry document, where it names C210 and C252; neither restates the stages, the four decisions or the card.
- Acceptance: The documentation verifier `docs/maintenance/reorganization-2026-10-17/verify_reorganization.py` passes.
- Depends on: REQ-002

### REQ-007 — README.md leads with the loop as it is actually delivered
- Requirement: `README.md` leads with the current authoring loop and its usable outcomes once they are delivered, and keeps the prototype status and the exact limits of the capability.
- Source: RH section 10, documents table — "Lead with the current authoring loop and usable outcomes; retain prototype status and exact capability limits."
- Source: AG — "Distinguish represented, constructed, evaluated, exported, destination-validated. Expose unsupported behavior, loss, failure, stale results."
- Acceptance: The opening of README describes the loop only in terms that the scope's final revision demonstrates under REQ-027, with a link to the evidence.
- Acceptance: README says that the interface is experimental, that OntoKin is a research prototype, and that no comparative advantage is established; its paragraph on the research question, which at capture presents the controlled benchmark as the priority, agrees with the decision record.
- Acceptance: No sentence of README describes curved bodies, the car, textures, Unreal simulation or another later stage as available.
- Depends on: REQ-002, REQ-027

### REQ-008 — C221's dispositions are cross-referenced, and earlier decisions keep their text
- Requirement: The decision record cross-references the C221 recommendations that this direction touches without changing their criteria or their states, and the C252 decision and roadmap, the C221 tracker, the product requirements and the capability definition are preserved as history.
- Source: RH section 10, documents table — "Select relevant R03 visible examples, R04 diagnostics, R05 registry work and R06 first-use checks as needed. Keep their original acceptance criteria; do not mark all R03–R06 active or complete merely because this plan touches them. R07 Godot remains deferred; R08 formal comparison is paused."
- Source: RH section 10 — "Preserve the C252 decision/roadmap, C221 tracker and completed trial records as history. Add current supersession/disposition links rather than rewriting what earlier work established. Keep the PRD and capability definition; cite their selected subset instead of rewriting the product's entire ambitions."
- Source: RH section 2 — "Selecting an exterior car at reduced depth does not complete all of that requirement."
- Acceptance: The decision record says for each of R03, R04, R05 and R06 which part this direction selects and that the original acceptance criteria apply unchanged. It marks none of them complete, says that R07 stays deferred and that R08 is paused, and cites PRD section 5.2 as selected at reduced depth and not completed.
- Acceptance: A comparison with the base revision shows that no task, criterion, status or evidence entry of `docs/engineering/review-integration-c221/RECOMMENDATIONS.json` and no sentence of the C252 `DECISION.md` and `ROADMAP.md` is removed or reworded; an added link or note that points to the decision record is the only change permitted in them.
- Acceptance: `docs/product/OK-PRD-001-product-requirements.md` and `docs/product/OK-CAP-001-modeling-motion-and-object-structure.md` keep their bytes.
- Depends on: REQ-002

### REQ-009 — The completed comparison and its runner are preserved, and the old admission is not maintained
- Requirement: The records of C253 to C275, the raw-record inventory, the historical inputs, the model settings and the trial runner stay as they are, no formal comparative trial is run in this scope, and the old admission is neither updated to the new main nor presented as valid for it.
- Source: RH section 9 — "Preserve C253–C275, the raw-record inventory, historical inputs, model settings and runner. Do not maintain the old admission against new main or change the completed result. The runner binds more than Agent/0.2, including all of `ontokin/`; resumed work requires an updated, separately identified admission."
- Source: RH section 1 — "Pause formal comparative trials during these capability increments."
- Source: QT — the list `CODE` names "ontokin" and "pyproject.toml" among the paths that an admission binds.
- Source: OP, requirement R1 — "Pause token and comparative measurement. Keep what exists, and resume later if wanted."
- Acceptance: A comparison with the base revision shows every frozen input, evidence file, code file and admission record in the 21 directories of `docs/engineering/` whose names end in `-c253` to `-c275` with unchanged bytes, the historical bridge and `TRIAL-ADMISSION.json` of C274 among them; a note that points to the decision record, added to a README or a report there, is the only change permitted.
- Acceptance: The scope writes nothing into the places that hold C275's raw records, their archive and their verified copy.
- Acceptance: A record of this scope states that the admission binds the whole `ontokin/` directory and `pyproject.toml`, that it no longer matches main once this scope's product change is merged, and that a resumed comparison needs a new, separately identified admission.
- Acceptance: No attempt of the frozen comparison is started, and no result of this scope is entered into C275's tables or presented as a remeasurement of it.
- Depends on: None.

### REQ-010 — The concise interface is explicitly identified, and every historical route answers as before
- Requirement: The concise authoring interface is an explicitly identified interface or negotiated mode around the existing services, entered only by a client that names it, and every historical route keeps its responses and its fixtures.
- Source: RH section 3 — "Add an explicitly identified interface or negotiated mode around existing services. Preserve the historical Agent/0.2 responses and fixtures."
- Source: RH section 10 — "Keep historical services/stores readable under their original contracts." and "A current entry point must not silently promote every experimental feature to a stable default."
- Source: E9 section 2 — "An incomplete capability must have an actual enforceable entry boundary, such as its explicit source/profile or Agent/destination version." and "Experimental paths must not become an implicit default".
- Acceptance: The interface has its own identifier and version, distinct from `ontokin.agent/0.1` to `ontokin.agent/0.22`. A request that does not name it is answered exactly as at the base revision, and the default of the command line stays `ontokin.agent/0.1`.
- Acceptance: The existing tests of the historical routes pass at the scope's final revision with unchanged expectation and fixture files.
- Acceptance: The scripted qualification of C272, `docs/engineering/localized-repair-c272/qualify.py`, passes again at the final revision on the frozen cases V1, V2 and N1.
- Acceptance: Discovery, the entry document and the card report the interface as experimental, with its supported behavior, its limits and its known failures.
- Depends on: None.

### REQ-011 — An ordinary edit result carries what the next action needs, without bulk
- Requirement: The result of an ordinary edit through the concise interface contains the request identity, the outcome, the relevant revision identities, a bounded description of the changed parts, the validation state, the essential diagnostics and handles for inspection and artifacts, and it carries no bulk state and no artifact bytes.
- Source: RH section 3 — "An ordinary edit result should contain the request identity, outcome, relevant revision identities, a bounded description of changed parts, validation state, essential diagnostics and inspection/artifact handles."
- Source: RH section 3 — "The existing service returns validation data with accepted edits and base64 chunks for artifact retrieval; the new path should avoid sending those bulk results in the model's ordinary context."
- Source: RH section 3 — "Do not meet it by deleting needed diagnostics or blindly truncating JSON. Page long change lists and provide a handle to complete diagnostics."
- Source: R275 section 14 — "`edit` responses of about 30 KB are cut to the 12,000-byte bound".
- Acceptance: A schema of the result names each of these fields, and a test on the keyed rack shows each of them in the result of an accepted one-object edit.
- Acceptance: The result holds no evaluated state of an unchanged part and no artifact bytes in any encoding.
- Acceptance: A change list longer than a declared bound is returned in pages through a cursor, and a result with shortened diagnostics carries a handle through which the complete diagnostics are returned; tests exercise both, with an edit that changes many parts and with a candidate that produces many diagnostics.
- Acceptance: No result is cut in the middle: every result is valid JSON that conforms to the schema, which a test checks on the largest results that the tests produce.
- Depends on: REQ-010

### REQ-012 — The routine rack edit returns at most 2,048 bytes, and both sizes are recorded
- Requirement: The result of the routine successful one-object edit of the keyed rack, with its ordinary metadata, is at most 2,048 bytes of serialized UTF-8 JSON, and the size of the result and the size of the tool envelope that the model actually receives are both recorded.
- Source: RH section 3 — "Use **2,048 bytes of serialized UTF-8 JSON** as the proposed target for the routine successful one-object rack edit, including ordinary result metadata. This is an engineering acceptance target, not a measured result."
- Source: RH section 3 — "Record both the result size and the actual tool envelope delivered to the model."
- Source: RH section 3 — "The scope is complete when that loop works, the concise response target passes, artifacts are revision-bound, legacy behavior is preserved, and the applicable integration checks and independent review are complete."
- Acceptance: A test performs case V1 on the frozen starting source through the concise interface and fails when the serialized result exceeds 2,048 bytes.
- Acceptance: The same result satisfies REQ-011: no named field is missing, and the diagnostics of this edit are complete in the result or reachable through its handle.
- Acceptance: The record of the measurement gives, for the same call, the byte count of the result and the byte count of the complete tool-result envelope as the adapter sent it to the client.
- Acceptance: The report calls 2,048 bytes an engineering acceptance target that RH proposed, and gives the measured value beside it.
- Depends on: REQ-011

### REQ-013 — A one-part edit does not return the scene, at 18 parts and at 100 parts
- Requirement: The result of the same one-part edit does not contain the entire scene in the 18-part keyed rack or in a 100-part fixture, discovery and inspection stay scoped and paged through the existing filtered discovery, scoped inspection and cursors, and the full state remains available when it is requested.
- Source: RH section 3 — "The same one-part edit in an 18-part and a 100-part fixture should not return the entire scene. Reuse existing filtered discovery, scoped inspection and cursors. Full state remains available when requested."
- Source: AC — the operations `discover` with a filter, a limit and a cursor, and `inspect` with a selector, fields, a limit and a cursor; G — no 100-part fixture was found at capture.
- Acceptance: A fixture with 100 parts exists as committed source in which the same one-part edit can be made, and a test performs that edit in it and in the 18-part rack.
- Acceptance: Neither result holds an entry for an unchanged part. The two results differ only in fields whose values differ between the fixtures, such as identifiers, hashes and counts, and their byte sizes are recorded side by side.
- Acceptance: An inspection scoped to the changed part returns that part without its siblings, a filtered discovery returns only the matching items with a cursor for the rest, and a request for the full state returns all 18 and all 100 parts, in pages where the existing limits require pages.
- Acceptance: The concise interface reaches these through the existing discovery, inspection and cursor code and adds no second implementation of them.
- Depends on: REQ-011

### REQ-014 — A refusal names the unchanged accepted revision
- Requirement: When a candidate is rejected or a request names a stale revision, the result says so and clearly identifies the accepted revision, which remains unchanged together with its source and its artifacts.
- Source: RH section 3 — "A rejected candidate must clearly identify the unchanged accepted revision."
- Source: RH section 3 — "Include an invalid edit and a stale-revision attempt. Verify the accepted source and unaffected parts are preserved when they should be."
- Source: GL — "Failed edits preserve accepted source/artifacts; failed evaluation cannot validate later state."
- Acceptance: An executed case submits the candidate of case N1: the outcome is a refusal, the result names the accepted revision, its diagnostics say what is wrong and what a valid value needs, and the accepted source and every stored artifact have the bytes they had before.
- Acceptance: An executed case submits a valid edit against a revision that is no longer the accepted one: the outcome is a refusal for staleness, the result names the current accepted revision, and the store is unchanged.
- Acceptance: In both cases a following valid edit against the named revision is accepted, which shows that the named revision is the usable one.
- Depends on: REQ-011

### REQ-015 — A timeout is an unknown outcome until it is reconciled
- Requirement: A connection timeout or a lost response is never reported as proof that no edit committed: the outcome is reported as unknown, it can be reconciled by the request identity, and a retry is safe for the accepted revision.
- Source: RH section 3 — "A connection timeout must not be reported as proof that no edit committed."
- Source: RH section 3 — the adapter needs "timeout/cancellation handling, revision-safe retry/reconciliation".
- Source: AG, check table, "Agent interface" — "Execute actual protocol cases, including failure/retry; schemas are insufficient."; AG — "Timeout proves neither termination nor failure."
- Acceptance: An executed case lets an edit commit and loses its response. The client is told that the outcome is unknown, with the request identity and the way to reconcile it; it is not told that the edit failed or did not commit.
- Acceptance: A reconciliation request with that identity returns the committed outcome and the resulting revision. For an edit that did not commit, it returns that fact and the accepted revision.
- Acceptance: Repeating the edit with the same request identity applies it at most once, and repeating it as a new request against the stale base revision is refused under REQ-014.
- Acceptance: A cancelled request leaves the accepted revision unchanged or reports the committed revision; no state between the two can be observed.
- Depends on: REQ-014

### REQ-016 — Artifacts are delivered as handles
- Requirement: Results name artifacts by handles that carry the source revision, the content hash, the media type, the byte size and the readiness state; the bytes are reached by a filesystem path where the client shares the filesystem and otherwise by a retrievable resource or download handle; and the legacy byte retrieval remains for old clients.
- Source: RH section 3 — "Return artifact handles with source revision, content hash, media type, byte size and readiness state. A filesystem path is appropriate when the agent shares that filesystem. Otherwise expose a retrievable resource or download handle."
- Source: RH section 3 — "Preserve legacy byte retrieval for old clients."
- Source: AC — the operation `artifact` returns chunks as `data_base64` with `next_offset`.
- Acceptance: A test requests the GLB of an accepted rack revision through the concise interface: the result is a handle with the five fields, and the bytes fetched through it have the stated size and hash.
- Acceptance: A second test fetches the same artifact as a resource through the adapter without a filesystem path, and the bytes are identical.
- Acceptance: A handle for an artifact that is not ready says so, and a handle whose source revision is no longer the accepted one says that it is stale.
- Acceptance: The chunked retrieval of the historical routes returns the same bytes as at the base revision.
- Depends on: REQ-010

### REQ-017 — One card and topic help come from one capability registry
- Requirement: The concise interface has one current authoring card that lists its supported operations and gives help on a topic on request, and the card and the help are generated from one capability registry that records source features, Agent operations, storage and export bindings and a support state for each entry.
- Source: RH section 3 — "Keep one current authoring card with supported operations and topic help on request."
- Source: RH section 10 — "Maintain one capability registry describing source features, Agent operations, storage/export bindings and support state. Generate the short card and detailed help from it. Distinguish experimental, implemented and released capability. A current entry point must not silently promote every experimental feature to a stable default."
- Source: RH section 2, correction 2 — "Cumulative feature membership does not prove Agent, storage or artifact compatibility."; PC — "They do not register an Agent service or infer compatibility from a numeric version."
- Source: T221, R05 — "Extend an explicit immutable registry for command choices, capabilities and shared descriptive or serialization data without merging distinct semantics or stores."
- Acceptance: One identified registry is the only place from which the card and the help text are produced; a test regenerates both and fails when a committed copy differs.
- Acceptance: Every registry entry has exactly one of the states experimental, implemented or released, the card shows the state of what it lists, and the concise interface itself is entered as experimental.
- Acceptance: The registry covers at least every operation and source feature that the concise interface exposes in this scope. Entries for further historical profiles and routes may follow later, and the report says which are not yet covered; R05 is not claimed complete.
- Acceptance: The card names each operation with its purpose and its required arguments, a help request returns the named topic only, and the byte sizes of the card and of each help topic are recorded.
- Acceptance: Each binding of a source feature to an Agent operation, a store or an artifact contract is stated in the registry; none is derived from the membership of a profile.
- Depends on: REQ-010

### REQ-018 — The production adapter stands outside the trial tree and calls the product service directly
- Requirement: A production Model Context Protocol adapter gives a model's client the concise interface by calling the product service directly; it is implemented outside the frozen trial tree, needs no part of the comparison runner, stays small, and leaves the reference package without runtime dependencies.
- Source: RH section 3 — "Keep the implementation small." and "It should call the product service directly rather than require the comparison runner. The historical bridge remains unchanged."
- Source: RH section 2, correction 1 — "Reuse its small forwarding design, then implement the missing product behavior outside the frozen trial tree. It is currently tied to trial environment variables, frozen tools and a runner socket."
- Source: RH section 5 — "Keep the core dependency-free."; AG — "Decide runtime dependencies, architecture and limits deliberately. Changing the standard-library reference needs a concrete reason, dependency/provenance review and evidence."
- Acceptance: The adapter starts and serves the concise interface in an environment that holds none of the variables `C274_BRIDGE`, `C274_TOKEN` and `C274_TOOLS`, no running trial runner, and no file of `docs/engineering/localized-repair-c274/` on its import path.
- Acceptance: `pyproject.toml` keeps `dependencies = []`. Where the adapter uses a third-party package at all, that package is optional, pinned with hashes, recorded with its role, and decided under the rule that AG gives for runtime dependencies.
- Acceptance: One entry document says how to start the adapter and how to connect a client to it; REQ-006 links it.
- Acceptance: The report gives the adapter's size in files and lines and names what it reuses of the bridge's forwarding design.
- Depends on: REQ-010

### REQ-019 — The adapter's protocol behavior is shown by executed cases
- Requirement: The adapter negotiates a supported protocol version, bounds its messages, validates requests against schemas, returns actionable errors, handles timeouts and cancellation, and serves resources, and each of these is shown by an executed protocol case.
- Source: RH section 3 — "The production Model Context Protocol (MCP) adapter needs supported version negotiation, bounded messages, schema validation, actionable errors, timeout/cancellation handling, revision-safe retry/reconciliation and resource retrieval."
- Source: AG, check table, "Agent interface" — "Execute actual protocol cases, including failure/retry; schemas are insufficient."
- Source: BR — the bridge answers `initialize` with the protocol version that the client names, whatever it is.
- Acceptance: Executed cases against the running adapter cover a client that names a supported protocol version and receives it, and a client that names an unsupported one and receives a version that the adapter implements or an error, never a confirmation of the unsupported version.
- Acceptance: A request over the declared size bound and a tool result over the declared bound are each answered by an error that names the bound, and neither changes the store.
- Acceptance: A request with a missing, an extra or a wrongly typed argument is refused by schema validation before it reaches the service, with an error that names the argument and what is expected.
- Acceptance: Every error names what failed, the accepted revision where one applies, and one next action.
- Acceptance: A tool call that exceeds its declared time limit and a tool call that the client cancels end as REQ-015 requires, and a resource request returns the artifact bytes of REQ-016.
- Acceptance: The cases run through the same entry point that a model's client uses, and their results are kept as evidence.
- Depends on: REQ-015, REQ-016, REQ-018

### REQ-020 — Blender 5.2.5 LTS is a separate, pinned external executable
- Requirement: Previews are rendered by Blender 5.2.5 LTS, run as an external executable with its own pinned scene and settings; the project's Python environment is not changed in order to import `bpy`, and the Blender installation and bindings of the historical comparison stay available and separate.
- Source: RH section 3 — "Use Blender **5.2.5 LTS as an external executable**, with its own pinned scene and settings. Do not replace the core Python environment to import `bpy`; the published `bpy==5.2.0` package targets Python 3.13, while the recorded local verification environment uses Python 3.12."
- Source: RH section 1 — "Keep the historical comparison's Blender installation and bindings available separately."
- Source: RH section 5 — "Pin any selected optional dependency and platform artifact with hashes. Record its role in artifact provenance and its tested reproducibility level. External applications retain separate environments."
- Source: BD — "The owner approved DEC-005 with the plan and, in this session before the download, the download of blender-4.3.2-macos-arm64.dmg (320,758,177 bytes) from download.blender.org and its placement outside every checkout."
- Acceptance: The owner approves the download before it happens. A dependency record gives the source address, the published checksum and its comparison, the installed location outside every checkout, the version and build that the executable reports, and the SHA-256 of the executable.
- Acceptance: The executable reports version 5.2.5, and a render refuses to start when the executable's hash differs from the record. Another patch release is used only after a recorded decision of the owner changes the pin.
- Acceptance: `.venv` keeps its interpreter and its packages, which `tools/doctor_local.py` shows, and no `bpy` package is installed into it.
- Acceptance: The installation under `../OntoKin-local/tools/blender-4.3.2-macos-arm64/` and the record BD keep their bytes, and the executable there still has the SHA-256 that BD states.
- Depends on: REQ-001

### REQ-021 — A procedural studio with fixed views produces a contact sheet
- Requirement: The render script builds a procedural studio with a ground plane, area lights and fixed views, and produces a contact sheet with the front, side, rear and three-quarter views of the accepted object.
- Source: RH section 3 — "Build a procedural studio with a ground plane, area lights and fixed views. Start with front, side, rear and three-quarter views on a contact sheet."
- Acceptance: The studio is built by the committed script from committed settings. The inputs of a render are the GLB of the requested revision, the script and its settings, and the record of a render lists them with their hashes.
- Acceptance: One preview request for the keyed rack returns one contact sheet that shows the four views, each labelled with its name.
- Acceptance: Two renders of the same revision with the same settings on this host have the same camera setups and image dimensions; whether the image bytes are identical is measured and reported, not assumed.
- Acceptance: A request can alter the scene only through declared options; it cannot supply a script, a file path or arguments for the executable.
- Depends on: REQ-020

### REQ-022 — The model receives a compact image, and a person a larger one
- Requirement: A requested preview is offered as a compact image that the model can view through its client's image or resource tools, and as a larger output for human inspection; a filesystem path alone is no delivery to a client that cannot open it.
- Source: RH section 3 — "Offer a compact preview to the model and a larger output for human inspection."
- Source: RH section 3 — "Small requested previews must be viewable through the client's image/resource tools; a path alone is insufficient if the client cannot open it."
- Acceptance: The compact preview's pixel dimensions and its byte bound are declared in the settings and recorded in its handle, and the compact image is delivered in a tool result or as a resource in a form that the model's client shows to the model as an image.
- Acceptance: The record of the model session of REQ-027 shows that the image reached the model: the client's record of the delivered image content, and the model's own description of something that only the image shows.
- Acceptance: The larger output is written outside the checkout and named by a handle with its path; it enters the model's context only when the model asks for it.
- Acceptance: A preview is rendered only on request, and no edit result carries an image.
- Depends on: REQ-016, REQ-021

### REQ-023 — Framing does not hide a change of scale
- Requirement: Camera placement may start from the bounding box, but between revisions that are compared the framing is preserved or the image displays the object's dimensions, so that a change of scale stays visible.
- Source: RH section 3 — "Camera placement may begin from the bounding box, but preserve framing across compared revisions or display dimensions; automatic reframing can conceal a scale change."
- Acceptance: A control renders two accepted revisions of the rack that differ only in one length, the second as the preview that follows the first. Either both use the first render's camera setup, or each image shows the overall dimensions with their units; the handle records which.
- Acceptance: In that control the difference can be found from the two images alone: the changed extent differs in pixels under the preserved framing, or the displayed dimensions differ.
- Acceptance: A request can ask for a fresh framing explicitly, and the handle then says that the framing changed.
- Depends on: REQ-021

### REQ-024 — Every image is bound to what produced it, and becomes stale after an edit
- Requirement: Every rendered image is bound to its source revision, to the hash of the GLB, to the camera setup, to the renderer version and to the settings, and a preview of an earlier revision is marked stale once a later edit is accepted.
- Source: RH section 3 — "Bind every image to its source revision, GLB hash, camera setup, renderer version and settings. Mark older previews as stale after an edit."
- Source: RH section 3 — "artifacts are revision-bound", among the completion conditions.
- Acceptance: Each image's handle or metadata record names the five bindings, and a check recomputes the GLB hash and compares the revision with the store.
- Acceptance: After an accepted edit, a request for the earlier preview returns it marked stale, with the revision it belongs to and the current accepted revision; no result presents it as the current object.
- Acceptance: The GLB that is rendered is the artifact of the accepted revision that the request names, never a candidate's.
- Depends on: REQ-016, REQ-021

### REQ-025 — A failed render changes nothing and presents nothing as fresh
- Requirement: A render that fails, exceeds its declared time limit or is cancelled leaves the accepted object and the earlier valid artifacts as they were, and no earlier image is presented as the result of the failed request.
- Source: RH section 3 — "A failed render must preserve the accepted object and previous valid artifacts without presenting them as fresh."
- Source: RH section 3 — the adapter needs "timeout/cancellation handling"; GL — "Ordinary source execution ceilings: **100,000 operations and 30,000 ms**."
- Acceptance: Executed cases cover a missing or wrong executable, a render that the script aborts, a render stopped at its declared time limit and a cancelled render. In each the result is an error with one next action, the accepted revision and the stored artifacts keep their bytes, and no partial image is registered as an artifact.
- Acceptance: After each case, a request for the latest preview returns the earlier image only with its own revision and its valid or stale state, never as the outcome of the failed request.
- Acceptance: A render runs outside source evaluation: the ordinary ceilings keep applying to source execution, and the render's own time limit is declared in its settings.
- Depends on: REQ-024

### REQ-026 — Rendering neither repairs nor reshapes the authored object
- Requirement: No Blender modifier and no mesh operation silently repairs or reshapes the authored object; rendering supplies only lighting and a declared material realization; imported normals and silhouettes are inspected; and the existing strict-normal failure stays failed.
- Source: RH section 3 — "No Blender modifier may silently repair or reshape the authored object. Rendering may supply lighting and a declared material realization. Inspect imported normals and silhouettes; attractive lighting cannot close the existing strict-normal failure."
- Source: RH section 6 — "Keep one authored geometry and material intent across the web viewer, Blender and Unreal. Destination coordinate conversion and declared material realization are allowed; undeclared geometry changes are not."
- Source: ST — "Strict-normal failure/finite Blender shading loss remain; exact save/reopen persistence does not imply lossless normals."
- Acceptance: The render script applies no modifier, no merging of vertices, no recalculation of normals and no other mesh edit to an imported object. A check after import compares vertex counts and positions with the GLB under the declared coordinate conversion and fails on a difference beyond the declared numerical tolerance.
- Acceptance: The geometry that Blender renders is the delivered GLB of the accepted revision; no second export path exists for rendering.
- Acceptance: The material realization that the script applies is declared in the settings and repeated in the image's metadata: which material values of the GLB it uses, and what it adds.
- Acceptance: For the keyed rack the report says what was inspected of the imported normals and of the silhouettes in the four views, by which method, and what differences were found.
- Acceptance: STATUS and the report keep the strict-normal failure as failed, and no text of this scope cites a render as evidence about normals.
- Depends on: REQ-021

### REQ-027 — A model performs the loop on the keyed rack through the ordinary interface
- Requirement: An AI model, working only through the ordinary interface, inspects the keyed rack, makes a valid localized edit, requests and inspects the preview of the result, and makes a second edit that follows from that feedback.
- Source: RH section 3 — "**Deliver a model-driven edit, inspect, render and revise loop on the existing keyed rack.** This is the first useful product result."
- Source: RH section 3 — "The model must use the ordinary interface to inspect the rack, make a valid localized edit, request and inspect its preview, and make a second edit from that feedback."
- Source: OP, requirement R3 — "An AI model can author 3D shapes and animations with OntoKin that are beautiful, precise, reliable and easy to work with."
- Acceptance: The session's record shows, in this order: an inspection of the rack, an accepted edit of one part, a preview request for the resulting revision, the delivery of that preview to the model as an image, and a second accepted edit.
- Acceptance: Every action of the model on the rack in that session is a tool call of the production adapter; the session gives the model no other tool that reads or writes the store, the source or the artifacts.
- Acceptance: The instructions given to the model do not supply the second edit. The model states its reason for the second edit in its own words, and that reason refers to what the preview shows.
- Acceptance: After each accepted edit the accepted source differs from its predecessor only in the edited part's parameter, and the unrelated parts keep their identities and values; a comparison that reads the stored source and artifact bytes directly shows it.
- Acceptance: The model's session is a conversation of its own. The session that developed the interface does not author the model's tool calls, and whatever it or a person adds to the model's session is recorded as an intervention under REQ-031.
- Depends on: REQ-012, REQ-019, REQ-022, REQ-024, REQ-030

### REQ-028 — The model's sessions include an invalid edit and a stale-revision attempt
- Requirement: The model-driven exercise includes an invalid edit and a stale-revision attempt, and after each of them the accepted source and the unaffected parts are verified to be preserved.
- Source: RH section 3 — "Include an invalid edit and a stale-revision attempt. Verify the accepted source and unaffected parts are preserved when they should be."
- Source: RH section 9 — "invalid-edit recovery" is among the engineering measurements that continue.
- Acceptance: In a model session a candidate that the interface must refuse is submitted and is refused under REQ-014, and the record shows what the model did next.
- Acceptance: In a model session an edit is submitted against a revision that is no longer accepted and is refused under REQ-014, and the record shows what the model did next.
- Acceptance: After each of the two, a comparison of the stored accepted source and artifacts with their state before shows no change.
- Acceptance: The account says how each situation arose: by the model's own action, by its instructions, or by a second client that changed the store.
- Depends on: REQ-014, REQ-027

### REQ-029 — The interface is exercised on a second, small object
- Requirement: A model exercises the same interface on a small new assembly or on a meaningful variant of the rack, so that the result does not rest on the one fixture.
- Source: RH section 3 — "Also exercise the interface on a small new assembly or meaningful variant."
- Source: RH section 2, correction 10 — "Maintain a small non-car generalization case for each new capability family. Reuse it across stages."
- Acceptance: The second object is committed source that was not the fixture of the interface's development; the report says whether it is a new assembly or a variant, and in what it differs from the rack.
- Acceptance: A model session inspects it, makes one valid localized edit, and requests and views a preview, all through the production adapter and with the same card.
- Acceptance: The interface, the adapter and the render path contain no branch that is specific to the rack or to the second object, which a search of their code shows.
- Depends on: REQ-027

### REQ-030 — The owner names and authorizes the model before its first session
- Requirement: Which model performs the exercise, through which client and at whose cost is the owner's recorded choice, made before the first model session, and no model call and no paid execution starts without it.
- Source: RH section 1 — "Continue ordinary engineering measurements and real model use."
- Source: AG — "Do not wait for hosted CI, retry blocked jobs or enable paid execution."; E6 — the owner's direction of October 19, 2026 against paid execution.
- Source: ST — C275 ran "with `claude-opus-5-5` at effort `medium` through Claude Code on the owner's subscription", and "The owner authorized a ceiling of 19,958,400 counted tokens, the maximum authorized exposure, not a forecast."
- Acceptance: A record made before the first session names the model, the client and its version, how a session is started, what a session can see besides the interface, and the owner's authorization with its date and, for metered use, its ceiling.
- Acceptance: The record of every model session names the model identity that the client reports.
- Acceptance: Tests of the adapter with a scripted client need no such authorization and are never counted as model sessions.
- Depends on: REQ-001

### REQ-031 — A short account records how the model used the interface
- Requirement: A short account records the model's instructions, every intervention, the tool calls, the response bytes, the latency and the failures of the model sessions, and presents them as usability evidence and not as a comparison.
- Source: RH section 3 — "Keep a short account of model instructions, interventions, tool calls, response bytes, latency and failures. This is usability evidence, not a comparative advantage study."
- Source: ST, on C274 — "The client adds lines to every thread, the account's email address among them, so isolation from the account identity is not established."
- Acceptance: The account reproduces the instructions as they were given, lists every message that a person or another agent added to a session with its reason, and gives for each tool call its name, the bytes of its result and of its envelope, and its duration.
- Acceptance: It gives the time from each accepted edit to the delivery of the preview that followed it, and lists every failure, refusal, timeout and repeated call with what the model did next.
- Acceptance: It names the model, the client, the number of sessions and what the sessions could see, and says that one model on one host with these objects supports no statement about other models, other objects or an advantage over another workflow.
- Acceptance: The committed account contains no account identifier, no email address and no home-directory path; the raw session records stay outside Git under REQ-033.
- Depends on: REQ-027, REQ-028, REQ-029

### REQ-032 — Sizes and round trips are measured before and after on the same fixture
- Requirement: The engineering measures are taken on the keyed rack before and after the interface work, with the same edit, and are reported without being presented as a new general advantage result.
- Source: RH section 9 — "Continue inexpensive engineering measurements: response bytes, tool round trips, edit-to-preview latency, tessellation time and memory, model interventions, invalid-edit recovery and geometry checks. Measure before and after interface work on the same fixture, without presenting this as a new general advantage result."
- Acceptance: With a scripted client, the bytes of each response and the number of tool round trips for the sequence of an inspection, case V1 and the retrieval of the GLB are measured on the existing `ontokin.agent/0.2` route at the scope's base revision and on the concise interface at its final revision, from the same starting source.
- Acceptance: The table of both runs is committed with the commands that reproduce it, and it marks as new the measures of RH's list that have no earlier value, such as the edit-to-preview latency.
- Acceptance: Tessellation time and memory are reported as not applicable to this scope, which adds no tessellation.
- Acceptance: The report draws no conclusion about tokens, about another workflow or about a general advantage from these numbers.
- Depends on: REQ-012

### REQ-033 — Generated outputs stay outside Git and can be regenerated
- Requirement: Generated GLBs, renders and raw model transcripts are kept outside ordinary Git; the source, the small necessary fixtures, the scripts and the content-hash manifests are committed; the evidence stays recoverable, with a command that regenerates it from a fresh checkout; and no Git LFS and no paid storage is added.
- Source: RH section 6 — "Keep generated GLBs, renders and raw model transcripts outside ordinary Git. Commit source, small necessary fixtures, scripts and content-hash manifests. Retain recoverable evidence and a fresh-checkout regeneration command; a manifest that points only to an unavailable local cache is not a durable result. Do not add Git LFS or another paid storage dependency as an incidental part of this scope."
- Source: LS — "Write driver output **outside the checkout**."; WF, PROTOCOL section 8 — "an ignored directory on one disk is no backup."
- Source: ST, on C275 — "The raw records are preserved outside the repository, inventoried, with an archive and a verified copy on the Mac internal disk."
- Acceptance: No GLB, image or raw session record that this scope produces is tracked, apart from a small fixture that a committed test reads and that the manifest lists as such. The others lie in a named directory beside the clone, and a committed manifest lists each with its size, its SHA-256, its source revision and the command that produced it.
- Acceptance: One documented command, run in a fresh checkout of the final revision with the pinned Blender present, regenerates the GLBs and the renders, and its result is compared with the manifest; the report says which outputs match byte for byte and which only in their bindings.
- Acceptance: The raw session records, which cannot be regenerated, exist in a second copy on another disk, and the manifest gives both places and one hash.
- Acceptance: `.gitattributes` and the root `.gitignore` keep their bytes, and no storage service is added.
- Depends on: None.

### REQ-034 — The routine driver resolves the macOS temporary directory itself
- Requirement: `tools/check_local.py` resolves the macOS temporary directory itself and passes the resolved value to its child processes, so that the routine check gives the same result with and without the caller's workaround, while every expected artifact and every numerical expectation stays as it is.
- Source: RH section 10 — "Resolve the macOS temporary directory in the driver and propagate the resolved value to child processes. The recorded setup distinguishes the 307 path-related failures from the remaining artifact-byte mismatch. Its floating-point explanation is an inference, not a confirmed diagnosis. Preserve expected artifacts and use a minimal cross-platform reproducer before changing numerical expectations."
- Source: LS — "On macOS give the driver a resolved temporary directory. The default one is reached through a symbolic link, and tests that refuse symlinked ancestors then do not pass" and "307 distinct unit tests do not pass with the default directory, and one with the resolved one."
- Source: AG — "Never change expectations to pass tests."
- Acceptance: On the owner's Mac the driver, started without a `TMPDIR` override, runs its child processes with a temporary directory that has no symbolic link among its ancestors, and its unit step shows the result that the override gives today: the 307 path-related tests pass.
- Acceptance: Focused tests of the driver cover a symlinked default directory, an already resolved one and an explicit value of the caller, which is respected.
- Acceptance: No expectation file changes. `test_force_contract.ForceContractReviewTests.test_original_corpus_and_author_remain_byte_identical` stays recorded as main's known failure with its cause labelled as inferred, and no numerical expectation is changed without a minimal reproducer that has run on a second platform.
- Acceptance: LOCAL-SETUP says that the driver no longer needs the override and keeps the override for the commands that still need it.
- Depends on: None.

### REQ-035 — The visual-verification environment is rechecked and prepared with Node.js 22
- Requirement: The actual state of Node on the owner's Mac is rechecked, and the `visual-verification` profile is prepared with its pinned Node.js 22 beside the other Node installations.
- Source: RH section 10 — "Prepare the selected visual-verification environment with its pinned Node 22 alongside other Node installations. Recheck the actual machine rather than treating the recorded Node 25 state as current."
- Source: LS — "The target is **Node.js 22**; other major versions are a mismatch, although the driver's own preflight accepts Node.js 18 or later." and "The setup tool does not install Node.js."; ST — "`visual-verification` is not prepared."
- Acceptance: A record states the Node versions found on the machine at that time and which of them is first on `PATH`.
- Acceptance: Node.js 22 is installed by the machine's existing mechanism after the owner's approval, without removing or replacing another installation, and `tools/doctor_local.py` reports the profile `visual-verification` ready when it is given that Node.
- Acceptance: The dependencies under `tools/node_modules` are replaced only under LOCAL-SETUP's rule, when no process uses them.
- Acceptance: The readiness of the profile is reported as environment readiness only, not as a visual check that has run.
- Depends on: None.

### REQ-036 — A fast focused subset serves daily work without replacing a required check
- Requirement: A fast, focused subset of checks for the area that this scope changes can be run in daily work, and it is labelled as no replacement for the integration and release checks.
- Source: RH section 10 — "Add fast focused daily subsets without pretending they replace integration or release checks."
- Acceptance: One documented command runs the focused tests of the concise interface, the adapter and the render path, and the report gives its duration on the owner's Mac beside the duration of the routine driver.
- Acceptance: The command's own output and its documentation say that it replaces neither `tools/check_local.py` nor any release check, and no integration record cites it in their place.
- Depends on: None.

### REQ-037 — Obsolete lease narratives move from STATUS.md into preserved history
- Requirement: The obsolete lease narratives are moved from `STATUS.md` into linked, preserved history, and the current action, the active ownership, the unresolved failures and the domain dispositions stay prominent.
- Source: RH section 10 — "Move obsolete lease narratives out of `STATUS.md` into linked preserved history. Keep current action, active ownership, unresolved failures and domain dispositions prominent. This is housekeeping within useful scopes, not another standalone phase."
- Source: E9 section 6 — "Keep current STATUS short: released capability, integrated development capability, current owner/scope, exact latest evidence, known blockers and the next unmet goal. Detailed history belongs in linked records and the reconciliation manifest."
- Source: ST — the section "Main integration lease" holds the current state and, below it, a chain of paragraphs that each begin "Previous lease: released."
- Acceptance: Every moved paragraph appears with identical text in one history file that STATUS links; nothing is deleted or reworded.
- Acceptance: STATUS keeps the lease's current state and owner, and its sections on the current action, the product state, the verification limits and the branches.
- Acceptance: The integrator makes the move as one commit that contains nothing else, and the documentation verifier and the workflow check pass on it.
- Depends on: None.

### REQ-038 — The increment is delivered in the experimental lane
- Requirement: The scope is delivered as an experimental increment with a short specification, examples, focused tests and visible output, and no existing required integration check is narrowed.
- Source: RH section 10 — "Use a short specification, examples, focused tests, visible output and independent review for an experimental increment. At integration, also run the impacted legacy checks and the current required routine driver."
- Source: RH section 10 — "Full finite release acceptance belongs at named release milestones. OK-ENG-009 already permits experimental integration; narrowing any existing required integration checks needs an explicit policy change."
- Source: E9 section 1 — the state "Integrated development": "The identified increment satisfies the development gates below; the broader feature remains incomplete or experimental."
- Acceptance: A short specification of the concise interface exists: its operations, its result schema, its errors, the handles and the render request, with at least one worked example of each operation, and tests execute the examples.
- Acceptance: The visible output of the scope is the contact sheets of the rack before and after the model's edits and of the second object, each reachable from the report.
- Acceptance: The integration record names the state "integrated development" for the interface, the adapter and the render path, and claims no release.
- Acceptance: No check that AGENTS or OK-ENG-009 requires at integration is dropped, shortened or replaced, and no policy file is changed to permit that.
- Depends on: None.

### REQ-039 — Contracts are versioned by compatibility, and no new family is created
- Requirement: This scope creates no new language profile, store format or export contract, gives a new version only to a contract whose public behavior changes, and makes neither a migration of profiles nor a consolidation of the stores a prerequisite of the loop.
- Source: RH section 1, question 3 — "Stop creating a complete language/protocol/store/export family automatically for every feature. A stage is a release cadence, not a substitute for semantic versioning. Preserve existing contracts and introduce explicit migrations only where needed."
- Source: RH section 10 — "Consolidate shared code incrementally when a feature touches it; use tested adapters or explicit migrations. Avoid a large rewrite of all 22 routes before delivering the first lean loop. Stage releases collect coherent capabilities; version only the contracts whose public behavior changes."
- Source: RH section 8, stage 1 — "Whole-store consolidation is not a prerequisite."; RH section 3 — "Do not make a complete profile migration, curved body shell or Unreal installation a prerequisite."
- Acceptance: The only new public identifiers of this scope are those of the concise interface and of the adapter. No source profile, no `ontokin.agent/0.N` route, no store schema and no GLB contract version is added, and the keyed rack is served from its existing construction-0.1 source, its program store and its GLB/0.2 delivery with the semantic sidecar.
- Acceptance: Shared code is changed only where the interface needs it, each such change is listed with the legacy tests that cover it, and no historical route is rewritten.
- Acceptance: The report lists which historical routes the concise interface can reach in this scope and which it cannot, and claims nothing for the others.
- Depends on: REQ-010

### REQ-040 — GOAL's invariants and the ordinary ceilings hold through the new interface
- Requirement: Requests through the concise interface keep the authority of accepted `.ok` source, stable identities, revision safety, the atomicity of failures and the ordinary source execution ceilings of 100,000 operations and 30,000 ms.
- Source: RH section 1 — "Keep OntoKin responsible for source meaning, dimensions, identities, relationships and checked delivery."
- Source: RH section 5 — "Preserve the ordinary source ceilings of **100,000 operations and 30,000 ms**."
- Source: GL — "Ordinary source execution ceilings: **100,000 operations and 30,000 ms**. Explicit larger requests require current host authority; animation duration separate."
- Acceptance: An edit through the interface produces the same accepted source bytes, the same revision identity and the same artifact bytes as the same edit through `ontokin.agent/0.2`, which a test shows for case V1.
- Acceptance: A request that exceeds a ceiling is refused through the interface with the service's own diagnostic and without effect, and the interface grants no larger ceiling than the service's host policy grants.
- Acceptance: No result of the interface reports a candidate, a render or an inspection as accepted source.
- Depends on: REQ-010

### REQ-041 — The checks that the changed scope requires are run, and main's known failures are classified
- Requirement: The checks that AGENTS names for the actual changed scope are run fresh on the owner's prepared environment, together with the impacted legacy checks and the routine driver, and main's known failures are classified by the baseline rule.
- Source: RH section 10 — "At integration, also run the impacted legacy checks and the current required routine driver. Shared language, numerical, Agent or export changes can affect more than the new example."
- Source: AG — the check table, and "A failure, error or skip that main shows too, with the same test ID and reason, is a known baseline: record it and merge. Only a new or worsened failure blocks."
- Source: E9 section 3 — "For changes to shared language, construction, numerical, Agent or delivery machinery, use the complete inherited regression cohort."
- Acceptance: `tools/check_local.py` is run through `.venv/bin/python` with its output outside the checkout. For the runtime change the unit suite and the conformance command are run; for the interface, the executed protocol cases of REQ-019; for documentation, the documentation verifier; for workflow records, `tools/chat_workflow.py check`; for the driver change, its focused tests.
- Acceptance: Where a required check also fails on main, the branch's run is compared with main's run on the same host by test ID and reason, both results are kept, and only a new or worsened failure blocks.
- Acceptance: Each check's record names the revision, the interpreter, the command, the result and what was not run; a check that was not run is reported as not run.
- Acceptance: Whether the Agent/0.5 cohort and the exporter and viewer checks apply is decided from the files actually changed, and the decision is recorded with its reason.
- Depends on: None.

### REQ-042 — An independent reviewer accepts the exact candidate
- Requirement: An actual separate reviewer inspects the exact candidate against this document's requirements, its mandatory findings are resolved, and the affected changes are reviewed again.
- Source: RH section 3 — "the applicable integration checks and independent review are complete", among the completion conditions.
- Source: WF, PROTOCOL section 5 — "Required independent review: reviewer identity, inspected candidate, acceptance criteria. Resolve mandatory findings; re-review affected changes; self-review cannot close this gate."
- Source: WF, ROLE — "Independence requires an actual separate worker inspecting the candidate."
- Acceptance: The review record names the reviewer, the inspected commit and a verdict for each requirement of this document.
- Acceptance: The reviewer runs the adapter itself: the steps of the loop with a scripted client, the two refusals of REQ-014 and one failed render, and it views the contact sheets.
- Acceptance: Every mandatory finding is closed by a change or by the owner's recorded decision, the changed parts are reviewed again, and a self-review does not close this requirement.
- Depends on: REQ-041

### REQ-043 — The reviewed work is integrated, and the scope closes on the local closing state
- Requirement: The reviewed candidate is integrated into main under the repository's lease and expected-head procedure, the resulting main is verified, and the scope closes on the closing state of local mode.
- Source: WF, PROTOCOL section 7 — "Integration order: review against current main; resolve dependencies/conflicts; conditional nonforce update or protected expected-head PR merge; read back actual merge commit/tree; applicable resulting-main checks."
- Source: WF, HANDOFF, local sessions — "**Local scope completion** needs all task acceptance, verified integration and resulting main, observed branch and worktree disposition, and a closing report."
- Acceptance: The integration record names the base, the candidate and the merge commit, the lease's acquisition and release, the checks on the resulting main and their results.
- Acceptance: STATUS and CURRENT name the result, its limits and the next unmet gate, which is the owner's choice among the following stages; the branch and worktree disposition is observed and recorded, and the push state is read from the remote.
- Acceptance: The closing report says for each requirement of this document whether it is met, with its evidence, and names every requirement that is not met.
- Depends on: REQ-042

### REQ-044 — Results are described within their limits
- Requirement: Every record and document of this scope describes its results within their limits and claims no advantage, no release and no destination support.
- Source: RH section 9 — "Neither a beautiful render nor a smaller reply establishes a general advantage."
- Source: RH section 3 — "This is usability evidence, not a comparative advantage study."; RH's suggested wording — "No comparative advantage is claimed."
- Source: AG — "Claim no untested destination, universal numerical accuracy, unrun benchmark/job or whole-product coverage from a small corpus."
- Acceptance: The report states its limits in one place: an experimental interface; one host; the named model and number of sessions; the keyed rack and one second object; a Blender render as a preview and not as a destination qualification; 2,048 bytes as an engineering target.
- Acceptance: No text of the scope says that X3 was measured, that tokens were reduced, that OntoKin is better than another workflow, or that a later stage exists.
- Depends on: None.

### REQ-045 — The scope stays small and inside its time box
- Requirement: The scope is planned against RH's proposed time box of two to three working days for the first authoring increment, ends with a result that can be inspected, and answers a missed time box with a smaller result or an explicit revised technical decision instead of an automatic extension.
- Source: RH section 8 — "Time-box implementation scopes in working days and end each with an inspectable result. Suggested planning defaults are two to three working days for the first authoring increment" and "A missed time box should produce a smaller result or an explicit revised technical decision, not an automatic extension of the same infrastructure task."
- Source: RH section 3 — "Do not add a new general workflow system to deliver it."
- Source: AG — "When checking would cost far more than the change it checks, tell the owner plainly before going on."; OP, section 4.5 — "Keep each gate in proportion to its change."
- Acceptance: The plan states its time box in working days and the inspectable result at its end, and the task record notes the working days actually used.
- Acceptance: When the time box is passed, the task record holds either a named smaller result or a named revised technical decision with its reason, the owner is told of it in plain words, and the same infrastructure task is not simply continued.
- Acceptance: The scope adds no general workflow system, no new mechanism for tracking tasks, and no gate beyond those that AGENTS, OK-ENG-009 and this document name.
- Acceptance: A check or gate that would cost far more than the change it checks is reported to the owner before it is run.
- Depends on: None.

### REQ-046 — Nothing of a later stage is started
- Requirement: No work of the Unreal trial, of curved geometry, of the material qualification, of the car, of textures, of authored motion or of engine simulation is started in this scope, and none of them is made a prerequisite of the loop.
- Source: RH section 3 — "Do not make a complete profile migration, curved body shell or Unreal installation a prerequisite."
- Source: RH section 4 — "Run this as an independent, small scope alongside the authoring loop when the local environment is ready."; RH section 8, the stage table.
- Acceptance: The scope's branch adds no curve, surface, revolution, mirror, texture, material-extension or physics feature to the language, installs no Unreal Engine, and adds neither Manifold nor OpenCASCADE.
- Acceptance: The updated STATUS names the later stages as not started, and the parallel Unreal feasibility trial as a separate scope that awaits the owner's selection.
- Depends on: None.

### REQ-047 — Failures stay visible
- Requirement: Every failure, timeout, refusal, interruption and unknown outcome of the scope is kept in its records and reported, and no earlier failed evidence is changed.
- Source: AG — "Expose unsupported behavior, loss, failure, stale results." and "Preserve product/semantic/foundation/diagram/maintenance history, archive hashes and failed evidence; record new decisions/results separately."
- Source: WF, PROTOCOL section 5 — "Distinguish passed/failed/not-run; preserve failures/interruptions."
- Acceptance: The report lists every failed or interrupted run of a check, a render and a model session with its cause or with the words "cause unknown"; a failed model session stays in the account and is not silently replaced by a later successful one.
- Acceptance: No expectation, tolerance or historical record is changed to make a check pass.
- Depends on: None.

## Decisions

- D01 — One document for one scope. RH separates seven stages and names one immediate next scope, the authoring loop of its section 3, into which it folds stage 0. This document carries stage 0 and stage 1 only. Stage 1U and stages 2 to 5 are listed under "Out of scope", with RH's conditions summarized under "Captured user intent"; they are not requirements here.
- D02 — RH is a recommendation that the owner supplied. Its statements about the next scope are captured as requirements because the owner made it the subject of this document. They are settled by the owner's approval of this document, not by this capture. Each checkable statement was compared with the repository, and the table "RH's statements checked at capture" gives the result. None was contradicted, and seven facts that RH does not mention were added.
- D03 — No selection is recorded. RH recommends, CUR says that the next action awaits the owner's direction, and LOCAL-START-HERE tells a session with no selected scope to report the state and ask. The invocation of to-trd asks for requirements. The selection is therefore a separate act of the owner (REQ-001), and the approval of this document approves the requirements only.
- D04 — Who decided what. The owner's five answers are in OP, in the owner's words. RH says that the owner accepted the Unreal target of question 1 and asked the reviewer to decide questions 2 to 4. This capture could read neither that acceptance nor that request, because they were not given in a local session. They rest on RH's statement, and the owner's approval of this document settles them. The decision record names these sources apart (REQ-002).
- D05 — Stage 0 comes first inside the scope. RH folds the adoption into the first implementation scope. GL defers MCP transport, vehicle systems, appearance and textures and live-engine behavior until they are selected, and D252 allows an implementation only after such a selection. REQ-002 therefore asks that the commit with the decision record precedes the first commit that changes the product package or adds the adapter. The other documents of the adoption may follow in the same scope, and `README.md` is updated only when the loop exists (REQ-007).
- D06 — The wording of GOAL is the owner's. RH offers its wording under the heading "Suggested concise current-priority wording for the new decision and GOAL update". OP says of the direction change: "you approve the exact wording." REQ-004 therefore treats RH's wording as the starting text and asks for the owner's recorded approval of the exact change before it is integrated.
- D07 — The Unreal boundary document belongs to the Unreal scope. RH's table of documents "to update during adoption" lists a new Unreal editor boundary that pins "5.8.4, the tested mapping, capture route and limitations". A tested mapping and a capture route exist only after the trial of stage 1U. In this scope the decision record names the target and says that the existing UEFN document is a conceptual boundary (REQ-003); the boundary document itself is written by the Unreal scope. The owner's approval settles this reading.
- D08 — RH's process items are captured so that they are not lost. RH's section 10 asks for four things that its stage table does not place: the driver's temporary directory, the visual-verification environment with Node.js 22, fast focused subsets, and the lease history in STATUS. RH calls the last "housekeeping within useful scopes, not another standalone phase". They are REQ-034 to REQ-037. No requirement of the loop depends on them, a blocker in one of them is recorded once and holds nothing else back, and RH says of main's known failures that "repairing one must not become a prerequisite for unrelated useful work".
- D09 — The model of the loop has a session of its own. RH asks for "a short account of model instructions, interventions, tool calls, response bytes, latency and failures". Instructions and interventions presuppose a model session that is distinct from whoever instructs and intervenes. REQ-027 therefore asks that the session which developed the interface does not author the model's tool calls, and REQ-030 that what a session can see is recorded. RH asks for no stricter isolation, and none is required here. Which model and which client serve is the owner's choice inside the scope (REQ-030), as it was in C274. The owner's approval settles this reading.
- D10 — Case V1 is the measured edit, and case N1 the refused one. RH names "the routine successful one-object rack edit" without naming the edit. V1 is the frozen valid edit of the keyed rack, and R275 measured the existing route with it, so the same edit gives the comparison before and after that RH asks for (REQ-012, REQ-032). N1's candidate serves as the invalid edit of the executed case in REQ-014. The model's own edits in REQ-027 to REQ-029 are not fixed by this document.
- D11 — The 100-part fixture has to be made. RH speaks of "an 18-part and a 100-part fixture"; no fixture with 100 parts was found at capture. REQ-013 asks for one in which the same one-part edit can be made. RH gives the 2,048-byte target for the rack only; for the 100-part fixture REQ-013 asks that the result does not grow with the unchanged parts, and sets no byte target of its own.
- D12 — The invalid edit and the stale-revision attempt occur inside a model session. RH writes "Include an invalid edit and a stale-revision attempt" directly after the sentence on what the model must do, and counts "invalid-edit recovery" among the measures of model use. REQ-028 therefore asks for both in a model session, beside the executed protocol cases of REQ-014 that need no model. How the two situations arise in a session is left to planning.
- D13 — The second object is exercised, not created, through the interface. RH's first scope is to "edit, inspect, render and revise", and it asks to "exercise the interface on a small new assembly or meaningful variant". Creating an object through the interface belongs to RH's overall loop and to stage 3, whose gate reads "The model can create and make meaningful localized edits without routine manual mesh surgery." REQ-029 therefore lets the second object be prepared as source. The owner's approval settles this reading.
- D14 — The turntable and the web viewer are outside this document. RH writes "Add a turntable after the still-image loop works" and "Improve the web viewer incrementally after the same accepted artifact renders correctly". Neither appears in RH's completion condition for the scope. They are listed under "Out of scope" and need their own selection.
- D15 — C272's command is run again. REQ-010 asks that the scripted qualification of C272 still passes at the final revision. RH asks to preserve the historical Agent/0.2 responses, and that command judges the actual source and GLB bytes of the frozen cases with the unchanged C255 checker. Running it again shows that the new interface left the existing route as it was.
- D16 — Acceptance lines that go beyond the words of a source only make a sourced requirement observable; they add no new outcome. Examples are the line that the instructions do not supply the second edit (REQ-027), the search for fixture-specific branches (REQ-029), the second copy of the raw session records (REQ-033), and the rule that a request cannot supply a script or arguments to the renderer (REQ-021).
- D17 — The decisions that the scope needs from the owner, and where each is recorded: the selection of the scope (REQ-001); the approval of GOAL's exact wording (REQ-004); the approval of the Blender download, and of a changed pin if one is ever needed (REQ-020); the model, its client and its authorization (REQ-030); and the approval of the Node.js 22 installation (REQ-035). This document records none of them.
- D18 — Preservation allows one kind of change. RH asks to preserve earlier decisions and records "as history", and continues: "Add current supersession/disposition links rather than rewriting what earlier work established." REQ-008 and REQ-009 therefore permit in those files only an added link or note that points to the decision record, and in the frozen inputs, evidence, code and admission records of the comparison no change at all.
- D19 — RH's version pins are used as RH gives them. A search at capture confirmed the Blender 5.2 LTS line with its support window and the existence of the 5.8.4 hotfix notice and of the `bpy` 5.2.0 package; it did not confirm the patch number 5.2.5 or the package's Python requirement. REQ-020 asks the implementation to record what the installed executable actually reports, and lets only the owner change the pin.
- D20 — How RH's parts and the owner's words map to this document's requirements:

| Source | This document |
| --- | --- |
| RH section 1: the decision, the four answers, who decided | REQ-002, REQ-003, REQ-039 |
| RH section 1: the two version pins | REQ-020; REQ-003 for 5.8.4 |
| RH section 2: the priority change; PRD section 5.2 | REQ-002, REQ-008 |
| RH section 2: the reading of C275 | REQ-003 |
| RH section 2: corrections 1, 2, 3 and 10 | REQ-018; REQ-017 and REQ-039; REQ-009; REQ-029 |
| RH section 2: corrections 4 to 9 | Later stages; out of scope |
| RH section 3, interface: identity and history | REQ-010 |
| RH section 3, interface: the edit result; the rejected candidate; the timeout | REQ-011; REQ-014; REQ-015 |
| RH section 3, interface: 2,048 bytes and the two sizes | REQ-012 |
| RH section 3, interface: 18 and 100 parts, discovery, full state | REQ-013 |
| RH section 3, interface: handles, viewable previews, legacy retrieval | REQ-016, REQ-022 |
| RH section 3, interface: the card; the adapter | REQ-017; REQ-018, REQ-019 |
| RH section 3, preview: Blender; the studio and the contact sheet | REQ-020; REQ-021 |
| RH section 3, preview: compact and larger output; framing; bindings and staleness; a failed render | REQ-022; REQ-023; REQ-024; REQ-025 |
| RH section 3, preview: no modifier, normals and silhouettes, the strict-normal failure | REQ-026 |
| RH section 3, preview: the turntable; the web viewer | Out of scope (D14) |
| RH section 3, completion: the loop; the invalid edit and the stale attempt; the second object; the account | REQ-027; REQ-028; REQ-029; REQ-031 |
| RH section 3, completion: the completion condition | REQ-012, REQ-024, REQ-010, REQ-041, REQ-042 |
| RH section 3, completion: no new general workflow system | REQ-045 |
| RH section 4 | Out of scope; REQ-046 |
| RH section 5 | Out of scope; from it the dependency-free core (REQ-018), pins and separate environments (REQ-020) and the ceilings (REQ-040) |
| RH section 6 | Out of scope; from it the storage rule (REQ-033) and the single geometry (REQ-026) |
| RH section 7 | Out of scope |
| RH section 8: stage 0; stage 1 | REQ-002 to REQ-008; REQ-010 to REQ-032 |
| RH section 8: the reassessments; the time boxes | REQ-003; REQ-045 |
| RH section 9: preservation; measurements; resume condition and next study; limits of claims | REQ-009; REQ-032; REQ-003; REQ-044 |
| RH section 10: the two lanes | REQ-038, REQ-041, REQ-042 |
| RH section 10: the temporary directory; Node.js 22; fast subsets; the lease history | REQ-034; REQ-035; REQ-036; REQ-037 |
| RH section 10: the registry; historical services and versioning | REQ-017; REQ-010, REQ-039 |
| RH section 10, documents: the decision record; GOAL; README; STATUS and CURRENT; docs/README and AGENTS; the C221 cross-reference | REQ-002, REQ-003; REQ-004; REQ-007; REQ-005; REQ-006; REQ-008 |
| RH section 10, documents: the new Unreal editor boundary | Out of scope (D07) |
| OP | REQ-002, REQ-004, REQ-009, REQ-027, REQ-045 |
| The repository's workflow, which RH names only as "the existing local workflow" | REQ-001, REQ-030, REQ-040 to REQ-043, REQ-047 |

- D21 — Left to implementation planning, within the requirements: the task's ID, its branch name and its directories; the places and names of the decision record, the interface, its specification, the registry, the card, the adapter, the render script and the manifests; whether the concise interface is a new interface or a negotiated mode, and its identifier; the names and schemas of its operations and tools within REQ-011 to REQ-017; which revisions and which transport of MCP the adapter supports; the declared bounds, which are the page size of change lists, the message sizes, the time limits, the pixel dimensions and byte bound of the compact preview and the numerical tolerance of the import check, each declared before it is tested; how request identities are kept for reconciliation; the form of the 100-part fixture and of the second object; the render engine and its settings inside the pinned settings; whether framing is preserved or dimensions are displayed; the method of the inspection of normals and silhouettes; the model's instructions and tasks within REQ-027 to REQ-029, and how the invalid edit and the stale attempt arise; the form of the account; the directory beside the clone that holds the outputs; how the focused subset is invoked; the name of the lease history file; the number of workers and who reviews, provided that REQ-042 is met; and whether one plan or several are made from this document. None of these changes what the owner receives or how success is recognized.
- D22 — This document is a requirements source, not a second ledger. The task's own `REQUIREMENTS.md`, `PLAN.md`, `task.json` and session checkpoints remain the record of progress (PROTOCOL section 3). They may carry these requirements with their IDs, and they cite this document by its identifier, revision and SHA-256.
- D23 — Later stages need their own documents. This document reproduces RH's direction, its stage table and its conditions for later stages because RH is not a repository file and the decision record has to be written from it. That reproduction creates no requirement for a later stage. Each later scope is selected by the owner and receives its own requirements.

## Open questions

None.

## Not yet specified

None.

## Assumptions

- Accepted: In RH, "the local agent" is a session that works in local mode in the owner's persistent clone. Basis: the repository's two execution modes (AG) and RH's words "the existing local workflow".
- Accepted: In RH, "the existing keyed rack" is the assembly of the family `keyed-rack-c210` whose frozen files CP binds. Basis: RH section 2 speaks of "a narrow, previously used assembly family", RH's "18-part" fixture matches CP's 18 source objects, and C272 to C275 used that family.
- Accepted: In RH, "the routine successful one-object rack edit" is an accepted edit of one object of that rack, of the kind of case V1. Basis: V1 is the frozen valid edit of that family, and R275 measured the existing route with it.
- Accepted: In RH, "the model" is an existing AI model that uses the interface as a client; nothing is trained. Basis: RH's words "real model use" and README's note that the project trains no model.
- Accepted: In RH, "the trial MCP bridge" and "The historical bridge" are BR, and "the comparison runner" is C274's trial runner with its launch command QT. Basis: the files that RH's source list names for them.
- Accepted: In RH, "Local proposal" and "the local agent's proposal" are LP. Basis: RH's four questions are LP's four questions, and the left column of RH's corrections table matches LP's text.
- Accepted: In RH's documents table, "current entry point" is the entry document of the concise interface and its adapter. Basis: a link needs a document as its target, and RH section 10 also writes "A current entry point must not silently promote every experimental feature to a stable default."
- Accepted: The owner's Mac, where this document names it, is the macOS 26.6.2 arm64 machine on which C272 to C275 ran and on which this capture made the observations G. Basis: ST and G.
