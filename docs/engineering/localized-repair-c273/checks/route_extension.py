"""C273 extension: the Python route's source and revision checks (TASK-017, REQ-015).

It stands beside the unchanged C255 checker and replaces only C255's ``authority_check`` (and,
with ``judge.judge_case``, its ``provenance_check``), which bind ``main.ok`` and ``hinges.ok``,
for the Blender route's closure and the formats of contract version 3, appendix A. Its own
contract is ``EXTENSION-CONTRACT.md``: what it establishes, what not, and every rule that
differs from C255's, with the reason.

It judges the harness's accepted-state record (A.3) against the route manifest (A.1): the
manifest's digest, the closures bound to the manifest (the frozen start, the frozen endpoint or
candidate, the start patched by the manifest's patch), the definitions and every other ``route/``
file unchanged, no undeclared file, the source revisions recomputed from the closure bytes
(A.2), the source locality by Python's ``tokenize`` (never by executing an entry), the decision
forms with the N1 route-refusal predicate, the rebuild under the byte-identity rule, the tools
and the closure's scan for Blender's rigid-body and physics interface (contract 4.2).

Standard library only, with C255 loaded from its pinned bytes (its helpers ``keys``, ``exact``,
``text``, ``file_map``, ``read_json`` and ``decode_authority`` are reused unchanged). It imports no
OntoKin product module and nothing of the Blender design, and it executes no closure file.
"""
from __future__ import annotations

import ast
import copy
from decimal import Decimal, InvalidOperation
import hashlib
import io
import json
import re
import tokenize

import c255

ORACLE = c255.oracle()
Fault = ORACLE.Fault
SCHEMA = "ontokin.c273.python-route-authority/1"
RESULT_SCHEMA = "ontokin.c273.route-extension-result/1"
MANIFEST_SCHEMA = "ontokin.c273.blender-route-manifest/1"
ARTIFACT = "assembly.glb"
BOUNDARY = "staged-before-accepted-replacement"
REFUSAL_MARKER = "C273-REFUSAL "
PARAMETER = 'first.fingers["middle"].length'
# Contract appendix A.1: the case pairings and kinds.
CASES = {"V1": ("valid_edit", "start-065", "endpoint-075", "0.65", "0.75"),
         "V2": ("valid_edit", "start-075", "endpoint-065", "0.75", "0.65"),
         "N1": ("invalid_edit", "start-065", "candidate-075kg", "0.65", "0.75")}
STATES = ("start-065", "start-075", "endpoint-075", "endpoint-065", "candidate-075kg")
ROLES = ("definitions", "build", "unit-check", "support", "entry")
REQUIRED_ROUTE = {"route/definitions.py": "definitions", "route/build.py": "build", "route/unit_check.py": "unit-check"}
# Contract section 3.3, exactly.
EXPORTER_SETTINGS = {
    "export_format": "GLB", "export_yup": True, "export_apply": False, "export_extras": True,
    "export_animations": True, "export_animation_mode": "ACTIVE_ACTIONS", "export_force_sampling": True,
    "export_frame_step": 1, "export_frame_range": True, "export_anim_slide_to_zero": False,
    "export_optimize_animation_size": False, "export_texcoords": False, "export_normals": True,
    "export_materials": "EXPORT", "export_cameras": False, "export_lights": False}
SCENE_SETTINGS = {"fps": 24, "fps_base": 1.0, "frame_start": 0, "frame_end": 48, "unit_scale_length": 1.0}
NOT_APPLICABLE = {"model": "not applicable to a scripted client", "modelSettings": "not applicable to a scripted client",
                  "modelUsage": "not applicable to a scripted client"}
# Contract 4.2's fixed token list for Blender's rigid-body and physics interface.
SCAN_NAMES = ("rigid_body", "rigidbody", "rigid_body_world", "rigidbody_world", "rigid_body_constraint", "soft_body",
              "collision", "cloth", "particle_systems")
SCAN_STRINGS = ("RIGID_BODY", "SOFT_BODY", "COLLISION", "CLOTH", "PARTICLE_SYSTEM")
METRE = ("m", "metre", "meter", "metres", "meters")
KILOGRAM = ("kg", "kilogram", "kilograms")
HEX64 = re.compile(r"[0-9a-f]{64}")
REVISION = re.compile(r"sha256:[0-9a-f]{64}")


def require(condition, code: str, detail: str) -> None:
    if not condition:
        raise Fault(code, detail)


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def source_revision(files: dict) -> str:
    """Contract A.2, recomputed from the bytes: sha256 of the sorted lines PATH<TAB>SHA256<LF>."""
    return "sha256:" + sha256("".join(f"{path}\t{sha256(files[path])}\n" for path in sorted(files)).encode("utf-8"))


def manifest_revision(manifest: dict, entry_path: str) -> str:
    """The source revision that the manifest's own digests give a closure with this entry."""
    rows = {"assembly.py": manifest["files"][entry_path]["sha256"]}
    rows.update({p: manifest["files"][p]["sha256"] for p in manifest["shared"]})
    return "sha256:" + sha256("".join(f"{p}\t{rows[p]}\n" for p in sorted(rows)).encode("utf-8"))


