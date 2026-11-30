# C276 requirements

The requirements baseline is the approved [TRD-20261130-430113A4](../../../../TRDs/trd_authoring-loop-on-the-keyed-rack-and-direction-adoption_2026-11-30.md),
revision 2, SHA-256 `ee145328a759bfc4d846554eb4de0fc2472659026b0105f68cd74ddf45bd0f4c`.
The TRD states each requirement, its sources, its acceptance criteria and its dependencies in
full. This file does not restate them. The titles below are the TRD's own headings, and
`task.json` records status and evidence. A session reads the TRD's sections for the
requirements of the step it carries out. The committed copy of the TRD is byte-identical to
the approved, untracked copy in the owner's main checkout (`cmp` and `shasum -a 256`, run at
about 19:49Z on 2026-11-30, before the declaration commit at 19:50Z), as DEC-004 requires.

## Authority and selection

- The owner approved the TRD's content at revision 1 in conversation on 2026-11-30. Revision 2
  is its `trd_done` record and differs only in its metadata block.
- The owner approved PLAN-20261130-50B5C661 with its decisions DEC-001 to DEC-017 as written,
  with the words "I approve", and the plan was marked ready (revision 3, canonical SHA-256
  `de460b6d88b9a6077e5ef8fbc0b68e7d3321912805d7d6d65cd0a4fc6f89c8fa`), on 2026-11-30.
