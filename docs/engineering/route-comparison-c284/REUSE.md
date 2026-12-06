# C284 reuse record

REQ-003, DEC-010. Each earlier component that the new comparison uses, with its source path and
SHA-256 at the base revision `3e690bd6`, and whether it is used unchanged (imported or run in place)
or copied under a new name. No file of C253 to C283 is edited. Entries are added as the components
are taken up; the runner's and the scorer's entries are completed in TASK-014 and TASK-016.

| Component | Source path | SHA-256 at the base | Use | New place |
| --- | --- | --- | --- | --- |
| C283's regeneration script | `docs/engineering/stage3-geometry-repair-c283/regenerate.py` | `0dbc7610ab4962ebc68b55afba04ee2e96f07e79eff84d593bdcb93795ea17e7` | run unchanged, in place (TASK-004, TASK-027) | — |
| The concise authoring interface and its MCP adapter | `ontokin/authoring/` | part of the product; bound by the freeze through the hash of `ontokin/` and the served interface hash | imported unchanged | — |