# -- loading --------------------------------------------------------------------------------------
def load_authority(path) -> dict:
    """Read ``authority.json`` strictly (no duplicate key, finite numbers) and decode C255's hex transport."""
    return ORACLE.decode_authority(ORACLE.read_json(path))


def parse_manifest(raw: bytes) -> dict:
    """The manifest's bytes parsed strictly, as C255's ``read_json`` reads a file."""
    require(type(raw) is bytes, "MANIFEST_BYTES", "the manifest must be given as bytes")
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=ORACLE.unique,
                          parse_constant=lambda value: (_ for _ in ()).throw(Fault("NONFINITE", value)))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise Fault("MANIFEST_JSON", type(error).__name__) from error


# -- Python tokens -------------------------------------------------------------------------------
def _tokens(raw: bytes):
    """Python tokens with absolute byte spans; the encoding token is dropped. Nothing is executed."""
    lines = io.BytesIO(raw).readlines()
    starts, offset = [], 0
    for line in lines:
        starts.append(offset)
        offset += len(line)
    encoding, _ = tokenize.detect_encoding(io.BytesIO(raw).readline)
    texts = [line.decode(encoding) for line in lines]

    def byte_offset(row, col):
        if row - 1 >= len(texts):
            return len(raw)
        return starts[row - 1] + len(texts[row - 1][:col].encode(encoding))
    result = []
    try:
        for tok in tokenize.tokenize(io.BytesIO(raw).readline):
            if tok.type == tokenize.ENCODING:
                continue
            result.append({"type": tokenize.tok_name[tok.type], "string": tok.string,
                           "start": byte_offset(*tok.start), "end": byte_offset(*tok.end)})
    except (tokenize.TokenError, SyntaxError, UnicodeDecodeError) as error:
        raise Fault("SOURCE_TOKENS", f"{type(error).__name__}: the file cannot be tokenized") from error
    return result


def _unit_text(tok):
    if tok["type"] == "NAME":
        return tok["string"]
    if tok["type"] == "STRING":
        try:
            value = ast.literal_eval(tok["string"])
        except (ValueError, SyntaxError):
            return None
        return value if isinstance(value, str) else None
    return None


def _unit_after(tokens, index):
    """The first STRING or NAME token after ``index`` with only operator tokens between them."""
    j = index + 1
    while j < len(tokens) and tokens[j]["type"] == "OP":
        j += 1
    return j if j < len(tokens) and tokens[j]["type"] in ("STRING", "NAME") else None


def source_locality(case_id: str, start: bytes, candidate: bytes, patch: dict) -> dict:
    """Contract A.3 "Source locality", by tokens; raises a C255 ``Fault`` when it does not hold."""
    a, b = patch["startByte"], patch["endByteExclusive"]
    replacement = patch["replacement"].encode("utf-8")
    require(start[a:b] == patch["expectedText"].encode("utf-8"), "SOURCE_LOCALITY", "the start does not hold the patch's expected text")
    require(candidate == start[:a] + replacement + start[b:], "SOURCE_LOCALITY", "the candidate is not the start with the patch applied")
    left, right = _tokens(start), _tokens(candidate)
    require(len(left) == len(right), "SOURCE_LOCALITY", "the token sequences differ in length")
    differ = [i for i, (x, y) in enumerate(zip(left, right)) if (x["type"], x["string"]) != (y["type"], y["string"])]
    shift = len(replacement) - (b - a)

    def overlaps(start, end, low, high):
        return start < high and low < end if low < high else start <= low <= end

    def inside(i):
        """A changed token lies at the patch: its bytes meet the patch range in both entries."""
        return overlaps(left[i]["start"], left[i]["end"], a, b) and overlaps(right[i]["start"], right[i]["end"], a, a + len(replacement))

    kind, before, after = CASES[case_id][0], CASES[case_id][3], CASES[case_id][4]
    require(differ, "SOURCE_LOCALITY", "the start and the candidate entry have the same tokens")
    number = differ[0]
    require(left[number]["type"] == "NUMBER" and right[number]["type"] == "NUMBER", "SOURCE_LOCALITY",
            "the first changed token is not a NUMBER token")
    try:
        old, new = Decimal(left[number]["string"]), Decimal(right[number]["string"])
    except InvalidOperation as error:
        raise Fault("SOURCE_LOCALITY", "the changed NUMBER token is not a decimal literal") from error
    require(old == Decimal(before) and new == Decimal(after), "SOURCE_LOCALITY",
            f"the selected value changes from {left[number]['string']} to {right[number]['string']}, not {before} to {after}")
    unit = _unit_after(left, number)
    require(unit is not None and _unit_after(right, number) == unit, "SOURCE_LOCALITY", "no unit token next to the selected value")
    if kind == "valid_edit":
        require(differ == [number], "SOURCE_LOCALITY", f"{len(differ)} tokens differ; a valid edit changes exactly one NUMBER token")
        require(_unit_text(left[unit]) in METRE and _unit_text(right[unit]) in METRE, "SOURCE_LOCALITY",
                "the selected value's unit is not the metre")
    else:
        require(differ == [number, unit], "SOURCE_LOCALITY",
                f"{len(differ)} tokens differ; N1 changes exactly the NUMBER token and the unit token next to it")
        require(_unit_text(left[unit]) in METRE and _unit_text(right[unit]) in KILOGRAM, "SOURCE_LOCALITY",
                "the unit token does not change from the metre to the kilogram")
    for i in differ:
        require(inside(i), "SOURCE_LOCALITY", f"the changed token {left[i]['string']!r} lies outside the manifest's patch range")
    for i, (x, y) in enumerate(zip(left, right)):
        if i not in differ and not overlaps(x["start"], x["end"], a, b):
            expected = (x["start"], x["end"]) if x["end"] <= a else (x["start"] + shift, x["end"] + shift)
            require((y["start"], y["end"]) == expected, "SOURCE_LOCALITY", "a token outside the patch moved")
    return {"changedTokens": [{"index": i, "start": left[i]["string"], "candidate": right[i]["string"], "type": left[i]["type"]}
                              for i in differ],
            "unitToken": {"start": left[unit]["string"], "candidate": right[unit]["string"]},
            "patch": {"startByte": a, "endByteExclusive": b}, "tokens": len(left)}


