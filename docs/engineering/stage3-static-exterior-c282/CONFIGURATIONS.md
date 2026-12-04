# C282: the configurations of the readiness run

The record of TASK-020 (REQ-026), written on 2026-12-03 (America/Denver) and committed before the
readiness run. The list is `CONFIGURATIONS` in [checks/configurations.py](checks/configurations.py).

## How a configuration is made

Every configuration is the complete exterior that a scripted client assembles from the starting project
`examples/authoring/static-exterior` through the concise interface (PREPARED-PROJECT.md): the 14
`instantiate` actions of `exterior_source.instantiate_plan()`, then the configuration's values set by
`edit` of the object `car`, and for the variant wheels the four `replace` actions of exercise 2. Every
named dimension that the table does not give keeps its starting value:

- front and rear overhang 850 mm;
- body width 1,800 mm;
- front and rear track 1,550 mm;
- tire 205/55 R16 (tire radius 315.95 mm);
- arch minimum clearance 20 mm;
- the closure gap 0.25 mm.

The paint is either the starting paint, `rgba(0.1, 0.22, 0.42, 1)`, or exercise 3's
`rgba(0.55, 0.08, 0.06, 1)`.

## The configurations

| # | Name | Wheelbase | Overall height | Ground clearance | Crown clearance | Wheels | Paint | Why |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| 1 | `start` | 2,600 mm | 1,450 mm | 140 mm | 45 mm | `WheelSet` | starting | The constructed exterior, from which exercise 1 starts. It is also C281's exposed 2,600 mm configuration (S281), at which the slot showed |
| 2 | `ex1` | 2,700 mm | 1,450 mm | 140 mm | 45 mm | `WheelSet` | starting | Reached by exercise 1 |
| 3 | `ex2` | 2,700 mm | 1,450 mm | 140 mm | 45 mm | `WheelSetDished` | starting | Reached by exercise 2 |
| 4 | `ex3` | 2,700 mm | 1,450 mm | 140 mm | 45 mm | `WheelSetDished` | exercise 3's | Reached by exercise 3: the judged revision |
| 5 | `ex4` | 2,700 mm | 1,500 mm | 140 mm | 45 mm | `WheelSetDished` | exercise 3's | Reached by exercise 4's recovery |
| 6 | `ex5` | 2,700 mm | 1,500 mm | 150 mm | 45 mm | `WheelSetDished` | exercise 3's | Reached by exercise 5's recovery |
| 7 | `crown20` | 2,600 mm | 1,450 mm | 140 mm | 20 mm | `WheelSet` | starting | The lowest admitted crown clearance (the minimum clearance) |
| 8 | `crown85` | 2,600 mm | 1,450 mm | 140 mm | 85 mm | `WheelSet` | starting | The highest admitted crown clearance at this tire (C281's PREPARED-PROJECT.md) |
| 9 | `low` | 2,550 mm | 1,420 mm | 130 mm | 45 mm | `WheelSetDished` | starting | The lower end of each admitted range below, together |
| 10 | `high` | 2,750 mm | 1,520 mm | 160 mm | 45 mm | `WheelSetDished` | starting | The upper end of each admitted range below, together |

Configurations 1 to 6 are every state that an exercise starts from or reaches (EXERCISE-DECLARATIONS.json
and CRITERIA.md). Exercise 4's invalid edit and exercise 5's stale edit are refused and reach no new
state. Configuration 4 has the geometry of configuration 3; it is kept so that the judged revision's
materials are checked.

## The admitted ranges

These are the ranges over which the prepared project is declared to hold. They were chosen before any
readiness result. The exercises' values lie inside them, and configurations 7 to 10 stand at their ends:

| Parameter | Admitted range | Exercises' values |
| --- | --- | --- |
| wheelbase | 2,550 to 2,750 mm | 2,600, 2,700 mm |
| overall height | 1,420 to 1,520 mm | 1,450, 1,500 mm |
| ground clearance | 130 to 160 mm | 140, 150 mm |
| arch crown clearance | 20 to 85 mm at 205/55 R16 | 45 mm |
| paint | any opaque color, each component in [0, 1] | the starting and exercise 3's colors |
| wheels | `WheelSet` or `WheelSetDished` | both |

## What is judged at every configuration

Everything that the criteria record (CRITERIA.md) asks of the rows, and the resource measures of
REQ-032 beside their unchanged limits. The expected values are computed from each configuration's own
named dimensions. The slot check of REQ-009 is run at configurations 1, 2 and 4 under both framings.
