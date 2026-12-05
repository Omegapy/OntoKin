# C283: the configuration record

The record of TASK-018 (REQ-005, REQ-016, REQ-021), written on 2026-12-04 (America/Denver) and committed before the
scripted sequence of REQ-016 runs. The configurations are `CONFIGURATIONS` in
[checks/configurations.py](checks/configurations.py); the table below is the one in section 7 of the criteria record,
[CRITERIA.md](CRITERIA.md#7-the-configurations), which is the authority. Each configuration has its entries in the
coverage matrix ([COVERAGE.json](COVERAGE.json): `cfg/<configuration>/<row>`, `cfg/<configuration>/CB-control` and
`cfg/<configuration>/inspections`).


C282's ten configurations ([../stage3-static-exterior-c282/CONFIGURATIONS.md](../stage3-static-exterior-c282/CONFIGURATIONS.md),
made the same way from the corrected starting project) and the earlier shell's configuration. The list is
`CONFIGURATIONS` in [checks/configurations.py](checks/configurations.py). Every named dimension that the table does not
give keeps its starting value (overhangs 850 mm, body width 1,800 mm, tracks 1,550 mm, tire 205/55 R16, arch minimum
clearance 20 mm).

| # | Name | Wheelbase | Overall height | Ground clearance | Crown clearance | Wheels | Paint | Why |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| 1 | `start` | 2,600 mm | 1,450 mm | 140 mm | 45 mm | `WheelSet` | starting | the constructed exterior, from which exercise 1 starts |
| 2 | `ex1` | 2,700 mm | 1,450 mm | 140 mm | 45 mm | `WheelSet` | starting | reached by exercise 1 |
| 3 | `ex2` | 2,700 mm | 1,450 mm | 140 mm | 45 mm | `WheelSetDished` | starting | reached by exercise 2 |
| 4 | `ex3` | 2,700 mm | 1,450 mm | 140 mm | 45 mm | `WheelSetDished` | exercise 3's | reached by exercise 3: the judged revision |
| 5 | `ex4` | 2,700 mm | 1,500 mm | 140 mm | 45 mm | `WheelSetDished` | exercise 3's | reached by exercise 4's recovery |
| 6 | `ex5` | 2,700 mm | 1,500 mm | 150 mm | 45 mm | `WheelSetDished` | exercise 3's | reached by exercise 5's recovery |
| 7 | `crown20` | 2,600 mm | 1,450 mm | 140 mm | 20 mm | `WheelSet` | starting | the lowest admitted crown clearance |
| 8 | `crown85` | 2,600 mm | 1,450 mm | 140 mm | 85 mm | `WheelSet` | starting | the highest admitted crown clearance at this tire |
| 9 | `low` | 2,550 mm | 1,420 mm | 130 mm | 45 mm | `WheelSetDished` | starting | the lower end of each admitted range, together |
| 10 | `high` | 2,750 mm | 1,520 mm | 160 mm | 45 mm | `WheelSetDished` | starting | the upper end of each admitted range, together |
| 11 | `crown60` | 2,600 mm | 1,450 mm | 140 mm | 60 mm | `WheelSet` | starting | the earlier shell's configuration (C281's S281), which C282's `start` did not reproduce (REQ-016) |

The admitted ranges are C282's: wheelbase 2,550 to 2,750 mm, overall height 1,420 to 1,520 mm, ground clearance 130
to 160 mm, arch crown clearance 20 to 85 mm at 205/55 R16, any opaque paint, `WheelSet` or `WheelSetDished`. Every
row of section 4 runs at every configuration; the coverage matrix names each (`cfg/<configuration>/<row>`).

## How each is reached in the scripted sequence

`start` is the scripted construction's last revision (the 14 `instantiate` actions of
`exterior_source.instantiate_plan()` from the starting project). `ex1` to `ex5` are reached on one line of revisions by
the exercises' requests, in order, as the judged sessions will make them: the wheelbase edit, the four wheel
replacements, the paint edit, the invalid height (refused), the valid height, the stale revision (refused) and the
ground clearance. `crown20`, `crown85`, `low`, `high` and `crown60` are each reached from `start`'s accepted source by
one edit of `car`'s authored values (`configurations.set_values`), and for `low` and `high` the four replacements, in a
store of their own.

## The exercises' declarations

[evidence/EXERCISE-DECLARATIONS.json](evidence/EXERCISE-DECLARATIONS.json), computed for the corrected project by
[checks/exercise_declarations.py](checks/exercise_declarations.py). The floor closures are nested parts of the bumpers,
so the declarations' part lists are C282's (PREPARED-PROJECT.md).

## The enclosure's states

The non-car project, [examples/authoring/instrument-enclosure-fine](../../../examples/authoring/instrument-enclosure-fine/),
in three states (`checks/enclosure_source.py`; [evidence/ENCLOSURE-ASSEMBLY.json](evidence/ENCLOSURE-ASSEMBLY.json)):

| State | Width | Upper knob | Matrix entries |
| --- | ---: | --- | --- |
| `assembled` | 240 mm | `KnobDome` | `enclosure/assembled/<row>` |
| `widened` | 300 mm | `KnobDome` | `enclosure/widened/<row>` |
| `replaced` | 300 mm | `KnobPointer` | `enclosure/replaced/<row>` |
