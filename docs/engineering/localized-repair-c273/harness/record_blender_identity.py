"""Record the identity of the approved Blender executable (C273 TASK-006, REQ-007).

Run from the checkout root with its own interpreter:

    .venv/bin/python -I docs/engineering/localized-repair-c273/harness/record_blender_identity.py \
        --work ../OntoKin-local/c273/blender-identity/NEW --out PATH.json

It hashes the executable and every file of the application bundle, reads its code signature,
runs the probe ``blender_identity_probe.py`` twice through ``blender_env`` and compares the two
reports. Machine-specific paths are replaced by labels before anything is written. Standard
library only; it computes no expected value and imports no OntoKin module.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import blender_env  # noqa: E402

HERE = Path(__file__).resolve().parent
PROBE = HERE / "blender_identity_probe.py"
MARKER = "C273-IDENTITY "


def now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def bundle_manifest(bundle: Path) -> dict:
    """SHA-256 over the sorted list of (relative path, kind, size, digest or link target)."""
    rows = []
    for path in sorted(bundle.rglob("*")):
        rel = path.relative_to(bundle).as_posix()
        if path.is_symlink():
            rows.append(f"link {rel} -> {os.readlink(path)}")
        elif path.is_file():
            rows.append(f"file {rel} {path.stat().st_size} {blender_env.sha256_file(path)}")
    text = "\n".join(rows) + "\n"
    return {"entries": len(rows), "files": sum(r.startswith("file ") for r in rows),
            "links": sum(r.startswith("link ") for r in rows),
            "manifest_sha256": hashlib.sha256(text.encode()).hexdigest(),
            "method": "SHA-256 of the newline-terminated sorted lines 'file REL SIZE SHA256' and 'link REL -> TARGET' over every entry below Blender.app"}, text


def subtree_digest(bundle: Path, relative: str) -> dict:
    root = bundle / relative
    rows = []
    for path in sorted(root.rglob("*")):
        if path.is_file() and not path.is_symlink() and "__pycache__" not in path.parts:
            rows.append(f"{path.relative_to(root).as_posix()} {blender_env.sha256_file(path)}")
    text = "\n".join(rows) + "\n"
    return {"path": relative, "files": len(rows), "manifest_sha256": hashlib.sha256(text.encode()).hexdigest(),
            "method": "SHA-256 of sorted 'REL SHA256' lines of its files, __pycache__ excluded"}


def codesign(bundle: Path) -> dict:
    result = subprocess.run(["codesign", "-dv", "--verbose=2", str(bundle)], capture_output=True, text=True)
    keep = ("Identifier=", "Format=", "Authority=", "TeamIdentifier=", "Timestamp=", "Runtime Version=", "Notarization Ticket=")
    lines = [line for line in (result.stdout + result.stderr).splitlines() if line.startswith(keep)]
    verify = subprocess.run(["codesign", "--verify", "--deep", "--strict", str(bundle)], capture_output=True, text=True)
    return {"details": lines, "verify_deep_strict_exit": verify.returncode,
            "verify_output": (verify.stdout + verify.stderr).strip()[:400]}


def find_gltf_dir(bundle: Path) -> str | None:
    for candidate in sorted(bundle.glob("Contents/Resources/*/scripts/*/io_scene_gltf2")):
        if (candidate / "__init__.py").is_file():
            return candidate.relative_to(bundle).as_posix()
    return None


def one_run(blender: Path, work: Path, index: int) -> tuple[dict, dict]:
    scratch = work / f"run-{index}" / "isolation"
    out_dir = work / f"run-{index}" / "output"
    started = now()
    proc = blender_env.run(blender, PROBE, [out_dir], scratch, cwd=work, timeout=300)
    finished = now()
    lines = [line for line in proc.stdout.splitlines() if line.startswith(MARKER)]
    identity = json.loads(lines[0][len(MARKER):]) if len(lines) == 1 else None
    trivial = out_dir / "trivial.glb"
    labels = {str(blender_env.bundle_of(blender)): "<Blender.app>", str(scratch): "<isolation>",
              str(out_dir): "<run-output>", str(work): "<work>"}
    record = {
        "started_utc": started, "finished_utc": finished, "exit_status": proc.returncode,
        "argv": blender_env.labelled(blender_env.command(blender, PROBE, [out_dir]),
                                     {str(blender): blender_env.EXECUTABLE_LABEL,
                                      str(PROBE): "docs/engineering/localized-repair-c273/harness/blender_identity_probe.py",
                                      **labels}),
        "trivial_glb": {"bytes": trivial.stat().st_size, "sha256": blender_env.sha256_file(trivial)} if trivial.is_file() else None,
        "isolation_dirs_after_run": sorted(p.relative_to(scratch).as_posix() for p in scratch.rglob("*")) if scratch.is_dir() else None,
        "stderr_tail": proc.stderr.strip().splitlines()[-5:],
    }
    if identity is not None:
        for key in ("python_executable",):
            identity[key] = relabel(identity[key], labels)
        identity["sys_path"] = [relabel(p, labels) for p in identity["sys_path"]]
        identity["addon_paths"] = [relabel(p, labels) for p in identity["addon_paths"]]
        identity["gltf_exporter"]["file"] = relabel(identity["gltf_exporter"].get("file", ""), labels)
    return record, identity


def relabel(value: str, labels: dict[str, str]) -> str:
    for prefix, label in sorted(labels.items(), key=lambda item: len(item[0]), reverse=True):
        if value.startswith(prefix):
            return label + value[len(prefix):]
    return "<outside the bundle and the isolation directory>" if value.startswith("/") else value


OBSERVED_FIELDS = ("executableBytes", "executableSha256", "bundleEntries", "bundleManifestSha256",
                   "exporterDirectoryFiles", "exporterDirectoryManifestSha256", "version", "buildHash")


def recorded_identity(dependency: dict) -> dict:
    """The identity that the committed dependency record states, in the fields a run observes."""
    return {"executableBytes": dependency["executable"]["bytes"], "executableSha256": dependency["executable"]["sha256"],
            "bundleEntries": dependency["bundle"]["entries"], "bundleManifestSha256": dependency["bundle"]["manifest_sha256"],
            "exporterDirectoryFiles": dependency["gltf_exporter_directory"]["files"],
            "exporterDirectoryManifestSha256": dependency["gltf_exporter_directory"]["manifest_sha256"],
            "version": dependency["identity"]["version_string"], "buildHash": dependency["identity"]["build_hash"]}


def observe(blender: Path, dependency: dict, scratch: Path) -> dict:
    """Measure the executable that a run is about to use and compare it with the committed record.

    It hashes the executable, every entry of its application bundle (the method of
    ``bundle_manifest``) and the glTF exporter's directory, and reads ``--version`` once in an
    isolated environment under ``scratch``. The package stops when any field differs, so that a
    record never names an identity that its run did not observe (review 1, finding M3).
    """
    blender = Path(blender)
    bundle = blender_env.bundle_of(blender)
    manifest, _ = bundle_manifest(bundle)
    exporter = subtree_digest(bundle, dependency["gltf_exporter_directory"]["path"])
    proc = subprocess.run([str(blender), "--factory-startup", "--version"], env=blender_env.isolated_env(scratch),
                          cwd=str(scratch), stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=120, check=False)
    version = re.search(r"^Blender (\S+)", proc.stdout, re.MULTILINE)
    build = re.search(r"build hash: (\S+)", proc.stdout)
    observed = {"executableBytes": blender.stat().st_size, "executableSha256": blender_env.sha256_file(blender),
                "bundleEntries": manifest["entries"], "bundleManifestSha256": manifest["manifest_sha256"],
                "exporterDirectoryFiles": exporter["files"], "exporterDirectoryManifestSha256": exporter["manifest_sha256"],
                "version": version.group(1) if version else None, "buildHash": build.group(1) if build else None}
    recorded = recorded_identity(dependency)
    mismatches = [field for field in OBSERVED_FIELDS if observed[field] != recorded[field]]
    return {"observedUtc": now(), "observed": observed, "recorded": recorded, "versionExitStatus": proc.returncode,
            "mismatches": mismatches, "equal": not mismatches and proc.returncode == 0,
            "method": ("the executable's size and SHA-256; the bundle manifest and the exporter directory's manifest by the "
                       "methods of evidence/BLENDER-DEPENDENCY.json; the version and build hash from --version, run once "
                       "in an isolated environment")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--blender", type=Path, default=blender_env.default_blender())
    parser.add_argument("--work", type=Path, required=True, help="new or empty directory outside every checkout")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    if any(work.iterdir()):
        raise SystemExit("--work must be new or empty")
    blender = args.blender.resolve()
    bundle = blender_env.bundle_of(blender)
    manifest, manifest_text = bundle_manifest(bundle)
    (work / "bundle-manifest.txt").write_text(manifest_text, encoding="utf-8")
    gltf_dir = find_gltf_dir(bundle)
    runs, identities = [], []
    for index in (1, 2):
        record, identity = one_run(blender, work, index)
        runs.append(record)
        identities.append(identity)
    comparable = ("version_string", "build_hash", "build_date", "build_time", "build_branch",
                  "build_commit_date", "build_commit_time", "build_platform", "build_type",
                  "python_version", "gltf_exporter")
    same = all(i is not None for i in identities) and all(identities[0][k] == identities[1][k] for k in comparable)
    first = identities[0] or {}
    env_example = blender_env.environment_labels(blender_env.isolated_env(work / "env-example"), work / "env-example")
    record = {
        "schema": "ontokin.c273.blender-dependency/1",
        "recorded_utc": now(),
        "approval": "The owner approved DEC-005 with the plan and, in this session before the download, the download of blender-4.3.2-macos-arm64.dmg (320,758,177 bytes) from download.blender.org and its placement outside every checkout.",
        "source": {
            "url": "https://download.blender.org/release/Blender4.3/blender-4.3.2-macos-arm64.dmg",
            "checksum_url": "https://download.blender.org/release/Blender4.3/blender-4.3.2.sha256",
            "published_sha256": "32297d20fae74683052267b9171945712c0aeb8a499d8e677e44740d3e30a034",
        },
        "installation": {
            "mechanism": "curl download into a new directory; SHA-256 compared with the published value; hdiutil attach -readonly -nobrowse; ditto of Blender.app only into ../OntoKin-local/tools/blender-4.3.2-macos-arm64/; hdiutil detach. Nothing placed in /Applications; Homebrew not used; no .venv changed.",
            "location_label": f"../OntoKin-local/tools/{blender_env.BLENDER_DIR_NAME}/Blender.app",
            "committed": False,
        },
        "executable": {"label": blender_env.EXECUTABLE_LABEL, "bytes": blender.stat().st_size,
                       "sha256": blender_env.sha256_file(blender)},
        "bundle": manifest,
        "gltf_exporter_directory": subtree_digest(bundle, gltf_dir) if gltf_dir else None,
        "code_signature": codesign(bundle),
        "host": {"platform": platform.platform(), "machine": platform.machine(), "mac_ver": platform.mac_ver()[0]},
        "invocation": {
            "flags": list(blender_env.FLAGS), "prelude": blender_env.PRELUDE,
            "environment": env_example,
            "rule": "Every C273 command runs this executable by explicit path with these flags and a new isolated environment: no startup file, user preferences, user add-ons, user scripts, extensions or datafiles are read, and Blender's Python ignores PYTHON* environment variables by default.",
        },
        "identity": first,
        "runs": runs,
        "two_runs_agree": same,
        "earlier_records": "Earlier records name Blender 4.3.2 from a Linux x86-64 executable (/usr/bin/blender, SHA-256 0dfe9af0...e2b4, C219 and C253). This is the same release number on another platform and architecture with another executable; no earlier Blender evidence is carried over to it.",
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(record, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    print(json.dumps({"version": first.get("version_string"), "build_hash": first.get("build_hash"),
                      "python": first.get("python_version_info"), "gltf": first.get("gltf_exporter", {}).get("version"),
                      "two_runs_agree": same, "exit_status": [r["exit_status"] for r in runs]}))
    return 0 if same and all(r["exit_status"] == 0 for r in runs) else 1


if __name__ == "__main__":
    sys.exit(main())