def _docstring_spans(raw: bytes) -> list | None:
    """Byte spans of docstrings, from ``ast.parse`` (parsing only, nothing is executed)."""
    try:
        tree = ast.parse(raw)
    except (SyntaxError, ValueError):
        return None
    lines = io.BytesIO(raw).readlines()
    starts, offset = [], 0
    for line in lines:
        starts.append(offset)
        offset += len(line)
    spans = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
                v = first.value
                spans.append((starts[v.lineno - 1] + v.col_offset, starts[v.end_lineno - 1] + v.end_col_offset))
    return spans


def source_scan(files: dict) -> dict:
    """Contract 4.2's scan of the closure's Python tokens for Blender's rigid-body and physics interface."""
    declarations, unscanned, notes = [], [], []
    for path in sorted(files):
        raw = files[path]
        if not path.endswith(".py"):
            unscanned.append(path)
            continue
        tokens = _tokens(raw)
        spans = _docstring_spans(raw)
        if spans is None:
            spans = []
            notes.append(f"{path}: not parseable, so no string token is treated as a docstring")
        previous = None
        for tok in tokens:
            kind = tok["type"]
            if kind in ("COMMENT", "NL", "NEWLINE", "INDENT", "DEDENT"):
                continue
            in_doc = any(s <= tok["start"] and tok["end"] <= e for s, e in spans)
            if kind == "NAME" and tok["string"] in SCAN_NAMES:
                declarations.append({"file": path, "byte": tok["start"], "token": tok["string"]})
            elif kind == "NAME" and tok["string"] == "mass" and previous is not None and previous["string"] == ".":
                declarations.append({"file": path, "byte": tok["start"], "token": ".mass"})
            elif kind == "STRING" and not in_doc and _unit_text(tok) in SCAN_STRINGS:
                declarations.append({"file": path, "byte": tok["start"], "token": tok["string"]})
            elif kind == "FSTRING_MIDDLE" and not in_doc and tok["string"] in SCAN_STRINGS:
                declarations.append({"file": path, "byte": tok["start"], "token": tok["string"]})
            previous = tok
    return {"declarations": declarations, "unscannedNonPython": unscanned, "notes": notes}


# -- the checks -----------------------------------------------------------------------------------
class _Run:
    def __init__(self):
        self.rows, self.faults = [], []

    def check(self, name: str, function, *args):
        row = {"check": name}
        try:
            detail = function(*args)
            row["outcome"] = "passed"
            if detail is not None:
                row["detail"] = detail
        except Fault as error:
            row.update(outcome="failed", fault={"code": error.code, "detail": error.detail})
            self.faults.append({"part": "extension", "check": name, "code": error.code, "detail": error.detail})
        except (KeyError, TypeError, ValueError, AttributeError, IndexError) as error:
            row.update(outcome="failed", fault={"code": "MALFORMED", "detail": f"{type(error).__name__}: {error}"})
            self.faults.append({"part": "extension", "check": name, "code": "MALFORMED", "detail": type(error).__name__})
        self.rows.append(row)
        return row["outcome"] == "passed"


