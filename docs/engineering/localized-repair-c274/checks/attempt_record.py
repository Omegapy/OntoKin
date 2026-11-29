"""The checker of the trial's attempt record (TASK-026; TRIAL-CONTRACT.md versions 2 and 3, section 8, appendix A).

Version 3 of the contract changed one field of appendix A: ``contractVersion`` is 2 or later.

``load_record(attempt_dir)`` reads ``attempt.jsonl`` and ``bytes/`` and enforces appendix A:

* every line in canonical form, one JSON object with exactly ``seq``, ``time_utc``, ``kind``,
  ``body`` and ``prev``; no duplicate key, finite numbers;
* ``seq`` counting from 1, times in the form ``YYYY-MM-DDTHH:MM:SS.ffffffZ`` and never going back;
* the hash chain: ``prev`` is the SHA-256 of the previous line's bytes, of the empty string first;
* every body's fields and values (A.3), in the order of A.3's last paragraph;
* exactly one ``attempt-start`` first and exactly one ``terminal``, after which only
  ``finalization`` entries follow, the last of them ``chain-head`` naming the head of the chain;
* every byte string an entry names by digest present in ``bytes/`` with that SHA-256 (and size);
* the counters recomputed from the entries and compared with every ``model-response`` and the
  ``terminal`` entry.

Any violation raises ``RecordFault`` with a code. A record in C272's or C273's scripted format
is refused with ``SCRIPTED_RECORD``; nothing here accepts C273's
``ontokin.c273.python-route-authority/1`` as a trial record.

``chain(record)`` and ``derivations(record)`` are the two record-level parts of the judgment
(contract sections 10 and 11, REQ-017, REQ-020): every candidate's parent was the current
accepted revision when it was decided, every accepted state followed an accepted decision, and
the bytes of every candidate can be derived again from the recorded tool calls.

Standard library only; it imports nothing of the runner, the inputs or the product.
"""
from __future__ import annotations

import datetime
import hashlib
import json
from pathlib import Path
import re

SCHEMA = "ontokin.c274.attempt-record/1"
CONTRACT_VERSION = 2
PROTOCOL_VERSION = "C253/0.1"
ROUTES = ("ontokin", "blender_python")
CASES = ("V1", "V2", "N1")
EMPTY_SHA256 = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
LIMITS = ("inputPlusOutputTokensPerAttempt", "outputTokensPerAttempt", "toolCallsPerAttempt",
          "candidateSubmissionsPerAttempt", "wallSecondsPerAttempt", "toolWallSecondsPerCall")
KINDS = ("attempt-start", "model-request", "model-response", "tool-call", "tool-result", "candidate", "accepted",
         "refusal", "limit", "incident", "interruption", "reconciliation", "terminal", "finalization")
TOOL_KINDS = ("inspection", "editing", "validation", "submission", "refusal", "unknown")
# The tools of contract section 3.1 and their kinds; any other name is "unknown".
ROUTE_TOOLS = {"ontokin": {"read_file": "inspection", "inspect": "inspection", "validate": "validation",
                           "edit": "submission", "refuse": "refusal"},
               "blender_python": {"read_file": "inspection", "edit_file": "editing", "build": "validation",
                                  "submit": "submission", "refuse": "refusal"}}
REASONS = ("route-accepted", "route-refused", "build-failed", "stale-parent", "no-candidate", "outcome-unknown")
MECHANISM = {"ontokin": "compiler", "blender_python": "script_unit_validator"}
CAUSES = ("model_ended", "refusal", "limit", "incident", "crash", "interrupted")
INCIDENTS = ("usage_missing", "provider_error", "provider_timeout", "transport", "collector")
POINTS = ("before-submission", "during-decision", "after-decision", "during-rebuild")
STEPS = ("delivery", "candidate-files", "rebuild", "incident", "chain-head")
DELIVERED = {"ontokin": ("scene.glb", "scene.semantic.json"), "blender_python": ("assembly.glb",)}
MAX_RESPONSE_BYTES = 12000
SHORTENED_WITHIN = 11800
SHORTENED = re.compile(r"\n?\[shortened by the runner: the first (\d+) of (\d+) bytes are shown\]\n?\Z")
TIME = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z")
HEX64 = re.compile(r"[0-9a-f]{64}")
HEX40 = re.compile(r"[0-9a-f]{40}")
OPAQUE = re.compile(r"att-[0-9a-f]{16}")
PROGRAM_REVISION = re.compile(r"sha256:[0-9a-f]{64}")
STORE_REVISION = re.compile(r"[A-Za-z0-9_.-]+-accepted-\d{4}")
NUMBER = (int, float)


