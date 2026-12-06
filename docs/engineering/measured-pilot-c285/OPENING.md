# C285 opening record

TASK-001 to TASK-003 of PLAN-20261206-4E26EF29; REQ-001, REQ-003, REQ-004 and REQ-019.

## Selection and order

- The owner's instruction to execute the ready plan came at 18:13:32Z on 2026-12-06 (11:13 in
  America/Denver; the session record). Before it, no task record, branch, worktree, issue or pull
  request of C285 existed: `docs/workflow/tasks/` held no C285, `docs/engineering/` named no C285, and
  neither the clone nor the remote had a branch naming it (the startup report; `git ls-remote --heads
  origin` showed main only, at `b6304a40`; `gh pr list` and `gh issue list` showed nothing open).
- One owner decision preceded the opening commit. The documentation verifier found one broken
  relative link in the approved TRD (line 446 quotes D284's `[PILOT-PLAN.json](PILOT-PLAN.json)`,
  whose target lies in C284's directory, not in `TRDs/`). The owner chose "Commit, record failure"
  (answered at 18:19:44Z): the TRD is committed byte for byte as revision 2, the failure is recorded
  in the task record's checks, and its repair is a separate small task outside C285.
- The opening commit `b2953acb` on main (parent `b6304a40`) carries the approved TRD, the ready plan
  tracker, both indexes and the task record, and names the scope in STATUS and CURRENT; it acquired
  and released the lease and was pushed without force. The scope issue is
  [#320](https://github.com/Omegapy/OntoKin/issues/320). The work branch `work/c285-measured-pilot`
  was created from the opening commit in `../OntoKin-worktrees/c285-measured-pilot`, with its own
  `.venv` made in place from the same Homebrew CPython 3.12.13 as the clone's (doctor: core and
  python-verification ready; visual-verification a mismatch on Node.js, which no check of this scope
  needs), and pushed.

## The base revision and the cited files

The base revision is `b6304a404a5853eeb582f028a3d521b11128bae6`, observed with `git ls-remote --heads
origin` at 18:14Z on 2026-12-06 as the only remote head. It is the revision that the requirements
document names, so **no file that the requirements document cites differs** between the base revision
and `b6304a40`. Between the base and the work branch's first commit only the opening records changed
(the TRD, the plan tracker, the two indexes, STATUS, CURRENT and `docs/workflow/tasks/C285/`); nothing
under `ontokin/`, `examples/`, `pyproject.toml` or C284's records directory changed.

## The frozen client

`evidence/CLIENT.json`: the executable of Claude Code 2.1.332 was copied byte for byte from the
installation's directory of versions to `OntoKin-local/tools/claude-code-2.1.332/claude` beside the
clone at 18:16:47Z, before any check. It reports `2.1.332 (Claude Code)` and has the SHA-256
`5b8214f8…700f` that FREEZE.json names. The name `claude` still starts 2.1.337, the owner's
installation, which the scope leaves unchanged. No client and no application was installed, updated
or removed.

## The frozen identities

`evidence/BASELINE.json`: at the base revision FREEZE.json, ADMISSION.json, DECISION-RULE.md,
PILOT-PLAN.json, pyproject.toml, scorer/scorer.py, analysis/analyze.py and analysis/stats.py have the
SHA-256 values that the requirements document (or, for PILOT-PLAN.json, FREEZE.json) names, the
work branch's files equal them, and the Git tree of `ontokin/` is `e8dee745…ecf` at both.

## Programs copied from C284

DEC-008 asks that a program that starts from a copy of a file of C284 is listed here with its source.

| Program of C285 | Source of the copy | What changed |
| --- | --- | --- |
| `records/requirements_map.py` | `docs/engineering/route-comparison-c284/checks/requirements_map.py` at `b6304a40` | The plan, the paths and the table of C285 |
| `records/effort.py` | `docs/engineering/route-comparison-c284/checks/effort.py` at `b6304a40` | No routes; REQ-019's six categories |
| `checks/test_boundary_planted.py` (TASK-005) | `docs/engineering/route-comparison-c284/runner/test_boundary.py` at `b6304a40` | The planted mark of C285 in place of a reserved file; the reference results' target left out (REQUALIFICATION.md) |
| `checks/account.py` (TASK-009) | `docs/engineering/route-comparison-c284/checks/account.py` at `b6304a40` | Reads the driver's ledger; checks each first message by the manifest's `statement_sha256` and reads no scored statement; compares with C284's `ATTEMPTS.json` when given; scans C285's files |

The requirements map (`REQUIREMENTS-MAP.json`) names a task and a record for each of the 116
acceptance lines of the 26 requirements, and its check reports no line without one. The effort record
(`EFFORT.md`) states its rule and categories before any other work of the scope was entered.
