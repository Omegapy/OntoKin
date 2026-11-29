---
name: ontokin-learning
description: Review evidence-backed OntoKin lessons after substantive verified work or an explicit learning request. Retrieve project memory, assess applicability, and capture authorized durable records without claiming automatic cross-session learning.
---

# Review and retain useful project knowledge

Use required [PROTOCOL](../../../docs/workflow/PROTOCOL.md),
[memory](../../../docs/workflow/memory.json), [knowledge](../../../docs/workflow/knowledge.json)
and relevant direct sources; recheck current authority before applying recalled conclusions.

## Retrieve and assess

Use `python3 tools/chat_workflow.py lookup QUERY --mode ranked` and `memory-audit` if
available; otherwise read JSON and [guide](../../../docs/workflow/KNOWLEDGE.md). Retrieval
grants neither write authority nor automatic cross-session learning.

Retrieve during the work too, at the three moments that
[ontokin-session](../ontokin-session/SKILL.md#recall-again-at-three-moments-of-the-work) names:
before a risky action, when a check fails unexpectedly, and before editing a file that records
bind. Query with words of the action or failure and without `--tag`, which leaves out untagged
records.

After substantive verified work, assess reusable decisions, lessons, constraints
or open questions. Skip acknowledgments, read-only requests, duplicates,
speculation and unsupported agent assertions; finding nothing useful is valid.
State applicability/limits: local checks cover only exercised inputs/environments,
not general language, physics, destination or comparative claims. Distinguish
current decisions, historical observations, proposals and unresolved questions.

## Reconcile at closeout

At the close of substantive verified work, the only capture point:

1. Identify the changed files, the affected capability IDs and the evidence actually produced;
   the closeout reruns no check, and an unreceipted statement supports no verified claim.
2. Find the related records and summaries: `memory-audit --path PATH`, `--capability ID` and
   `--task ID` through bindings, citations, capability links and origins, plus a bounded ranked
   lookup with `--include-history`; a lookup shows matches and proves no absence. Add the IDs
   that the session checkpoint's recall line records from the work.
3. Decide for each affected claim whether it stays applicable, needs a narrower scope, is
   superseded or needs review; the policy maps each outcome to a status and a disposition.
4. Select any durable new lesson, decision, failure or open question; a suspected cause stays
   an interpretation or an open question, never an observation.
5. Check for duplicates by the identity of the work and of its evidence, in the committed state
   first, also on a repeated closeout or retried publication; reuse the same record and evidence
   when that is the truthful representation.
6. Prepare the change of the capability record when the evidence justifies it; a changed
   reviewed record needs a new review, marked when it is a self-review. No helper writes
   `GOAL.md` or another document.
7. The assigned canonical writer validates and applies the change by the update sequence of
   [MEMORY-POLICY](../../../docs/workflow/MEMORY-POLICY.md), then runs `knowledge-summary --write`
   and commits the catalogs, the guide and the disposition together.
8. Record one disposition, `updated`, `superseded`, `review required` or `no durable change`,
   with a short reason, in the task's existing closeout evidence and session checkpoint, and
   update the task's next action.

## Capture under current ownership

Respect opt-outs; the user's current direction overrides any recorded preference. Discussion
alone grants no publication authority; existing milestone
authorization may cover scoped evidence-backed notes without repeated permission.
Only the assigned canonical writer edits memory; others propose evidence/allowed scope
through the Director.

1. Search existing IDs/summaries; choose stable ID, kind, status, concise summary,
   scope, recorded date.
2. Cite exact evidence; prefer immutable commit links for byte-specific observations.
   Live specification links identify current authority, not old results.
3. Add only supported new information; retain replaced records as `superseded`
   with `supersedes` links; use `historical` for valid old-context observations.
4. Exclude credentials, personal data, transcripts and private reasoning.
5. Run `python3 tools/chat_workflow.py check` if executable; review diff; publish
   through PROTOCOL's authorized conditional delivery procedure, in that order.

Change knowledge definitions/capabilities only with their authoritative source;
never rewrite adopted semantics. Record stale sources as open questions naming
the source the next worker must reconcile.
