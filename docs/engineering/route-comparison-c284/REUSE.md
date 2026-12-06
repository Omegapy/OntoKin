# C284 reuse record

REQ-003, DEC-010. Each earlier component that the new comparison uses, with its source path and
SHA-256 at the base revision `3e690bd6`, and whether it is used unchanged (imported or run in place)
or copied under a new name. No file of C253 to C283 is edited. Entries are added as the components
are taken up; the runner's and the scorer's entries are completed in TASK-014 and TASK-016.

| Component | Source path | SHA-256 at the base | Use | New place |
| --- | --- | --- | --- | --- |
| C283's regeneration script | `docs/engineering/stage3-geometry-repair-c283/regenerate.py` | `0dbc7610ab4962ebc68b55afba04ee2e96f07e79eff84d593bdcb93795ea17e7` | run unchanged, in place (TASK-004, TASK-027) | — |
| The concise authoring interface and its MCP adapter | `ontokin/authoring/` | part of the product; bound by the freeze through the hash of `ontokin/` and the served interface hash | imported unchanged | — |
| C273's staging rule: the closure's source revision, the build contract, classification and the accepted store (`AcceptedStore.submit`) | `docs/engineering/localized-repair-c273/harness/staging.py` | `ef2a1fd45d7ade79ddc29aac8ce641a5eb293c6033482be2e79c7c8ac8c7dcea` | imported unchanged, through C274's `common.c273_harness` (TASK-012, the Blender server, TASK-014) | — |
| C273's Blender identity recorder (bundle manifest, exporter manifest, code signature, identity probe) | `docs/engineering/localized-repair-c273/harness/record_blender_identity.py` | `fa1392d6276838437b1b0f3a4d96a6ce04d40c73d63be1ea4af0b0102fd2efec` | its functions imported unchanged by `routes/blender/check_route.py` (TASK-012) | — |
| C274's confined Blender builder | `docs/engineering/localized-repair-c274/runner/confined_blender.py` | `a2ae3611b312e046d52f4fa77859152c8df3926a96ca8b1c25763470927584ad` | imported unchanged (`ConfinedBlenderRoute`) by the route check and the Blender server | — |
| C274's runner helpers (loading C273's harness, path labelling) | `docs/engineering/localized-repair-c274/runner/common.py` | `e4d2bfcacd8b769ce9a35e5fe901a123d11822ea5a7ab470c4227ee85bffea38` | imported unchanged | — |
| C274's sandbox profile for Blender | `docs/engineering/localized-repair-c274/runner/blender.sb` | `d090eaeb5ab10390a85ae2e666ecbe0c832d9045f771a74fa95b0bdce24452f9` | used unchanged by the confined builder | — |
| C276's record of the Blender 5.2.5 dependency | `docs/engineering/authoring-loop-c276/evidence/BLENDER-DEPENDENCY.json` | `92e208074b2caf1eaf2731e8739e304b7c9aad4931a8fd57f4bd2334fd75e4cf` | read unchanged: the executable's SHA-256 is compared with it (TASK-012) | — |
| C279's judged delivery checks (T2 deviation bound, GLB, normals, Khronos with Three.js) | `docs/engineering/stage3-first-shell-c279/checks/check_delivery.py` | `dee71e0256ef1a753edc24569c6adc98bec949259c397c7d8a0d18d5805f7a15` | `check_dir` run unchanged on every state (TASK-011, TASK-018) | — |
| C279's operation-counting harness | `docs/engineering/stage3-first-shell-c279/measure/measure_edit.py` | `adb3af114d57692c5c42dcb8c9c669045e9ca51c7d27bc1020a9211933ac381a` | run unchanged, ordinary mode, for each scripted request (row RS, TASK-011) | — |
| C283's resource reading of a delivery (row RS: tessellation units beside the limits) | `docs/engineering/stage3-geometry-repair-c283/checks/enclosure_source.py` | `ffcc1bb964f45b8dff2da780b54a0894154b229d94d733819ce570d17f9945e9` | its `resources` function imported unchanged (TASK-011) | — |
| OntoKin's previewer (the four views of one studio) | `ontokin/authoring/preview.py`, `ontokin/authoring/blender_studio.py` | `1abd0d07…5687`, `b1900b8a…1ccc` | imported unchanged by the Blender server's `preview`, so that both routes' previews are made by the same studio and settings | — |
| C283's session launcher: the client's command, its environment, the run loop with its limits, the summary of the stream and the second copy | `docs/engineering/stage3-geometry-repair-c283/sessions/launch_session.py` | `6c3ec4219f7502c5f8415c4b902b8bb1d4992425bbad83e72ec6bd5caa22c646` | copied and adapted into `runner/run_attempt.py` (TASK-014): `argv` unchanged but for the one server named `design`; `environment` unchanged; `run` with the client in its own process group, which is ended at a limit and after the client's end, the stream written line by line with the home directory and the user name replaced by labels, and a new empty working directory named `attempt-*`; `summarize` without the adapter's log, whose tool calls come from the stream on both routes (`calls_of`); `second_copy` without C283's continued stores | `runner/run_attempt.py` |
| C283's interface freeze (the served hash of the concise interface) | `docs/engineering/stage3-geometry-repair-c283/checks/interface_freeze.py` | `dd6bdf2e8937b3411af39e727f34fe5a0c03744a04f960715173bfc4d68689d3` | imported unchanged by the runner; the OntoKin route is refused unless the hash is C283's frozen `sha256:f3172cca…1d86` | — |

**A new GLB reader, not C273's.** `scorer/glb_reader.py` is new: the scorer needs one reader that applies to
both routes' deliveries and reads every mesh node's world-space bounds, base bounds and identity carrier
(OntoKin's `extras.ontokin`, the Blender route's `part_key`, `part_class` and `part_values`). C273's reader
judged its own case's rack, and C279's checks judge geometry and validity, not parts. The new reader imports
neither route's builder. On the OntoKin route's deliveries it agrees with the semantic sidecar to within
2.4e-5 mm (TASK-012, TASK-016).
