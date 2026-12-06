#!/usr/bin/env python3
"""The Blender/Python route's preparation check (C284, TASK-012; REQ-009, REQ-018, REQ-024; DEC-009).

    TMPDIR=... .venv/bin/python -I -B docs/engineering/route-comparison-c284/routes/blender/check_route.py \
        --work NEW_DIR --identity evidence/BLENDER-IDENTITY.json --record evidence/BLENDER-ROUTE.json

1. **The Blender build's identity** (DEC-009): the pinned Blender 5.2.5 beside the clone, by C273's unchanged
   identity functions (``record_blender_identity.py``: the executable's and the bundle's SHA-256, the code signature
   and the identity probe run twice), compared with C276's record of the same build.
2. **Every starting state, built twice** under C274's unchanged confinement (``ConfinedBlenderRoute``: the macOS
   sandbox profile, no network, no read outside the closure, the bundle and the isolation directory): both builds
   succeed, the two GLBs are byte-identical, and the reader (``checks/glb_reader.py``) finds in the assembled state
   each occurrence of the specification with its key, class and values and with bounds and base bounds within
   0.001 mm of ``geometry.py``'s.
3. **The parts' validity tests**: for each part class, a design whose one part has a value that the specification
   rejects is refused by the build with the part's diagnostic, and nothing is written; two parts with one key are
   refused likewise.
4. **No task-specific helper**: the functions of the supplied files are the part classes and the shared mesh and
   validity helpers, and no supplied file names a task, a role of a task or an expected value.
"""
from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
SCOPE = HERE.parents[1]
ROOT = SCOPE.parents[2]
C273 = ROOT / "docs/engineering/localized-repair-c273"
C274_RUNNER = ROOT / "docs/engineering/localized-repair-c274/runner"
for p in (str(SCOPE / "assemblies"), str(SCOPE / "checks"), str(HERE), str(C274_RUNNER)):
    if p not in sys.path:
        sys.path.insert(0, p)
import designs as D  # noqa: E402
import geometry as G  # noqa: E402
import glb_reader  # noqa: E402

BLENDER = ROOT.parent / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"
if ROOT.parent.name == "OntoKin-worktrees":
    BLENDER = ROOT.parent.parent / "OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"
BLENDER_LABEL = "../OntoKin-local/tools/blender-5.2.5-macos-arm64/Blender.app/Contents/MacOS/Blender"
C276_RECORD = ROOT / "docs/engineering/authoring-loop-c276/evidence/BLENDER-DEPENDENCY.json"
TOLERANCE_MM = 0.001
INVALID = {  # class -> (parameter, the value that the specification rejects)
    "top": ("thickness", "0"), "leg": ("size", "0"), "leg-tapered": ("foot", "0"), "rail-long": ("height", "0"),
    "rail-short": ("run", "0"), "shelf": ("depth", "0"), "base": ("radius", "0.5"), "pole": ("length", "0"),
    "crossbar": ("size", "0"), "lantern": ("radius", "1.5"), "lantern-cone": ("height", "0"),
}


def load(name: str, path: Path):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def identity(work: Path) -> dict:
    sys.path.insert(0, str(C273 / "harness"))
    recorder = load("c273_record_blender_identity", C273 / "harness/record_blender_identity.py")
    env = recorder.blender_env
    bundle = env.bundle_of(BLENDER)
    manifest, text = recorder.bundle_manifest(bundle)
    (work / "bundle-manifest.txt").write_text(text, encoding="utf-8")
    runs, identities = [], []
    for index in (1, 2):
        record, ident = recorder.one_run(BLENDER, work, index)
        runs.append(record)
        identities.append(ident)
    comparable = ("version_string", "build_hash", "build_date", "build_time", "build_branch", "build_platform",
                  "build_type", "python_version", "gltf_exporter")
    same = all(i is not None for i in identities) and all(identities[0].get(k) == identities[1].get(k) for k in comparable)
    executable_sha = env.sha256_file(BLENDER)
    c276 = json.loads(C276_RECORD.read_text(encoding="utf-8"))
    gltf_dir = recorder.find_gltf_dir(bundle)
    first = identities[0] or {}
    return {"schema": "ontokin.c284.blender-identity/1", "task": "TASK-012", "decision": "DEC-009",
            "executable": {"label": BLENDER_LABEL, "bytes": BLENDER.stat().st_size, "sha256": executable_sha},
            "bundle": manifest, "gltf_exporter_directory": recorder.subtree_digest(bundle, gltf_dir) if gltf_dir else None,
            "code_signature": recorder.codesign(bundle),
            "identity": {k: first.get(k) for k in ("version_string", "build_hash", "build_date", "build_platform",
                                                   "python_version") if k in first} |
                        {"gltf_exporter_version": (first.get("gltf_exporter") or {}).get("version")},
            "two_probe_runs_agree": same, "probe_runs": runs,
            "c276_record": {"path": str(C276_RECORD.relative_to(ROOT)), "executable_sha256": c276["executable"]["sha256"],
                            "same_executable": c276["executable"]["sha256"] == executable_sha},
            "lay_beside_the_clone_at_planning": "yes: the same build that the concise interface's previews use, recorded by C276",
            "functions": "C273's record_blender_identity.py (bundle_manifest, subtree_digest, codesign, find_gltf_dir, "
                         "one_run) imported unchanged; its record's own text names 4.3.2 and is not used"}


