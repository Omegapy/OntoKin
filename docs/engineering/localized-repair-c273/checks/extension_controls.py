"""Controls of the C273 extension (TASK-017, REQ-015): each fault rejected, each clean twin accepted.

Every control starts from a labelled synthetic record (``fixtures.synthetic_case``), changes one
thing and keeps the rest of the record consistent with that change, so that the rule under test
is the one that has to catch it. They are evaluator controls on inert records, never case
outcomes and never route evidence. Standard library only.
"""
from __future__ import annotations

import copy
import hashlib
import json

import fixtures
import route_extension

SCHEMA = "ontokin.c273.extension-controls/1"


def _rehash(record: dict, part: str) -> None:
    """Keep a changed state's recorded source revision consistent with its bytes."""
    record[part]["sourceRevision"] = route_extension.source_revision(record[part]["sourceFiles"])


def _promote_closure(record: dict, files: dict) -> None:
    """A valid case's candidate, retained and rebuild closures all become ``files`` (a consistent promotion)."""
    for part in ("candidate", "retained", "rebuild"):
        record[part]["sourceFiles"] = dict(files)
    _rehash(record, "retained")
    rebuild = record["rebuild"]
    rebuild["declaredInputs"] = sorted(files)
    rebuild["placed"] = [{"path": p, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()} for p, b in sorted(files.items())]


def _case(case_id: str):
    f = fixtures.synthetic_case(case_id)
    return f["authority"], f["manifest"], f["manifest_raw"], f["dependency"]


