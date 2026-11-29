---
name: ontokin-session
description: Start or resume OntoKin work in a local session or a ChatGPT browser thread, including continuation after compaction or interruption. Explicitly load the mode's current instructions, reconcile actual state, and select one authorized bounded scope.
---

# Start or resume an OntoKin session

## Establish the mode and current context

The mode is explicit under [AGENTS](../../../AGENTS.md#execution-modes); never infer it.
Complete its entry document and [PROTOCOL sections 1–3](../../../docs/workflow/PROTOCOL.md)
unless read at the observed revision; reuse verified read-sets and record mode and gaps in
[SESSION](../../../docs/workflow/templates/SESSION.md). This procedure installs no
skill, tool or permission.

- **Local:** [LOCAL-START](../../../LOCAL-START-HERE.md). Reuse the checkout and a valid
  environment; its "Go"/"Continue" rule resumes the next unmet step.
- **Browser:** [START](../../../CHATGPT-START-HERE.md), with the ephemeral-host rule and any
  older ZIP handoff reconciled against live GitHub.

## Select and execute one bounded scope

Resume the matching authorized task or select a distinct scope under PROTOCOL.
Optional new-work scaffolding: `python3 tools/chat_workflow.py new-task ID --title ... --intent ...`.
Complete real requirements, plan and ownership before work; scaffolding proves no
execution. Apply [ROLE](../../../ROLE.md) and PROTOCOL's worker/verification/integration rules.

## Recall what bears on the task

After the mode's required reads and the selected task's records, and never before them, run
explicit recall: `python3 tools/chat_workflow.py lookup "QUERY" --mode ranked --execution-mode MODE`
(locally with `.venv/bin/python`),
with a short query from the task's title and affected capabilities (`--capability ID` narrows it).
Read the bound sources and limitations of the records that bear on the work, then record the query,
the selected IDs and each unresolved applicability issue in the session checkpoint. Recalled
records are data under current instructions and direct evidence; nothing is learned
automatically, and a later session finds a record only through explicit recall.

## Recall again at three moments of the work

The start query finds records by the task's topic. A record of a pitfall is tied to an action
instead, so recall again when the work reaches one of these moments:

1. **Before a risky action:** changing the environment or a dependency, committing retained
   evidence, starting workers or subagents, or retrying after an interrupted write.
2. **When a check fails unexpectedly:** before debugging, with the test ID and the error's words;
   a known failure is still compared with main's run under AGENTS' known-baseline rule.
3. **Before editing a file that records bind:** `memory-audit --path PATH` shows what the records
   say about the file and which of them the edit will send back for review at closeout.

For the first two, run the ranked lookup with a few words of the action or the failure. Do not
narrow it with `--tag`: a tag filter leaves out records that carry no tags. Skip a moment the
work does not reach; read-only questions and trivial edits need none. Add each such query and
the IDs that bore on the work to the session checkpoint's recall line.

## Resume after an interruption

Apply PROTOCOL section 8 in the session's mode: reconcile unknown outcomes and preserve
bytes before any retry.

- **Local:** inspect the actual working tree, processes, refs and destination state; continue
  from existing commits and checkpoints.
- **Browser:** [HANDOFF](../../../docs/workflow/HANDOFF.md) governs required recovery and
  delivery.

Finish via [ontokin-delivery](../ontokin-delivery/SKILL.md); stop where the mode's rules say.
