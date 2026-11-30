# Accounts of use

These accounts serve REQ-028 and MONITORING.md. Each one is the output of `runner/account.py` on
one attempt record, rendered as the procedure in MONITORING.md describes.

| File | Record | What it is |
| --- | --- | --- |
| [toy-task.md](toy-task.md) | The toy task's record (`../OntoKin-local/c274/toy-task/record`) | The one real-model thread of this scope that used a tool: two calls of `claude-opus-5-5` on the owner's subscription, on a toy sum with the tool `add`; no case |
| [ontokin-V1.md](ontokin-V1.md), [ontokin-N1.md](ontokin-N1.md) | Attempts of the schedule test at `baca68bb` ([SCHEDULE-RUN.json](../schedule-run/SCHEDULE-RUN.json)) | **Tests of the runner with the fake provider**: a scripted stand-in author, not a model |
| [blender_python-V1.md](blender_python-V1.md), [blender_python-N1.md](blender_python-N1.md) | As above | **Tests of the runner with the fake provider** |

The accounts of the fake-provider attempts show the account's form on both routes; they say
nothing about how a model uses either route. No account of a frozen case with a real model exists
before the admitted run (REQ-028).
