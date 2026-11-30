"""Inventory, archive and verify the raw records of a C275 run (TASK-016, TASK-017, DEC-008).

    preserve.py inventory RUN_DIR --beside FILE... --out INVENTORY.json
    preserve.py chains RUN_DIR --out CHAINS.json
    preserve.py archive RUN_DIR INVENTORY.json --out ARCHIVE.tar.gz
    preserve.py verify ARCHIVE.tar.gz INVENTORY.json

- **inventory** lists every entry of the run directory, except the rebuild environment, with
  its relative path, its size and its SHA-256. The rebuild environment is an installed copy of
  the package built from the run's revision, and it can be made again. A symbolic link is
  listed as a link, with its target as text, and is not followed. Files beside the run
  directory, the console log, the watch record and the measurements, are listed in their own
  group. The inventory names what it leaves out and why. Its paths are relative, and a link
  target that names a host path is published with that path replaced.
- **chains** verifies every attempt's hash chain with the checking path's own reader
  (`checks/attempt_record.load_record`) and compares the head of the chain with the
  judgment's.
- **archive** writes one gzip-compressed tar archive of exactly the inventoried entries.
- **verify** reads an archive back and compares every member with the inventory. It reports
  each changed, missing and added member.

Nothing is written into the run directory: every file of it is opened read-only, and outputs
go to the places given. Standard library only.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import tarfile

EXCLUDED = {"ontokin-rebuild-env": "the rebuild environment: an installed copy of the ontokin package built from the run's revision by C272's rebuild preparation; it can be made again from that revision and is not a record of the run"}
SCHEMA = "ontokin.c275.raw-inventory/1"
ROOT_PREFIX = "run"
BESIDE_PREFIX = "beside"


def utc_now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def scrub(text: str, replacements: list[tuple[str, str]]) -> str:
    for old, new in replacements:
        if old:
            text = text.replace(old, new)
    return text


def default_replacements(run_dir: Path) -> list[tuple[str, str]]:
    """The run directory's own path first, then its parents, then the home directory."""
    run_dir = Path(run_dir).resolve()
    local = next((p for p in [run_dir, *run_dir.parents] if p.name == "OntoKin-local"), None)
    pairs = [(str(run_dir), "<run>")]
    if local is not None:
        pairs += [(str(local), "<OntoKin-local>"), (str(local.parent), "<clone-parent>")]
    home = os.path.expanduser("~")
    if home and home != "/":
        pairs.append((home, "~"))
    return pairs


def _entry(path: Path, rel: str, replacements) -> dict:
    if path.is_symlink():
        return {"path": rel, "kind": "link", "target": scrub(os.readlink(path), replacements),
                "targetSha256": hashlib.sha256(os.readlink(path).encode()).hexdigest()}
    return {"path": rel, "kind": "file", "bytes": path.stat().st_size, "sha256": sha256_file(path)}


def walk(run_dir: Path):
    """Every file and link under RUN_DIR outside the excluded tops, in sorted order; directories are not listed."""
    for dirpath, dirnames, filenames in os.walk(run_dir, followlinks=False):
        here = Path(dirpath)
        if here == run_dir:
            dirnames[:] = [d for d in dirnames if d not in EXCLUDED]
        dirnames.sort()
        links = [d for d in dirnames if (here / d).is_symlink()]
        for name in sorted(filenames + links):
            yield here / name


def inventory(run_dir: Path, beside: list[Path] | None = None) -> dict:
    run_dir = Path(run_dir).resolve()
    replacements = default_replacements(run_dir)
    entries = sorted((_entry(p, f"{ROOT_PREFIX}/{p.relative_to(run_dir).as_posix()}", replacements) for p in walk(run_dir)),
                     key=lambda e: e["path"])
    beside_entries = [_entry(Path(b), f"{BESIDE_PREFIX}/{Path(b).name}", replacements) for b in (beside or [])]
    left_out = []
    for name, reason in EXCLUDED.items():
        top = run_dir / name
        if top.exists():
            count = size = 0
            for dirpath, _, filenames in os.walk(top, followlinks=False):
                for f in filenames:
                    p = Path(dirpath) / f
                    count += 1
                    size += p.lstat().st_size
            left_out.append({"path": f"{ROOT_PREFIX}/{name}", "files": count, "bytes": size, "reason": reason})
    files = [e for e in entries + beside_entries if e["kind"] == "file"]
    return {"schema": SCHEMA, "madeUtc": utc_now(), "run": "<run>", "entries": entries, "beside": beside_entries,
            "leftOut": left_out,
            "totals": {"entries": len(entries) + len(beside_entries), "files": len(files),
                       "links": len(entries) + len(beside_entries) - len(files), "bytes": sum(e["bytes"] for e in files)},
            "note": "paths are relative: run/ is the run directory, beside/ the files beside it; host paths in link targets are replaced"}


def _source(run_dir: Path, beside: dict, rel: str) -> Path:
    if rel.startswith(BESIDE_PREFIX + "/"):
        return beside[rel.split("/", 1)[1]]
    return Path(run_dir) / rel.split("/", 1)[1]


def archive(run_dir: Path, inv: dict, out: Path, beside: list[Path] | None = None) -> dict:
    run_dir = Path(run_dir).resolve()
    out = Path(out).resolve()
    if out.exists():
        raise FileExistsError("the archive must be new")
    if out.is_relative_to(run_dir):
        raise ValueError("the archive must lie outside the run directory")
    beside_map = {Path(b).name: Path(b) for b in (beside or [])}
    with tarfile.open(out, "w:gz", format=tarfile.PAX_FORMAT) as tar:
        for e in inv["entries"] + inv["beside"]:
            src = _source(run_dir, beside_map, e["path"])
            info = tarfile.TarInfo(e["path"])
            st = src.lstat()
            info.mtime, info.mode = int(st.st_mtime), st.st_mode & 0o777
            if e["kind"] == "link":
                info.type, info.linkname = tarfile.SYMTYPE, os.readlink(src)
                tar.addfile(info)
            else:
                info.size = st.st_size
                with open(src, "rb") as f:
                    tar.addfile(info, f)
    return {"archive": out.name, "bytes": out.stat().st_size, "sha256": sha256_file(out)}


