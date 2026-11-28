# Review of the priority records (TASK-014)

Task [MEMORY-M1-20261128](../../../workflow/tasks/MEMORY-M1-20261128/REQUIREMENTS.md), REQ-025. After the mechanical
migration the records of the five groups that the brief lists were reviewed against their actual
sources, bound, classified and given a recorded review, under
[MEMORY-POLICY](../../../workflow/MEMORY-POLICY.md) revision 1. The release does not wait for the
other records.

- **Inspected revision:** `816a668bd0288b0f841c903c3e62ec3592dad562`, the task's base on main. Every binding pins that
  commit, and its SHA-256 was computed from the raw Git blob at that commit (`byte_basis: git_blob`)
  when the review was made. The bound files are byte-identical at the branch head.
- **Reviewer:** the task's Director, reading the sources in this session. This is a self-review of
  sources, recorded as such in each review's `reviewer` field; it is not the independent review of the
  task (TASK-018).
- **Update sequence:** both catalogs were read at the branch head with SHA-256 memory
  `a0fd1a5956fb778dda5134ec9793620c69e7ea429c23a1328c759fa1caa6f839` and knowledge `68c2234e54d9ec3ff766edb12f82dd111cb9645be38f52f4b41f9a20bf8ce30a`; the candidate
  was prepared outside the checkout, validated with `check` in an exported copy of the branch and with
  `memory-migrate --compare-to 816a668b` (no version-1 field changed), the digests were rechecked, and
  each file was replaced atomically. The audit after the change agrees with every recorded review.
- **What did not change:** no record's `id`, `kind`, `status`, `summary`, `scope`, `recorded_at`,
  `sources` or `supersedes`; no capability or term status; no record gained a receipt, an execution
  date or a statement of re-execution. No record needed `retracted`, so the contract keeps none.

## 1. Source authority and semantic-preservation constraints

| Entry | Class | Bindings (role, use; path; SHA-256 at the inspected revision) | Review | Audit |
| --- | --- | --- | --- | --- |
| `memory:MEM-001` | `accepted_decision` | `goal` decision, both; `GOAL.md`; `0a978bd65d03b76a…`<br>`c210` decision, both; `docs/engineering/semantic-export-c210/DECISION.md`; `58634fff46ec66b3…` | support `supported`, applicability `current` | supported, reviewed_current, retained |
| `memory:MEM-002` | `accepted_decision` | `goal` decision, both; `GOAL.md`; `0a978bd65d03b76a…`<br>`agents` decision, both; `AGENTS.md`; `7bdfe22e0d7705a7…`<br>`lang` specification, both; `docs/language-design/OK-LANG-001-core-language-specification.md`; `d19d117cf26a281f…` | support `supported`, applicability `current` | supported, reviewed_current, retained |
| `term:accepted-source` | `not used for knowledge` | `goal` decision, both; `GOAL.md`; `0a978bd65d03b76a…`<br>`lang2` specification, both; `docs/language-design/OK-LANG-002-pinned-modules-and-keyed-assembly-construction.md`; `7a3700b2b7292458…` | support `supported`, applicability `current` | supported, reviewed_current, retained |

- `memory:MEM-001`: GOAL.md states 'Authority: accepted .ok' and that destinations own runtime behavior; the C210 decision states 'Accepted .ok source remains authoritative' and that the destination owns runtime behavior. Limitations: States the authority boundary only; it establishes no implemented destination support.
- `memory:MEM-002`: GOAL.md requires separate ownership, placement, following, connection and motion authority and counting matter once; OK-LANG-001 section 2 says composition, following and physical connection cannot be substituted for one another, and SEM-15 counts sphere mass once; AGENTS.md keeps adopted meanings unless a versioned decision changes them. Limitations: Restates adopted rules; the adopted specifications govern every detail.
- `term:accepted-source`: GOAL.md names accepted .ok as the authority and requires pinned dependencies and provenance; OK-LANG-002 keeps the editable source bundle authoritative and gives the complete immutable program a content identity.