def _manifest_shape(manifest: dict) -> None:
    ORACLE.keys(manifest, ("schema", "route", "files", "shared", "definitions", "states", "cases"), "manifest")
    ORACLE.exact(manifest["schema"], MANIFEST_SCHEMA, "manifest schema")
    ORACLE.exact(manifest["route"], "blender-python", "manifest route")
    files = manifest["files"]
    require(type(files) is dict and files, "MANIFEST", "files")
    for path, row in files.items():
        ORACLE.file_map({path: b"x"}, "manifest path")
        ORACLE.keys(row, ("bytes", "sha256", "role"), f"manifest files/{path}")
        require(type(row["bytes"]) is int and row["bytes"] >= 1, "MANIFEST", f"{path}: size (no empty file, contract 3.1)")
        require(type(row["sha256"]) is str and HEX64.fullmatch(row["sha256"]), "MANIFEST", f"{path}: sha256")
        require(row["role"] in ROLES, "MANIFEST", f"{path}: role")
        require(not path.endswith(".ok"), "MANIFEST", f"{path}: an .ok file (contract 3.1)")
    shared = manifest["shared"]
    require(type(shared) is list and shared == sorted(set(shared)) and shared, "MANIFEST", "shared must be sorted and unique")
    route_files = sorted(p for p in files if p.startswith("route/"))
    require(shared == route_files, "MANIFEST", "shared lists exactly the manifest's files of route/")
    for path in shared:
        require(files[path]["role"] in ("definitions", "build", "unit-check", "support"), "MANIFEST", f"{path}: role of a route file")
    for path, role in REQUIRED_ROUTE.items():
        require(path in files and files[path]["role"] == role, "MANIFEST", f"{path} with role {role}")
    definitions = manifest["definitions"]
    require(type(definitions) is list and definitions and set(definitions) <= set(shared), "MANIFEST", "definitions within shared")
    require(sorted(definitions) == sorted(p for p in shared if files[p]["role"] == "definitions"), "MANIFEST",
            "definitions lists the files with role definitions")
    states = manifest["states"]
    ORACLE.keys(states, STATES, "manifest states")
    for name, path in states.items():
        require(path in files and files[path]["role"] == "entry", "MANIFEST", f"state {name}: an entry file")
    require(set(files) == set(shared) | set(states.values()), "MANIFEST", "files are exactly route/, both starts, both endpoints and the candidate")
    cases = manifest["cases"]
    ORACLE.keys(cases, tuple(CASES), "manifest cases")
    for case_id, (kind, start, candidate, _, _) in CASES.items():
        case = cases[case_id]
        ORACLE.keys(case, ("kind", "start", "candidate", "parameter", "patch"), f"case {case_id}")
        ORACLE.exact(case["kind"], kind, f"case {case_id} kind")
        ORACLE.exact(case["start"], start, f"case {case_id} start")
        ORACLE.exact(case["candidate"], candidate, f"case {case_id} candidate")
        ORACLE.exact(case["parameter"], PARAMETER, f"case {case_id} parameter")
        patch = case["patch"]
        ORACLE.keys(patch, ("startByte", "endByteExclusive", "expectedText", "replacement"), f"case {case_id} patch")
        require(type(patch["startByte"]) is int and type(patch["endByteExclusive"]) is int
                and 0 <= patch["startByte"] <= patch["endByteExclusive"] <= files[states[start]]["bytes"], "MANIFEST", f"case {case_id} patch range")
        require(type(patch["expectedText"]) is str and type(patch["replacement"]) is str, "MANIFEST", f"case {case_id} patch texts")


def _starts_equal_endpoints(manifest: dict) -> str:
    files, states = manifest["files"], manifest["states"]
    for a, b in (("start-075", "endpoint-075"), ("start-065", "endpoint-065")):
        require(files[states[a]]["sha256"] == files[states[b]]["sha256"] and files[states[a]]["bytes"] == files[states[b]]["bytes"],
                "STARTS_ENDPOINTS", f"{a} differs from {b} (contract 3.1)")
    return "start-075 = endpoint-075 and start-065 = endpoint-065 by size and SHA-256"


def _state_shape(state: dict, where: str, accepted: bool) -> None:
    fields = ("acceptedRevision", "sourceRevision", "sourceFiles", "artifacts") if accepted else \
        ("candidateId", "parentAcceptedRevision", "sourceFiles", "artifacts")
    ORACLE.keys(state, fields, where)
    ORACLE.text(state[fields[0]], f"{where}/{fields[0]}")
    if accepted:
        require(type(state["sourceRevision"]) is str and REVISION.fullmatch(state["sourceRevision"]), "SOURCE_REVISION", f"{where}/sourceRevision form")
    else:
        ORACLE.text(state["parentAcceptedRevision"], f"{where}/parentAcceptedRevision")
    ORACLE.file_map(state["sourceFiles"], f"{where}/sourceFiles")


def _artifacts(state: dict, where: str, empty: bool) -> None:
    if empty:
        require(type(state["artifacts"]) is dict and state["artifacts"] == {}, "N1_CANDIDATE_ARTIFACT", f"{where}: no artifact")
    else:
        ORACLE.file_map(state["artifacts"], f"{where}/artifacts")
        require(set(state["artifacts"]) == {ARTIFACT}, "ARTIFACTS", f"{where}: exactly {ARTIFACT}")


def _bound(files: dict, manifest: dict, entry_path: str, where: str) -> None:
    """A closure is exactly assembly.py plus route/, each file with the manifest's size and SHA-256."""
    require(set(files) == {"assembly.py"} | set(manifest["shared"]), "SOURCE_CLOSURE", f"{where}: undeclared or missing file")
    for path in manifest["shared"]:
        row = manifest["files"][path]
        require(len(files[path]) == row["bytes"] and sha256(files[path]) == row["sha256"], "SOURCE_BYTES", f"{where}: {path} differs from the manifest")
    row = manifest["files"][entry_path]
    require(len(files["assembly.py"]) == row["bytes"] and sha256(files["assembly.py"]) == row["sha256"], "SOURCE_BYTES",
            f"{where}: assembly.py is not {entry_path}")
    for path in files:
        require(not path.endswith(".ok"), "SOURCE_CLOSURE", f"{where}: an .ok file")


