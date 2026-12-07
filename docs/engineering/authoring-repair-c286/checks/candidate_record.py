#!/usr/bin/env python3
"""C286 TASK-019: the record of the fixed candidate (REQ-014, REQ-003; the plan's DEC-013).

    .venv/bin/python -B docs/engineering/authoring-repair-c286/checks/candidate_record.py --revision REVISION \
        [--freeze-record ../OntoKin-local/c286/checks/freeze-check-REVISION.json] [--root CLEAN_CHECKOUT] \
        --record docs/engineering/authoring-repair-c286/evidence/CANDIDATE.json

Everything is computed from Git's objects at the candidate's revision and at the base revision 7bba2214:
the candidate's Git tree of ``ontokin/authoring``; its interface identifier and code identity, computed from the
subpackage's Python files as ``ontokin.authoring.interface_code_sha256`` computes it; the files under ``ontokin/``
that differ from the base (each must lie under ``ontokin/authoring/``); the SHA-256 of ``pyproject.toml`` at both
revisions; the trees of the three records directories that must not change, at both; the declared bounds as the
specification's table states them and as the code's constants hold them, at both. If the checkout's HEAD is the
candidate with no tracked change, it also imports ``ontokin.authoring`` there and reads the identifier and the code
identity as the runner reads them before an attempt of the after-measurement (``interface_identity``), and checks
that both agree. With ``--freeze-record`` it reads what C284's freeze check named, from its record beside the clone,
and states it; the check itself is run apart (its command is in the record).
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parent
ROOT = SCOPE.parents[2]
BASE = "7bba221489cf896628b412ff6853faf3c4770388"
CHECKOUT = [ROOT]  # the checkout whose Git objects and interface are read (--root)
RECORDS = ("docs/engineering/route-comparison-c284", "docs/engineering/measured-pilot-c285",
           "docs/engineering/stage3-geometry-repair-c283")
SPEC = "docs/engineering/authoring-interface/SPECIFICATION.md"
SPEC_BOUNDS = {  # the specification's table of declared bounds and its ceilings, as text that must stand in it
    "request message": "| Request message (one JSON-RPC line) | 262,144 bytes |",
    "text of one result": "| Text of one tool result (serialized JSON of its structured result) | 16,384 bytes |",
    "call that renders nothing": "| Time limit of a tool call that renders nothing | 30 s |",
    "render": "| Time limit of a render | 180 s |",
    "service ceilings": "100,000\n  operations and 30,000 ms",
}
CODE_BOUNDS = {  # (file, pattern): the constant that holds a declared bound
    "result bytes": ("ontokin/authoring/interface.py", r"^MAX_RESULT_BYTES = 16384$"),
    "call seconds (interface)": ("ontokin/authoring/interface.py", r"^CALL_TIMEOUT_S = 30\.0$"),
    "message bytes": ("ontokin/authoring/mcp_server.py", r"^MAX_MESSAGE_BYTES = 262144$"),
    "call seconds (adapter)": ("ontokin/authoring/mcp_server.py", r"^TOOL_TIMEOUT_S = 30\.0$"),
    "render seconds": ("ontokin/authoring/mcp_server.py", r"^RENDER_TIMEOUT_S = 180\.0$"),
    "operations ceiling": ("ontokin/authoring/registry.py", r'"max_operations": \{"type": "integer", "minimum": 1, "maximum": 100000\}'),
    "elapsed ceiling": ("ontokin/authoring/registry.py", r'"max_elapsed_ms": \{"type": "integer", "minimum": 1, "maximum": 30000\}'),
}


def git(*args: str, binary: bool = False):
    out = subprocess.run(["git", *args], cwd=CHECKOUT[0], capture_output=True, check=True)
    return out.stdout if binary else out.stdout.decode("utf-8").strip()


def code_identity(revision: str) -> str:
    """As ontokin.authoring.interface_code_sha256: names and bytes of the subpackage's Python files, in name order."""
    digest = hashlib.sha256()
    names = []
    for line in git("ls-tree", revision, "ontokin/authoring/").splitlines():
        mode_type_object, path = line.split("\t", 1)
        if mode_type_object.split()[1] == "blob" and path.endswith(".py") and path.count("/") == 2:
            names.append(path)
    for path in sorted(names, key=lambda p: Path(p).name):
        digest.update(Path(path).name.encode("utf-8") + b"\0" + git("show", f"{revision}:{path}", binary=True) + b"\0")
    return "sha256:" + digest.hexdigest()


