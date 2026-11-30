"""Scan files before they are published (C275 TASK-025, REQ-011, DEC-008, ANALYSIS-SPEC section 7).

    scan.py --out FILE PATH...

Searches every given file for:
- an email address pattern;
- the account's own address, which is read from `claude auth status` at run time, held in memory only, and
  never written or hashed;
- credential patterns;
- host paths.
The record names the files scanned, the patterns and each match's file, line and pattern name, never the
matched text. Exit status 0 means no match. Standard library only.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

PLACEHOLDER_KEY = "c274-capture-placeholder-not-a-credential"
PATTERNS = {
    "email address": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"),
    "Anthropic key": re.compile(r"sk-ant-[A-Za-z0-9_-]{8,}"),
    "GitHub token": re.compile(r"\b(?:gho|ghp|ghs|ghu|ghr)_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"),
    "AWS key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "bearer token": re.compile(r"Bearer\s+[A-Za-z0-9._~+/=-]{16,}"),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "API key assignment": re.compile(r"ANTHROPIC_API_KEY\s*[=:]\s*\"?(?!" + re.escape(PLACEHOLDER_KEY) + r")[A-Za-z0-9_-]{8,}"),
    # A host path is the prefix followed by a path component; the bare prefixes in this file and in the
    # specification's text name the patterns and are not paths.
    "host path /Users": re.compile(r"/Users/[A-Za-z0-9._-]"),
    "host path /Volumes": re.compile(r"/Volumes/[A-Za-z0-9._-]"),
    "host path /private/var/folders": re.compile(r"/private/var/folders/[A-Za-z0-9._-]"),
}
# Addresses that are part of the repository's own published text, not of the run: the commit attribution
# line and the example address of a test. Each allowed match is still reported in the record by pattern.
ALLOWED_EMAILS = {"noreply@anthropic.com", "someone@example.com"}


def account_address() -> str | None:
    try:
        out = subprocess.run(["claude", "auth", "status"], capture_output=True, text=True, timeout=60)
        value = json.loads(out.stdout).get("email")
        return value if isinstance(value, str) and "@" in value else None
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


def scan(paths: list[Path], account: str | None) -> dict:
    matches, allowed, files = [], [], []
    for path in paths:
        try:
            text = Path(path).read_text(encoding="utf-8", errors="replace")
        except (IsADirectoryError, FileNotFoundError):
            continue
        files.append(str(path))
        for number, line in enumerate(text.splitlines(), 1):
            if account and account.casefold() in line.casefold():
                matches.append({"file": str(path), "line": number, "pattern": "the account's own address"})
            for name, pattern in PATTERNS.items():
                for m in pattern.finditer(line):
                    if name == "email address" and m.group(0).casefold() in ALLOWED_EMAILS:
                        allowed.append({"file": str(path), "line": number, "pattern": name, "allowed": "a known public address of the repository's text"})
                        continue
                    matches.append({"file": str(path), "line": number, "pattern": name})
    return {"schema": "ontokin.c275.publication-scan/1",
            "scannedUtc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "files": sorted(files), "fileCount": len(files),
            "patterns": ["the account's own address (read at run time; neither written nor hashed)", *PATTERNS],
            "accountAddressRead": account is not None,
            "allowedMatches": allowed, "matches": matches, "passed": not matches,
            "note": "a match is named by file, line and pattern only; the matched text is not recorded"}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", required=True)
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args(argv)
    result = scan([Path(p) for p in args.paths], account_address())
    Path(args.out).write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"files": result["fileCount"], "matches": len(result["matches"]), "allowed": len(result["allowedMatches"]),
                      "accountAddressRead": result["accountAddressRead"], "passed": result["passed"]}))
    for m in result["matches"][:40]:
        print(f"  {m['file']}:{m['line']}: {m['pattern']}")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
