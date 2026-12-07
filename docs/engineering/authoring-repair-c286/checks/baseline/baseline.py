"""C286 TASK-002: the baseline of the identities that the scope must preserve. Standard library only.

Run from the worktree's root:
    .venv/bin/python -I -B ../../OntoKin-local/c286/baseline/tools/baseline.py 7bba221489cf896628b412ff6853faf3c4770388 OUT.json

Every value at the base revision is computed from Git's objects (git ls-tree, git rev-parse BASE:PATH, git cat-file
blob BASE:PATH piped into SHA-256), and every value in the worktree from its HEAD tree or from the file's bytes.
The values that C284 recorded are read from MANIFEST.json and evidence/START-STATES.json as they stand at the base.
"""
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

BASE, OUT = sys.argv[1], Path(sys.argv[2])
C284 = "docs/engineering/route-comparison-c284"
RECORDS = (C284, "docs/engineering/measured-pilot-c285", "docs/engineering/stage3-geometry-repair-c283")
PYPROJECT_EXPECTED = "fc84233c812a44419e8f10b3cefffcf5bebe78f2493b3f60c0a9f700af25d2aa"
commands: list[str] = []


def git(*args: str, record: bool = True) -> bytes:
    if record:
        commands.append("git " + " ".join(args))
    return subprocess.run(("git",) + args, check=True, capture_output=True).stdout


def blob_sha256(rev: str, path: str) -> str:
    return hashlib.sha256(git("cat-file", "blob", f"{rev}:{path}", record=False)).hexdigest()