- The owner then instructed, as a session goal: "execute
  `Implementation_Plans/Plan_authoring-loop-on-the-keyed-rack-and-direction-adoption_2026-11-30_50B5C661\`".
  Under DEC-003 this instruction is the selection of the scope that REQ-001 requires. No task
  record, branch, worktree, issue or pull request existed for the scope before it, and nothing
  was installed for it.
- That instruction does not give the decisions that stay with the owner inside the scope
  (TRD D17, plan DEC-003):
  - the approval of GOAL.md's exact wording (REQ-004);
  - the approval of the Blender download and of a changed pin (REQ-020);
  - the model with its client and authorization (REQ-030);
  - the approval of a Node.js installation (REQ-035) and of the visual profile's packages and
    browser (DEC-014);
  - the place of the second copy of the raw session records (DEC-013);
  - a smaller result when the time box is missed (DEC-016);
  - the selection of the next stage after the scope.

  Each is asked for at its task, recorded in
  `docs/engineering/authoring-loop-c276/OWNER-DECISIONS.md` and in `task.json` under
  `owner_decisions`.

## Base

RH, the reviewer's handoff that the TRD reproduces, reviewed main
`7f8459ede6707f3cb44d1aab9eb47e6730988440`. The branch starts at the same revision. That
revision was read from the remote with `git ls-remote --heads origin` at 2026-11-30T19:46Z as
the only remote head, and no commit exists after it. The decisions made after it on which this
scope relies are the owner's approval of the TRD, of the plan and of its decisions, and the
instruction above; `task.json` lists them under `sources.decisions_after_base`.

## Scope

One bounded scope in local mode on `work/c276-authoring-loop`, in the worktree
`../OntoKin-worktrees/c276` with its own `.venv`. The TRD's "In scope" section and the plan's
scope govern. The scope's own records live in `docs/engineering/authoring-loop-c276/`, the
decision record in `docs/engineering/direction-20261130/`, the interface's durable documents in
`docs/engineering/authoring-interface/` and its entry document at
`docs/user-guide/authoring-interface.md`. New product code lives only in the subpackage
`ontokin/authoring/` (DEC-006); working output lives in `../OntoKin-local/c276/` beside the
clone (DEC-002, DEC-013).

Before the names were used on 2026-11-30, the session looked for each of them and found none:
a remote or local branch `work/c276*`; a task directory C276; the directories
`docs/engineering/authoring-loop-c276`, `docs/engineering/direction-20261130` and
`docs/engineering/authoring-interface`; `ontokin/authoring`; `examples/authoring`; an issue or
pull request of C276 (the latest are issue 294 and pull request 295, both of C275 and closed);
and `../OntoKin-local/c276`.

## Time box

Three working days (DEC-016). A working day is a calendar day on which the scope's session
worked, as the checkpoints show. The first working day is 2026-11-30. The inspectable result at
the end of the box is the working loop: the adapter that the owner can start, the contact
sheets of the rack before and after a model's edits, the measured size of the routine edit, and
the account. When the box is passed the session records and proposes a named smaller result or
a named revised technical decision, and the owner decides. `task.json` records the days used
under `time_box`.

## Requirements (titles from the TRD)

| ID | Title |
| --- | --- |
| REQ-001 | Work starts in local mode, after the owner has selected the scope |
| REQ-002 | One short decision record adopts the direction |
| REQ-003 | The decision record carries the four decisions, the stages and the conditions of the pause |
| REQ-004 | GOAL.md states the new priority in wording that the owner approved |
| REQ-005 | STATUS.md and CURRENT.json name the scope and describe the remeasurement as deferred |
| REQ-006 | docs/README.md and AGENTS.md link the decision and the entry point |
| REQ-007 | README.md leads with the loop as it is actually delivered |
| REQ-008 | C221's dispositions are cross-referenced, and earlier decisions keep their text |
| REQ-009 | The completed comparison and its runner are preserved, and the old admission is not maintained |
| REQ-010 | The concise interface is explicitly identified, and every historical route answers as before |
| REQ-011 | An ordinary edit result carries what the next action needs, without bulk |
| REQ-012 | The routine rack edit returns at most 2,048 bytes, and both sizes are recorded |
| REQ-013 | A one-part edit does not return the scene, at 18 parts and at 100 parts |
| REQ-014 | A refusal names the unchanged accepted revision |
| REQ-015 | A timeout is an unknown outcome until it is reconciled |
| REQ-016 | Artifacts are delivered as handles |
| REQ-017 | One card and topic help come from one capability registry |
| REQ-018 | The production adapter stands outside the trial tree and calls the product service directly |
| REQ-019 | The adapter's protocol behavior is shown by executed cases |
| REQ-020 | Blender 5.2.5 LTS is a separate, pinned external executable |
| REQ-021 | A procedural studio with fixed views produces a contact sheet |
| REQ-022 | The model receives a compact image, and a person a larger one |
| REQ-023 | Framing does not hide a change of scale |
| REQ-024 | Every image is bound to what produced it, and becomes stale after an edit |
| REQ-025 | A failed render changes nothing and presents nothing as fresh |
| REQ-026 | Rendering neither repairs nor reshapes the authored object |
| REQ-027 | A model performs the loop on the keyed rack through the ordinary interface |
| REQ-028 | The model's sessions include an invalid edit and a stale-revision attempt |
| REQ-029 | The interface is exercised on a second, small object |
| REQ-030 | The owner names and authorizes the model before its first session |
| REQ-031 | A short account records how the model used the interface |
| REQ-032 | Sizes and round trips are measured before and after on the same fixture |
| REQ-033 | Generated outputs stay outside Git and can be regenerated |
| REQ-034 | The routine driver resolves the macOS temporary directory itself |
| REQ-035 | The visual-verification environment is rechecked and prepared with Node.js 22 |
| REQ-036 | A fast focused subset serves daily work without replacing a required check |
| REQ-037 | Obsolete lease narratives move from STATUS.md into preserved history |
| REQ-038 | The increment is delivered in the experimental lane |
| REQ-039 | Contracts are versioned by compatibility, and no new family is created |
| REQ-040 | GOAL's invariants and the ordinary ceilings hold through the new interface |
| REQ-041 | The checks that the changed scope requires are run, and main's known failures are classified |
| REQ-042 | An independent reviewer accepts the exact candidate |
| REQ-043 | The reviewed work is integrated, and the scope closes on the local closing state |
| REQ-044 | Results are described within their limits |
| REQ-045 | The scope stays small and inside its time box |
| REQ-046 | Nothing of a later stage is started |
| REQ-047 | Failures stay visible |
