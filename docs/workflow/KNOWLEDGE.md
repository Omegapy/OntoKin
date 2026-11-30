# Project knowledge and recall

Use this page to find OntoKin's governing sources and bounded capability
records. [knowledge.json](knowledge.json) contains terms, relationships and
capability entries; [memory.json](memory.json) contains source-backed decisions,
constraints, lessons and open questions. These records support explicit recall
across sessions when the agent reads them.

This knowledge map provides navigation. It changes no adopted language
semantics, proves no new release or comparative result, and implements no
RDF/SPARQL/SHACL, inference, vector retrieval, or background learning service.
Current source documents govern their own subject. An older memory record must
be checked against those sources before it is applied.

## Find the authoritative source

| Need | Start here | Boundary |
| --- | --- | --- |
| Product purpose and current priority | [GOAL](../../GOAL.md) and [C252 decision](../engineering/review-integration-c252/DECISION.md) | Current scope remains semantic authoring and evidence-based investment. |
| Current work and actual observations | [CURRENT](CURRENT.json), [STATUS](../../STATUS.md), and the linked live issue/PR | A saved checkpoint can become stale; reconcile live GitHub before writing. |
| Language meaning and adopted profiles | [Specification index](../README.md) | Separate adopted contracts from proposals and measured implementation support. |
| Source-authoritative object repair | [GOAL](../../GOAL.md) and [Agent contracts](../engineering/OK-AGENT-001-ai-agent-authoring-and-inspection-interface.md) | Supported behavior depends on the named source/Agent/export profile. |
| Localized-repair qualification | [C253 protocol](../engineering/localized-repair-c253/README.md) | A public qualification family does not demonstrate a general authoring advantage. |
| Hinge declarations and observation boundaries | [C260 contract](../engineering/localized-repair-c260/CONTRACT.md), [C261 reader](../engineering/localized-repair-c261/README.md) and [C265 source observer](../engineering/localized-repair-c265/README.md) | Raw metadata claims, independent source facts, comparison and historical admission are separate. |
| Verification and integration | [AGENTS](../../AGENTS.md), [OK-ENG-006](../engineering/OK-ENG-006-local-validation-and-hosted-ci-policy.md), and [OK-ENG-009](../engineering/OK-ENG-009-development-integration-and-branch-lifecycle.md) | Applicable checks and resulting-main evidence govern an increment; a merge alone is not a full release. |
| Session operation | Entry point of the [execution mode](../../AGENTS.md#execution-modes), [local](../../LOCAL-START-HERE.md) or [browser](../../CHATGPT-START-HERE.md), [Director role](../../ROLE.md), and [protocol](PROTOCOL.md) | Repository instructions do not create execution tools or platform permissions. |
| Local environment | [Setup guide](../development/LOCAL-SETUP.md) and `tools/doctor_local.py` | A ready environment is not task completion or product qualification. |

## Read the records

For a local checkout with an execution tool:

```sh
python3 tools/chat_workflow.py lookup hinge
python3 tools/chat_workflow.py lookup integration
python3 tools/chat_workflow.py lookup "Is historical hinge admission implemented?" --mode ranked
python3 tools/chat_workflow.py brief
```

The helper is a deterministic lookup and summary tool. The literal default needs
every word of the query. `--mode ranked` matches any informative word, returns at
most five entries by default with their warnings and computed assessments, and
leaves superseded and historical records out unless asked; the
[memory policy](MEMORY-POLICY.md) states its rules. Open the referenced source
before relying on a claim. Without an execution tool, fetch the JSON files and
relevant sources directly through GitHub.

Memory records distinguish `current`, `historical`, `proposed`, `unresolved`,
and `superseded`. A superseding record identifies the old record; history is
retained. Capability entries have explicit status and limits. `documented`
means a governing procedure or contract exists, not that this session has
executed it. `partial` identifies a bounded implementation whose broader
obligations remain open. `unimplemented` and `deferred` remain visible.

Current hinge records distinguish four finite components under the unchanged
C260 contract: C261 raw artifact observation, C265 independent source
observation, [C267](../engineering/localized-repair-c267/README.md) finite
declaration comparison after C266's input binding, and
[C268](../engineering/localized-repair-c268/README.md) exact historical input
admission, which supplies the original recorded bytes to that comparison. Site
poses remain unevaluated. No component establishes physical, native-engine or
model-trial validity, and neither C267 nor C268 establishes general physical
behavior, authentic accepted revisions, full qualification or a comparative
authoring advantage.

## Capability summary

The table below is generated from [knowledge.json](knowledge.json); the catalog's
sources govern each entry. `python3 tools/chat_workflow.py knowledge-summary --check`
reports drift between the two without writing.

<!-- BEGIN GENERATED SECTION: capability summary. Written by `python3 tools/chat_workflow.py knowledge-summary --write` from docs/workflow/knowledge.json; do not edit by hand. -->

| Capability | Status | Limits |
| --- | --- | --- |
| `source-authoring`: Versioned source authoring and repair | `documented` | Support is profile-specific. This map is navigation and does not rerun or extend any release evidence. |
| `raw-hinge-observation`: Raw GLB hinge observation | `partial` | Untrusted artifact interface only; no source agreement, accepted revision, complete C260 H group, or execution authority. |
| `source-hinge-observation`: Independent source hinge observation | `partial` | Source-only finite profile, including explicit unsupported bare-CR line comments; no artifact agreement, historical admission, site-pose evaluation, full source validity or accepted-revision authority. |
| `hinge-source-artifact-comparison`: Hinge source/artifact comparison | `partial` | Finite declaration agreement only. Historical admission, site poses/world behavior, full validity, accepted revisions, execution and comparative claims remain unqualified; omitted top-level metadata stays unobserved. |
| `hinge-historical-admission`: Historical hinge input admission | `partial` | Exact historical byte identity only; supported changed raw inputs remain separate. No authentic accepted revision, full H-group qualification, site/world behavior, edit atomicity, rebuild, native/model or comparative claim. |
| `localized-repair-qualification`: Localized-repair evaluator qualification | `partial` | C272 qualified the existing OntoKin route, and C273 the direct Blender/Python route, for the C253 edit, animation-pose and clean-rebuild cases V1, V2 and N1 of one public, previously used keyed-rack family, on one host, with a scripted client and no model; one documented package runs both routes at one revision, and an admission record admits both for that scripted qualification only. The Blender route is judged by an independent GLB reader, the unchanged C255 checker and a separately reviewed extension; the semantic values of both routes are delivered producer claims checked against C255's expectations and decoded motion. Complete semantics, other families, unseen tests, live physics, destinations other than the offline viewer, model trials, Blender receiving OntoKin's output and any comparative benefit are not established. C274 prepared and admitted the comparison for one pinned model, claude-opus-5-5 through Claude Code on the owner's subscription, on both routes: a trial runner with enforced limits and confined Blender builds, a neutral task sheet, matched packs and a checking path of its own, qualified with a fake provider only. C275 then ran the admitted 36 attempts once with that model on the owner's Mac (2026-11-30): final success 12 of 12 on V1 and V2 on each route and 6 of 6 on N1 on each route, every N1 success by the model's own refusal, with about twice the counted tokens on the OntoKin route at equal success, mostly in its tool responses (an estimate by bytes). That is a qualification on one public, previously used family with three cases on one host and one pinned model; it establishes no advantage of either route, no result on unseen families and no repeatability of sampling. |
| `local-validation`: Local development validation | `documented` | Requires actual execution tools. Missing compatibility, external roles and unrun visual checks remain unverified; no automatic or paid hosted jobs. |
| `planar-reach`: Reusable planar reach actions | `deferred` | Incomplete reference profile; further work requires a selected semantic-authoring or interoperability need. |
| `hinge-input-binding`: Source/program/object input binding | `partial` | Input association only; no hinge-field/set/endpoint comparison, historical admission, omitted module/scene/collection metadata or broader validity claim. |

<!-- END GENERATED SECTION: capability summary -->

## Maintain useful knowledge

Follow [ontokin-learning](../../.agents/skills/ontokin-learning/SKILL.md).
Capture only useful supported findings under the current owner's write scope.
Check for duplicates, cite the real source, state applicability, and preserve
earlier records when conclusions change. Honor the user's capture opt-out.

At closeout, follow its reconciliation steps; after a capability record changes,
run `python3 tools/chat_workflow.py knowledge-summary --write`. Run
`python3 tools/chat_workflow.py check` after authorized record edits when
execution is available. This checks structure and references; a human or agent
still has to assess whether cited evidence supports each conclusion. Update
capability status only after the corresponding source and verification record
justify it.
