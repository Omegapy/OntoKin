# Unreal Engine 5.8.4 feasibility trial objects (C278)

These are three construction-0.1 sources for the stage 1U trial
([task record](../../docs/workflow/tasks/C278/task.json), DEC-009). Each folder holds `main.ok`
and `bundle.json`, which carries `main.ok` unchanged. The GLB files and semantic sidecars are
produced by the concise interface's own route and written outside the checkout. They are never
edited by hand. The delivery script and its record are
`docs/engineering/unreal-trial-c278/scripts/host/deliver_inputs.py` and
`docs/engineering/unreal-trial-c278/evidence/INPUTS.json`.

| Folder | Object | What it is for |
| --- | --- | --- |
| `calibration/` | Three boxes of different, known sizes, joined by fixed follows | The calibration import. The object is asymmetric along all three axes, its placement and orientation are not trivial, each part has a pivot site away from its center, and it has three colors |
| `falling-box/` | A 0.30 x 0.20 x 0.25 m box above a 3 x 0.10 x 3 m floor | The falling box |
| `pendulum/` | A fixed anchor and a 0.04 x 0.60 x 0.04 m bar on a hinge about +Z, starting at 30 degrees | The pendulum |

None of these sources authors motion. The exporter still writes constant animation channels into
each GLB. The trial does not apply them in the engine.

The construction-0.1 profile cannot declare what the falling box and the pendulum need in the
engine: an enabled collision, a collision proxy, a box body's mass and inertia, or a dynamic
body. The committed trial declarations in `docs/engineering/unreal-trial-c278/declarations/`
supply these values. They are bound to these sources' revisions and GLB hashes, and they are not
source meaning (REQ-011).