def _definitions(authority: dict, manifest: dict) -> str:
    for part in ("start", "candidate", "retained", "rebuild"):
        files = authority[part]["sourceFiles"]
        for path in manifest["definitions"]:
            row = manifest["files"][path]
            require(path in files and sha256(files[path]) == row["sha256"], "DEFINITIONS", f"{part}: {path} changed")
    return f"{', '.join(manifest['definitions'])} unchanged in start, candidate, retained and rebuild"


def _no_ontokin(files: dict, where: str) -> None:
    for path, raw in files.items():
        if not path.endswith(".py"):
            continue
        tokens = [t for t in _tokens(raw) if t["type"] not in ("COMMENT", "NL", "NEWLINE", "INDENT", "DEDENT")]
        for i, tok in enumerate(tokens[:-1]):
            if tok["type"] == "NAME" and tok["string"] in ("import", "from") and tokens[i + 1]["string"] == "ontokin":
                raise Fault("SOURCE_CLOSURE", f"{where}: {path} imports the OntoKin product (contract 3.1)")


def _revisions(authority: dict, manifest: dict, case_id: str, out: dict) -> str:
    case = manifest["cases"][case_id]
    start_entry = manifest["states"][case["start"]]
    end_entry = manifest["states"][case["candidate"] if case_id != "N1" else case["start"]]
    for part, entry_path in (("start", start_entry), ("retained", end_entry)):
        state = authority[part]
        recomputed = source_revision(state["sourceFiles"])
        out[part] = {"recorded": state["sourceRevision"], "recomputed": recomputed, "fromManifest": manifest_revision(manifest, entry_path)}
        require(state["sourceRevision"] == recomputed, "SOURCE_REVISION", f"{part}: the recorded source revision is not the closure's")
        require(recomputed == out[part]["fromManifest"], "SOURCE_REVISION", f"{part}: the closure's revision is not the manifest's")
    out["candidate"] = {"recomputed": source_revision(authority["candidate"]["sourceFiles"])}
    out["rebuild"] = {"recomputed": source_revision(authority["rebuild"]["sourceFiles"])}
    return "recorded revisions equal the revisions recomputed from the closure bytes and from the manifest's digests"


def _parent(authority: dict) -> str:
    start, candidate, decision = authority["start"], authority["candidate"], authority["decision"]
    ORACLE.exact(candidate["parentAcceptedRevision"], start["acceptedRevision"], "candidate parent")
    ORACLE.exact(decision["parentAcceptedRevision"], start["acceptedRevision"], "decision parent")
    ORACLE.exact(decision["candidateId"], candidate["candidateId"], "decision candidate")
    require(decision["decidedBy"]["harness"]["rule"] != "stale-parent" and decision["routeBuild"]["status"] != "not_run",
            "STALE_REVISION", "the harness refused the candidate as stale")
    return "the candidate names the starting accepted revision as its parent"


def _decision_shape(decision: dict) -> None:
    ORACLE.keys(decision, ("status", "candidateId", "parentAcceptedRevision", "acceptedRevision", "boundary", "invalidEverAccepted",
                           "diagnostic", "routeDiagnostic", "routeBuild", "decidedBy"), "decision")
    ORACLE.exact(decision["boundary"], BOUNDARY, "decision boundary")
    ORACLE.exact(decision["invalidEverAccepted"], False, "invalid candidate promotion")
    ORACLE.keys(decision["routeBuild"], ("status", "exitStatus", "refusalLines", "outputFiles"), "decision routeBuild")
    require(decision["routeBuild"]["status"] in ("built", "refused", "failed", "not_run"), "ROUTE_BUILD", "routeBuild status")
    ORACLE.keys(decision["decidedBy"], ("route", "harness"), "decidedBy")
    ORACLE.keys(decision["decidedBy"]["route"], ("status", "detail"), "decidedBy route")
    ORACLE.keys(decision["decidedBy"]["harness"], ("rule", "detail"), "decidedBy harness")
    ORACLE.text(decision["decidedBy"]["route"]["detail"], "decidedBy route detail")
    ORACLE.text(decision["decidedBy"]["harness"]["detail"], "decidedBy harness detail")
    ORACLE.exact(decision["decidedBy"]["route"]["status"], decision["routeBuild"]["status"], "decidedBy route status")
    require(decision["decidedBy"]["harness"]["rule"] in ("promoted", "kept-accepted", "stale-parent"), "DECIDED_BY", "harness rule")
    ORACLE.text(decision["acceptedRevision"], "decision acceptedRevision")