def builder(timeout: float = 120.0):
    import confined_blender
    return confined_blender.ConfinedBlenderRoute(BLENDER, timeout=timeout), confined_blender


def build(route, files: dict, base: Path) -> dict:
    from common import c273_harness
    st = c273_harness("staging")
    st.write_tree(base / "closure", files)
    result = route.build(base / "closure", base / "output", base)
    out = {"status": result.status, "exit_status": result.exit_status, "reason": result.reason,
           "route_diagnostic": result.route_diagnostic, "refusal": result.refusal,
           "glb_sha256": glb_reader.hashlib.sha256(result.artifacts["assembly.glb"]).hexdigest()
           if "assembly.glb" in result.artifacts else None,
           "invocation": result.invocation, "stdout_tail": result.stdout_tail}
    out["_glb"] = result.artifacts.get("assembly.glb")
    return out


def judge_assembled(assembly: str, glb: bytes) -> dict:
    read = glb_reader.read(glb)
    expected = G.state(assembly, G.NAMED[assembly], G.assembled_roles(assembly))
    findings, worst = [], 0.0
    found = {}
    for p in read["parts"]:
        ident = glb_reader.identity(p)
        found[ident["key"]] = (p, ident)
    for role, e in expected.items():
        if role not in found:
            findings.append(f"{role}: missing")
            continue
        p, ident = found[role]
        if ident["class"] != e["class"]:
            findings.append(f"{role}: class {ident['class']}")
        if {k: float(v) for k, v in (ident["values"] or {}).items()} != {k: float(v) for k, v in e["values"].items()}:
            findings.append(f"{role}: values {ident['values']}")
        for key in ("bounds", "base_bounds"):
            d = max(abs(a - b) for u, v in zip(p[key], e[key]) for a, b in zip(u, v))
            worst = max(worst, d)
            if d > TOLERANCE_MM:
                findings.append(f"{role}: {key} differ by {d:g} mm")
    if len(read["parts"]) != len(expected):
        findings.append(f"{len(read['parts'])} parts delivered, {len(expected)} expected")
    return {"parts": len(read["parts"]), "largest_difference_mm": worst, "findings": findings, "passed": not findings}


def invalid_design(assembly: str, cls: str) -> tuple[str, str]:
    """The empty design with one part of class ``cls`` whose parameter has a rejected value."""
    role = next(r for r, (c, _) in G.ROLES[assembly].items() if c == cls.replace("-tapered", "").replace("-cone", ""))
    parameter, value = INVALID[cls]
    line = D.call(assembly, role, cls)
    bound = dict(G.BINDINGS[assembly][cls]).get(parameter)
    if bound is not None:
        line = line.replace(f"{parameter}={bound}", f"{parameter}={value}")
    else:
        line = line.replace("),\n", f", {parameter}={value}),\n")
    text = D.design(assembly, []).replace("PARTS = [\n]", "PARTS = [\n" + line + "]")
    return text, role


def duplicate_design(assembly: str) -> str:
    role = next(iter(G.ROLES[assembly]))
    line = D.call(assembly, role)
    return D.design(assembly, []).replace("PARTS = [\n]", "PARTS = [\n" + line + line + "]")