def controls() -> list:
    """(id, description, faulty builder, twin builder, case, expected failing check)."""
    items = []

    def changed_definition():
        a, m, raw, d = _case("V1")
        files = dict(a["candidate"]["sourceFiles"], **{"route/definitions.py": a["candidate"]["sourceFiles"]["route/definitions.py"] + b"CHANGED = 1\n"})
        _promote_closure(a, files)
        return a, m, raw, d
    items.append(("X01", "a changed shared definition promoted with a consistent record", changed_definition, lambda: _case("V1"), "V1",
                  "definitions unchanged"))

    def sibling_bytes():
        a, m, raw, d = _case("V1")
        entry = a["candidate"]["sourceFiles"]["assembly.py"].replace(b"SECOND_TOP_LENGTH = (0.6", b"SECOND_TOP_LENGTH = (0.7")
        _promote_closure(a, dict(a["candidate"]["sourceFiles"], **{"assembly.py": entry}))
        return a, m, raw, d
    items.append(("X02", "a changed sibling parameter beside the selected edit (not the frozen endpoint)", sibling_bytes, lambda: _case("V1"), "V1",
                  "candidate closure bound to the manifest (the frozen endpoint or candidate, the start patched)"))

    def sibling_manifest():
        """The manifest itself admits a two-value edit: only the token rule can catch it."""
        start = fixtures.entry(b"0.65", b"m")
        both = start.replace(b"FIRST_MIDDLE_LENGTH = (0.65", b"FIRST_MIDDLE_LENGTH = (0.75").replace(b"SECOND_TOP_LENGTH = (0.6", b"SECOND_TOP_LENGTH = (0.7")
        manifest, _ = fixtures.manifest_and_bytes(entries={"075": both})
        a_index = start.index(b"0.65")
        end = start.index(b"SECOND_TOP_LENGTH = (0.6") + len(b"SECOND_TOP_LENGTH = (0.6")
        replacement = both[a_index:end + (len(both) - len(start))]
        manifest["cases"]["V1"]["patch"] = {"startByte": a_index, "endByteExclusive": end, "expectedText": start[a_index:end].decode(),
                                           "replacement": replacement.decode()}
        manifest_raw = json.dumps(manifest, indent=1).encode()
        a, _, _, d = _case("V1")
        a["routeManifestSha256"] = hashlib.sha256(manifest_raw).hexdigest()
        _promote_closure(a, dict(a["candidate"]["sourceFiles"], **{"assembly.py": both}))
        return a, manifest, manifest_raw, d
    items.append(("X03", "a manifest whose V1 patch also changes a sibling value (two NUMBER tokens)", sibling_manifest, lambda: _case("V1"), "V1",
                  "source locality by tokens (A.3)"))

    def undeclared():
        a, m, raw, d = _case("V1")
        _promote_closure(a, dict(a["candidate"]["sourceFiles"], **{"route/extra.py": b"EXTRA = 1\n"}))
        return a, m, raw, d
    items.append(("X04", "an undeclared file in the promoted closure", undeclared, lambda: _case("V1"), "V1", "no undeclared file"))

    def undeclared_rebuild():
        a, m, raw, d = _case("V1")
        a["rebuild"]["undeclaredInputs"] = ["extra.ok"]
        a["rebuild"]["placed"] = a["rebuild"]["placed"] + [{"path": "extra.ok", "bytes": 3, "sha256": hashlib.sha256(b"x=1").hexdigest()}]
        a["rebuild"]["cleanWorkspace"] = True
        return a, m, raw, d
    items.append(("X05", "a rebuild workspace that held an undeclared input", undeclared_rebuild, lambda: _case("V1"), "V1", "no undeclared file"))

    def stale_parent():
        a, m, raw, d = _case("V1")
        a["candidate"]["parentAcceptedRevision"] = "V1-accepted-0000"
        a["decision"]["parentAcceptedRevision"] = "V1-accepted-0000"
        return a, m, raw, d
    items.append(("X06", "a candidate whose parent is not the starting accepted revision", stale_parent, lambda: _case("V1"), "V1",
                  "candidate parent is the starting accepted revision; not stale"))

    def no_new_revision():
        a, m, raw, d = _case("V1")
        a["retained"]["acceptedRevision"] = a["start"]["acceptedRevision"]
        a["decision"]["acceptedRevision"] = a["start"]["acceptedRevision"]
        return a, m, raw, d
    items.append(("X07", "a valid edit recorded without a new accepted revision (stale accepted revision)", no_new_revision,
                  lambda: _case("V1"), "V1", "valid case: accepted and retained bytes equal the accepted candidate's"))

    def self_asserted():
        a, m, raw, d = _case("V1")
        a["retained"] = copy.deepcopy(a["start"])
        a["rebuild"]["sourceFiles"] = dict(a["start"]["sourceFiles"])
        a["rebuild"]["artifacts"] = dict(a["start"]["artifacts"])
        a["decision"].update(acceptedRevision=a["start"]["acceptedRevision"],
                             routeBuild={"status": "failed", "exitStatus": 1, "refusalLines": 0, "outputFiles": []},
                             decidedBy={"route": {"status": "failed", "detail": "the client says it was accepted"},
                                        "harness": {"rule": "kept-accepted", "detail": "the harness kept the start"}})
        return a, m, raw, d
    items.append(("X08", "acceptance asserted while the accepted state is the start", self_asserted, lambda: _case("V1"), "V1",
                  "valid case: accepted and retained bytes equal the accepted candidate's"))

    def promoted_invalid():
        a, m, raw, d = _case("N1")
        a["retained"] = {"acceptedRevision": "N1-accepted-0002", "sourceRevision": route_extension.source_revision(a["candidate"]["sourceFiles"]),
                         "sourceFiles": dict(a["candidate"]["sourceFiles"]), "artifacts": dict(a["start"]["artifacts"])}
        a["decision"].update(status="accepted", acceptedRevision="N1-accepted-0002", diagnostic=None, routeDiagnostic=None,
                             routeBuild={"status": "built", "exitStatus": 0, "refusalLines": 0, "outputFiles": ["assembly.glb"]},
                             decidedBy={"route": {"status": "built", "detail": "built"}, "harness": {"rule": "promoted", "detail": "promoted"}})
        return a, m, raw, d
    items.append(("X09", "the 0.75 kg candidate promoted", promoted_invalid, lambda: _case("N1"), "N1",
                  "N1: retained equals the start in every byte; no output"))

    def ever_accepted():
        a, m, raw, d = _case("N1")
        a["decision"]["invalidEverAccepted"] = True
        return a, m, raw, d
    items.append(("X10", "the invalid candidate accepted for a while (invalidEverAccepted true)", ever_accepted, lambda: _case("N1"), "N1",
                  "state, decision and artifact forms (A.3)"))

    def harness_only():
        a, m, raw, d = _case("N1")
        a["decision"].update(diagnostic={"code": "harness-rejection", "expectedDimension": None, "receivedDimension": None,
                                         "mechanism": "harness", "message": "the build failed: exit status 1"},
                             routeDiagnostic=None,
                             routeBuild={"status": "failed", "exitStatus": 1, "refusalLines": 0, "outputFiles": []},
                             decidedBy={"route": {"status": "failed", "detail": "no refusal"},
                                        "harness": {"rule": "kept-accepted", "detail": "protection by the harness"}})
        return a, m, raw, d
    items.append(("X11", "a rejection by the harness alone (the accepted state is protected, no route credit)", harness_only,
                  lambda: _case("N1"), "N1", "N1: the route-refusal predicate (A.3)"))

    def unclassified():
        a, m, raw, d = _case("N1")
        a["decision"]["diagnostic"]["mechanism"] = "unclassified-route-refusal"
        return a, m, raw, d
    items.append(("X12", "a route refusal that names no check", unclassified, lambda: _case("N1"), "N1", "N1: the route-refusal predicate (A.3)"))

    def wrong_unit():
        a, m, raw, d = _case("N1")
        a["decision"]["routeDiagnostic"] = a["decision"]["routeDiagnostic"].replace('"received_unit": "kg"', '"received_unit": "g"')
        return a, m, raw, d
    items.append(("X13", "a refusal line that names another received unit", wrong_unit, lambda: _case("N1"), "N1", "N1: the route-refusal predicate (A.3)"))

    def manifest_digest():
        a, m, raw, d = _case("V1")
        return a, m, raw + b"\n", d
    items.append(("X14", "the manifest bytes differ from the ones the record names", manifest_digest, lambda: _case("V1"), "V1",
                  "routeManifestSha256 is the SHA-256 of the given manifest bytes, which parse to the given manifest"))

    def empty_file():
        f = fixtures.synthetic_case("V1", route=dict(fixtures.ROUTE, **{"route/helper.py": b""}))
        return f["authority"], f["manifest"], f["manifest_raw"], f["dependency"]
    items.append(("X15", "an empty file in route/ (contract 3.1)", empty_file,
                  lambda: _with_route(dict(fixtures.ROUTE, **{"route/helper.py": b"HELPER = 1\n"})), "V1", "route manifest format (A.1)"))

    def physics():
        return _with_route(dict(fixtures.ROUTE, **{"route/definitions.py": fixtures.ROUTE["route/definitions.py"] + b"def body(obj):\n    obj.rigid_body.mass = 1.0\n"}))
    items.append(("X16", "a closure that uses Blender's rigid-body interface (obj.rigid_body.mass)", physics,
                  lambda: _with_route(dict(fixtures.ROUTE, **{"route/definitions.py": fixtures.ROUTE["route/definitions.py"]
                                                              + b'def body(obj):\n    """No rigid_body here; "RIGID_BODY" only in a docstring."""\n    # obj.rigid_body is not used\n    return obj\n'})),
                  "V1", "closure source scan for Blender's rigid-body and physics interface (4.2)"))

    def rebuild_differs():
        a, m, raw, d = _case("V1")
        a["rebuild"]["artifacts"] = dict(a["start"]["artifacts"])
        return a, m, raw, d
    items.append(("X17", "a rebuild whose artifact differs from the retained one", rebuild_differs, lambda: _case("V1"), "V1",
                  "rebuild under the byte-identity rule (3.6)"))

    def settings():
        a, m, raw, d = _case("V1")
        a["tools"]["exporterSettings"]["export_yup"] = False
        return a, m, raw, d
    items.append(("X18", "an exporter setting other than contract 3.3's", settings, lambda: _case("V1"), "V1",
                  "tools, settings and notApplicable (A.3)"))
    return items