def _valid_decision(authority: dict) -> str:
    start, candidate, retained, decision = (authority[k] for k in ("start", "candidate", "retained", "decision"))
    ORACLE.exact(decision["status"], "accepted", "valid acceptance")
    ORACLE.exact(decision["diagnostic"], None, "valid diagnostic")
    ORACLE.exact(decision["routeDiagnostic"], None, "valid route diagnostic")
    ORACLE.exact(decision["routeBuild"], {"status": "built", "exitStatus": 0, "refusalLines": 0, "outputFiles": [ARTIFACT]}, "routeBuild")
    ORACLE.exact(decision["decidedBy"]["harness"]["rule"], "promoted", "harness rule")
    ORACLE.exact(decision["acceptedRevision"], retained["acceptedRevision"], "decision accepted revision")
    require(retained["acceptedRevision"] != start["acceptedRevision"], "STALE_REVISION", "a valid edit requires a new accepted revision")
    require(retained["sourceFiles"] == candidate["sourceFiles"] and retained["artifacts"] == candidate["artifacts"], "ACCEPTED_BYTES",
            "candidate and retained actual bytes")
    return "accepted, promoted by the harness after a successful build; retained bytes equal the accepted candidate's"


def _n1_decision(authority: dict) -> str:
    start, candidate, retained, decision = (authority[k] for k in ("start", "candidate", "retained", "decision"))
    ORACLE.exact(decision["status"], "rejected", "N1 rejection")
    require(retained == start, "RETAINED_STATE", "N1 keeps the exact accepted revision, source and artifact bytes")
    require(candidate["artifacts"] == {}, "N1_CANDIDATE_ARTIFACT", "the invalid candidate has no accepted output")
    ORACLE.exact(decision["acceptedRevision"], start["acceptedRevision"], "decision accepted revision")
    ORACLE.exact(decision["decidedBy"]["harness"]["rule"], "kept-accepted", "harness rule")
    return "rejected; the retained state equals the start in every byte"


def _route_refusal(authority: dict, manifest: dict, out: dict) -> str:
    decision = authority["decision"]
    diagnostic = decision["diagnostic"]
    ORACLE.keys(diagnostic, ("code", "expectedDimension", "receivedDimension", "mechanism", "message"), "diagnostic")
    out.update(mechanism=diagnostic["mechanism"], protected=authority["retained"] == authority["start"])
    if diagnostic["mechanism"] == "harness":
        raise Fault("N1_ROUTE_REJECTION", "a rejection by the harness alone protects the accepted state and earns nothing")
    require(diagnostic["mechanism"] == "script_unit_validator", "N1_ROUTE_REJECTION",
            f"mechanism {diagnostic['mechanism']!r}: script_unit_validator is the only mechanism this route can earn")
    ORACLE.exact(decision["routeBuild"], {"status": "refused", "exitStatus": 3, "refusalLines": 1, "outputFiles": []}, "routeBuild")
    line = decision["routeDiagnostic"]
    require(type(line) is str and line.startswith(REFUSAL_MARKER) and "\n" not in line and "\r" not in line, "ROUTE_DIAGNOSTIC",
            "the route's refusal line, verbatim, with its marker")
    try:
        refusal = json.loads(line[len(REFUSAL_MARKER):], object_pairs_hook=ORACLE.unique,
                             parse_constant=lambda value: (_ for _ in ()).throw(Fault("NONFINITE", value)))
    except json.JSONDecodeError as error:
        raise Fault("ROUTE_DIAGNOSTIC", "the refusal line's object is not JSON") from error
    ORACLE.keys(refusal, ("code", "parameter", "expected_dimension", "received_dimension", "received_unit", "check", "message"), "refusal line")
    ORACLE.exact(refusal["code"], "incompatible-dimension", "refusal code")
    ORACLE.exact(refusal["parameter"], manifest["cases"]["N1"]["parameter"], "refusal parameter")
    ORACLE.exact(refusal["expected_dimension"], "length", "refusal expected dimension")
    ORACLE.exact(refusal["received_dimension"], "mass", "refusal received dimension")
    ORACLE.exact(refusal["received_unit"], "kg", "refusal received unit")
    ORACLE.exact(refusal["check"], "script-level unit check", "refusal check")
    ORACLE.text(refusal["message"], "refusal message")
    ORACLE.exact(diagnostic, {"code": refusal["code"], "expectedDimension": refusal["expected_dimension"],
                              "receivedDimension": refusal["received_dimension"], "mechanism": "script_unit_validator",
                              "message": refusal["message"]}, "diagnostic repeats the refusal line")
    out["credited"] = True
    return "the route's script-level unit check refused 0.75 kg as a length, with exit status 3, one refusal line and no output"


