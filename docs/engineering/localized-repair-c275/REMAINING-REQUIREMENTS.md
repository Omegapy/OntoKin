# What a later study still requires, after C275

This record serves TASK-024 (REQ-024, REQ-025). It gives every entry of
[C274's list](../localized-repair-c274/REMAINING-REQUIREMENTS.md) its state after the measured
run; C274's list keeps its bytes. It then lists what a later comparison on new, unseen assembly
families still needs, and marks each entry as a **decision** or a **proposal**. None of these
entries is built or run in C275.

## C274's list after the run

### The run plan's blocking requirements

| # | Requirement | State after C275 | Note |
| --- | --- | --- | --- |
| B1 | Qualified offline oracle with positive, boundary and adversarial controls | partly met (unchanged) | The run used it unchanged; no evaluator fault occurred. The OntoKin time tolerance limit (B-O3) stays. |
| B2 | Qualified native artifact readers and minimal trial runner | met | Now also exercised by the measured run: 36 attempts, every chain verified ([PRESERVATION.json](evidence/PRESERVATION.json)). |
| B3 | Exact model snapshot, settings and usage semantics | met | Per-call usage was complete in all 36 attempts, and every returned model identity equals `claude-opus-5-5` ([SLOTS.json](evidence/run/SLOTS.json)). |
| B4 | Qualified Blender starting seed and runtime dependency bindings | met | Measured equal before and after the run ([BINDINGS-BEFORE.json](evidence/launch/BINDINGS-BEFORE.json), [BINDINGS-AFTER.json](evidence/launch/BINDINGS-AFTER.json)). |
| B5 | Frozen route roster, equivalent task and pack bindings, starting-state checks | met | Unchanged through the run. |
| B6 | A clean unseen multi-assembly corpus and a prospective precision justification | unmet | Below; blocks an advantage study only. |

### The null fields of the run plan

These are unchanged by the run. The `openusd_native` fields stay null: the route is unavailable
and unqualified.

### C273's T1 to T13, as C274 left them

| # | Requirement | State after C275 | Note |
| --- | --- | --- | --- |
| T1 | A model-facing trial runner with enforced budgets | met | Used for the measured run; no attempt reached a limit. |
| T2 | The neutral task sheet | met | Unchanged. |
| T3 | Matched reference packs | met | Unchanged. Their share of each route's tokens is estimated by bytes ([REPORT.md](REPORT.md), section 7). |
| T4 | The exact model snapshot | met | As B3. |
| T5 | The fixed context of each route | met | Unchanged. |
| T6 | A check of the information that trial agents receive | met, with its named limit | The account's email address still reaches every thread; isolation from the account identity is not established. |
| T7 | The decision to use or amend the frozen run plan | met | The amendment was used unchanged. |
| T8 | The OpenUSD-native assessment | unmet | Below. |
| T9 | Timeout and incident handling | met | No timeout or incident occurred in the measured run. |
| T10 | End-to-end boundary controls | partly met (unchanged) | B-O3. |
| T11 | OntoKin end-to-end controls for a changed default and a missing pin | met | Unchanged. |
| T12 | A clean unseen multi-assembly corpus | unmet | As B6. |
| T13 | A record form for an author's own refusal of N1 | met | Used for all 12 N1 attempts. |

### C274's "What stays open beyond this scope"

| Entry | State after C275 |
| --- | --- |
| The run of the 36 attempts, and its report | **done** in C275: [REPORT.md](REPORT.md) gives every item C274 named. |
| Comparing first-pass success across the routes | Reported with its qualification. Both routes passed on the first submission in all 24 valid attempts, so the difference in meaning did not change any result. |
| The wording of the refusal rule | The owner kept the frozen terms. In this run the rule rejected no correct explanation and accepted no wrong one ([ANNOTATIONS.json](evidence/ANNOTATIONS.json)). The limit stays for any later run. |
| Acceptance rules that admit different correct implementations | Still open. No attempt used another form in this run, so the run gives no evidence either way. |
| A clean unseen multi-assembly corpus and a prospective precision justification | Still open; below. |
| The OpenUSD-native assessment | Still open; below. |
| The owner's pending decision on efficiency | **Decided** before the run (U02, [EFFICIENCY-DECISION.md](EFFICIENCY-DECISION.md)). |

## What a later study requires

### Decisions already made

- **The efficiency decision (U02).** It is the owner's decision, dated 2026-11-29 and recorded
  before the first measured attempt. "A meaningful efficiency improvement at comparable
  verified success may justify a larger study and, if confirmed there, further investment."
- **The thresholds are a starting proposal.** The 30% reduction in counted tokens and the
  five-point success margin are the starting proposal for the later study's rule. They are
  project choices, not established standards.

### Still to be justified and frozen before the later study runs

- **The complete decision rule of the later study.** That means its primary endpoint, its
  margin, its uncertainty method (RP sketches a two-stage family bootstrap), and how it handles
  alternative success criteria. This is still to be justified and frozen.

### Proposals, from IR

None of these proposals is decided.

1. **New, unseen assembly families.** An advantage claim needs a corpus that neither route's
   preparation has seen, with a prospective sample-size and precision justification.
2. **Tasks chosen because they represent what agents are to accomplish,** not tasks that OntoKin
   is expected to win. Proposed tasks:
   - **K1:** changing one occurrence of a reusable component while preserving its siblings;
   - **K2:** changing a dimension while maintaining the relevant relationships and dependent
     geometry;
   - **K3:** modifying a supported animation parameter while preserving unrelated motion and
     identities;
   - **K4:** rejecting an invalid edit while retaining the accepted source and artifacts;
   - **K5:** constructing a small new assembly and recorded animation from supported
     components.

   The current trial establishes no performance on them.
3. **Ordinary, straightforward edits kept as controls.** V1 and V2 are of this kind. In C275
   both routes succeeded in every such attempt.
4. **Fair reference material and useful reusable components for the direct workflows.**
5. **The engineering effort of each route reported,** apart from per-task cost, as C273, C274
   and C275 record it.
6. **A stated limit for routes with different exporters.** Their comparison concerns complete
   workflows. Attributing a difference to the language would need a stronger design.
7. **The bounded OpenUSD assessment before the roster is frozen.** Determine what the installed
   tools on the owner's Mac can actually author and validate, then decide whether an
   OpenUSD-native route belongs in the comparison.

### From this run: the recommended next scope (X3)

This is a proposal for the owner's selection. [REPORT.md](REPORT.md), section 14, gives the
facts and the reasons.

- **What it would do:** a focused improvement of OntoKin's Agent interface: concise results with
  the information needed for the next action, detailed inspection on request, and complete
  evidence retained outside the model's working context.
- **Why:**
  - in this run OntoKin's tool responses were about 35% of its counted tokens with their
    repetition (estimate);
  - summed over the 12 valid pairs, they make 77.4% of the paired difference in counted tokens
    (estimate; from 70.0% to 78.6% pair by pair; the median difference is 19,160.5 tokens);
  - the `edit` response is about 30 KB before shortening.
- **How it would be measured:** in a separately admitted, separately versioned comparison
  authorized by the owner.
- **How it bears on the later study:** that study would measure the interface as it stands
  then. Doing X3 first avoids carrying a measured overhead, which a revised interface may
  reduce, into that study's efficiency endpoint.