def interface_id(revision: str) -> str:
    text = git("show", f"{revision}:ontokin/authoring/__init__.py")
    return re.search(r'^INTERFACE_ID = "([^"]+)"$', text, re.M).group(1)


def bounds_at(revision: str) -> dict:
    spec = git("show", f"{revision}:{SPEC}")
    out = {"specification": {name: text in spec for name, text in SPEC_BOUNDS.items()}, "code": {}}
    for name, (path, pattern) in CODE_BOUNDS.items():
        out["code"][name] = bool(re.search(pattern, git("show", f"{revision}:{path}"), re.M))
    return out


def reported_by_the_interface(revision: str) -> dict | None:
    """The identity that the interface's state reports, if the checkout is the candidate with no tracked change."""
    if git("rev-parse", "HEAD") != revision or git("status", "--porcelain", "--untracked-files=no"):
        return None
    code = ("import json, tempfile; from pathlib import Path; from ontokin.authoring import INTERFACE_ID, "
            "interface_code_sha256; print(json.dumps({'interface': INTERFACE_ID, "
            "'interface_code_sha256': interface_code_sha256()}))")
    out = subprocess.run([sys.executable, "-B", "-c", code], cwd=CHECKOUT[0], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--revision", required=True)
    parser.add_argument("--freeze-record", type=Path)
    parser.add_argument("--record", type=Path)
    parser.add_argument("--root", type=Path, default=ROOT,
                        help="the checkout to read (default: this one), e.g. a clean detached worktree at the candidate")
    args = parser.parse_args(argv)
    CHECKOUT[0] = args.root.resolve()
    revision = git("rev-parse", f"{args.revision}^{{commit}}")
    problems = []
    changed = git("diff", "--name-only", BASE, revision, "--", "ontokin/").splitlines()
    outside = [p for p in changed if not p.startswith("ontokin/authoring/")]
    if outside:
        problems.append("files outside ontokin/authoring/ differ from the base: " + ", ".join(outside))
    pyproject = {r: hashlib.sha256(git("show", f"{r}:pyproject.toml", binary=True)).hexdigest()
                 for r in (BASE, revision)}
    if len(set(pyproject.values())) != 1:
        problems.append("pyproject.toml differs from the base")
    records = {d: {"at_base": git("rev-parse", f"{BASE}:{d}"), "at_candidate": git("rev-parse", f"{revision}:{d}")}
               for d in RECORDS}
    for d, trees in records.items():
        trees["equal"] = trees["at_base"] == trees["at_candidate"]
        if not trees["equal"]:
            problems.append(f"{d} differs from the base")
    bounds = {"base": bounds_at(BASE), "candidate": bounds_at(revision)}
    for name, present in bounds["candidate"]["specification"].items():
        if not present:
            problems.append(f"the specification's declared bound '{name}' is not stated as before")
    for name, present in bounds["candidate"]["code"].items():
        if not present or not bounds["base"]["code"][name]:
            problems.append(f"the code's constant of '{name}' is not as at the base")
    identity = {"interface": interface_id(revision), "interface_code_sha256": code_identity(revision)}
    if identity["interface"] != "ontokin.author/0.3":
        problems.append(f"the interface is {identity['interface']}, not ontokin.author/0.3")
    reported = reported_by_the_interface(revision)
    if reported is not None and reported != identity:
        problems.append(f"the interface reports {reported}, the Git objects give {identity}")
    freeze = None
    if args.freeze_record:
        found = json.loads(args.freeze_record.read_text(encoding="utf-8"))
        diffs = found.get("differences", [])
        freeze = {"record": f"../OntoKin-local/c286/checks/{args.freeze_record.name} (beside the clone)",
                  "record_sha256": "sha256:" + hashlib.sha256(args.freeze_record.read_bytes()).hexdigest(),
                  "command": ("TMPDIR=... PATH=<the kept client 2.1.332>:$PATH .venv/bin/python -B "
                              "docs/engineering/route-comparison-c284/checks/freeze.py check --record "
                              f"../OntoKin-local/c286/checks/{args.freeze_record.name}"),
                  "observed_not_repaired": ("The check is run once to observe what it names. No entry is added to "
                                            "FREEZE-CHANGES.json and no new freeze or admission is built (the plan's "
                                            "constraints); C284's frozen comparison stays as it was frozen."),
                  **{k: found.get(k) for k in ("freeze_id", "files_frozen", "files_now", "clean", "all_permitted",
                                               "runner_admits_every_scored_variant", "runner_comparisons")},
                  "files_named": [{"path": d.get("path") or d.get("name"), "what": d["what"], "decision": d["decision"]}
                                  for d in diffs if d["kind"] == "file"],
                  "tools_named": [{"name": d.get("name"), "what": d["what"], "decision": d["decision"]}
                                  for d in diffs if d["kind"] == "tools"],
                  "runner_named": [{"name": d.get("name"), "what": d["what"], "decision": d["decision"]}
                                   for d in diffs if d["kind"] == "runner"],
                  "runner_admissions_named": len([d for d in diffs if d["kind"] == "runner admission"]),
                  "runner_admission_identities": sorted({d["what"].split(":")[0] for d in diffs
                                                         if d["kind"] == "runner admission"}),
                  "every_named_file_under_ontokin_authoring": all(
                      (d.get("path") or d.get("name") or "").startswith("ontokin/authoring/") for d in diffs if d["kind"] == "file")}
    record = {
        "record": "C286 TASK-019: the fixed candidate (DEC-013)",
        "candidate_revision": revision,
        "base_revision": BASE,
        "authoring_tree": git("rev-parse", f"{revision}:ontokin/authoring"),
        "authoring_tree_at_base": git("rev-parse", f"{BASE}:ontokin/authoring"),
        **identity,
        "interface_reported_by_the_checkout": reported,
        "ontokin_files_changed_from_the_base": changed,
        "ontokin_files_changed_outside_authoring": outside,
        "pyproject_toml_sha256": {"base": pyproject[BASE], "candidate": pyproject[revision],
                                  "equal": len(set(pyproject.values())) == 1},
        "records_directories": records,
        "declared_bounds": {
            "statement": ("The specification's table still gives 16,384 bytes for the text of one result, 262,144 bytes "
                          "for one request, 30 s for a call that renders nothing, 180 s for a render and the service's "
                          "ceilings of 100,000 operations and 30,000 ms; the code's constants hold the same values at "
                          "the base and at the candidate."),
            "checked": bounds},
        "freeze_check": freeze,
        "problems": problems,
        "method": "git ls-tree, git show and git rev-parse at both revisions; the interface asked in the checkout when "
                  "its HEAD is the candidate with no tracked change",
    }
    text = json.dumps(record, indent=1, ensure_ascii=False) + "\n"
    for marker in ("/Users/", "/Volumes/", "/private/"):
        if marker in text:
            raise SystemExit(f"a machine path ({marker}) would be recorded")
    if args.record:
        args.record.write_text(text, encoding="utf-8")
    print(json.dumps({k: record[k] for k in ("candidate_revision", "authoring_tree", "interface", "interface_code_sha256",
                                             "interface_reported_by_the_checkout", "problems")}, indent=1))
    return 0 if not problems else 1


if __name__ == "__main__":
    raise SystemExit(main())