## 2. Current C267/C268 capability summaries and their finite limits

| Entry | Class | Bindings (role, use; path; SHA-256 at the inspected revision) | Review | Audit |
| --- | --- | --- | --- | --- |
| `capability:hinge-source-artifact-comparison` | `not used for knowledge` | `readme` implementation, both; `docs/engineering/localized-repair-c267/README.md`; `e79b94a2e41578be…`<br>`coverage` test, evidence; `docs/engineering/localized-repair-c267/CONTROL-COVERAGE.md`; `cbd858047e31970e…`<br>`contract` specification, both; `docs/engineering/localized-repair-c260/CONTRACT.md`; `39bf90c51256cb39…` | support `supported`, applicability `current` | supported, reviewed_current, retained |
| `capability:hinge-historical-admission` | `not used for knowledge` | `readme` implementation, both; `docs/engineering/localized-repair-c268/README.md`; `8a9f4a0c780d0d4f…`<br>`results` artifact, evidence; `docs/engineering/localized-repair-c268/RESULTS.md`; `1fcdb1168d984e52…`<br>`integration` artifact, evidence; `docs/engineering/localized-repair-c268/INTEGRATION.json`; `fbf9c5c858e3ad6f…`<br>`contract` specification, both; `docs/engineering/localized-repair-c260/CONTRACT.md`; `39bf90c51256cb39…` | support `supported`, applicability `current` | supported, reviewed_current, retained |

