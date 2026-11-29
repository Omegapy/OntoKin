"""C273 clean-rebuild procedure for the direct Blender/Python route (TASK-020, REQ-018).

``rebuild`` places an accepted closure, and nothing else unless a control asks for an extra
input, into a new empty workspace outside every checkout, runs the route's own build there with
the recorded Blender executable (which lies outside the workspace), and compares the rebuilt
``assembly.glb`` with the delivered one under the rule that the common data contract declared
before any comparison: byte identity (contract 3.6, DEC-009). It retains the listing of the
workspace before and after, the labelled invocation, the tool identity and the raw bytes of both
artifacts, and exempts no field. Standard library only; it computes no expected value.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blender_env  # noqa: E402
import staging  # noqa: E402

RULE = "byte identity of assembly.glb with the delivered artifact under the same closure, Blender executable, exporter and scene settings and host (contract section 3.6, DEC-009)"


def checkout_roots() -> list[Path]:
    """The clone and the worktrees beside it, which no rebuild workspace may lie inside."""
    root = blender_env.checkout_root()
    base = root.parent.parent if root.parent.name == "OntoKin-worktrees" else root.parent
    return [base / "OntoKin", base / "OntoKin-worktrees"]


def inside(path: Path, roots: list[Path]) -> bool:
    path = path.resolve()
    return any(path == r.resolve() or path.is_relative_to(r.resolve()) for r in roots if r.exists())


def rebuild(closure: dict[str, bytes], delivered: dict[str, bytes], route, work: Path,
            contract_version: int, extra_inputs: dict[str, bytes] | None = None,
            roots: list[Path] | None = None) -> dict:
    """Rebuild one accepted closure in a new empty workspace and compare under the declared rule."""
    work = Path(work)
    if work.exists() and any(work.iterdir()):
        raise staging.HarnessError("the rebuild directory must be new or empty")
    workspace, output, scratch, retained = work / "workspace", work / "output", work / "scratch", work / "retained"
    workspace.mkdir(parents=True)
    empty_before = staging.listing(workspace) == []
    declared = sorted(closure)
    staging.write_tree(workspace, {**closure, **(extra_inputs or {})})
    placed = staging.listing(workspace)
    undeclared = sorted({row["path"] for row in placed} - set(declared))
    result = route.build(workspace, output, scratch)
    after = staging.listing(workspace)
    written = sorted({row["path"] for row in after} - {row["path"] for row in placed})
    rebuilt = result.artifacts
    staging.write_tree(retained / "delivered", delivered)
    if rebuilt:
        staging.write_tree(retained / "rebuilt", rebuilt)
    identical = result.status == "built" and set(rebuilt) == set(delivered) and all(
        rebuilt[name] == delivered[name] for name in delivered)
    outside = not inside(workspace, roots if roots is not None else checkout_roots())
    reasons = []
    if not empty_before:
        reasons.append("the workspace was not empty before the inputs were placed")
    if undeclared:
        reasons.append(f"undeclared inputs in the workspace: {undeclared}")
    if written:
        reasons.append(f"the build wrote into the workspace: {written}")
    if result.status != "built":
        reasons.append(f"the rebuild did not build: {result.reason}")
    elif not identical:
        reasons.append("the rebuilt artifact differs from the delivered one")
    if not outside:
        reasons.append("the workspace lies inside a checkout")
    record = {
        "schema": "ontokin.c273.rebuild-record/1",
        "contractVersion": contract_version,
        "rule": RULE,
        "workspace": {"location": "<rebuild>/workspace", "outsideEveryCheckout": outside,
                      "emptyBeforePlacement": empty_before, "declaredInputs": declared,
                      "placed": placed, "afterBuild": after, "undeclaredInputs": undeclared,
                      "writtenIntoWorkspaceByBuild": written},
        "build": result.summary(),
        "delivered": {n: {"bytes": len(b), "sha256": staging.sha256(b)} for n, b in sorted(delivered.items())},
        "rebuilt": {n: {"bytes": len(b), "sha256": staging.sha256(b)} for n, b in sorted(rebuilt.items())},
        "byteIdentical": identical,
        "retainedRawBytes": {"delivered": "retained/delivered/", "rebuilt": "retained/rebuilt/" if rebuilt else None},
        "result": "passed" if not reasons else "failed",
        "reasons": reasons,
    }
    (work / "record.json").write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    record["_rebuilt_bytes"] = rebuilt
    return record


def authority_part(record: dict, closure: dict[str, bytes]) -> dict:
    """The ``rebuild`` member of the accepted-state record (contract appendix A.3)."""
    ws = record["workspace"]
    return {"sourceFiles": dict(closure), "artifacts": dict(record["_rebuilt_bytes"]),
            "cleanWorkspace": ws["emptyBeforePlacement"] and ws["outsideEveryCheckout"] and not ws["writtenIntoWorkspaceByBuild"],
            "outsideEveryCheckout": ws["outsideEveryCheckout"],
            "declaredInputs": list(ws["declaredInputs"]), "placed": list(ws["placed"]),
            "undeclaredInputs": list(ws["undeclaredInputs"]), "writtenByBuild": list(ws["writtenIntoWorkspaceByBuild"]),
            "determinism": "byte-exact", "rule": record["rule"], "result": record["result"],
            "contractVersion": record["contractVersion"]}
