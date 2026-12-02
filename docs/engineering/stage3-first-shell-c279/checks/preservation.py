"""The preservation comparison of the scope (C279, TASK-049; REQ-002, REQ-015, REQ-032, REQ-040, REQ-041).

    .venv/bin/python -I -B docs/engineering/stage3-first-shell-c279/checks/preservation.py --base dfe923ca --output FILE

It compares the candidate (HEAD) with the scope's base revision:

1. Every directory under ``docs/engineering/`` other than this scope's, by its Git tree identity at the
   two revisions. The two adopted specifications that the scope changes on purpose
   (``parametric-geometry`` and ``authoring-interface``) are listed apart with their changed files.
2. The changed files outside the scope's own directory, each with the requirement that it serves.
3. The added lines of the whole diff are searched for physical values and simulation words (mass,
   inertia, damping, collision, physics step, substep, capture) and for out-of-scope detail (glazing,
   glass, lamp, interior, panel split), and every hit is listed for reading.
4. ``git ls-files`` for binary outputs (GLB, images, engine assets, stores) under the scope's paths.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[4]
SCOPE = "docs/engineering/stage3-first-shell-c279"
SPECS = ("docs/engineering/parametric-geometry", "docs/engineering/authoring-interface")
REQUIREMENT = [
    (r"^ontokin/parametric/service\.py$", "REQ-004 to REQ-006 (the repaired identity comparison)"),
    (r"^ontokin/parametric/(curves|recipe|backend|catalog|delivery|__init__)\.py$", "REQ-009, REQ-012 (the bounded joint and the 0.3 sidecar)"),
    (r"^ontokin/parametric/entry\.py$", "REQ-025, REQ-035 (the tessellation memo; edit latency within the adapter's limit)"),
    (r"^ontokin/authoring/(highlight|blender_studio|preview_settings|__main__)\.py$", "REQ-027 (the highlight-line view)"),
    (r"^ontokin/authoring/registry\.py$", "REQ-019 (help texts on construction and the bounded joint)"),
    (r"^tools/parametric_shape_check\.py$", "REQ-010, REQ-011 (independent shape evaluation)"),
    (r"^tools/parametric_deviation_bound\.py$", "REQ-012, REQ-029 (the bound for the bounded joint)"),
    (r"^tests/test_parametric_identity_comparison\.py$|^tests/test_authoring_mcp_cases_large_assembly\.py$", "REQ-004 to REQ-007"),
    (r"^tests/test_parametric_(shape_control|shape_check|body_section|body_dimensions|tessellation_memo)\.py$", "REQ-009 to REQ-016, REQ-035"),
    (r"^examples/authoring/body-section/", "REQ-009 (the body section)"),
    (r"^examples/authoring/compact-car-shell/", "REQ-016, REQ-017 (the dimensions and the prepared project)"),
    (r"^docs/engineering/parametric-geometry/", "REQ-012, REQ-035 (sections 4.6 and 5)"),
    (r"^docs/engineering/authoring-interface/", "REQ-019, REQ-027 (help, card, highlight section)"),
    (r"^docs/workflow/tasks/C279/|^docs/workflow/CURRENT\.json$|^STATUS\.md$|^README\.md$", "REQ-001, REQ-037, REQ-038 (task and shared records)"),
    (r"^TRDs/", "REQ-001 (the approved TRD, committed unchanged)"),
]
TERMS = r"\b(mass|inertia|damping|collision|physics|substep|capture|glazing|glass|lamp|interior|panel split)\b"


def git(*args) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def tree(rev: str, path: str):
    out = subprocess.run(["git", "rev-parse", f"{rev}:{path}"], cwd=ROOT, capture_output=True, text=True)
    return out.stdout.strip() if out.returncode == 0 else None


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--base", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    head = git("rev-parse", "HEAD").strip()
    base = git("rev-parse", args.base).strip()
    folders = sorted({p.split("/")[2] for p in git("ls-tree", "-r", "--name-only", base, "docs/engineering").split()
                      if p.count("/") >= 3})
    records = {}
    for name in folders:
        path = f"docs/engineering/{name}"
        if path == SCOPE:
            continue
        a, b = tree(base, path), tree(head, path)
        records[path] = {"unchanged": a == b, "base_tree": a, "candidate_tree": b}
    changed = [line.split("\t") for line in git("diff", "--name-status", f"{base}..{head}").splitlines()]
    mapped = []
    for status, path in changed:
        if path.startswith(SCOPE + "/"):
            continue
        req = next((r for pattern, r in REQUIREMENT if re.search(pattern, path)), None)
        mapped.append({"path": path, "status": status, "serves": req})
    added = [l[1:] for l in git("diff", "-U0", f"{base}..{head}", "--", ".", f":(exclude){SCOPE}", ":(exclude)TRDs",
                                    ":(exclude)docs/workflow/tasks/C279").splitlines()
             if l.startswith("+") and not l.startswith("+++")]
    hits = sorted({l.strip()[:200] for l in added if re.search(TERMS, l, re.IGNORECASE)})
    tracked = [p for p in git("ls-files", "*.glb", "*.png", "*.jpg", "*.uasset", "*.umap", "*.sqlite3").split()
               if p.startswith(SCOPE) or p.startswith("examples/authoring/compact-car-shell") or p.startswith("examples/authoring/body-section")]
    record = {"schema": "ontokin.c279.preservation/1", "base": base, "candidate": head,
              "command": f".venv/bin/python -I -B {SCOPE}/checks/preservation.py --base {args.base} --output {args.output}",
              "engineering_records": records,
              "changed_engineering_records": sorted(k for k, v in records.items() if not v["unchanged"] and k not in SPECS),
              "adopted_specifications_changed": sorted(k for k in SPECS if not records.get(k, {}).get("unchanged", True)),
              "changed_files_outside_scope": mapped,
              "unmapped": [m["path"] for m in mapped if m["serves"] is None],
              "term_hits_in_added_lines_outside_scope_records": hits,
              "tracked_binary_outputs": tracked}
    args.output.write_text(json.dumps(record, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("changed_engineering_records", "adopted_specifications_changed", "unmapped",
                                             "tracked_binary_outputs")} | {"hits": len(hits)}))
    for h in hits:
        print("  hit:", h)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