class RecordFault(ValueError):
    """The record violates appendix A, or is not a trial record at all."""

    def __init__(self, code: str, detail: str, seq: int | None = None):
        self.code, self.detail, self.seq = code, detail, seq
        super().__init__(f"{code}{'' if seq is None else f' at seq {seq}'}: {detail}")

    def as_dict(self) -> dict:
        return {"code": self.code, "detail": self.detail, "seq": self.seq}


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def canonical(value) -> bytes:
    """Appendix A.2's canonical form of one line (without its newline)."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise RecordFault("REC_JSON", f"duplicate key {key!r}")
        result[key] = value
    return result


def _nonfinite(value):
    raise RecordFault("REC_JSON", f"nonfinite number {value}")


def parse_json(raw: bytes):
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=_unique, parse_constant=_nonfinite)
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise RecordFault("REC_JSON", type(error).__name__) from error


# -- small validators ---------------------------------------------------------------------------
class _Check:
    def __init__(self, seq: int | None, kind: str):
        self.seq, self.kind = seq, kind

    def fail(self, code: str, detail: str):
        raise RecordFault(code, f"{self.kind}: {detail}", self.seq)

    def require(self, condition, code: str, detail: str):
        if not condition:
            self.fail(code, detail)

    def keys(self, value, wanted, where):
        self.require(type(value) is dict and set(value) == set(wanted), "REC_BODY",
                     f"{where} must have exactly {sorted(wanted)}; found {sorted(value) if type(value) is dict else type(value).__name__}")

    def integer(self, value, where, minimum=0):
        self.require(type(value) is int and value >= minimum, "REC_BODY", f"{where} must be an integer >= {minimum}")

    def number(self, value, where, minimum=0.0):
        self.require(type(value) in NUMBER and value >= minimum, "REC_BODY", f"{where} must be a number >= {minimum}")

    def text(self, value, where, empty=False):
        self.require(type(value) is str and (empty or value != ""), "REC_BODY", f"{where} must be text")

    def maybe_text(self, value, where):
        self.require(value is None or type(value) is str, "REC_BODY", f"{where} must be text or null")

    def boolean(self, value, where):
        self.require(type(value) is bool, "REC_BODY", f"{where} must be true or false")

    def digest(self, value, where):
        self.require(type(value) is str and HEX64.fullmatch(value) is not None, "REC_BODY", f"{where} must be a SHA-256 digest")

    def time(self, value, where):
        self.require(type(value) is str and TIME.fullmatch(value) is not None, "REC_TIME", f"{where} is not YYYY-MM-DDTHH:MM:SS.ffffffZ")
        try:
            datetime.datetime.strptime(value, "%Y-%m-%dT%H:%M:%S.%fZ")
        except ValueError:
            self.fail("REC_TIME", f"{where} is not a valid time")

    def file_map(self, value, where, empty=True):
        self.require(type(value) is dict and (empty or value), "REC_BODY", f"{where} must map names to digests")
        for name, digest in value.items():
            self.require(type(name) is str and name and not name.startswith("/") and "\\" not in name
                         and all(p not in ("", ".", "..") for p in name.split("/")), "REC_BODY", f"{where}: unsafe path {name!r}")
            self.digest(digest, f"{where}/{name}")


def _revision(check: _Check, route: str, value, where: str):
    pattern = PROGRAM_REVISION if route == "ontokin" else STORE_REVISION
    check.require(type(value) is str and pattern.fullmatch(value) is not None, "REC_BODY", f"{where} is not a revision of the route")


# -- bodies -------------------------------------------------------------------------------------
def _attempt_start(c: _Check, b: dict) -> None:
    c.keys(b, ("schema", "contractVersion", "attemptId", "opaqueId", "rerunOf", "plan", "limits", "model", "inputs",
               "runner", "tools", "workspace", "start"), "body")
    if b["schema"] != SCHEMA:
        raise RecordFault("SCRIPTED_RECORD" if b["schema"] in SCRIPTED_SCHEMAS else "REC_SCHEMA",
                          f"schema {b['schema']!r} is not {SCHEMA}", c.seq)
    c.require(type(b["contractVersion"]) is int and b["contractVersion"] >= CONTRACT_VERSION, "REC_VERSION",
              "contractVersion must be 2 or later (the version in force; version 3 changed no field)")
    a = b["attemptId"]
    c.keys(a, ("protocolVersion", "routeId", "caseId", "repetition"), "attemptId")
    c.require(a["protocolVersion"] == PROTOCOL_VERSION, "REC_BODY", "attemptId.protocolVersion must be C253/0.1")
    c.require(a["routeId"] in ROUTES, "REC_BODY", "attemptId.routeId must be ontokin or blender_python")
    c.require(a["caseId"] in CASES, "REC_BODY", "attemptId.caseId must be V1, V2 or N1")
    c.integer(a["repetition"], "attemptId.repetition", 1)
    c.require(type(b["opaqueId"]) is str and OPAQUE.fullmatch(b["opaqueId"]) is not None, "REC_BODY", "opaqueId must be att- and 16 hex")
    c.require(b["rerunOf"] is None or (type(b["rerunOf"]) is str and OPAQUE.fullmatch(b["rerunOf"]) is not None
                                       and b["rerunOf"] != b["opaqueId"]), "REC_BODY", "rerunOf must be null or another opaque identifier")
    plan = b["plan"]
    c.keys(plan, ("path", "sha256", "amendment"), "plan")
    c.text(plan["path"], "plan.path")
    c.digest(plan["sha256"], "plan.sha256")
    if plan["amendment"] is not None:
        c.keys(plan["amendment"], ("path", "sha256"), "plan.amendment")
        c.text(plan["amendment"]["path"], "plan.amendment.path")
        c.digest(plan["amendment"]["sha256"], "plan.amendment.sha256")
    c.keys(b["limits"], LIMITS, "limits")
    for name in LIMITS:
        c.require(type(b["limits"][name]) in NUMBER and b["limits"][name] > 0, "REC_BODY", f"limits.{name} must be positive")
    m = b["model"]
    c.keys(m, ("method", "provider", "configuration", "configurationSha256"), "model")
    c.require(m["method"] in ("fake", "api", "cli"), "REC_BODY", "model.method must be fake, api or cli")
    c.text(m["provider"], "model.provider")
    c.require(type(m["configuration"]) is dict, "REC_BODY", "model.configuration must be an object")
    c.digest(m["configurationSha256"], "model.configurationSha256")
    c.require(sha256(canonical(m["configuration"])) == m["configurationSha256"], "REC_MODEL",
              "configurationSha256 is not the SHA-256 of the configuration's canonical JSON")
    i = b["inputs"]
    c.keys(i, ("taskSheetSha256", "requestSection", "packSha256", "toolDefinitionsSha256", "startingFiles"), "inputs")
    for name in ("taskSheetSha256", "packSha256", "toolDefinitionsSha256"):
        c.digest(i[name], f"inputs.{name}")
    c.text(i["requestSection"], "inputs.requestSection")
    c.file_map(i["startingFiles"], "inputs.startingFiles", empty=False)
    r = b["runner"]
    c.keys(r, ("revision", "tree", "clean"), "runner")
    c.require(type(r["revision"]) is str and HEX40.fullmatch(r["revision"]) is not None, "REC_BODY", "runner.revision must be a Git commit")
    c.require(type(r["tree"]) is str and HEX40.fullmatch(r["tree"]) is not None, "REC_BODY", "runner.tree must be a Git tree")
    c.boolean(r["clean"], "runner.clean")
    route = a["routeId"]
    t = b["tools"]
    if route == "ontokin":
        c.keys(t, ("implementation",), "tools")
        c.require(type(t["implementation"]) is dict and t["implementation"], "REC_BODY", "tools.implementation must be the service's record")
    else:
        c.keys(t, ("executableSha256", "version", "dependencyRecordSha256", "exporterSettings", "sceneSettings"), "tools")
        c.digest(t["executableSha256"], "tools.executableSha256")
        c.text(t["version"], "tools.version")
        c.digest(t["dependencyRecordSha256"], "tools.dependencyRecordSha256")
        c.require(type(t["exporterSettings"]) is dict and type(t["sceneSettings"]) is dict, "REC_BODY", "tools settings must be objects")
    w = b["workspace"]
    c.require(type(w) is list and w, "REC_BODY", "workspace must be a listing")
    listed = {}
    for row in w:
        c.keys(row, ("path", "bytes", "sha256"), "workspace row")
        c.text(row["path"], "workspace path")
        c.integer(row["bytes"], "workspace bytes")
        c.digest(row["sha256"], "workspace sha256")
        c.require(row["path"] not in listed, "REC_BODY", "workspace lists a path twice")
        listed[row["path"]] = row["sha256"]
    c.require(listed == i["startingFiles"], "REC_WORKSPACE", "the verified workspace listing is not the starting files")
    s = b["start"]
    c.keys(s, ("acceptedRevision", "sourceRevision", "files", "artifacts"), "start")
    _revision(c, route, s["acceptedRevision"], "start.acceptedRevision")
    c.require(type(s["sourceRevision"]) is str and PROGRAM_REVISION.fullmatch(s["sourceRevision"]) is not None, "REC_BODY",
              "start.sourceRevision must be sha256:<hex>")
    c.file_map(s["files"], "start.files", empty=False)
    c.file_map(s["artifacts"], "start.artifacts")
    c.require(s["files"] == i["startingFiles"], "REC_WORKSPACE", "the start's files are not the starting files")
    if route == "ontokin":
        c.require(s["artifacts"] == {}, "REC_BODY", "[OntoKin] start.artifacts stays {} until the collector")
        c.require(set(s["files"]) == {"main.ok", "hinges.ok"}, "REC_BODY", "[OntoKin] the start is main.ok and hinges.ok")
    else:
        c.require(set(s["artifacts"]) == {"assembly.glb"}, "REC_BODY", "[Blender] start.artifacts is assembly.glb")
        c.require("assembly.py" in s["files"], "REC_BODY", "[Blender] the start holds assembly.py")


SCRIPTED_SCHEMAS = ("ontokin.c255.inert-authority/0.1", "ontokin.c273.python-route-authority/1",
                    "ontokin.c272.case-outcome/1", "ontokin.c272.accepted-state/1", "ontokin.c273.rebuild-record/1")


def _usage(c: _Check, u) -> None:
    if u is None:
        return
    c.keys(u, ("input", "cachedInput", "cacheCreationInput", "output", "reasoning"), "usage")
    for name, value in u.items():
        c.require(value is None or (type(value) is int and value >= 0), "REC_BODY", f"usage.{name} must be a count or null")
    if u["input"] is not None:
        for part in ("cachedInput", "cacheCreationInput"):
            c.require(u[part] is None or u[part] <= u["input"], "REC_USAGE", f"usage.{part} is a part of input, never above it")
    if u["output"] is not None and u["reasoning"] is not None:
        c.require(u["reasoning"] <= u["output"], "REC_USAGE", "usage.reasoning is a part of output, never above it")


def _counters(c: _Check, value, where) -> None:
    c.keys(value, ("tokens", "outputTokens", "toolCalls", "submissions", "elapsedS"), where)
    for name in ("tokens", "outputTokens"):
        c.require(value[name] is None or (type(value[name]) is int and value[name] >= 0), "REC_BODY", f"{where}.{name}")
    c.integer(value["toolCalls"], f"{where}.toolCalls")
    c.integer(value["submissions"], f"{where}.submissions")
    c.number(value["elapsedS"], f"{where}.elapsedS")


def _blocks(c: _Check, blocks) -> None:
    c.require(type(blocks) is list, "REC_BODY", "blocks must be a list")
    ids = set()
    for block in blocks:
        c.require(type(block) is dict and block.get("type") in ("text", "tool_call"), "REC_BODY", "a block is text or tool_call")
        if block["type"] == "text":
            c.keys(block, ("type", "text"), "text block")
            c.text(block["text"], "text block", empty=True)
        else:
            c.keys(block, ("type", "id", "name", "arguments"), "tool_call block")
            c.text(block["id"], "tool_call id")
            c.text(block["name"], "tool_call name", empty=True)
            c.require(block["id"] not in ids, "REC_BODY", "a tool call id repeats in one response")
            ids.add(block["id"])


def _diagnostic(c: _Check, d, route: str) -> None:
    if d is None:
        return
    c.keys(d, ("code", "expectedDimension", "receivedDimension", "mechanism", "message"), "decision.diagnostic")
    c.require(d["code"] == "incompatible-dimension" and d["expectedDimension"] == "length" and d["receivedDimension"] == "mass",
              "REC_DIAGNOSTIC", "decision.diagnostic is C255's incompatible-dimension form only")
    c.require(d["mechanism"] == MECHANISM[route], "REC_MECHANISM",
              f"a candidate's diagnostic names only the route's own mechanism {MECHANISM[route]!r}, never {d['mechanism']!r}")
    c.text(d["message"], "decision.diagnostic.message")


# -- the record ---------------------------------------------------------------------------------
class Record(dict):
    """A loaded record: a dict with the entries and what the checks derived, plus byte access."""

    def blob(self, digest: str) -> bytes:
        return blob(self, digest)


def blob(record: dict, digest: str) -> bytes:
    """The bytes in ``bytes/`` named by a digest, verified again."""
    if type(digest) is not str or HEX64.fullmatch(digest) is None:
        raise RecordFault("REC_BYTES", f"not a digest: {digest!r}")
    path = Path(record["bytesDir"]) / digest
    if path.is_symlink() or not path.is_file():
        raise RecordFault("REC_BYTES", f"bytes/{digest} is missing")
    raw = path.read_bytes()
    if sha256(raw) != digest:
        raise RecordFault("REC_BYTES", f"bytes/{digest} does not have that SHA-256")
    return raw


def _scripted(attempt_dir: Path) -> str | None:
    """A reason when the directory holds a record of C272's or C273's scripted format."""
    for candidate in (attempt_dir, attempt_dir / "record"):
        authority = candidate / "authority.json"
        if authority.is_file():
            try:
                schema = json.loads(authority.read_text(encoding="utf-8")).get("schema")
            except (ValueError, OSError, AttributeError):
                schema = None
            return f"a scripted accepted-state record ({schema or 'unknown schema'})"
        if (candidate / "exchanges.jsonl").is_file() or (candidate / "outcome.json").is_file():
            return "a scripted exchange record (exchanges.jsonl / outcome.json)"
    return None


def load_record(attempt_dir: Path) -> dict:
    """Read and check one attempt record; raise ``RecordFault`` on any violation of appendix A."""
    attempt_dir = Path(attempt_dir)
    log = attempt_dir / "attempt.jsonl"
    if not log.is_file():
        reason = _scripted(attempt_dir)
        if reason:
            raise RecordFault("SCRIPTED_RECORD", f"{reason} is not a trial record")
        raise RecordFault("REC_FILES", "attempt.jsonl is missing")
    if log.is_symlink():
        raise RecordFault("REC_FILES", "attempt.jsonl is a link")
    bytes_dir = attempt_dir / "bytes"
    if bytes_dir.is_symlink() or not bytes_dir.is_dir():
        raise RecordFault("REC_FILES", "bytes/ is missing")
    raw = log.read_bytes()
    if not raw:
        raise RecordFault("REC_LINE", "the record is empty")
    if not raw.endswith(b"\n"):
        raise RecordFault("REC_LINE", "the last line is not complete (no newline)")
    lines = raw[:-1].split(b"\n")
    record = Record(schema=SCHEMA, bytesDir=str(bytes_dir), entries=[], lineDigests=[])
    previous = EMPTY_SHA256
    last_time = None
    for index, line in enumerate(lines):
        seq = index + 1
        if not line:
            raise RecordFault("REC_LINE", "an empty line", seq)
        obj = parse_json(line)
        if type(obj) is not dict:
            raise RecordFault("REC_LINE", "a line is not a JSON object", seq)
        if index == 0 and ({"direction", "case"} <= set(obj) or {"sequence", "time_unix"} <= set(obj)):
            raise RecordFault("SCRIPTED_RECORD", "the lines are C273's or C272's exchange log, not a trial record", seq)
        if set(obj) != {"seq", "time_utc", "kind", "body", "prev"}:
            raise RecordFault("REC_FIELDS", f"a line has {sorted(obj)}", seq)
        if canonical(obj) != line:
            raise RecordFault("REC_CANONICAL", "the line is not in the canonical form of A.2", seq)
        if type(obj["seq"]) is not int or obj["seq"] != seq:
            raise RecordFault("REC_SEQ", f"seq {obj['seq']!r} where {seq} was due", seq)
        if obj["prev"] != previous:
            raise RecordFault("REC_CHAIN", "prev is not the SHA-256 of the previous line: an earlier entry was changed or removed", seq)
        check = _Check(seq, str(obj["kind"]))
        check.time(obj["time_utc"], "time_utc")
        if last_time is not None and obj["time_utc"] < last_time:
            raise RecordFault("REC_TIME", "time goes back", seq)
        last_time = obj["time_utc"]
        if obj["kind"] not in KINDS:
            raise RecordFault("REC_KIND", f"unknown kind {obj['kind']!r}", seq)
        if type(obj["body"]) is not dict:
            raise RecordFault("REC_BODY", "body must be an object", seq)
        record["entries"].append(obj)
        previous = sha256(line)
        record["lineDigests"].append(previous)
    record["headSha256"] = previous
    _walk(record)
    return record


def _need(record: dict, digest: str, seq: int, where: str, size: int | None = None) -> None:
    try:
        raw = blob(record, digest)
    except RecordFault as error:
        raise RecordFault(error.code, f"{where}: {error.detail}", seq) from None
    if size is not None and len(raw) != size:
        raise RecordFault("REC_BYTES", f"{where}: bytes/{digest} has {len(raw)} bytes, the entry says {size}", seq)


def _walk(record: dict) -> None:
    """The order and content of the entries, the byte references and the recomputed counters."""
    entries = record["entries"]
    first = entries[0]
    if first["kind"] != "attempt-start":
        if first["body"].get("schema") in SCRIPTED_SCHEMAS:
            raise RecordFault("SCRIPTED_RECORD", "a scripted record, not a trial record", 1)
        raise RecordFault("REC_ORDER", "the first entry is not attempt-start", 1)
    _attempt_start(_Check(1, "attempt-start"), first["body"])
    start = first["body"]
    route, case = start["attemptId"]["routeId"], start["attemptId"]["caseId"]
    limits = start["limits"]
    tools = ROUTE_TOOLS[route]
    record.update(start=start, route=route, case=case, opaqueId=start["opaqueId"], limits=limits)
    for name, digest in {**start["start"]["files"], **start["start"]["artifacts"]}.items():
        _need(record, digest, 1, f"start {name}")

    state = {"call": 0, "open_request": None, "response": None, "tool_calls": [], "pending": {}, "tool_number": 0,
             "submission_number": 0, "tokens": 0, "output": 0, "tokens_missing": False, "output_missing": False,
             "elapsed": 0.0, "limit_refused": False, "response_calls": [], "response_next": 0, "missing_at": None,
             "current": start["start"]["acceptedRevision"], "current_files": start["start"]["files"],
             "current_artifacts": start["start"]["artifacts"], "awaiting_accept": None, "terminal": None,
             "submissions": [], "candidates": [], "accepted": [], "refusals": [], "limits": [], "incidents": [],
             "interruptions": [], "reconciliations": [], "responses": [], "requests": [], "results": {},
             "finalization": [], "chain_head": None, "submission_calls": [], "last_tool_seq": None}
    record["chainState"] = []
    for entry in entries[1:]:
        seq, kind, body = entry["seq"], entry["kind"], entry["body"]
        c = _Check(seq, kind)
        if kind == "attempt-start":
            c.fail("REC_ORDER", "a second attempt-start")
        if state["chain_head"] is not None:
            c.fail("REC_ORDER", "an entry after chain-head")
        if state["terminal"] is not None and kind != "finalization":
            c.fail("REC_ORDER", "only finalization entries follow the terminal entry")
        if kind != "accepted" and state["awaiting_accept"] is not None:
            c.fail("REC_CHAIN_STATE", "an accepted decision is not followed by its accepted entry")
        handler = HANDLERS[kind]
        handler(record, state, c, entry)
    if state["terminal"] is None:
        raise RecordFault("REC_TERMINAL", "no terminal entry: an unfinished attempt fails the checks")
    if state["chain_head"] is None:
        raise RecordFault("REC_FINALIZATION", "no chain-head entry closes the record")
    record.update(
        requests=state["requests"], responses=state["responses"], toolCalls=state["tool_calls"], results=state["results"],
        candidates=state["candidates"], accepted=state["accepted"], refusals=state["refusals"], limitEntries=state["limits"],
        incidents=state["incidents"], interruptions=state["interruptions"], reconciliations=state["reconciliations"],
        terminal=state["terminal"]["body"], terminalSeq=state["terminal"]["seq"], finalization=state["finalization"],
        recomputed={"tokens": None if state["tokens_missing"] else state["tokens"],
                    "outputTokens": None if state["output_missing"] else state["output"],
                    "toolCalls": state["tool_number"], "submissions": state["submission_number"],
                    "tokensMissing": state["tokens_missing"], "elapsedS": state["terminal"]["body"]["elapsedS"]})


def _model_request(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("call", "requestSha256", "requestBytes", "messagesSha256", "maxOutputTokens", "timeoutS"), "body")
    c.require(state["open_request"] is None, "REC_ORDER", "a model request before the previous request's response")
    c.require(type(b["call"]) is int and b["call"] == state["call"] + 1, "REC_ORDER", "model calls count from 1 without a gap")
    c.digest(b["requestSha256"], "requestSha256")
    c.integer(b["requestBytes"], "requestBytes")
    _need(record, b["requestSha256"], entry["seq"], "model request", b["requestBytes"])
    c.digest(b["messagesSha256"], "messagesSha256")
    c.integer(b["maxOutputTokens"], "maxOutputTokens")
    c.number(b["timeoutS"], "timeoutS")
    c.require(b["timeoutS"] > 0, "REC_BODY", "timeoutS must be positive")
    if not state["output_missing"]:
        c.require(b["maxOutputTokens"] <= record["limits"]["outputTokensPerAttempt"] - state["output"], "REC_LIMIT",
                  "the output allowed in one call exceeds the remaining output budget")
    state["call"] = b["call"]
    state["open_request"] = entry
    state["requests"].append(entry)


def _model_response(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("call", "responseSha256", "status", "stopReason", "modelIdentity", "servingFingerprint", "usageRaw", "usage",
               "blocks", "counters", "incident"), "body")
    c.require(state["open_request"] is not None and b["call"] == state["open_request"]["body"]["call"], "REC_ORDER",
              "a model response answers the open request of the same call")
    c.require(b["responseSha256"] is None or (type(b["responseSha256"]) is str and HEX64.fullmatch(b["responseSha256"])),
              "REC_BODY", "responseSha256 must be a digest or null")
    if b["responseSha256"] is not None:
        _need(record, b["responseSha256"], entry["seq"], "model response")
    c.require(b["status"] in ("ok", "incident"), "REC_BODY", "status must be ok or incident")
    c.maybe_text(b["stopReason"], "stopReason")
    c.maybe_text(b["modelIdentity"], "modelIdentity")
    c.maybe_text(b["servingFingerprint"], "servingFingerprint")
    _usage(c, b["usage"])
    _blocks(c, b["blocks"])
    _counters(c, b["counters"], "counters")
    if b["status"] == "incident":
        c.keys(b["incident"], ("kind", "detail"), "incident")
        c.require(b["incident"]["kind"] in INCIDENTS, "REC_BODY", "incident.kind")
    else:
        c.require(b["incident"] is None, "REC_BODY", "incident must be null when status is ok")
    usage = b["usage"]
    if usage is None or usage["input"] is None or usage["output"] is None:
        if not state["tokens_missing"]:
            state["missing_at"] = entry
        state["tokens_missing"] = True
    else:
        state["tokens"] += usage["input"] + usage["output"]
    if usage is None or usage["output"] is None:
        state["output_missing"] = True
    elif not state["output_missing"]:
        state["output"] += usage["output"]
    counters = b["counters"]
    c.require(counters["tokens"] == (None if state["tokens_missing"] else state["tokens"]), "REC_COUNTERS",
              f"counters.tokens {counters['tokens']} is not the sum of input and output over the calls "
              f"({'missing' if state['tokens_missing'] else state['tokens']})")
    c.require(counters["outputTokens"] == (None if state["output_missing"] else state["output"]), "REC_COUNTERS",
              "counters.outputTokens is not the sum of output over the calls")
    c.require(counters["toolCalls"] == state["tool_number"], "REC_COUNTERS", "counters.toolCalls is not the number of tool calls so far")
    c.require(counters["submissions"] == state["submission_number"], "REC_COUNTERS", "counters.submissions is not the number of submissions so far")
    c.require(counters["elapsedS"] >= state["elapsed"], "REC_COUNTERS", "counters.elapsedS goes back")
    state["elapsed"] = counters["elapsedS"]
    state["open_request"] = None
    state["response"] = entry
    state["response_calls"] = [blk for blk in b["blocks"] if blk["type"] == "tool_call"]
    state["response_next"] = 0
    state["responses"].append(entry)


def _tool_call(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("call", "toolCallId", "name", "arguments", "kind", "toolCallNumber", "submissionNumber", "executed", "notExecutedReason"), "body")
    c.require(state["open_request"] is None and state["response"] is not None and b["call"] == state["response"]["body"]["call"],
              "REC_ORDER", "a tool call belongs to the latest model response")
    c.require(not state["pending"], "REC_ORDER", "a tool call before the previous tool call's result")
    calls = state["response_calls"]
    c.require(state["response_next"] < len(calls), "REC_ORDER", "more tool-call entries than the response requested")
    block = calls[state["response_next"]]
    c.require(b["toolCallId"] == block["id"] and b["name"] == block["name"] and b["arguments"] == block["arguments"],
              "REC_TOOL_CALL", "the tool call is not the model's call exactly as requested, in its order")
    state["response_next"] += 1
    expected_kind = ROUTE_TOOLS[record["route"]].get(b["name"], "unknown")
    c.require(b["kind"] == expected_kind, "REC_TOOL_CALL", f"tool {b['name']!r} has kind {expected_kind!r}, not {b['kind']!r}")
    c.require(type(b["toolCallNumber"]) is int and b["toolCallNumber"] == state["tool_number"] + 1, "REC_COUNTERS",
              "toolCallNumber counts every requested call from 1")
    state["tool_number"] += 1
    if b["kind"] == "submission":
        c.require(type(b["submissionNumber"]) is int and b["submissionNumber"] == state["submission_number"] + 1, "REC_COUNTERS",
                  "submissionNumber counts every submission from 1")
        state["submission_number"] += 1
        state["submission_calls"].append(entry)
    else:
        c.require(b["submissionNumber"] is None, "REC_BODY", "submissionNumber is null for a call that is no submission")
    c.boolean(b["executed"], "executed")
    if b["executed"]:
        c.require(b["notExecutedReason"] is None, "REC_BODY", "an executed call has no notExecutedReason")
        c.require(not state.get("limit_refused"), "REC_LIMIT", "a call is executed after a limit refused an earlier one")
        if b["kind"] == "submission":
            c.require(b["submissionNumber"] <= record["limits"]["candidateSubmissionsPerAttempt"], "REC_LIMIT",
                      "a submission beyond candidateSubmissionsPerAttempt was executed")
        c.require(b["toolCallNumber"] <= record["limits"]["toolCallsPerAttempt"], "REC_LIMIT", "a tool call beyond toolCallsPerAttempt was executed")
        limit = record["limits"]["inputPlusOutputTokensPerAttempt"]
        c.require(state["tokens_missing"] is False, "REC_LIMIT", "a tool call was executed while usage was missing")
        c.require(state["tokens"] <= limit, "REC_LIMIT", "a tool call of a response above the token limit was executed")
        c.require(state["output"] <= record["limits"]["outputTokensPerAttempt"], "REC_LIMIT",
                  "a tool call of a response above the output limit was executed")
        state["pending"] = {b["toolCallId"]: entry}
    else:
        reason = b["notExecutedReason"]
        c.require(reason == "after-limit" or (type(reason) is str and reason.startswith("limit:") and reason[6:] in LIMITS),
                  "REC_BODY", "notExecutedReason is limit:NAME or after-limit")
        if reason == "after-limit":
            c.require(state.get("limit_refused"), "REC_LIMIT", "after-limit without an earlier refused call")
        state["limit_refused"] = True
    state["tool_calls"].append(entry)
    state["last_tool_seq"] = entry["seq"]


def _shortened_ok(c, text: str, raw: bytes, total: int) -> None:
    match = SHORTENED.search(text)
    c.require(match is not None, "REC_SHORTENING", "a shortened response ends with the runner's marker line")
    shown, of = int(match.group(1)), int(match.group(2))
    c.require(of == total, "REC_SHORTENING", "the marker names the unshortened size")
    head = text[:match.start()].encode("utf-8")
    c.require(len(head) == shown and shown <= SHORTENED_WITHIN and raw.startswith(head), "REC_SHORTENING",
              "the shortened response is the first bytes of the unshortened one, within 11,800 bytes")
    c.require(shown >= len(raw[:SHORTENED_WITHIN].decode("utf-8", errors="ignore").encode("utf-8")), "REC_SHORTENING",
              "the response is cut at the last complete UTF-8 character within 11,800 bytes")


def _tool_result(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("toolCallId", "text", "isError", "unshortenedSha256", "unshortenedBytes", "shortened", "startedUtc", "finishedUtc",
               "durationS", "timedOut", "routeExchanges"), "body")
    c.require(b["toolCallId"] in state["pending"], "REC_ORDER", "a tool result without its executed tool call")
    call = state["pending"].pop(b["toolCallId"])
    c.text(b["text"], "text", empty=True)
    c.boolean(b["isError"], "isError")
    c.digest(b["unshortenedSha256"], "unshortenedSha256")
    c.integer(b["unshortenedBytes"], "unshortenedBytes")
    _need(record, b["unshortenedSha256"], entry["seq"], "unshortened tool output", b["unshortenedBytes"])
    c.boolean(b["shortened"], "shortened")
    text = b["text"].encode("utf-8")
    c.require(len(text) <= MAX_RESPONSE_BYTES, "REC_SHORTENING", "a tool response is above 12,000 bytes")
    raw = blob(record, b["unshortenedSha256"])
    if b["shortened"]:
        c.require(len(raw) > MAX_RESPONSE_BYTES, "REC_SHORTENING", "only a response above 12,000 bytes is shortened")
        _shortened_ok(c, b["text"], raw, len(raw))
    else:
        c.require(text == raw, "REC_SHORTENING", "the text sent back is not the unshortened output")
    c.time(b["startedUtc"], "startedUtc")
    c.time(b["finishedUtc"], "finishedUtc")
    c.require(b["startedUtc"] <= b["finishedUtc"], "REC_TIME", "a tool call ends before it starts")
    c.number(b["durationS"], "durationS")
    c.boolean(b["timedOut"], "timedOut")
    c.require(b["timedOut"] or b["durationS"] <= record["limits"]["toolWallSecondsPerCall"], "REC_LIMIT",
              "a tool call ran beyond toolWallSecondsPerCall without being ended")
    c.require(type(b["routeExchanges"]) is list, "REC_BODY", "routeExchanges must be a list")
    for x in b["routeExchanges"]:
        c.keys(x, ("operation", "requestSha256", "responseSha256", "status"), "route exchange")
        c.text(x["operation"], "route exchange operation")
        c.digest(x["requestSha256"], "route exchange requestSha256")
        _need(record, x["requestSha256"], entry["seq"], "route request")
        if x["responseSha256"] is not None:
            c.digest(x["responseSha256"], "route exchange responseSha256")
            _need(record, x["responseSha256"], entry["seq"], "route response")
        c.require(x["status"] is None or type(x["status"]) is str, "REC_BODY", "route exchange status")
    state["results"][b["toolCallId"]] = {"call": call, "result": entry}


def _candidate(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("toolCallId", "submissionNumber", "candidateId", "parentAcceptedRevision", "files", "derivedFrom", "decision"), "body")
    submission = next((t for t in state["submission_calls"] if t["body"]["toolCallId"] == b["toolCallId"]), None)
    c.require(submission is not None and submission["body"]["executed"], "REC_ORDER", "a candidate without its executed submission call")
    c.require(submission["seq"] == state["last_tool_seq"], "REC_ORDER", "a candidate entry follows its own submission call")
    c.require(all(x["body"]["toolCallId"] != b["toolCallId"] for x in state["candidates"]), "REC_ORDER", "two candidates for one submission")
    c.require(b["submissionNumber"] == submission["body"]["submissionNumber"], "REC_BODY", "submissionNumber is the call's")
    c.maybe_text(b["candidateId"], "candidateId")
    c.file_map(b["files"], "files")
    c.require((b["candidateId"] is None) == (b["files"] == {}), "REC_BODY", "files are empty exactly when no candidate was formed")
    for name, digest in b["files"].items():
        _need(record, digest, entry["seq"], f"candidate file {name}")
    _revision(c, record["route"], b["parentAcceptedRevision"], "parentAcceptedRevision")
    c.require(type(b["derivedFrom"]) is list and all(type(x) is int for x in b["derivedFrom"]), "REC_BODY", "derivedFrom lists seq numbers")
    tool_seqs = {t["seq"]: t for t in state["tool_calls"]}
    c.require(all(x in tool_seqs for x in b["derivedFrom"]), "REC_BODY", "derivedFrom names tool-call entries only")
    c.require(submission["seq"] in b["derivedFrom"], "REC_BODY", "derivedFrom includes the submission call")
    d = b["decision"]
    c.keys(d, ("status", "reason", "acceptedRevisionAfter", "routeDiagnostic", "diagnostic", "decidedBy"), "decision")
    c.require(d["status"] in ("accepted", "rejected", "unknown"), "REC_BODY", "decision.status")
    c.require(d["reason"] in REASONS, "REC_BODY", "decision.reason")
    consistent = {"route-accepted": ("accepted",), "route-refused": ("rejected",), "build-failed": ("rejected",),
                  "stale-parent": ("rejected",), "no-candidate": ("rejected",),
                  "outcome-unknown": ("accepted", "rejected", "unknown")}[d["reason"]]
    c.require(d["status"] in consistent, "REC_BODY", f"status {d['status']} with reason {d['reason']}")
    c.require(d["reason"] != "no-candidate" or b["candidateId"] is None, "REC_BODY", "reason no-candidate names no candidate")
    _revision(c, record["route"], d["acceptedRevisionAfter"], "decision.acceptedRevisionAfter")
    c.maybe_text(d["routeDiagnostic"], "decision.routeDiagnostic")
    _diagnostic(c, d["diagnostic"], record["route"])
    c.require(d["diagnostic"] is None or d["reason"] == "route-refused", "REC_MECHANISM",
              "a dimension diagnostic is filled only when the route's own check refused the candidate")
    if d["status"] == "accepted":
        c.require(b["candidateId"] is not None, "REC_BODY", "an accepted decision names its candidate")
        c.require(d["acceptedRevisionAfter"] != b["parentAcceptedRevision"], "REC_CHAIN_STATE", "an accepted decision makes a new accepted revision")
        state["awaiting_accept"] = entry
    else:
        c.require(d["status"] == "unknown" or d["acceptedRevisionAfter"] == state["current"], "REC_CHAIN_STATE",
                  "a rejected decision leaves the accepted revision as it was")
    state["candidates"].append(entry)


def _accepted(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("acceptedRevision", "sourceRevision", "parent", "candidateId", "files", "artifacts"), "body")
    pending = state["awaiting_accept"]
    c.require(pending is not None, "REC_CHAIN_STATE", "an accepted state that followed no accepted decision")
    _revision(c, record["route"], b["acceptedRevision"], "acceptedRevision")
    c.require(type(b["sourceRevision"]) is str and PROGRAM_REVISION.fullmatch(b["sourceRevision"]) is not None, "REC_BODY", "sourceRevision")
    c.file_map(b["files"], "files", empty=False)
    c.file_map(b["artifacts"], "artifacts")
    for name, digest in {**b["files"], **b["artifacts"]}.items():
        _need(record, digest, entry["seq"], f"accepted {name}")
    d = pending["body"]
    c.require(b["acceptedRevision"] == d["decision"]["acceptedRevisionAfter"] and b["candidateId"] == d["candidateId"],
              "REC_CHAIN_STATE", "the accepted entry is not the accepted decision's revision and candidate")
    c.require(b["parent"] == state["current"], "REC_CHAIN_STATE", "the accepted revision did not replace the current one")
    c.require(b["files"] == d["files"], "REC_CHAIN_STATE", "the accepted files are not the accepted candidate's")
    if record["route"] == "ontokin":
        c.require(b["artifacts"] == {}, "REC_BODY", "[OntoKin] accepted artifacts are {}")
    else:
        c.require(set(b["artifacts"]) == {"assembly.glb"}, "REC_BODY", "[Blender] accepted artifacts are assembly.glb")
    state["awaiting_accept"] = None
    state["current"] = b["acceptedRevision"]
    state["current_files"], state["current_artifacts"] = b["files"], b["artifacts"]
    state["accepted"].append(entry)


def _refusal(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("toolCallId", "explanation", "beforeAnySubmission", "acceptedRevisionAtRefusal"), "body")
    call = next((t for t in state["tool_calls"] if t["body"]["toolCallId"] == b["toolCallId"]), None)
    c.require(call is not None and call["body"]["kind"] == "refusal" and call["body"]["executed"], "REC_ORDER",
              "a refusal without its executed refuse call")
    arguments = call["body"]["arguments"]
    c.require(type(arguments) is dict and b["explanation"] == arguments.get("explanation"), "REC_REFUSAL",
              "the explanation is not the thread's own words exactly as given")
    c.boolean(b["beforeAnySubmission"], "beforeAnySubmission")
    earlier = [t for t in state["submission_calls"] if t["seq"] < call["seq"]]
    c.require(b["beforeAnySubmission"] == (not earlier), "REC_REFUSAL", "beforeAnySubmission does not match the submissions before it")
    c.require(b["acceptedRevisionAtRefusal"] == state["current"], "REC_REFUSAL", "acceptedRevisionAtRefusal is not the current revision")
    state["refusals"].append(entry)


def _limit(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("limit", "value", "observed"), "body")
    c.require(b["limit"] in LIMITS, "REC_BODY", "limit is one of the six counted limits")
    c.require(b["value"] == record["limits"][b["limit"]], "REC_LIMIT", "the limit's value is not the one in force")
    c.require(b["observed"] is None or type(b["observed"]) in NUMBER, "REC_BODY", "observed")
    state["limits"].append(entry)


def _incident(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("kind", "detail", "evidence"), "body")
    c.require(b["kind"] in INCIDENTS, "REC_BODY", "incident kind")
    state["incidents"].append(entry)


def _interruption(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("point", "detail"), "body")
    c.require(b["point"] in POINTS, "REC_BODY", "interruption point")
    state["interruptions"].append(entry)


def _reconciliation(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("point", "found", "concluded", "acceptedRevision"), "body")
    c.require(b["point"] in POINTS, "REC_BODY", "reconciliation point")
    c.text(b["concluded"], "concluded")
    _revision(c, record["route"], b["acceptedRevision"], "acceptedRevision")
    state["reconciliations"].append(entry)


def _wall_timeout(record, state, b) -> bool:
    """Contract section 4 with section 6: a model call ended at the attempt's wall limit has no usage.

    The terminal cause ``limit`` with ``wallSecondsPerAttempt`` is allowed with a missing token
    total only when the first response without usage is the last response, has status
    ``incident`` with the kind ``provider_timeout``, was recorded at or after the wall limit
    (its ``counters.elapsedS`` at least the limit), and a ``limit`` entry of
    ``wallSecondsPerAttempt`` follows it. The total stays missing (CHECKS-CONTRACT.md, reading 12).
    """
    missing = state.get("missing_at")
    if b["cause"] != "limit" or b["limit"] != "wallSecondsPerAttempt" or missing is None:
        return False
    body = missing["body"]
    wall = record["limits"]["wallSecondsPerAttempt"]
    return (missing is state["responses"][-1] and body["status"] == "incident"
            and (body["incident"] or {}).get("kind") == "provider_timeout"
            and body["counters"]["elapsedS"] >= wall
            and any(x["seq"] > missing["seq"] and x["body"]["limit"] == "wallSecondsPerAttempt" for x in state["limits"]))


def _interrupted_call(record, state, b, terminal) -> bool:
    """Contract section 11: after the decision, before the thread received it, the attempt ends as interrupted.

    The thread is not told, so the call has no ``tool-result`` (its ``text`` is "exactly what was
    sent back"). A tool call without its result at the terminal entry is accepted only when the
    cause is ``interrupted``, it is the only pending call, and an ``interruption`` entry follows it
    before the terminal entry with no model request, model response or other tool call between
    the call and the interruption (CHECKS-CONTRACT.md, reading 13).
    """
    if b["cause"] != "interrupted" or len(state["pending"]) != 1:
        return False
    call = next(iter(state["pending"].values()))
    between = [e for e in record["entries"] if call["seq"] < e["seq"] < terminal["seq"]]
    for e in between:
        if e["kind"] == "interruption":
            return True
        if e["kind"] in ("model-request", "model-response", "tool-call"):
            return False
    return False


def _terminal(record, state, c, entry):
    b = entry["body"]
    c.keys(b, ("cause", "limit", "incidentKind", "startAcceptedRevision", "finalAcceptedRevision", "counters", "elapsedS",
               "firstSubmission", "submissions", "repairs"), "body")
    if state["pending"]:
        c.require(_interrupted_call(record, state, b, entry), "REC_ORDER", "the terminal entry leaves a tool call without its result")
    c.require(state["open_request"] is None or b["cause"] in ("incident", "crash", "interrupted", "limit"), "REC_ORDER",
              "a model request without its response ends the attempt only by an incident, a crash, an interruption or a limit")
    c.require(b["cause"] in CAUSES, "REC_BODY", "cause")
    if b["cause"] == "limit":
        c.require(b["limit"] in LIMITS and any(x["body"]["limit"] == b["limit"] for x in state["limits"]), "REC_TERMINAL",
                  "a terminal cause limit names a recorded limit")
    else:
        c.require(b["limit"] is None, "REC_BODY", "limit is null unless the cause is limit")
    if b["cause"] == "incident":
        c.require(b["incidentKind"] in INCIDENTS and any(x["body"]["kind"] == b["incidentKind"] for x in state["incidents"]),
                  "REC_TERMINAL", "a terminal cause incident names a recorded incident")
    else:
        c.require(b["incidentKind"] is None, "REC_BODY", "incidentKind is null unless the cause is incident")
    if b["cause"] == "refusal":
        c.require(bool(state["refusals"]), "REC_TERMINAL", "a terminal cause refusal follows a refusal entry")
    if b["cause"] == "interrupted":
        c.require(bool(state["interruptions"]), "REC_TERMINAL", "a terminal cause interrupted follows an interruption entry")
    if b["cause"] == "model_ended":
        last = state["responses"][-1] if state["responses"] else None
        c.require(last is not None and last["body"]["status"] == "ok"
                  and not any(blk["type"] == "tool_call" for blk in last["body"]["blocks"]), "REC_TERMINAL",
                  "model_ended follows a response that calls no tool")
    if state["tokens_missing"]:
        c.require(b["cause"] in ("incident", "crash", "interrupted") or _wall_timeout(record, state, b), "REC_TERMINAL",
                  "missing usage ends the attempt as an incident (usage_missing), a crash or an interruption, or as the wall "
                  "limit when the call without usage is a provider_timeout ended at that limit")
    c.require(b["startAcceptedRevision"] == record["start"]["start"]["acceptedRevision"], "REC_TERMINAL", "startAcceptedRevision")
    c.require(b["finalAcceptedRevision"] == state["current"], "REC_TERMINAL",
              "finalAcceptedRevision is not the last accepted decision's revision")
    _counters(c, b["counters"], "counters")
    c.require(b["counters"]["tokens"] == (None if state["tokens_missing"] else state["tokens"]), "REC_COUNTERS", "terminal counters.tokens")
    c.require(b["counters"]["outputTokens"] == (None if state["output_missing"] else state["output"]), "REC_COUNTERS",
              "terminal counters.outputTokens")
    c.require(b["counters"]["toolCalls"] == state["tool_number"], "REC_COUNTERS", "terminal counters.toolCalls")
    c.require(b["counters"]["submissions"] == state["submission_number"], "REC_COUNTERS", "terminal counters.submissions")
    c.number(b["elapsedS"], "elapsedS")
    c.require(b["elapsedS"] >= state["elapsed"] and b["counters"]["elapsedS"] == b["elapsedS"], "REC_COUNTERS", "elapsedS")
    c.require(b["submissions"] == state["submission_number"], "REC_COUNTERS", "terminal submissions")
    by_call = {x["body"]["toolCallId"]: x for x in state["candidates"]}
    repairs, previous = 0, None
    for call in state["submission_calls"]:
        if previous is not None and previous["body"]["decision"]["status"] == "rejected":
            repairs += 1
        previous = by_call.get(call["body"]["toolCallId"])
    c.require(b["repairs"] == repairs, "REC_COUNTERS", f"terminal repairs {b['repairs']} is not {repairs} (a submission after a rejected one)")
    first = state["candidates"][0]["body"] if state["candidates"] else None
    wanted = None if first is None else {"candidateId": first["candidateId"], "status": first["decision"]["status"]}
    c.require(b["firstSubmission"] == wanted, "REC_COUNTERS", "firstSubmission is not the first candidate's identity and status")
    missing = [t["body"]["toolCallId"] for t in state["submission_calls"] if t["body"]["executed"] and t["body"]["toolCallId"] not in by_call]
    c.require(not missing, "REC_ORDER", f"an executed submission without its candidate entry: {missing}")
    state["terminal"] = entry


def _finalization(record, state, c, entry):
    b = entry["body"]
    c.require(state["terminal"] is not None, "REC_ORDER", "a finalization entry before the terminal entry")
    c.require(b.get("step") in STEPS, "REC_BODY", "finalization step")
    step = b["step"]
    route = record["route"]
    if step == "delivery":
        c.keys(b, ("step", "acceptedRevision", "files", "artifacts"), "delivery")
        _revision(c, route, b["acceptedRevision"], "acceptedRevision")
        c.file_map(b["files"], "files", empty=False)
        c.file_map(b["artifacts"], "artifacts", empty=False)
        c.require(set(b["artifacts"]) == set(DELIVERED[route]), "REC_BODY", f"a delivery holds exactly {list(DELIVERED[route])}")
        for name, digest in {**b["files"], **b["artifacts"]}.items():
            _need(record, digest, entry["seq"], f"delivery {name}")
        known = {record["start"]["start"]["acceptedRevision"]: record["start"]["start"]["files"]}
        known.update({a["body"]["acceptedRevision"]: a["body"]["files"] for a in state["accepted"]})
        c.require(b["acceptedRevision"] in known and known[b["acceptedRevision"]] == b["files"], "REC_FINALIZATION",
                  "a delivery names an accepted revision of this attempt with its files")
        c.require(all(x["body"]["acceptedRevision"] != b["acceptedRevision"] for x in state["finalization"] if x["body"]["step"] == "delivery"),
                  "REC_FINALIZATION", "two deliveries of one accepted revision")
    elif step == "candidate-files":
        c.keys(b, ("step", "candidateId", "files"), "candidate-files")
        c.text(b["candidateId"], "candidateId")
        c.file_map(b["files"], "files", empty=False)
        for name, digest in b["files"].items():
            _need(record, digest, entry["seq"], f"candidate file {name}")
        formed = {x["body"]["candidateId"]: x["body"]["files"] for x in state["candidates"] if x["body"]["candidateId"]}
        c.require(b["candidateId"] in formed and formed[b["candidateId"]] == b["files"], "REC_FINALIZATION",
                  "candidate-files names a candidate of this attempt with its files")
    elif step == "rebuild":
        c.keys(b, ("step", "acceptedRevision", "rule", "status", "artifacts", "recordSha256"), "rebuild")
        _revision(c, route, b["acceptedRevision"], "acceptedRevision")
        c.text(b["rule"], "rule")
        c.text(b["status"], "status")
        c.file_map(b["artifacts"], "artifacts")
        for name, digest in b["artifacts"].items():
            _need(record, digest, entry["seq"], f"rebuilt {name}")
        c.digest(b["recordSha256"], "recordSha256")
        _need(record, b["recordSha256"], entry["seq"], "rebuild record")
    elif step == "incident":
        c.keys(b, ("step", "kind", "detail"), "incident")
        c.text(b["kind"], "kind")
    else:
        c.keys(b, ("step", "headSha256", "lines"), "chain-head")
        c.require(b["lines"] == entry["seq"] - 1 and b["headSha256"] == record["lineDigests"][entry["seq"] - 2], "REC_FINALIZATION",
                  "chain-head does not name the head of the chain before it")
        state["chain_head"] = entry
    state["finalization"].append(entry)


HANDLERS = {"model-request": _model_request, "model-response": _model_response, "tool-call": _tool_call,
            "tool-result": _tool_result, "candidate": _candidate, "accepted": _accepted, "refusal": _refusal,
            "limit": _limit, "incident": _incident, "interruption": _interruption, "reconciliation": _reconciliation,
            "terminal": _terminal, "finalization": _finalization}


# -- record-level parts of the judgment ---------------------------------------------------------
def chain(record: dict) -> dict:
    """Contract sections 10 and 11: the decisions and accepted states form one chain from the start.

    ``load_record`` already refuses an accepted entry that follows no accepted decision and an
    accepted revision that does not replace the current one. This adds what belongs to the
    judgment: every candidate's parent was the current accepted revision when it was decided
    (a stale parent must have been rejected as stale), an unknown outcome was reconciled, and
    the accepted revisions in order.
    """
    current = record["start"]["start"]["acceptedRevision"]
    revisions = [current]
    faults = []
    accepted = {a["body"]["candidateId"]: a for a in record["accepted"]}
    reconciled = {r["seq"] for r in record["reconciliations"]}
    for entry in record["candidates"]:
        b, d = entry["body"], entry["body"]["decision"]
        if d["reason"] == "stale-parent":
            if b["parentAcceptedRevision"] == current:
                faults.append({"seq": entry["seq"], "code": "CHAIN_STALE", "detail": "rejected as stale although its parent was current"})
        elif b["parentAcceptedRevision"] != current and d["status"] != "unknown":
            faults.append({"seq": entry["seq"], "code": "CHAIN_PARENT",
                           "detail": f"decided with parent {b['parentAcceptedRevision']} while {current} was current"})
        if d["reason"] == "outcome-unknown" and not any(s > entry["seq"] for s in reconciled) \
                and not any(r["seq"] < entry["seq"] for r in record["reconciliations"]):
            faults.append({"seq": entry["seq"], "code": "CHAIN_UNRECONCILED", "detail": "an unknown outcome without a reconciliation entry"})
        if d["status"] == "accepted":
            current = accepted[b["candidateId"]]["body"]["acceptedRevision"]
            revisions.append(current)
    if current != record["terminal"]["finalAcceptedRevision"]:
        faults.append({"seq": record["terminalSeq"], "code": "CHAIN_FINAL", "detail": "the final accepted revision is not the chain's last"})
    return {"passed": not faults, "faults": faults, "acceptedRevisions": revisions,
            "rule": "each candidate's parent was the current accepted revision when it was decided; every accepted state followed a decision"}


def _replace_once(files: dict, path: str, old: str, new: str) -> tuple[dict, str | None]:
    if path not in files:
        return files, "no such file"
    text = files[path]
    try:
        decoded = text.decode("utf-8")
    except UnicodeDecodeError:
        return files, "not UTF-8"
    if not old or decoded.count(old) != 1:
        return files, "old_text does not occur exactly once"
    return dict(files, **{path: decoded.replace(old, new, 1).encode("utf-8")}), None


def _apply_patches(files: dict, patches, module_changes) -> tuple[dict | None, str]:
    """[OntoKin] Apply an edit's exact byte patches to the parent's files; None when not re-derivable."""
    if module_changes not in (None, [], {}):
        return None, "module_changes are not re-derived by the checks"
    if type(patches) is not list or not patches:
        return None, "no patches"
    by_source = {}
    for patch in patches:
        if type(patch) is not dict:
            return None, "a patch is not an object"
        source = patch.get("source_id")
        name = "main.ok" if source == "entry" else (source if source in files else None)
        if name is None:
            return None, f"patch source {source!r} is not a file of the program"
        by_source.setdefault(name, []).append(patch)
    out = dict(files)
    for name, group in by_source.items():
        raw = out[name]
        for patch in sorted(group, key=lambda p: p.get("start_byte", -1), reverse=True):
            a, b = patch.get("start_byte"), patch.get("end_byte")
            if type(a) is not int or type(b) is not int or not 0 <= a <= b <= len(raw):
                return None, "a patch range is outside its file"
            if raw[a:b] != str(patch.get("expected_text", "")).encode("utf-8"):
                return None, "a patch's expected_text is not at its range"
            raw = raw[:a] + str(patch.get("replacement", "")).encode("utf-8") + raw[b:]
        out[name] = raw
    return out, "the edit's patches applied to the parent's files"


def derivations(record: dict) -> dict:
    """REQ-017: the bytes of each formed candidate derived again from the recorded tool calls alone.

    [Blender] every successful ``edit_file`` since the start is replayed on the starting files;
    at each submission the working copy must equal the candidate by SHA-256, and ``derivedFrom``
    must name exactly those calls and the submission. [OntoKin] the ``edit`` call's patches are
    applied to the parent accepted revision's files; module changes are reported as not
    re-derived. A difference is a fault.
    """
    rows, faults = [], []
    blobs = lambda m: {p: blob(record, d) for p, d in m.items()}
    results = record["results"]
    if record["route"] == "blender_python":
        working = blobs(record["start"]["start"]["files"])
        edits = []
        for call in record["toolCalls"]:
            b = call["body"]
            if not b["executed"]:
                continue
            if b["name"] == "edit_file" and type(b["arguments"]) is dict:
                args = b["arguments"]
                result = results.get(b["toolCallId"], {}).get("result")
                replayed, problem = _replace_once(working, args.get("path"), args.get("old_text"), args.get("new_text", ""))
                reported_error = result is not None and result["body"]["isError"]
                if problem is None and not reported_error:
                    working = replayed
                    edits.append(call["seq"])
                elif problem is None:
                    faults.append({"seq": call["seq"], "code": "DERIVATION", "detail": "an edit that applies was reported as an error"})
                elif not reported_error:
                    faults.append({"seq": call["seq"], "code": "DERIVATION", "detail": f"an edit reported as made does not apply: {problem}"})
            if b["kind"] == "submission":
                candidate = next((x for x in record["candidates"] if x["body"]["toolCallId"] == b["toolCallId"]), None)
                if candidate is None or candidate["body"]["candidateId"] is None:
                    continue
                staged = {p: sha256(v) for p, v in working.items()}
                equal = staged == candidate["body"]["files"]
                named = sorted(candidate["body"]["derivedFrom"]) == sorted(edits + [call["seq"]])
                rows.append({"candidateId": candidate["body"]["candidateId"], "rederived": True, "equal": equal, "derivedFromExact": named})
                if not equal:
                    faults.append({"seq": candidate["seq"], "code": "DERIVATION", "detail": "the staged files are not the replayed working copy"})
                if not named:
                    faults.append({"seq": candidate["seq"], "code": "DERIVATION", "detail": "derivedFrom does not name exactly the edits and the submission"})
    else:
        files_at = {record["start"]["start"]["acceptedRevision"]: record["start"]["start"]["files"]}
        files_at.update({a["body"]["acceptedRevision"]: a["body"]["files"] for a in record["accepted"]})
        for candidate in record["candidates"]:
            b = candidate["body"]
            if b["candidateId"] is None:
                continue
            call = next(t for t in record["toolCalls"] if t["body"]["toolCallId"] == b["toolCallId"])
            if b["derivedFrom"] != [call["seq"]]:
                faults.append({"seq": candidate["seq"], "code": "DERIVATION", "detail": "[OntoKin] derivedFrom is the edit call itself"})
            parent = files_at.get(b["parentAcceptedRevision"])
            args = call["body"]["arguments"] if type(call["body"]["arguments"]) is dict else {}
            if parent is None:
                rows.append({"candidateId": b["candidateId"], "rederived": False, "reason": "the parent is not an accepted revision of this attempt"})
                continue
            derived, how = _apply_patches(blobs(parent), args.get("patches"), args.get("module_changes"))
            if derived is None:
                rows.append({"candidateId": b["candidateId"], "rederived": False, "reason": how})
                continue
            equal = {p: sha256(v) for p, v in derived.items()} == b["files"]
            rows.append({"candidateId": b["candidateId"], "rederived": True, "equal": equal, "how": how})
            if not equal:
                faults.append({"seq": candidate["seq"], "code": "DERIVATION", "detail": "the candidate's files are not the parent with the edit's patches"})
        for accepted in record["accepted"]:
            files_at[accepted["body"]["acceptedRevision"]] = accepted["body"]["files"]
    return {"passed": not faults, "faults": faults, "candidates": rows}


def finalization(record: dict) -> dict:
    """The collector's entries by step: deliveries by accepted revision, candidate files, rebuilds, incidents."""
    out = {"deliveries": {}, "candidateFiles": {}, "rebuilds": {}, "incidents": []}
    for entry in record["finalization"]:
        b = entry["body"]
        if b["step"] == "delivery":
            out["deliveries"][b["acceptedRevision"]] = b
        elif b["step"] == "candidate-files":
            out["candidateFiles"][b["candidateId"]] = b
        elif b["step"] == "rebuild":
            out["rebuilds"].setdefault(b["acceptedRevision"], []).append(b)
        elif b["step"] == "incident":
            out["incidents"].append(b)
    return out