def helper_search() -> dict:
    allowed_common = {"require_extent", "require_side", "box", "quad_prism", "revolve", "__init__"}
    functions, findings = {}, []
    words = set()
    for entry in json.loads((SCOPE / "MANIFEST.json").read_text())["tasks"]:
        words.add(entry["id"])
    classes = {c for a in G.BINDINGS for c in G.BINDINGS[a]}
    words |= {r for a in G.ROLES for r in G.ROLES[a] if r not in classes} | {"practice", "reserved", "fallback",
                                                                             "preferred", "scored"}
    for path in [HERE / "build.py", HERE / "parts/common.py", *D.PARTS_FILE.values()]:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        names = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]
        functions[str(path.relative_to(SCOPE))] = names
        text = path.read_text(encoding="utf-8")
        for w in sorted(words):
            if re.search(rf"\b{re.escape(w)}\b", text):
                findings.append(f"{path.name} names '{w}'")
        if path.name in ("workbench.py", "lamp_post.py"):
            for n in names:
                if n not in D.FUNCTION.values():
                    findings.append(f"{path.name}: function {n} is no part class")
        if path.name == "common.py":
            for n in names:
                if n not in allowed_common:
                    findings.append(f"common.py: function {n} is not a shared helper")
    return {"functions": functions, "words_searched": sorted(words), "findings": findings, "passed": not findings}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--identity", type=Path, required=True)
    parser.add_argument("--record", type=Path, required=True)
    args = parser.parse_args(argv)
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=False)
    (work / "identity").mkdir()
    ident = identity(work / "identity")
    route, confined = builder()
    starts, validity = {}, []
    for assembly in G.NAMED:
        for state in ("empty", "assembled"):
            files = D.start(assembly, state)
            runs = [build(route, files, work / "starts" / f"{assembly}-{state}-{i}") for i in (1, 2)]
            glbs = [r.pop("_glb") for r in runs]
            entry = {"source_revision": confined.staging.source_revision(files), "builds": runs,
                     "byte_identical": glbs[0] is not None and glbs[0] == glbs[1],
                     "built": all(r["status"] == "built" for r in runs)}
            if state == "assembled" and glbs[0]:
                entry["judged"] = judge_assembled(assembly, glbs[0])
            else:
                entry["parts"] = len(glb_reader.read(glbs[0])["parts"]) if glbs[0] else None
            starts[f"{assembly}-{state}"] = entry
        for cls in sorted({c for c in G.BINDINGS[assembly]}):
            text, role = invalid_design(assembly, cls)
            r = build(route, D.closure(assembly, text), work / "validity" / f"{assembly}-{cls}")
            r.pop("_glb")
            refusal = r.get("refusal") or {}
            validity.append({"assembly": assembly, "class": cls, "parameter": INVALID[cls][0], "value": INVALID[cls][1],
                             "status": r["status"], "diagnostic": r["route_diagnostic"],
                             "passed": r["status"] == "refused" and refusal.get("part") == role})
        r = build(route, D.closure(assembly, duplicate_design(assembly)), work / "validity" / f"{assembly}-duplicate")
        r.pop("_glb")
        validity.append({"assembly": assembly, "class": None, "parameter": "key", "value": "duplicate",
                         "status": r["status"], "diagnostic": r["route_diagnostic"],
                         "passed": r["status"] == "refused" and (r.get("refusal") or {}).get("code") == "duplicate-key"})
    helpers = helper_search()
    passed = (ident["two_probe_runs_agree"] and ident["c276_record"]["same_executable"]
              and all(s["built"] and s["byte_identical"] for s in starts.values())
              and all(s["judged"]["passed"] for k, s in starts.items() if k.endswith("assembled"))
              and all(v["passed"] for v in validity) and helpers["passed"])
    record = {"schema": "ontokin.c284.blender-route-check/1", "task": "TASK-012",
              "code_revision": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip(),
              "confinement": confined.identity(), "starts": starts, "validity": validity, "helpers": helpers,
              "passed": passed}
    labels = {str(work): "<work>", str(BLENDER.resolve()): BLENDER_LABEL, str(ROOT): "<checkout>",
              str(BLENDER.resolve().parents[2]): "<Blender.app>", str(Path.home()): "<home>"}
    for path, data in ((args.identity, ident), (args.record, record)):
        text = json.dumps(data, indent=1, ensure_ascii=False) + "\n"
        (work / f"raw-{path.name}").write_text(text, encoding="utf-8")
        for full, label in sorted(labels.items(), key=lambda item: -len(item[0])):
            text = text.replace(full, label)
        left = sorted(set(re.findall(r"/(?:Users|Volumes)/[^\s\"]*", text)))
        if left:
            raise SystemExit(f"a machine path would be recorded in {path.name}: {left[:5]}")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print(json.dumps({"passed": passed, "identity_agree": ident["two_probe_runs_agree"],
                      "same_as_c276": ident["c276_record"]["same_executable"],
                      "starts": {k: (v["built"], v["byte_identical"], (v.get("judged") or {}).get("passed")) for k, v in starts.items()},
                      "validity": [(v["assembly"], v["class"], v["status"], v["passed"]) for v in validity],
                      "helpers": helpers["findings"]}, indent=1))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
