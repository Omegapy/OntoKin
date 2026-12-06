# What follows each outcome of C285's pilot

TASK-010, REQ-008. Written on 2026-12-06, before the first measured attempt. This record states, for each of the seven
outcomes that the frozen decision rule can return, what the rule says follows and the follow-up that LR proposes.
It is the record that the owner is asked to adopt (TASK-011); the owner's decision is entered under
[The owner's decision](#the-owners-decision) with its date and its words, and the record's commit precedes the first
measured attempt.

This record changes no word of the frozen rule, [DECISION-RULE.md](../route-comparison-c284/DECISION-RULE.md)
(SHA-256 `b997728be22875ec17a645bb46cf338fbf8aaa532083da79971cd12d214c0cce`), and decides no outcome. The outcome is
decided by the frozen rule and the frozen analysis alone. No follow-up starts in this scope (REQ-022): each is a
proposal for a later scope, which the owner selects or not.

Quotations in curly quotation marks are word for word: those of the rule from its section 11, those of LR from LR's table and
sketch as the requirements document reproduces them (`TRDs/trd_measured-pilot-of-the-frozen-comparison-with-direct-blender_2026-12-06.md`,
"LR on what should follow each outcome" and "LR's sketch of the follow-up scope"). The check of every quotation is
[evidence/FOLLOW-UPS-QUOTES.json](evidence/FOLLOW-UPS-QUOTES.json).

## The six rows

LR's table has six rows, which together cover the seven outcomes.

| LR's row | What the rule says follows (section 11) | The follow-up that LR proposes | Agreement with the rule |
| --- | --- | --- | --- |
| 1. Outcome 5 with the Blender/Python route cheaper | Outcome 5: “the result justifies a larger study. The pilot cannot show that the cheaper route is non-inferior (section 10), so it reports the efficiency difference as conditional on that unresolved quality, never as "30 % less effort at non-inferior success". The larger study is sized to settle Q1: at least 73 attempts per route, more if the pilot saw failures.” | “The repair scope below, then a second measurement. Skip the 73-per-route study: it would settle non-inferiority of success, which does not change what to do about a gap this large.” | **Differs.** The rule says that this result justifies a larger study of at least 73 attempts per route. LR proposes, in its place, the repair of the interface and a second measurement, and no larger study. The report still states the result as the rule requires: conditional on the unresolved quality. |
| 2. Outcome 5 with the OntoKin route cheaper, or outcome 6 | Outcome 5: “the result justifies a larger study.” Outcome 6: “on these tasks neither route costs 30 % less than the other. No larger study of efficiency is justified by this pilot.” | “This would contradict the practice. Check the analysis first; if it holds, the larger study is worth running.” | **Agrees for outcome 5**, with a check of the analysis first. **Differs for outcome 6:** the rule says that no larger study of efficiency is justified by this pilot, and LR's row says that the larger study is worth running if the analysis holds. |
| 3. Outcome 4 | “this is an outcome of its own (section 7), reported with the efficiency result beside it. It justifies a larger study of success.” | “The most important finding either way. Follow with a larger study of success on the task kinds that separated.” | Agrees. LR narrows the larger study of success to the kinds of task that separated. |
| 4. Outcome 3 | “the result is that the cheaper route is less reliable on these tasks. Its lower cost is reported but is not an efficiency gain. No larger study of efficiency is justified by this pilot.” | “Report it. The repair still applies if OntoKin is the costlier route.” | Agrees. The repair is no study of efficiency; the rule neither asks for it nor excludes it. |
| 5. Outcome 2, or outcome 1 | Outcome 2: “the flaw and its evidence are the pilot's result; no comparison of success or effort is claimed. A repair scope fixes the flaw, and a new pilot runs under a new freeze.” Outcome 1: “no result of the pilot is reported as a result. The cause is repaired, the reserved variants are replaced, and the pilot is run again under a new freeze.” | “As the rule says: repair, a new freeze, and for 1 new reserved tasks.” | Agrees. |
| 6. Outcome 7 | “the pilot says so, reports every figure, and names what a further study would need. No threshold is moved to reach another outcome.” | “State what a further study needs. The cost breakdown still guides the repair.” | Agrees. The cost breakdown is descriptive ([BREAKDOWN-SPEC.md](BREAKDOWN-SPEC.md)) and decides no outcome. |

## Where the proposal differs from the rule, in plain words

- **Outcome 5 with the Blender/Python route cheaper.** The rule says that the result justifies a larger study, sized
  to settle Q1, of at least 73 attempts per route. LR proposes the repair of the interface and a second measurement
  in its place, and skips the larger study. If the owner adopts this record, the scope that follows such a result is
  that repair and that second measurement, not the larger study. The rule's words stand unchanged, and the report
  states the efficiency difference as conditional on the unresolved quality.
- **Outcome 6.** The rule says that no larger study of efficiency is justified by this pilot. LR's row, which it
  shares with outcome 5 with the OntoKin route cheaper, says that the larger study is worth running if the analysis
  holds. If the owner adopts this record, a larger study after outcome 6 is a choice of the owner's that the pilot does
  not justify.

## LR's sketch of the follow-up scope (a proposal)

LR sketches the scope that would follow the outcome it expects. The sketch is a proposal; nothing of it is built in
this scope. In LR's words:

- “**Repair.** Fix the six causes above as a versioned successor of `ontokin.author/0.2`. The largest is one call that returns what `assembly.py` gives the other route: the objects, the parts with their classes, and each editable parameter with its source literal. Measure the practice cases before and after as an engineering measurement, not a result.”
- “**Second measurement.** A new freeze and admission with fresh reserved tasks, since the present ten are spent once measured. Two additions would make it more informative:”
  - “**A larger assembly.** The workbench and lamp post have 11 and 7 parts and a design file of 1.5 to 2 KB, the size at which reading a whole file is cheapest.”
  - “**A smaller model as a second arm.** `claude-opus-5-5` succeeded on every valid case of C275 and every practice case here on both routes, so success cannot separate them.”

"The six causes above" are the six causes that LR lists after its table of the practice records (the requirements
document, "LR on what the practice records show").

## The owner's decision

**Adopted as written**, by the owner's decision D3 of 2026-12-06 (answered at 18:54:09Z, 11:54:09 in America/Denver),
in one message with the platform's permission and the authorization of the attempts. The owner's words: "Adopt as
written". The question as it was asked and the options offered are in [OWNER-DECISIONS.md](OWNER-DECISIONS.md).

Every row's adopted follow-up is the one that LR proposes, as the table above gives it. No row was changed, and the
two rows that differ from the rule (row 1, outcome 5 with the Blender/Python route cheaper; row 2, outcome 6) are
adopted with that difference stated. The rule's words stand unchanged, the outcome is decided by the frozen rule and
the frozen analysis alone, and no follow-up starts in this scope.