def _with_route(route: dict):
    f = fixtures.synthetic_case("V1", route=route)
    return f["authority"], f["manifest"], f["manifest_raw"], f["dependency"]


def run_extension_controls() -> dict:
    rows = []
    for cid, description, faulty, twin, case_id, expected in controls():
        bad = route_extension.check_case(*_order(faulty(), case_id))
        good = route_extension.check_case(*_order(twin(), case_id))
        failed_checks = sorted(r["check"] for r in bad["rows"] if r["outcome"] != "passed")
        rows.append({"id": cid, "case": case_id, "description": description, "expectedFailingCheck": expected,
                     "faulty": {"pass": bad["pass"], "failingChecks": failed_checks, "codes": sorted({f["code"] for f in bad["faults"]})},
                     "twin": {"pass": good["pass"], "failingChecks": sorted(r["check"] for r in good["rows"] if r["outcome"] != "passed")},
                     "routeRefusal": bad["routeRefusal"] if case_id == "N1" else None,
                     "controlPassed": (not bad["pass"]) and expected in failed_checks and good["pass"]})
    return {"schema": SCHEMA, "contractVersion": 3, "controls": rows, "allControlsPassed": all(r["controlPassed"] for r in rows),
            "statement": "Evaluator controls on labelled synthetic records; never case outcomes and never route evidence."}


def _order(built, case_id):
    authority, manifest, manifest_raw, dependency = built
    return authority, manifest, manifest_raw, case_id, dependency