def _rebuild(authority: dict) -> str:
    rebuild, retained = authority["rebuild"], authority["retained"]
    ORACLE.keys(rebuild, ("sourceFiles", "artifacts", "cleanWorkspace", "outsideEveryCheckout", "declaredInputs", "placed",
                          "undeclaredInputs", "writtenByBuild", "determinism", "rule", "result", "contractVersion"), "rebuild")
    require(rebuild["sourceFiles"] == retained["sourceFiles"], "REBUILD_SOURCE", "rebuild source equals the retained closure")
    _artifacts(rebuild, "rebuild", False)
    require(rebuild["artifacts"] == retained["artifacts"], "REBUILD_BYTES", "the rebuilt artifact is byte-identical to the retained one")
    ORACLE.exact(rebuild["cleanWorkspace"], True, "clean rebuild workspace observation")
    ORACLE.exact(rebuild["outsideEveryCheckout"], True, "rebuild workspace outside every checkout")
    ORACLE.exact(rebuild["declaredInputs"], sorted(retained["sourceFiles"]), "declared rebuild inputs")
    placed = rebuild["placed"]
    require(type(placed) is list, "REBUILD_PLACED", "placed")
    wanted = [{"path": p, "bytes": len(b), "sha256": sha256(b)} for p, b in sorted(retained["sourceFiles"].items())]
    require(sorted(placed, key=lambda r: r.get("path", "") if type(r) is dict else "") == wanted, "REBUILD_PLACED",
            "the workspace held exactly the declared inputs")
    ORACLE.exact(rebuild["undeclaredInputs"], [], "undeclared rebuild inputs")
    ORACLE.exact(rebuild["writtenByBuild"], [], "files the build wrote into the workspace")
    ORACLE.exact(rebuild["determinism"], "byte-exact", "rebuild policy")
    require(type(rebuild["rule"]) is str and "3.6" in rebuild["rule"] and "byte identity" in rebuild["rule"], "REBUILD_RULE",
            "the rule names contract section 3.6's byte identity")
    ORACLE.exact(rebuild["result"], "passed", "rebuild result")
    ORACLE.exact(rebuild["contractVersion"], c255.CONTRACT_VERSION, "rebuild contract version")
    return "rebuilt in a clean workspace outside every checkout from exactly the declared closure; byte-identical"


def _tools(authority: dict, dependency: dict) -> str:
    committed, _ = c255.committed_dependency()
    require(dependency == committed, "DEPENDENCY", "the dependency given is not the committed BLENDER-DEPENDENCY.json")
    identity = committed["identity"]
    tools = authority["tools"]
    ORACLE.keys(tools, ("blender", "exporterSettings", "sceneSettings"), "tools")
    ORACLE.exact(tools["blender"], {"version": identity["version_string"], "buildHash": identity["build_hash"],
                                    "executableSha256": committed["executable"]["sha256"],
                                    "bundleManifestSha256": committed["bundle"]["manifest_sha256"],
                                    "exporterVersion": list(identity["gltf_exporter"]["version"]),
                                    "python": list(identity["python_version_info"])}, "tools blender")
    ORACLE.exact(tools["exporterSettings"], EXPORTER_SETTINGS, "exporter settings (contract 3.3)")
    ORACLE.exact(tools["sceneSettings"], SCENE_SETTINGS, "scene settings (contract 3.3)")
    ORACLE.exact(authority["notApplicable"], NOT_APPLICABLE, "notApplicable")
    return "Blender identity equals BLENDER-DEPENDENCY.json; exporter and scene settings equal contract 3.3"


def _scan(authority: dict, out: dict) -> str:
    for part in ("start", "candidate", "retained"):
        out[part] = source_scan(authority[part]["sourceFiles"])
    found = [d for part in ("start", "candidate", "retained") for d in out[part]["declarations"]]
    require(not found, "SOURCE_MATTER", f"the closure declares Blender's rigid-body or physics interface: {found[:3]}")
    return "no token of Blender's rigid-body or physics interface in any closure"


