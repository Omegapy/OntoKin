"""Publish the compact, path-free evidence of a package run (TASK-032, REQ-020, REQ-031).

    .venv/bin/python -I -B docs/engineering/localized-repair-c273/harness/publish_evidence.py \
        --run ../OntoKin-local/c273/package/RUN --label RUN --out docs/engineering/localized-repair-c273/evidence/package-run

From a package output directory it copies what the record needs and nothing machine-specific:
the structured results of both routes, each Blender case's accepted-state record in digest form
with its decision, exchange record, outcome and rebuild record, a summary of each case judgment
(verdict, faults, rows, per-property table, largest errors, locality), the protocol exercise, the
controls, and the distinct delivered files of both routes: the Blender route's GLB files and the
OntoKin route's GLB and semantic sidecar files, which the repository then holds byte for byte.
Every absolute path is replaced by a label; a receipt lists each published file with its size and
SHA-256. Standard library only; it computes no expected value.

    ... publish_evidence.py --run RUN --label RUN --out DIR --complete

adds the OntoKin route's delivered files to an existing publication of the same run, leaves every
file already there unchanged, and rewrites the receipt over the whole directory.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil

CASES = ("V1", "V2", "N1")
# An absolute machine path; a label such as "<isolation>/tmp/" is not one (review 1, O1).
PATH_PATTERN = re.compile(r"(?<![\w>.~-])(/Volumes|/Users|/private|/var/folders|/tmp)/[^\"\s,\]\}]*")


def scrub(value, labels: dict[str, str]):
    """Replace machine paths by labels, recursively; unknown absolute paths become <path>."""
    if isinstance(value, str):
        for prefix, label in sorted(labels.items(), key=lambda kv: len(kv[0]), reverse=True):
            value = value.replace(prefix, label)
        return PATH_PATTERN.sub("<path>", value)
    if isinstance(value, dict):
        return {k: scrub(v, labels) for k, v in value.items()}
    if isinstance(value, list):
        return [scrub(v, labels) for v in value]
    return value


def write(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=1, default=str) + "\n", encoding="utf-8")


def summary_of_judgment(judgment: dict) -> dict:
    keep = ("schema", "contractVersion", "caseId", "attemptId", "pass", "faults", "rows", "table", "largestErrors",
            "locality", "manifestSha256", "statement")
    out = {k: judgment.get(k) for k in keep}
    ext = judgment.get("extension") or {}
    out["extension"] = {k: ext.get(k) for k in ("pass", "faults", "rows", "sourceRevisions", "sourceScan", "routeRefusal",
                                                  "sourceLocality", "manifestSha256")}
    scores = judgment.get("scores") or {}
    out["scores"] = {name: {k: (s or {}).get(k) for k in ("pass", "faults", "c255", "profile", "crossChecks", "derived",
                                                          "largestErrors", "artifact")} for name, s in scores.items()}
    return out


def ontokin_deliveries(run: Path, target: Path) -> list[str]:
    """Copy the OntoKin route's distinct delivered GLB and sidecar files byte for byte."""
    found = {}
    for case in CASES:
        for which in ("start", "retained"):
            base = run / "ontokin" / "delivery" / "cases" / case / "record" / "files" / which
            for name in ("scene.glb", "scene.semantic.json"):
                raw = (base / name).read_bytes()
                stem, suffix = name.split(".", 1)
                found[f"{stem}-{hashlib.sha256(raw).hexdigest()[:12]}.{suffix}"] = raw
    folder = target / "ontokin" / "deliveries"
    folder.mkdir(parents=True, exist_ok=True)
    for name, raw in sorted(found.items()):
        path = folder / name
        if path.exists() and path.read_bytes() != raw:
            raise SystemExit(f"{path.relative_to(target)} exists with other bytes")
        path.write_bytes(raw)
    return sorted(found)


