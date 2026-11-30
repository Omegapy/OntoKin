# C276: authoring loop on the keyed rack, and adoption of the 2026-11-30 direction

Experimental. Start with the [report](REPORT.md). Task record:
[docs/workflow/tasks/C276](../../workflow/tasks/C276/task.json).

| Record | What it holds |
| --- | --- |
| [REPORT.md](REPORT.md) | The result, the limits in one place, every failure |
| [OWNER-DECISIONS.md](OWNER-DECISIONS.md) | The owner's decisions inside the scope, with their dates |
| [MODEL-SESSIONS.md](MODEL-SESSIONS.md) | The pre-session record: model, client, authorization, what a session sees |
| [ACCOUNT.md](ACCOUNT.md) | How the model used the interface in three sessions |
| [MEASURES.md](MEASURES.md) | Sizes and round trips before and after, on the same fixture |
| [sessions/](sessions/launch_session.py) | Instructions, the launcher, the verifier, the summarizer, the preservation script |
| [measure/](measure/measure_routes.py) | The measurement script |
| [checks/](checks/test_render.py) | The checks that need the pinned Blender |
| [regenerate.py](regenerate.py) | Regenerates the GLBs and sheets from a fresh checkout and compares them with the manifest |
| [evidence/](evidence/OUTPUTS.json) | Manifest of outputs outside Git, measures, protocol cases, render controls, sessions, Blender and Node records |
| [history/](history/MAIN-INTEGRATION-LEASE-HISTORY.md) | Lease narratives moved from STATUS |

The decision record is [docs/engineering/direction-20261130/DECISION.md](../direction-20261130/DECISION.md);
the interface's documents are in [docs/engineering/authoring-interface/](../authoring-interface/SPECIFICATION.md)
and [docs/user-guide/authoring-interface.md](../../user-guide/authoring-interface.md).