def file_sha256(path: str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def bare(value: str) -> str:
    return value.split(":", 1)[1] if value.startswith("sha256:") else value


def compared(path: str, expected: str, expected_from: str) -> dict:
    at_base = blob_sha256(BASE, path)
    in_worktree = file_sha256(path)
    return {"path": path, "sha256_at_base": at_base, "sha256_in_worktree": in_worktree, "expected": bare(expected),
            "expected_from": expected_from, "equal": at_base == bare(expected),
            "equal_in_worktree": in_worktree == bare(expected)}


head = git("rev-parse", "HEAD").decode().strip()
base = git("rev-parse", f"{BASE}^{{commit}}").decode().strip()

# 1. ontokin/: every entry other than ontokin/authoring, and the two trees.
entries, entries_head = [], {}
for line in git("ls-tree", base, "ontokin/").decode().splitlines():
    meta, path = line.split("\t", 1)
    mode, kind, obj = meta.split()
    if path != "ontokin/authoring":
        entries.append({"path": path, "mode": mode, "type": kind, "object": obj})
for line in git("ls-tree", "HEAD", "ontokin/").decode().splitlines():
    meta, path = line.split("\t", 1)
    entries_head[path] = meta.split()[2]
ontokin = {
    "tree_at_base": git("rev-parse", f"{base}:ontokin").decode().strip(),
    "tree_at_worktree_head": git("rev-parse", "HEAD:ontokin").decode().strip(),
    "authoring_tree_at_base": git("rev-parse", f"{base}:ontokin/authoring").decode().strip(),
    "authoring_tree_at_worktree_head": git("rev-parse", "HEAD:ontokin/authoring").decode().strip(),
    "entries_other_than_authoring": len(entries),
    "entries_by_type": {t: sum(1 for e in entries if e["type"] == t) for t in sorted({e["type"] for e in entries})},
    "every_entry_equal_at_worktree_head": all(entries_head.get(e["path"]) == e["object"] for e in entries)
    and len(entries_head) == len(entries) + 1,
    "diff_stat_against_base": git("diff", "--stat", base, "--", "ontokin").decode().strip() or "(empty)",
    "uncommitted_changes": git("status", "--porcelain", "--", "ontokin").decode().strip() or "(none)",
    "entries": entries,
}
ontokin["equal_at_worktree_head"] = (ontokin["tree_at_base"] == ontokin["tree_at_worktree_head"]
                                     and ontokin["authoring_tree_at_base"] == ontokin["authoring_tree_at_worktree_head"])

# 2. pyproject.toml.
pyproject = compared("pyproject.toml", PYPROJECT_EXPECTED, "the task brief and C285's BASELINE.json (REQ-003 of C285's TRD)")

# 3. The three records directories.
records = {}
for path in RECORDS:
    at_base = git("rev-parse", f"{base}:{path}").decode().strip()
    at_head = git("rev-parse", f"HEAD:{path}").decode().strip()
    records[path] = {"tree_at_base": at_base, "tree_at_worktree_head": at_head, "equal": at_base == at_head,
                     "uncommitted_changes": git("status", "--porcelain", "--", path).decode().strip() or "(none)"}

# 4. The twenty cases.
manifest = json.loads(git("cat-file", "blob", f"{base}:{C284}/MANIFEST.json"))
starts = json.loads(git("cat-file", "blob", f"{base}:{C284}/evidence/START-STATES.json"))
start_of = {t["task"]: t for t in starts["tasks"]}
system = compared(f"{C284}/tasks/SYSTEM.md", manifest["system_sha256"], "MANIFEST.json system_sha256")
cases = []
for t in manifest["tasks"]:
    folder = f"{C284}/{t['path']}"
    statement = compared(f"{folder}/statement.md", t["statement_sha256"], "MANIFEST.json tasks[].statement_sha256")
    declaration = compared(f"{folder}/declaration.json", t["declaration_sha256"],
                           "MANIFEST.json tasks[].declaration_sha256")
    joined = hashlib.sha256((statement["sha256_at_base"] + declaration["sha256_at_base"]).encode("ascii")).hexdigest()
    s = start_of[t["id"]]
    case = {
        "id": t["id"], "assembly": t["assembly"], "set": t["set"], "kind": t["kind"], "start": t["start"],
        "statement": statement, "declaration": declaration,
        "manifest_sha256": {"computed": joined, "expected": t["sha256"], "equal": joined == t["sha256"],
                            "rule": "SHA-256 of the ASCII text of the statement's hex digest followed directly by the "
                                    "declaration's hex digest (MANIFEST.json note)"},
        "starting_state": {
            "state": s["state"],
            "start_states_record_entry_agrees": (s["assembly"], s["kind"], s["start"]) == (t["assembly"], t["kind"], t["start"]),
            "start_states_record_passed": s["passed"],
            "ontokin": compared(s["ontokin_start"]["file"], s["ontokin_start"]["sha256"],
                                "evidence/START-STATES.json tasks[].ontokin_start.sha256"),
            "blender": compared(s["blender_start"]["file"], s["blender_start"]["sha256"],
                                "evidence/START-STATES.json tasks[].blender_start.sha256"),
            "blender_closure_source_revision": {
                "recorded": s["blender_start"]["closure_source_revision"],
                "recomputed": False,
                "note": "The source revision of the Blender route's staged closure, carried from "
                        "evidence/BLENDER-ROUTE.json by checks/start_states.py; it depends on the route's staging "
                        "code, so it is recorded, not recomputed here."},
        },
    }
    checks = [statement["equal"], statement["equal_in_worktree"], declaration["equal"], declaration["equal_in_worktree"],
              case["manifest_sha256"]["equal"], case["starting_state"]["start_states_record_entry_agrees"],
              case["starting_state"]["ontokin"]["equal"], case["starting_state"]["ontokin"]["equal_in_worktree"],
              case["starting_state"]["blender"]["equal"], case["starting_state"]["blender"]["equal_in_worktree"]]
    case["all_equal"] = all(checks)
    cases.append(case)

order = ["WB-P1", "WB-P2", "WB-P3", "WB-P4", "WB-P5", "LP-P1", "LP-P2", "LP-P3", "LP-P4", "LP-P5",
         "WB-S1", "WB-S2", "WB-S3", "WB-S4", "WB-S5", "LP-S1", "LP-S2", "LP-S3", "LP-S4", "LP-S5"]
record = {
    "record": "C286 baseline of the identities that the scope must preserve (TASK-002; REQ-003, REQ-012)",
    "base_revision": base,
    "worktree_head": head,
    "observed_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "generator": {"script": "../OntoKin-local/c286/baseline/tools/baseline.py",
                  "sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  "command": ".venv/bin/python -I -B ../../OntoKin-local/c286/baseline/tools/baseline.py "
                             f"{BASE} docs/engineering/authoring-repair-c286/evidence/BASELINE.json "
                             "(from the worktree's root)",
                  "note": "Kept beside the raw outputs, outside every checkout."},
    "method": "Values at the base revision are computed from Git's objects: git ls-tree and git rev-parse BASE:PATH for "
              "objects and trees, and SHA-256 of git cat-file blob BASE:PATH for files. Values in the worktree come "
              "from git rev-parse HEAD:PATH and from the files' bytes. The recorded values are read from C284's "
              "MANIFEST.json and evidence/START-STATES.json at the base revision.",
    "ontokin": ontokin,
    "pyproject_toml": pyproject,
    "records_directories": records,
    "system_text": system,
    "cases": cases,
    "summary": {
        "cases": len(cases),
        "cases_in_expected_order": [c["id"] for c in cases] == order,
        "cases_all_equal": sum(c["all_equal"] for c in cases),
        "files_compared": 4 * len(cases) + 2,
        "not_equal": [f"{c['id']}" for c in cases if not c["all_equal"]]
        + ([] if pyproject["equal"] and pyproject["equal_in_worktree"] else ["pyproject.toml"])
        + ([] if system["equal"] and system["equal_in_worktree"] else ["SYSTEM.md"])
        + [p for p, r in records.items() if not r["equal"]]
        + ([] if ontokin["equal_at_worktree_head"] and ontokin["every_entry_equal_at_worktree_head"] else ["ontokin"]),
    },
    "commands_used": sorted(set(commands)) + [
        f"git cat-file blob {base}:<path> | SHA-256 (for every file named above)",
        "SHA-256 of the file's bytes in the worktree (for every file named above)",
    ],
}
record["summary"]["all_equal"] = not record["summary"]["not_equal"]
OUT.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps(record["summary"], indent=1))