def write_receipt(target: Path, label: str, revision: str) -> list[dict]:
    """List every published file except the receipt itself, refusing any machine path."""
    receipt = []
    for path in sorted(p for p in target.rglob("*") if p.is_file() and p != target / "RECEIPT.json"):
        data = path.read_bytes()
        if PATH_PATTERN.search(data.decode("latin-1")):
            raise SystemExit(f"a machine path is left in {path.relative_to(target)}")
        receipt.append({"path": path.relative_to(target).as_posix(), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    write(target / "RECEIPT.json", {"schema": "ontokin.c273.evidence-receipt/1", "label": label,
                                    "revision": revision, "files": receipt})
    return receipt


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--label", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--complete", action="store_true",
                        help="add the OntoKin route's delivered files to an existing publication of the same run")
    args = parser.parse_args()
    run, out = args.run.resolve(), args.out.resolve()
    labels = {str(run): f"<package-run {args.label}>", str(run.parent.parent.parent.parent): "<parent of the clone>"}
    target = out / args.label
    results = json.loads((run / "RESULTS.json").read_text(encoding="utf-8"))
    if args.complete:
        published = json.loads((target / "RESULTS.json").read_text(encoding="utf-8"))
        if published.get("revision") != results["revision"]:
            raise SystemExit("the existing publication is of another run")
        before = {p: p.read_bytes() for p in target.rglob("*") if p.is_file() and p != target / "RECEIPT.json"}
        added = ontokin_deliveries(run, target)
        if any(p.read_bytes() != raw for p, raw in before.items()):
            raise SystemExit("a published file changed")
        receipt = write_receipt(target, args.label, results["revision"])
        print(json.dumps({"files": len(receipt), "added": added}))
        return 0
    if target.exists():
        raise SystemExit("the evidence directory for this label exists already")
    write(target / "RESULTS.json", scrub(results, labels))
    write(target / "ontokin" / "RESULTS.json", scrub(json.loads((run / "ontokin" / "RESULTS.json").read_text()), labels))
    glbs = {}
    for case in CASES:
        base = run / "blender" / "cases" / case
        for name in ("accepted-state.json", "decision.json", "outcome.json"):
            write(target / "blender" / case / name, scrub(json.loads((base / "record" / name).read_text()), labels))
        shutil.copyfile(base / "record" / "exchanges.jsonl", target / "blender" / case / "exchanges.jsonl")
        (target / "blender" / case / "exchanges.jsonl").write_text(
            "".join(json.dumps(scrub(json.loads(line), labels), sort_keys=True) + "\n"
                    for line in (base / "record" / "exchanges.jsonl").read_text().splitlines()), encoding="utf-8")
        write(target / "blender" / case / "rebuild-record.json", scrub(json.loads((base / "rebuild" / "record.json").read_text()), labels))
        write(target / "blender" / case / "judgment-summary.json", scrub(summary_of_judgment(json.loads((base / "judgment.json").read_text())), labels))
        for which in ("start-artifacts", "retained-artifacts"):
            raw = (base / "record" / "files" / which / "assembly.glb").read_bytes()
            glbs[hashlib.sha256(raw).hexdigest()] = raw
    for digest, raw in sorted(glbs.items()):
        (target / "blender" / "deliveries").mkdir(parents=True, exist_ok=True)
        (target / "blender" / "deliveries" / f"assembly-{digest[:12]}.glb").write_bytes(raw)
    write(target / "blender" / "protocol" / "outcome.json", scrub(json.loads((run / "blender" / "protocol" / "record" / "outcome.json").read_text()), labels))
    (target / "blender" / "protocol" / "exchanges.jsonl").write_text(
        "".join(json.dumps(scrub(json.loads(line), labels), sort_keys=True) + "\n"
                for line in (run / "blender" / "protocol" / "record" / "exchanges.jsonl").read_text().splitlines()), encoding="utf-8")
    write(target / "blender" / "controls" / "end-to-end.json", scrub(json.loads((run / "blender" / "controls" / "end-to-end.json").read_text()), labels))
    write(target / "blender" / "controls" / "reader.json", scrub(results["routes"]["blender-python"]["controls"]["reader"], labels))
    ontokin = ontokin_deliveries(run, target)
    receipt = write_receipt(target, args.label, results["revision"])
    print(json.dumps({"files": len(receipt), "bytes": sum(r["bytes"] for r in receipt), "glbs": sorted(d[:12] for d in glbs),
                      "ontokinDeliveries": ontokin}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