def verify(archive_path: Path, inv: dict) -> dict:
    expected = {e["path"]: e for e in inv["entries"] + inv["beside"]}
    seen, changed, added = set(), [], []
    with tarfile.open(archive_path, "r:gz") as tar:
        for member in tar:
            if member.isdir():
                continue
            name = member.name
            e = expected.get(name)
            if e is None:
                added.append(name)
                continue
            seen.add(name)
            if e["kind"] == "link":
                if not member.issym() or hashlib.sha256(member.linkname.encode()).hexdigest() != e["targetSha256"]:
                    changed.append(name)
                continue
            f = tar.extractfile(member)
            digest = hashlib.sha256()
            for block in iter(lambda: f.read(1 << 20), b""):
                digest.update(block)
            if member.size != e["bytes"] or digest.hexdigest() != e["sha256"]:
                changed.append(name)
    missing = sorted(set(expected) - seen)
    return {"verifiedUtc": utc_now(), "members": len(seen) + len(added), "expected": len(expected),
            "changed": sorted(changed), "missing": missing, "added": sorted(added),
            "passed": not (changed or missing or added)}


def verify_tree(run_dir: Path, inv: dict, beside: list[Path] | None = None) -> dict:
    """The run directory itself against the inventory (after a worktree removal, for instance)."""
    run_dir = Path(run_dir).resolve()
    beside_map = {Path(b).name: Path(b) for b in (beside or [])}
    changed, missing = [], []
    for e in inv["entries"] + inv["beside"]:
        src = _source(run_dir, beside_map, e["path"])
        if not src.exists() and not src.is_symlink():
            missing.append(e["path"])
            continue
        now = _entry(src, e["path"], default_replacements(run_dir))
        if {k: v for k, v in now.items() if k != "target"} != {k: v for k, v in e.items() if k != "target"}:
            changed.append(e["path"])
    added = sorted(f"{ROOT_PREFIX}/{p.relative_to(run_dir).as_posix()}" for p in walk(run_dir)
                   if f"{ROOT_PREFIX}/{p.relative_to(run_dir).as_posix()}" not in {e['path'] for e in inv['entries']})
    return {"verifiedUtc": utc_now(), "changed": changed, "missing": missing, "added": added,
            "passed": not (changed or missing or added)}


def chains(run_dir: Path, checks_dir: Path) -> dict:
    """Every attempt's chain, verified by the checking path's own reader, read-only."""
    sys.path.insert(0, str(checks_dir))
    import attempt_record  # noqa: E402
    out = []
    for adir in sorted((Path(run_dir) / "attempts").iterdir()):
        row = {"opaqueId": adir.name}
        try:
            record = attempt_record.load_record(adir)
            row.update(passed=True, lines=len(record["entries"]), headSha256=record["headSha256"])
        except attempt_record.RecordFault as fault:
            row.update(passed=False, fault=fault.as_dict())
        judgment = adir / "judgment.json"
        if judgment.is_file():
            j = json.loads(judgment.read_bytes())
            head = ((j.get("components") or {}).get("record") or {}).get("headSha256")
            row["judgmentHeadAgrees"] = head == row.get("headSha256")
        out.append(row)
    return {"verifiedUtc": utc_now(), "attempts": len(out), "passed": sum(1 for r in out if r["passed"]),
            "headsAgreeWithJudgments": sum(1 for r in out if r.get("judgmentHeadAgrees")), "chains": out}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    i = sub.add_parser("inventory")
    i.add_argument("run_dir")
    i.add_argument("--beside", nargs="*", default=[])
    i.add_argument("--out", required=True)
    c = sub.add_parser("chains")
    c.add_argument("run_dir")
    c.add_argument("--checks", default=str(Path(__file__).resolve().parents[2] / "localized-repair-c274" / "checks"))
    c.add_argument("--out", required=True)
    a = sub.add_parser("archive")
    a.add_argument("run_dir")
    a.add_argument("inventory")
    a.add_argument("--beside", nargs="*", default=[])
    a.add_argument("--out", required=True)
    v = sub.add_parser("verify")
    v.add_argument("archive")
    v.add_argument("inventory")
    t = sub.add_parser("verify-tree")
    t.add_argument("run_dir")
    t.add_argument("inventory")
    t.add_argument("--beside", nargs="*", default=[])
    args = parser.parse_args(argv)
    if args.command == "inventory":
        result = inventory(Path(args.run_dir), [Path(b) for b in args.beside])
        Path(args.out).write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
        print(json.dumps(result["totals"]))
        return 0
    if args.command == "chains":
        result = chains(Path(args.run_dir), Path(args.checks))
        Path(args.out).write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
        print(json.dumps({k: result[k] for k in ("attempts", "passed", "headsAgreeWithJudgments")}))
        return 0 if result["passed"] == result["attempts"] else 1
    inv = json.loads(Path(args.inventory).read_bytes())
    if args.command == "archive":
        print(json.dumps(archive(Path(args.run_dir), inv, Path(args.out), [Path(b) for b in args.beside])))
        return 0
    if args.command == "verify":
        result = verify(Path(args.archive), inv)
    else:
        result = verify_tree(Path(args.run_dir), inv, [Path(b) for b in args.beside])
    print(json.dumps(result))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
