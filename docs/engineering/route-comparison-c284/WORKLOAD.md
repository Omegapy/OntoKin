# C284 workload of the practice attempts, and the pilot's plan

TASK-022; REQ-016, REQ-017, REQ-021. Computed by `checks/workload.py` from the raw records of the 20 practice
attempts (`ATTEMPTS.md`); the record is `evidence/WORKLOAD.json` and the plan `PILOT-PLAN.json`. Counted tokens are
input, cache creation, cache read and output, each once, as the client reports them at the end (PROTOCOL section 7).
Every attempt counts; all 20 ended with the model and succeeded.

## The workload, by route and kind

Each cell is the median and, in brackets, the largest of two attempts (one on each assembly).

| Route | Kind | Attempts | Successful | Counted tokens | Output tokens | Cache-read tokens | Tool calls | Seconds |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Blender/Python | construction | 2 | 2 | 20,724 (23,724) | 941 (969) | 14,353 (16,474) | 6 (6) | 10.84 (11.55) |
| Blender/Python | dependent change | 2 | 2 | 10,428 (10,796) | 493 (523) | 7,087 (7,253) | 4 (4) | 7.03 (7.35) |
| Blender/Python | local edit | 2 | 2 | 14,173.50 (18,525) | 395 (420) | 9,960.50 (13,030) | 4.50 (5) | 6.05 (6.48) |
| Blender/Python | recovery | 2 | 2 | 16,118 (16,979) | 564 (624) | 12,370 (13,402) | 6 (6) | 9.03 (9.66) |
| Blender/Python | replacement | 2 | 2 | 18,027 (19,032) | 637.50 (697) | 12,590 (13,102) | 5 (5) | 9.52 (9.94) |
| OntoKin | construction | 2 | 2 | 706,173.50 (937,721) | 8,143.50 (9,414) | 648,804.50 (873,134) | 28.50 (36) | 134.66 (169.19) |
| OntoKin | dependent change | 2 | 2 | 125,712 (174,844) | 1,436.50 (1,909) | 108,870 (153,932) | 11.50 (15) | 17.95 (23.07) |
| OntoKin | local edit | 2 | 2 | 122,427.50 (147,865) | 1,432 (1,661) | 106,543.50 (132,019) | 11.50 (13) | 18.06 (20.30) |
| OntoKin | recovery | 2 | 2 | 115,824 (119,335) | 1,383.50 (1,393) | 100,635.50 (105,142) | 11 (11) | 18.07 (18.95) |
| OntoKin | replacement | 2 | 2 | 175,278 (197,049) | 3,065.50 (3,297) | 147,676 (172,215) | 13.50 (14) | 48.58 (68.62) |

Each value rests on measurement: every route and kind has two attempts. Two attempts give the order of the workload,
not its spread; the pilot's three repetitions measure that. `evidence/WORKLOAD.json` also gives each route,
assembly and kind apart.

## The limits of a measured attempt

The owner's practice ceilings (DEC-014), the same on both routes, are kept for a measured attempt where the largest
practice value on either route is at most 70 % of the ceiling. Nothing is raised here.

| Kind | Limit | Ceiling | OntoKin: largest | margin | Blender/Python: largest | margin | Largest share | |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Construction | Wall time (s) | 900 | 169.19 | 730.81 | 11.55 | 888.45 | 19 % | kept |
| Construction | Tool calls | 50 | 36 | 14 | 6 | 44 | 72 % | **for the owner** |
| Construction | Output tokens | 25,000 | 9,414 | 15,586 | 969 | 24,031 | 38 % | kept |
| Construction | Cache-read tokens | 1,600,000 | 873,134 | 726,866 | 16,474 | 1,583,526 | 55 % | kept |
| Other kinds | Wall time (s) | 600 | 68.62 | 531.38 | 9.94 | 590.06 | 11 % | kept |
| Other kinds | Tool calls | 30 | 15 | 15 | 6 | 24 | 50 % | kept |
| Other kinds | Output tokens | 15,000 | 3,297 | 11,703 | 697 | 14,303 | 22 % | kept |
| Other kinds | Cache-read tokens | 1,000,000 | 172,215 | 827,785 | 13,402 | 986,598 | 17 % | kept |

**One limit is for the owner's decision**: the tool calls of a construction. The OntoKin route's WB-P1 attempt
(P01) used 36 of the 50 calls (72 %); the lamp post's construction used 21. Every other limit keeps at least
45 % of its ceiling unused. The choice is between keeping 50, under which a measured construction that needs more
than 50 calls ends at the limit and counts as unsuccessful, and a higher limit, the same on both routes, set by the
owner before the freeze. The other measures of a construction (time 19 %, output 38 %, cache-read 55 %)
leave room for more calls. **The owner kept 50** (answered at 04:30:18Z on 2026-12-06, `OWNER-DECISIONS.md`), so every
limit of a measured attempt is the practice ceiling.

## The pilot's plan

`PILOT-PLAN.json`: DEC-007's three repetitions of each of the ten scored variants on each route, **60 measured
attempts**, with the limits above, the same on both routes. Three rounds over the scored variants in the manifest's
order; within a round the route that goes first alternates from case to case, and the first route on WB-S1 changes
from round to round, so each scored variant has each route first at least once.

| | Attempts | Counted tokens | Wall time |
| --- | ---: | ---: | ---: |
| Upper bound | 60 | 74,104,740 | 39,708 s (11.0 h) |
| Expected from the practice medians | 60 | 7,949,313 | 1,743 s (29 min) |

The upper bound takes each attempt at its cache-read and output ceilings, plus three times the largest practice
input and cache-creation tokens of its kind (55,173 for a
construction, 27,073 otherwise). That last term is an
estimate, because input is not capped. Each attempt's time is its wall-time limit plus the largest practice overhead
of the runner (1.8 s). The expected values take each route and kind's practice median
once for each attempt; they are estimates from two attempts each. No figure is in money: the attempts run on the
owner's subscription.

The pilot itself is not part of C284. This plan is frozen with the comparison (TASK-025), and the decision rule's
second part (TASK-023) states what the pilot's numbers can resolve.
