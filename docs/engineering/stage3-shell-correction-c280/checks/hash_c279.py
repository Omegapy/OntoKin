import hashlib, json, sys
from pathlib import Path
man = json.load(open(sys.argv[1])); base = Path(sys.argv[2])
out = {"checked": 0, "matched": 0, "missing": [], "differing": [], "bytes": 0}
for run in man["runs"]:
    for e in run["entries"]:
        out["checked"] += 1
        p = base / e["path"]
        if not p.is_file(): out["missing"].append(e["path"]); continue
        h = hashlib.sha256(); n = 0
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""): h.update(b); n += len(b)
        if n == e["bytes"] and h.hexdigest() == e["sha256"]: out["matched"] += 1; out["bytes"] += n
        else: out["differing"].append({"path": e["path"], "bytes": n, "sha256": h.hexdigest()})
print(json.dumps(out, indent=1))