- `capability:hinge-source-artifact-comparison`: The C267 README states the comparison (one-to-one hinge occurrence and display-path set, fields, ordered endpoints, after the pinned C266 binding) and its limits (no world alignment, physical validity, complete validity or accepted revisions; C266's top-level metadata unobserved). The limit on historical admission is C267's own; admission is the separate partial capability hinge-historical-admission (C268). Status partial is unchanged.
- `capability:hinge-historical-admission`: The C268 README states that the reader admits the exact original sizes and hashes and supplies the captured bytes to the pinned C267 comparator, and that historical admission means only that; accepted revisions, edit atomicity, clean rebuilds, site poses and world behavior, full validity, native or model trials and comparative benefit remain unqualified. RESULTS.md and INTEGRATION.json record the candidate and integration checks. Status partial is unchanged.

## 3. C272 quaternion sign-equivalence and evidence-retention lessons

| Entry | Class | Bindings (role, use; path; SHA-256 at the inspected revision) | Review | Audit |
| --- | --- | --- | --- | --- |
| `memory:memory-c272-sign-equivalence-control` | `failure_observation` | `review1` artifact, evidence; `docs/engineering/localized-repair-c272/evidence/review-1/REVIEW.md`; `1b2af1cb028596e4…`<br>`review2` artifact, evidence; `docs/engineering/localized-repair-c272/evidence/review-2/REVIEW.md`; `67227aff7f37dcd4…`<br>`controls` artifact, both; `docs/engineering/localized-repair-c272/CONTROLS.md`; `50c2523555a8e048…` | support `supported`, applicability `current` | supported, reviewed_current, retained |
| `memory:memory-c272-ignored-evidence-files` | `failure_observation` | `review1` artifact, evidence; `docs/engineering/localized-repair-c272/evidence/review-1/REVIEW.md`; `1b2af1cb028596e4…`<br>`manifest` artifact, evidence; `docs/engineering/localized-repair-c272/evidence/MANIFEST.json`; `9d32b89746a5058e…` | support `supported`, applicability `needs_review` | supported, needs_review, retained |

- `memory:memory-c272-sign-equivalence-control`: Review 1, finding M2, records that stored rotation keyframes negated in the actual V1 GLB were rejected and that P03 negated pose records only after G3 had run; review 2 confirms the fix and the end-to-end sign variants; CONTROLS.md records that negating all 18 nodes cancels the sign inside each relative rotation. Limitations: Observed once, in C272's hinge-angle reader; the rule for controls generalizes that one defect.
- `memory:memory-c272-ignored-evidence-files`: Review 1 records that the .gitignore rule *.log (line 318) excluded two logs that MANIFEST.json lists, which existed only as ignored files. The ignore rule is a current repository fact that the record does not cite; .gitignore at 816a668b excludes *.log at lines 74 and 318, but no binding can watch it, so current applicability stays open. Limitations: Observed once, in C272's evidence set; The record cites no current source for the ignore rule: .gitignore is not among its citations.

## 4. Local/browser mode and environment applicability

| Entry | Class | Bindings (role, use; path; SHA-256 at the inspected revision) | Review | Audit |
| --- | --- | --- | --- | --- |
| `memory:memory-c264-browser-handoff` | `accepted_decision` | `c264` decision, both; `docs/engineering/browser-handoff-c264/DECISION.md`; `c13afd308457c4cc…`<br>`handoff` specification, both; `docs/workflow/HANDOFF.md`; `699a67e52970b564…` | support `supported`, applicability `current` | supported, reviewed_current, retained |
| `memory:memory-c266-recovery-closure` | `interpretation` | `closure` artifact, evidence; `docs/workflow/tasks/C266/RECOVERY-CLOSURE.md`; `b3e5407f4dd9d121…`<br>`handoff` specification, both; `docs/workflow/HANDOFF.md`; `699a67e52970b564…`<br>`checks` artifact, evidence; `docs/engineering/localized-repair-c266/evidence/candidate/CHECKS.json`; `53d7dd26fa5f99d9…` | support `supported`, applicability `current` | supported, reviewed_current, retained |
| `memory:MEM-006` | `accepted_decision` | `agents` decision, both; `AGENTS.md`; `7bdfe22e0d7705a7…`<br>`policy` decision, both; `docs/engineering/OK-ENG-006-local-validation-and-hosted-ci-policy.md`; `f0ef22f3d63ac9ee…` | support `supported`, applicability `current` | supported, reviewed_current, retained |
| `memory:memory-c272-homebrew-shared-dependency` | `failure_observation` | `profile` artifact, both; `docs/engineering/localized-repair-c272/evidence/VISUAL-PROFILE.json`; `69ea557320077dfd…` | support `supported`, applicability `current` | supported, reviewed_current, retained |
| `capability:local-validation` | `not used for knowledge` | `agents` decision, both; `AGENTS.md`; `7bdfe22e0d7705a7…`<br>`policy` decision, both; `docs/engineering/OK-ENG-006-local-validation-and-hosted-ci-policy.md`; `f0ef22f3d63ac9ee…` | support `supported`, applicability `current` | supported, reviewed_current, retained |

- `memory:memory-c264-browser-handoff`: The C264 decision requires a verified handoff ZIP saved in the OntoKin Library folder for browser development and recovery; HANDOFF.md keeps that for browser sessions, and its local section makes the ZIP optional for local sessions. Modes: browser. Limitations: Browser mode only: under the owner's November 24, 2026 direction a local session closes on its local state and needs a ZIP only when its task requires one (HANDOFF, local sessions).
- `memory:memory-c266-recovery-closure`: RECOVERY-CLOSURE.md reconciles the gates from preserved evidence, records that ten candidate logs were omitted by *.log rules and staged explicitly, reuses the candidate receipt after an identity audit and freezes one final ZIP; HANDOFF.md requires the verified saved session ZIP for browser sessions. Modes: browser. Limitations: Browser recovery practice drawn from one recovery; it guarantees no prevention of host limits and reduces no verification obligation.
- `memory:MEM-006`: OK-ENG-006 makes fresh, relevant, identified checks the normal requirement and keeps hosted jobs manual-only and default-false; it does not turn a failed, blocked, skipped or unexecuted job into a pass. AGENTS.md repeats the executor of each mode and forbids waiting for hosted CI or enabling paid execution. Limitations: 'Local checks' means checks on the session's explicitly selected executor: the owner's prepared environment in local mode, the assistant's hosted workspace in browser mode (OK-ENG-006 amendment of 2026-11-24); the record predates that amendment.
- `memory:memory-c272-homebrew-shared-dependency`: VISUAL-PROFILE.json records that brew install node@22 upgraded simdjson as a dependency and that the existing default Node.js 25.9.0 then stopped starting. Modes: local. Limitations: Observed once, on 2026-11-28, on the owner's Mac with Homebrew and the formula node@22.
- `capability:local-validation`: AGENTS.md gives the check table and the executor of each mode; OK-ENG-006 makes fresh local checks the normal requirement and keeps hosted jobs manual-only. Status documented is unchanged and is no claim of execution.

## 5. Private-memory contamination in fresh-session evaluations

| Entry | Class | Bindings (role, use; path; SHA-256 at the inspected revision) | Review | Audit |
| --- | --- | --- | --- | --- |
| `memory:memory-local-state-in-checkpoint` | `failure_observation` | `acceptance` artifact, evidence; `docs/engineering/local-migration-20261124/FRESH-SESSION-ACCEPTANCE.md`; `48d102cb4c783e8d…`<br>`account` artifact, evidence; `docs/engineering/local-migration-20261124/FRESH-SESSION-1.md`; `f397891ce7439918…`<br>`protocol` specification, both; `docs/workflow/PROTOCOL.md`; `57e5e46ca8624229…` | support `supported`, applicability `current` | supported, reviewed_current, retained |

- `memory:memory-local-state-in-checkpoint`: FRESH-SESSION-ACCEPTANCE.md records that the first run does not count because a private agent note saved at 18:32Z reached the session; FRESH-SESSION-1.md section 2 describes the memory index that the application put into the session; PROTOCOL.md section 3 says that no agent memory owns current status. Modes: local. Limitations: Observed once, with one version of the Claude desktop application; Concerns sessions of an application that loads private persistent memory; other applications may differ.

## Changes after the independent review

The independent review of `a048bb3e` (finding O11) noted that the summary of
`memory:memory-c272-sign-equivalence-control` says that C272's reader "shipped" the defect, while main never
held the defective reader. Git history confirms it: the C272 merge `30e27479` contains the fix `3c206ac7`, and no
first-parent main commit holds the defective revision without it. The summary is a version-1 field and stays;
the record gained the limitation "'Shipped' refers to C272's review candidate: the independent review found the
defect and C272 merged with the fix, so main never held the defective reader", and its review was recorded again
at 2026-11-28T19:22:19Z with the same verdicts. Every other review keeps the observed time 2026-11-28T18:14:11Z
(an earlier stamp of 18:30:00Z was corrected in `494beb2c`).

## Gaps that remain

- `memory:memory-c272-ignored-evidence-files` keeps current applicability `needs_review`: its claim is about
  the current `.gitignore`, which the record does not cite, so no binding can watch the rule. A successor
  record that cites `.gitignore` would let a review keep it current; this task adds none.
- Every reviewed record of a lesson rests on one observation; its limitations say so.
- `origin` is set only where Git history shows the task that added the record (C272 and
  LOCAL-MIGRATION-20261124); for the others it stays `null`.
- Relationships carry one source and no bindings; they are not assessed.

## Unreviewed entries (27)

These keep `legacy_unclassified` (memory) or no binding (knowledge) and are reported by the audit as
`legacy_unverified` with no coverage. Their requalification is not a condition of the release (REQ-025).

`memory:MEM-003`, `memory:MEM-004`, `memory:MEM-005`, `memory:MEM-007`, `memory:MEM-008`, `memory:MEM-009`, `memory:memory-c265-next-interface`, `memory:memory-c266-input-binding`, `memory:memory-c267-site-authority`, `memory:memory-c270-unsupported-form-classification`, `term:ontokin`, `term:semantic-ir`, `term:ownership`, `term:follow`, `term:hinge`, `term:artifact-claim`, `term:source-observation`, `term:qualification`, `term:integration`, `term:release`, `term:checkpoint`, `capability:source-authoring`, `capability:raw-hinge-observation`, `capability:source-hinge-observation`, `capability:localized-repair-qualification`, `capability:planar-reach`, `capability:hinge-input-binding`
