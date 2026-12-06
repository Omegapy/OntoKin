# C285: the measured pilot of the frozen comparison with direct Blender/Python

C285 ran, once and as frozen, the measured pilot that C284 prepared and froze: OntoKin's `ontokin.author/0.2` route
against direct Blender/Python, on the ten scored variants of the workbench and the lamp post, three repetitions on
each route, 60 attempts, with `claude-opus-5-5` at effort `medium` and client 2.1.332. Requirements:
`TRDs/trd_measured-pilot-of-the-frozen-comparison-with-direct-blender_2026-12-06.md`; plan:
PLAN-20261206-4E26EF29; task record: [docs/workflow/tasks/C285](../../workflow/tasks/C285/).

**Result.** Outcome 5 of the frozen rule: an efficiency difference of 30 % or more, quality not resolved. The
Blender/Python route is the cheaper, at a median paired ratio of counted tokens of 8.20 (OntoKin over Blender/Python;
interval 7.39 to 23.00), conditional on a quality of success that 30 attempts per route cannot resolve. Success was
30 of 30 on Blender/Python and 29 of 30 on OntoKin, with no guardrail on either route. The limits are in
[REPORT.md](REPORT.md), section 11. The ten scored variants are spent.

## Records, in the order of the work

| Record | What it holds |
| --- | --- |
| [OPENING.md](OPENING.md) | The starting state, the kept client and the copies of C284's scripts |
| [REQUALIFICATION.md](REQUALIFICATION.md) | The upgraded Mac requalified on practice material |
| [BREAKDOWN-SPEC.md](BREAKDOWN-SPEC.md) | The cost breakdown's definitions, committed before the run |
| [FOLLOW-UPS.md](FOLLOW-UPS.md) | What follows each outcome, as the owner adopted it before the run |
| [OWNER-DECISIONS.md](OWNER-DECISIONS.md) | The owner's decisions D1 to D3 in their own words |
| [MEASURED-ATTEMPTS.md](MEASURED-ATTEMPTS.md) | The authorization, the reservation, the launch check, the notice and the run |
| [ATTEMPTS.md](ATTEMPTS.md) | The account of the 60 attempts and the table of slots |
| [OUTCOME.md](OUTCOME.md) | T8, the conditions read from the records, and the outcome |
| [REPORT.md](REPORT.md) | The report, in the order of C284's analysis specification |
| [EFFORT.md](EFFORT.md) | The effort of this scope by category |
| `evidence/` | The ledger, the freeze checks, the account, the analysis, the breakdown, the archive's record and every other evidence file |
| `driver/`, `checks/`, `records/` | The scope's programs: the driver and its tests, the account, the breakdown, the contamination search, the claim search and the records' scripts |

The raw attempt directories are outside Git, in `OntoKin-local/c285/attempts` beside the clone, with second copies
and the archive on the Mac's internal disk ([evidence/ARCHIVE.json](evidence/ARCHIVE.json)).
