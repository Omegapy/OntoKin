"""Focused tests of C273's harness on a stand-in route (TASK-019, TASK-020).

The stand-in route keeps the Blender route's build contract (contract 3.2) but runs with the
checkout's own interpreter, so these tests need no Blender:

    .venv/bin/python -I -B -m unittest discover -s docs/engineering/localized-repair-c273/harness -p 'test_*.py'
"""
from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import blender_env  # noqa: E402
import client  # noqa: E402
import rebuild  # noqa: E402
import records  # noqa: E402
import staging  # noqa: E402

STANDIN_BUILD = r'''
import hashlib, json, pathlib, sys
args = sys.argv[1:]
entry = pathlib.Path(args[args.index("--entry") + 1])
out = pathlib.Path(args[args.index("--out") + 1])
text = entry.read_text()
namespace = {}
exec(compile(text, str(entry), "exec"), namespace)
value, unit = namespace["MIDDLE_LENGTH"]
if unit != "m":
    refusal = {"code": "incompatible-dimension", "parameter": "first.fingers[\"middle\"].length",
               "expected_dimension": "length", "received_dimension": "mass", "received_unit": unit,
               "message": "stand-in: " + unit + " is not a length"}
    if not namespace.get("UNNAMED_CHECK"):
        refusal["check"] = "script-level unit check"
    print("C273-REFUSAL " + json.dumps(refusal))
    sys.exit(3)
h = hashlib.sha256()
for p in sorted(pathlib.Path(".").rglob("*")):
    if p.is_file():
        h.update(p.as_posix().encode()); h.update(p.read_bytes())
if namespace.get("NONDETERMINISTIC"):
    import os
    h.update(os.urandom(8))
out.mkdir(parents=True, exist_ok=True)
(out / "assembly.glb").write_bytes(b"STANDIN" + h.digest())
'''

ENTRY = 'MIDDLE_LENGTH = ({value}, "{unit}")\n'


class StandInRoute:
    name = "stand-in"

    def build(self, closure_dir, output_dir, scratch):
        closure_dir, output_dir = Path(closure_dir), Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        started = staging.utc_now()
        proc = subprocess.run([sys.executable, "-I", "-B", "route/build.py", "--entry", "assembly.py", "--out", str(output_dir)],
                              cwd=closure_dir, capture_output=True, text=True, timeout=60)
        status, artifacts, diagnostic, refusal, reason = staging.classify(proc.returncode, proc.stdout, output_dir)
        lines, written = staging.observe_build(proc.returncode, proc.stdout, output_dir)
        return staging.BuildResult(status, proc.returncode, artifacts, diagnostic, refusal, reason,
                                   ["python", "route/build.py"], started, staging.utc_now(),
                                   proc.stdout.splitlines()[-5:], proc.stderr.splitlines()[-5:], None, lines, written)