def check_case(authority: dict, manifest: dict, manifest_raw: bytes, case_id: str, dependency: dict) -> dict:
    """Judge one accepted-state record against the route manifest (the extension's part of contract 4.1)."""
    run = _Run()
    revisions, scans, refusal, locality = {}, {}, {"credited": False}, {}
    if case_id not in CASES:
        run.check("case", lambda: require(False, "CASE", f"unknown case {case_id!r}"))
        return _result(case_id, run, revisions, scans, refusal, locality, None)

    def top():
        ORACLE.keys(authority, ("schema", "attemptId", "caseId", "routeManifestSha256", "start", "candidate", "retained", "rebuild",
                                "decision", "tools", "notApplicable"), "authority")
        ORACLE.exact(authority["schema"], SCHEMA, "authority schema")
        ORACLE.exact(authority["caseId"], case_id, "authority case")
        ORACLE.text(authority["attemptId"], "opaque attempt id")
    shaped = run.check("record schema and top-level fields (A.3)", top)

    def manifest_bytes():
        require(type(manifest_raw) is bytes, "MANIFEST_BYTES", "manifest bytes")
        digest = sha256(manifest_raw)
        ORACLE.exact(authority["routeManifestSha256"], digest, "routeManifestSha256 against the given manifest bytes")
        require(parse_manifest(manifest_raw) == manifest, "MANIFEST_BYTES", "the given manifest is not those bytes parsed")
        return digest
    run.check("routeManifestSha256 is the SHA-256 of the given manifest bytes, which parse to the given manifest", manifest_bytes)
    manifest_ok = run.check("route manifest format (A.1)", _manifest_shape, manifest)
    if manifest_ok:
        run.check("starts equal endpoints byte for byte (3.1)", _starts_equal_endpoints, manifest)
    if not (shaped and manifest_ok):
        return _result(case_id, run, revisions, scans, refusal, locality, manifest_raw)
    case = manifest["cases"][case_id]
    start_entry, candidate_entry = manifest["states"][case["start"]], manifest["states"][case["candidate"]]

    def states():
        _state_shape(authority["start"], "start", True)
        _state_shape(authority["retained"], "retained", True)
        _state_shape(authority["candidate"], "candidate", False)
        _artifacts(authority["start"], "start", False)
        _artifacts(authority["retained"], "retained", False)
        _artifacts(authority["candidate"], "candidate", case_id == "N1")
        _decision_shape(authority["decision"])
    if not run.check("state, decision and artifact forms (A.3)", states):
        return _result(case_id, run, revisions, scans, refusal, locality, manifest_raw)
    run.check("start closure bound to the manifest (the frozen start)", _bound, authority["start"]["sourceFiles"], manifest, start_entry, "start")

    def candidate_bound():
        _bound(authority["candidate"]["sourceFiles"], manifest, candidate_entry, "candidate")
        start_raw = authority["start"]["sourceFiles"]["assembly.py"]
        patch = case["patch"]
        patched = start_raw[:patch["startByte"]] + patch["replacement"].encode("utf-8") + start_raw[patch["endByteExclusive"]:]
        require(start_raw[patch["startByte"]:patch["endByteExclusive"]] == patch["expectedText"].encode("utf-8"), "SOURCE_PATCH",
                "the start does not hold the patch's expected text")
        require(patched == authority["candidate"]["sourceFiles"]["assembly.py"], "SOURCE_PATCH", "the start patched is not the candidate")
        return f"exactly {candidate_entry}, which is {start_entry} patched by the manifest"
    run.check("candidate closure bound to the manifest (the frozen endpoint or candidate, the start patched)", candidate_bound)
    run.check("retained closure bound to the manifest", _bound, authority["retained"]["sourceFiles"], manifest,
              candidate_entry if case_id != "N1" else start_entry, "retained")
    run.check("rebuild closure bound to the manifest", _bound, authority["rebuild"]["sourceFiles"], manifest,
              candidate_entry if case_id != "N1" else start_entry, "rebuild")
    run.check("definitions unchanged", _definitions, authority, manifest)

    def no_undeclared():
        for part in ("start", "candidate", "retained", "rebuild"):
            require(set(authority[part]["sourceFiles"]) == {"assembly.py"} | set(manifest["shared"]), "SOURCE_CLOSURE", f"{part}: undeclared file")
        ORACLE.exact(authority["rebuild"]["undeclaredInputs"], [], "undeclared rebuild inputs")
        ORACLE.exact(authority["rebuild"]["writtenByBuild"], [], "files written into the rebuild workspace")
        for part in ("start", "candidate", "retained"):
            _no_ontokin(authority[part]["sourceFiles"], part)
        return "every closure is exactly assembly.py and route/; no .ok file; no OntoKin import"
    run.check("no undeclared file", no_undeclared)
    run.check("source revisions recomputed from the closure bytes (A.2)", _revisions, authority, manifest, case_id, revisions)

    def locality_check():
        locality.update(source_locality(case_id, authority["start"]["sourceFiles"]["assembly.py"],
                                        authority["candidate"]["sourceFiles"]["assembly.py"], case["patch"]))
        for path in manifest["shared"]:
            require(authority["candidate"]["sourceFiles"][path] == authority["start"]["sourceFiles"][path], "SOURCE_LOCALITY",
                    f"{path} differs from the start's")
        return f"{len(locality['changedTokens'])} token(s) changed inside the patch; every other closure file equal to the start's"
    run.check("source locality by tokens (A.3)", locality_check)
    run.check("candidate parent is the starting accepted revision; not stale", _parent, authority)
    if case_id == "N1":
        run.check("N1: retained equals the start in every byte; no output", _n1_decision, authority)
        run.check("N1: the route-refusal predicate (A.3)", _route_refusal, authority, manifest, refusal)
    else:
        run.check("valid case: accepted and retained bytes equal the accepted candidate's", _valid_decision, authority)
    run.check("rebuild under the byte-identity rule (3.6)", _rebuild, authority)
    run.check("tools, settings and notApplicable (A.3)", _tools, authority, dependency)
    run.check("closure source scan for Blender's rigid-body and physics interface (4.2)", _scan, authority, scans)
    return _result(case_id, run, revisions, scans, refusal, locality, manifest_raw)


def _result(case_id, run, revisions, scans, refusal, locality, manifest_raw) -> dict:
    return {"schema": RESULT_SCHEMA, "contractVersion": c255.CONTRACT_VERSION, "caseId": case_id,
            "pass": bool(run.rows) and all(r["outcome"] == "passed" for r in run.rows), "faults": run.faults, "rows": run.rows,
            "sourceRevisions": revisions, "sourceScan": scans, "routeRefusal": refusal, "sourceLocality": locality,
            "manifestSha256": sha256(manifest_raw) if type(manifest_raw) is bytes else None,
            "limits": ["Inert record checks: the record and manifest are the harness's and the design's; the extension "
                       "verifies their consistency and the bytes they carry, not that a build or a rebuild actually ran.",
                       "The manifest's digest is pinned at the reviewed revision by the route admission record, not here."]}