def make_route(root: Path, build: str = STANDIN_BUILD) -> Path:
    files = {
        "route/build.py": build.encode(),
        "route/definitions.py": b"# stand-in definitions\n",
        "route/unit_check.py": b"# stand-in unit check\n",
        "start/start-065/assembly.py": ENTRY.format(value="0.65", unit="m").encode(),
        "start/start-075/assembly.py": ENTRY.format(value="0.75", unit="m").encode(),
        "answers/endpoint-075/assembly.py": ENTRY.format(value="0.75", unit="m").encode(),
        "answers/endpoint-065/assembly.py": ENTRY.format(value="0.65", unit="m").encode(),
        "answers/candidate-075kg/assembly.py": ENTRY.format(value="0.75", unit="kg").encode(),
    }
    staging.write_tree(root, files)
    start = files["start/start-065/assembly.py"]
    offset = start.index(b"0.65")

    def patch(source, old, new):
        a = files[source].index(old.encode())
        return {"startByte": a, "endByteExclusive": a + len(old.encode()), "expectedText": old, "replacement": new}
    roles = {"route/build.py": "build", "route/definitions.py": "definitions", "route/unit_check.py": "unit-check"}
    manifest = {
        "schema": client.MANIFEST_SCHEMA, "route": "blender-python",
        "files": {p: {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(), "role": roles.get(p, "entry")} for p, b in files.items()},
        "shared": ["route/build.py", "route/definitions.py", "route/unit_check.py"],
        "definitions": ["route/definitions.py"],
        "states": {"start-065": "start/start-065/assembly.py", "start-075": "start/start-075/assembly.py",
                   "endpoint-075": "answers/endpoint-075/assembly.py", "endpoint-065": "answers/endpoint-065/assembly.py",
                   "candidate-075kg": "answers/candidate-075kg/assembly.py"},
        "cases": {
            "V1": {"kind": "valid_edit", "start": "start-065", "candidate": "endpoint-075", "parameter": "first.fingers[\"middle\"].length",
                   "patch": patch("start/start-065/assembly.py", "0.65", "0.75")},
            "V2": {"kind": "valid_edit", "start": "start-075", "candidate": "endpoint-065", "parameter": "first.fingers[\"middle\"].length",
                   "patch": patch("start/start-075/assembly.py", "0.75", "0.65")},
            "N1": {"kind": "invalid_edit", "start": "start-065", "candidate": "candidate-075kg", "parameter": "first.fingers[\"middle\"].length",
                   "patch": {"startByte": offset, "endByteExclusive": offset + len(b'0.65, "m'),
                             "expectedText": '0.65, "m', "replacement": '0.75, "kg'}},
        },
    }
    (root / "MANIFEST.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    return root


TOOLS = {"blender": {"version": "stand-in"}, "exporterSettings": {}}


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.route_dir = make_route(self.root / "route-dir")
        self.route = StandInRoute()

    def tearDown(self):
        self.tmp.cleanup()

    def test_source_revision_is_order_free_and_shaped(self):
        a = staging.source_revision({"b": b"2", "a": b"1"})
        self.assertEqual(a, staging.source_revision({"a": b"1", "b": b"2"}))
        self.assertRegex(a, r"^sha256:[0-9a-f]{64}$")
        with self.assertRaises(staging.HarnessError):
            staging.source_revision({"../x": b"1"})

    def test_v1_is_accepted_promoted_and_rebuilt(self):
        result = client.run_case("V1", self.route_dir, self.route, self.root / "out" / "V1", TOOLS)
        auth = result["authority"]
        self.assertEqual(auth["decision"]["status"], "accepted")
        self.assertNotEqual(auth["start"]["acceptedRevision"], auth["retained"]["acceptedRevision"])
        self.assertEqual(auth["retained"]["sourceFiles"], auth["candidate"]["sourceFiles"])
        self.assertEqual(auth["retained"]["artifacts"], auth["candidate"]["artifacts"])
        self.assertIn(b"0.75", auth["retained"]["sourceFiles"]["assembly.py"])
        self.assertEqual(auth["rebuild"]["artifacts"], auth["retained"]["artifacts"])
        self.assertTrue(auth["rebuild"]["cleanWorkspace"])
        self.assertEqual(auth["rebuild"]["declaredInputs"], sorted(auth["retained"]["sourceFiles"]))
        self.assertIsNone(auth["decision"]["diagnostic"])
        self.assertFalse(auth["decision"]["invalidEverAccepted"])
        self.assertEqual(auth["decision"]["routeBuild"], {"status": "built", "exitStatus": 0, "refusalLines": 0, "outputFiles": ["assembly.glb"]})
        self.assertEqual(auth["decision"]["decidedBy"]["harness"]["rule"], "promoted")
        self.assertEqual(auth["routeManifestSha256"], hashlib.sha256((self.route_dir / "MANIFEST.json").read_bytes()).hexdigest())
        self.assertEqual(auth["rebuild"]["result"], "passed")
        self.assertEqual([r["path"] for r in auth["rebuild"]["placed"]], auth["rebuild"]["declaredInputs"])
        self.assertEqual(auth["rebuild"]["contractVersion"], records.CONTRACT_VERSION)
        written = records.from_transport(json.loads((result["record_dir"] / "authority.json").read_text()))
        self.assertEqual(written["retained"]["artifacts"], auth["retained"]["artifacts"])
        lines = (result["record_dir"] / "exchanges.jsonl").read_text(encoding="utf-8").splitlines()
        kinds = [(e["direction"], e["body"].get("operation")) for e in map(json.loads, lines)]
        self.assertEqual(kinds[0], ("client->harness", "start-case"))
        self.assertIn(("client->harness", "submit"), kinds)
        self.assertEqual(kinds[-1], ("harness", "case-complete"))

    def test_n1_is_refused_by_the_route_and_keeps_every_byte(self):
        result = client.run_case("N1", self.route_dir, self.route, self.root / "out" / "N1", TOOLS)
        auth = result["authority"]
        self.assertEqual(auth["decision"]["status"], "rejected")
        self.assertEqual(auth["retained"], auth["start"])
        self.assertEqual(auth["candidate"]["artifacts"], {})
        self.assertEqual(auth["decision"]["diagnostic"]["mechanism"], "script_unit_validator")
        self.assertEqual(auth["decision"]["diagnostic"]["expectedDimension"], "length")
        self.assertEqual(auth["decision"]["diagnostic"]["receivedDimension"], "mass")
        self.assertTrue(auth["decision"]["routeDiagnostic"].startswith("C273-REFUSAL "))
        self.assertEqual(auth["decision"]["routeBuild"], {"status": "refused", "exitStatus": 3, "refusalLines": 1, "outputFiles": []})
        self.assertEqual(auth["decision"]["decidedBy"]["route"]["status"], "refused")
        self.assertFalse(auth["decision"]["invalidEverAccepted"])
        self.assertEqual(len(result["outcome"]["acceptedHistory"]), 1)
        self.assertEqual(result["retained"], result["baseline"])

    def test_stale_parent_is_refused_and_nothing_is_built(self):
        store = staging.AcceptedStore(self.root / "store", "S")
        log = staging.ExchangeLog(self.root / "log.jsonl", "S")
        manifest, _ = client.load_manifest(self.route_dir)
        rev, _ = store.initialize(client.closure_for(self.route_dir, manifest, "start-065"), self.route, log, self.root / "scratch")
        closure, artifacts = store.retrieve(rev)
        decision = store.submit("stale-1", "S-accepted-0000", closure, self.route, log, self.root / "scratch")
        self.assertEqual((decision.status, decision.reason), ("rejected", "stale-parent"))
        self.assertEqual(decision.route_build["status"], "not_run")
        self.assertFalse((store.root / "staging" / "stale-1").exists())
        self.assertEqual(store.retrieve(store.current()), (closure, artifacts))

    def test_failed_build_is_not_promoted_and_a_retry_is_accepted(self):
        result = client.run_protocol_exercise(self.route_dir, self.route, self.root / "protocol")
        self.assertEqual(result["stale"]["reason"], "stale-parent")
        self.assertEqual(result["failed"]["reason"], "build-failed")
        self.assertTrue(result["acceptedUnchangedAfterFailure"])
        self.assertEqual(result["retry"]["status"], "accepted")
        self.assertEqual([h["reason"] for h in result["history"]], ["start", "candidate protocol-retry-0001"])

    def test_refusal_without_a_named_check_earns_no_mechanism_and_failure_is_harness_protection(self):
        decision = staging.Decision("rejected", "route-refused", "c", "p", "p", "p", "C273-REFUSAL {}", {"code": "x"},
                                    {"route": {"status": "refused", "detail": "r"}, "harness": {"rule": "kept-accepted", "detail": "h"}}, None)
        self.assertEqual(records.diagnostic(decision)["mechanism"], "unclassified-route-refusal")
        failed = staging.Decision("rejected", "build-failed", "c", "p", "p", "p", None, None,
                                  {"route": {"status": "failed", "detail": "crash"}, "harness": {"rule": "kept-accepted", "detail": "h"}}, None)
        self.assertEqual(records.diagnostic(failed)["mechanism"], "harness")
        self.assertIsNone(records.diagnostic(failed)["expectedDimension"])

    def test_a_statement_of_acceptance_from_the_client_is_never_used(self):
        store = staging.AcceptedStore(self.root / "store", "A")
        log = staging.ExchangeLog(self.root / "log.jsonl", "A")
        manifest, _ = client.load_manifest(self.route_dir)
        rev, _ = store.initialize(client.closure_for(self.route_dir, manifest, "start-065"), self.route, log, self.root / "scratch")
        closure, _ = store.retrieve(rev)
        claim = dict(closure, **{"assembly.py": ENTRY.format(value="0.75", unit="kg").encode(),
                                 "accepted.json": b'{"status": "accepted"}'})
        decision = store.submit("claim-1", rev, claim, self.route, log, self.root / "scratch")
        self.assertEqual(decision.status, "rejected")
        self.assertEqual(store.current(), rev)

    def test_a_route_file_that_differs_from_the_manifest_stops_the_run(self):
        (self.route_dir / "route" / "definitions.py").write_bytes(b"# changed\n")
        with self.assertRaises(client.RouteMismatch):
            client.run_case("V1", self.route_dir, self.route, self.root / "out" / "V1", TOOLS)
        entries = (self.root / "out" / "V1" / "record" / "exchanges.jsonl").read_text().splitlines()
        self.assertEqual(json.loads(entries[-1])["body"]["status"], "stopped")

    def test_rebuild_identity_undeclared_input_difference_and_checkout_location(self):
        manifest, _ = client.load_manifest(self.route_dir)
        closure = client.closure_for(self.route_dir, manifest, "start-065")
        first = rebuild.rebuild(closure, {}, self.route, self.root / "rb0", 2, roots=[])
        delivered = first["_rebuilt_bytes"]
        same = rebuild.rebuild(closure, delivered, self.route, self.root / "rb1", 2, roots=[])
        self.assertEqual(same["result"], "passed")
        self.assertTrue(same["workspace"]["emptyBeforePlacement"])
        extra = rebuild.rebuild(closure, delivered, self.route, self.root / "rb2", 2, extra_inputs={"extra.py": b"x"}, roots=[])
        self.assertEqual(extra["result"], "failed")
        self.assertEqual(extra["workspace"]["undeclaredInputs"], ["extra.py"])
        noisy = dict(closure, **{"assembly.py": closure["assembly.py"] + b"NONDETERMINISTIC = True\n"})
        first_noisy = rebuild.rebuild(noisy, {}, self.route, self.root / "rb3", 2, roots=[])["_rebuilt_bytes"]
        differs = rebuild.rebuild(noisy, first_noisy, self.route, self.root / "rb4", 2, roots=[])
        self.assertEqual(differs["result"], "failed")
        self.assertFalse(differs["byteIdentical"])
        self.assertTrue((self.root / "rb4" / "retained" / "rebuilt" / "assembly.glb").is_file())
        inside = rebuild.rebuild(closure, delivered, self.route, self.root / "rb5", 2, roots=[self.root])
        self.assertIn("the workspace lies inside a checkout", inside["reasons"])

    def test_transport_round_trip(self):
        value = {"a": b"\x00\xff", "b": [b"x", {"c": b""}], "d": 1}
        self.assertEqual(records.from_transport(json.loads(json.dumps(records.to_transport(value)))), value)

    def test_isolated_environment_and_command(self):
        env = blender_env.isolated_env(self.root / "iso")
        self.assertEqual(set(env), {"PATH", "HOME", "TMPDIR", "LANG", "LC_ALL", "BLENDER_USER_RESOURCES", "BLENDER_USER_CONFIG",
                                    "BLENDER_USER_SCRIPTS", "BLENDER_USER_EXTENSIONS", "BLENDER_USER_DATAFILES"})
        self.assertTrue(all(not any(Path(env[k]).iterdir()) for k in env if k.startswith("BLENDER_USER") or k == "HOME"))
        self.assertEqual(blender_env.environment_labels(env, self.root / "iso"), blender_env.describe_env())
        with self.assertRaises(ValueError):
            blender_env.isolated_env(self.root / "iso")
        argv = blender_env.command(Path("/x/Blender"), Path("/y/build.py"), ["--out", "o"])
        self.assertEqual(argv[1:7], ["--background", "--factory-startup", "--offline-mode", "--disable-autoexec", "--python-exit-code", "1"])
        self.assertEqual(argv[-3:], ["--", "--out", "o"])
        self.assertEqual(blender_env.labelled(["/x/Blender", "/x/Blender/a"], {"/x/Blender": "<B>"}), ["<B>", "<B>/a"])

    def test_blender_identity_is_measured_and_a_mismatch_is_named(self):
        # Review 1, M3: the run measures the executable, the bundle and the exporter directory.
        import record_blender_identity as identity
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            exe = tmp / "Fake.app" / "Contents" / "MacOS" / "Blender"
            exe.parent.mkdir(parents=True)
            exe.write_text("#!/bin/sh\necho 'Blender 4.3.2'\necho '\tbuild hash: 32f5fdce0a0a'\n")
            exe.chmod(0o755)
            exporter = tmp / "Fake.app" / "Contents" / "Resources" / "io_scene_gltf2"
            exporter.mkdir(parents=True)
            (exporter / "__init__.py").write_text("# exporter\n")
            bundle = blender_env.bundle_of(exe)
            manifest, _ = identity.bundle_manifest(bundle)
            subtree = identity.subtree_digest(bundle, "Contents/Resources/io_scene_gltf2")
            dependency = {"executable": {"bytes": exe.stat().st_size, "sha256": blender_env.sha256_file(exe)},
                          "bundle": {"entries": manifest["entries"], "manifest_sha256": manifest["manifest_sha256"]},
                          "gltf_exporter_directory": {"path": "Contents/Resources/io_scene_gltf2", "files": subtree["files"],
                                                      "manifest_sha256": subtree["manifest_sha256"]},
                          "identity": {"version_string": "4.3.2", "build_hash": "32f5fdce0a0a"}}
            same = identity.observe(exe, dependency, tmp / "scratch-1")
            self.assertTrue(same["equal"], same["mismatches"])
            other = json.loads(json.dumps(dependency))
            other["executable"]["sha256"] = "0" * 64
            self.assertEqual(identity.observe(exe, other, tmp / "scratch-2")["mismatches"], ["executableSha256"])
            (exporter / "changed.py").write_text("# changed\n")
            later = identity.observe(exe, dependency, tmp / "scratch-3")
            self.assertFalse(later["equal"])
            self.assertIn("bundleManifestSha256", later["mismatches"])
            self.assertIn("exporterDirectoryManifestSha256", later["mismatches"])

    def test_a_fault_control_must_name_and_find_its_intended_reason(self):
        # Review 1, O3: a control passes only when its intended fault is among the faults.
        import controls
        clean = {"pass": True, "faults": [], "faultCount": 0, "_all": []}
        fault = {"code": "TOLERANCE", "detail": "pose position"}
        faulty = {"pass": False, "faults": [fault], "faultCount": 1, "_all": [fault]}
        with self.assertRaises(ValueError):
            controls.control("X", "kind", "fault", faulty, clean)
        self.assertTrue(controls.control("X", "kind", "fault", faulty, clean, expect=[("TOLERANCE", "pose")])["passed"])
        wrong = controls.control("X", "kind", "fault", faulty, clean, expect=[("SEMANTIC", None)])
        self.assertFalse(wrong["passed"])
        self.assertFalse(wrong["expectedFound"])
        self.assertNotIn("_all", json.dumps(wrong))

    def test_the_evidence_scrubber_keeps_labels_and_removes_machine_paths(self):
        # Review 1, O1: "<isolation>/tmp/" is a label, not a machine path.
        import publish_evidence
        self.assertEqual(publish_evidence.scrub('"TMPDIR": "<isolation>/tmp/"', {}), '"TMPDIR": "<isolation>/tmp/"')
        self.assertEqual(publish_evidence.scrub("/private/var/folders/x/T/run", {}), "<path>")
        self.assertEqual(publish_evidence.scrub("cwd=/Volumes/disk/x", {}), "cwd=<path>")

    def test_no_harness_module_shares_a_name_with_a_checks_module(self):
        # The package loads both directories into one process; a shared name would let one
        # directory's module stand in for the other's (observed: glb_edit, renamed glb_bytes).
        checks = HERE.parent / "checks"
        if checks.is_dir():
            ours = {p.stem for p in HERE.glob("*.py")}
            theirs = {p.stem for p in checks.glob("*.py")}
            self.assertEqual(ours & theirs, set())

    def test_harness_imports_no_reader_extension_design_or_product(self):
        forbidden = {"ontokin", "glb_reader", "route_extension", "score_route", "corruption_controls", "definitions", "unit_check", "oracle"}
        for path in HERE.glob("*.py"):
            if path.name.startswith("test_"):
                continue
            tree = ast.parse(path.read_text(encoding="utf-8"))
            names = {alias.name.split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}
            names |= {(node.module or "").split(".")[0] for node in ast.walk(tree) if isinstance(node, ast.ImportFrom)}
            self.assertFalse(names & forbidden, f"{path.name} imports {sorted(names & forbidden)}")


if __name__ == "__main__":
    unittest.main()
