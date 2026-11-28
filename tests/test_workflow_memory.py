"""Controls for development memory: catalog schema 2, source assessment, the audit and the migration.

Each evidence test builds a fixture project, changes real bytes of a file or a Git object and
runs the helper's own reader, as MEMORY-POLICY.md and the requirements document ask.
"""

from contextlib import redirect_stdout
from copy import deepcopy
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from tools import chat_workflow, workflow_memory
from tools.chat_workflow import Project, main

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures" / "workflow_memory"
HELPER = HERE.parent / "tools" / "chat_workflow.py"
PRE_MIGRATION_SHA256 = {"memory-v1.json": "6cd249d5b5f922f7b67cd8ef16b11309e6d4a57360fdd086f075f746e1088e47",
                        "knowledge-v1.json": "b785e168ccafcf5887b5eb83e0b6a92f701151f2ec39b41ce3cd3835a807c2bf"}
V2_MEMORY_DEFAULTS = {"claim_class": "legacy_unclassified", "limitations": None, "tags": [], "related_capabilities": [],
                      "source_bindings": [], "applicability": None, "review": None, "origin": None}
V2_KNOWLEDGE_DEFAULTS = {"source_bindings": [], "applicability": None, "review": None, "origin": None}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class ProjectFixture(unittest.TestCase):
    """A valid schema-2 workflow project in a temporary directory, with small version-2 catalogs."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name).resolve()
        self.root = self.base / "repo"
        self.root.mkdir()
        for path, content in (("LOCAL-START-HERE.md", "Local entry.\n"), ("CHATGPT-START-HERE.md", "Browser entry.\n"),
                              ("AGENTS.md", "Preserve evidence.\n"), ("docs/workflow/HANDOFF.md", "# Handoff\n"),
                              ("docs/decision.md", "The accepted decision.\n"), ("src/feature.py", "VALUE = 1\n"),
                              ("tests/test_feature.py", "assert True\n"), ("evidence/result.json", '{"outcome": "passed"}\n'),
                              ("evidence/run.log", "run log\n"),
                              (".agents/skills/continue-project/SKILL.md",
                               "---\nname: continue-project\ndescription: Continue one bounded task.\n---\nRead.\n")):
            self.write(path, content)
        self.write("evidence/CURRENT-before.json", json.dumps({"historical_handoff": {"scope": "old"}}))
        retained = (self.root / "evidence/CURRENT-before.json").read_bytes()
        self.registry = {"schema_version": 2, "repository": "Omegapy/OntoKin",
                         "modes": {"local": {"entrypoint": "LOCAL-START-HERE.md", "required_reads": ["LOCAL-START-HERE.md", "AGENTS.md"],
                                             "declared_by": "Entry document"},
                                   "browser": {"entrypoint": "CHATGPT-START-HERE.md", "required_reads": ["CHATGPT-START-HERE.md", "AGENTS.md"],
                                               "declared_by": "Entry document"}},
                         "skills": [{"id": "continue-project", "path": ".agents/skills/continue-project/SKILL.md", "when": "Resume"}],
                         "task_root": "docs/workflow/tasks", "memory": "docs/workflow/memory.json",
                         "knowledge": "docs/workflow/knowledge.json", "current": "docs/workflow/CURRENT.json"}
        self.current = {"schema_version": 2, "project": "Omegapy/OntoKin", "latest_task": "T1", "active_task": None,
                        "execution_mode": None, "observed_main": "1" * 40, "snapshot_date": "2026-11-28T00:00:00Z",
                        "next_action": {"status": "awaiting_user_direction", "summary": "Await direction",
                                        "suggested_task": "None", "sources": ["AGENTS.md"]},
                        "checkpoint": {"record": None, "session": None}, "unfinished": [], "boundaries": ["Test project"],
                        "delivery_policy": {"local": {"contract": "docs/workflow/HANDOFF.md", "zip_required": False, "completion_gate": "Records"},
                                            "browser": {"kind": "browser-session", "required": True, "contract": "docs/workflow/HANDOFF.md",
                                                        "folder": "OntoKin", "completion_gate": "Saved ZIP"}},
                        "history": [{"path": "evidence/CURRENT-before.json", "sha256": digest(retained), "bytes": len(retained),
                                     "source_commit": "2" * 40, "holds": ["historical_handoff"], "purpose": "Earlier record"}]}
        self.task = {"schema_version": 1, "id": "T1", "title": "Task", "intent": "Intent", "status": "draft", "owner": "unassigned",
                     "branch": "unassigned", "base_sha": "1" * 40, "requirements": [], "plan": [], "checks": [],
                     "completion": {"implementation_commit": None, "merge_commit": None, "pull_request": None,
                                    "branch_disposition": "active", "evidence": []}, "next_action": "Plan it"}
        self.memory = {"schema_version": 2, "records": [
            dict({"id": "M01", "kind": "decision", "summary": "Accepted source is authoritative for object meaning.", "status": "current",
                  "sources": ["docs/decision.md", "AGENTS.md#preservation"], "scope": "Product direction",
                  "recorded_at": "2026-11-18", "supersedes": None}, **deepcopy(V2_MEMORY_DEFAULTS)),
            dict({"id": "M02", "kind": "lesson", "summary": "The feature value is one.", "status": "current",
                  "sources": ["src/feature.py", "tests/test_feature.py"], "scope": "Feature checks",
                  "recorded_at": "2026-11-20", "supersedes": None}, **deepcopy(V2_MEMORY_DEFAULTS))]}
        self.knowledge = {"schema_version": 2,
                          "terms": [dict({"id": "source", "term": "Accepted source", "definition": "Source owns meaning",
                                          "authority": ["docs/decision.md"], "status": "current"}, **deepcopy(V2_KNOWLEDGE_DEFAULTS))],
                          "relationships": [{"subject": "feature", "relation": "uses", "object": "source", "source": "AGENTS.md"}],
                          "capabilities": [dict({"id": "feature", "name": "Feature", "description": "A finite feature",
                                                 "status": "partial", "sources": ["src/feature.py"], "limits": "Finite"},
                                                **deepcopy(V2_KNOWLEDGE_DEFAULTS))]}
        self.save()

    def write(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            target.write_bytes(content)
        else:
            target.write_text(content, encoding="utf-8")

    def save(self):
        for path, value in (("docs/workflow/registry.json", self.registry), ("docs/workflow/CURRENT.json", self.current),
                            (f"{self.registry['task_root']}/T1/task.json", self.task), ("docs/workflow/memory.json", self.memory),
                            ("docs/workflow/knowledge.json", self.knowledge)):
            self.write(path, json.dumps(value, indent=2) + "\n")

    def check(self):
        self.save()
        return Project(self.root).validate()

    def rejected(self, *fragments):
        report = self.check()
        self.assertFalse(report["passed"], report)
        joined = "\n".join(report["errors"])
        for fragment in fragments:
            self.assertIn(fragment, joined)
        return joined

    def run_cli(self, *args):
        output = io.StringIO()
        with redirect_stdout(output):
            code = main(["--root", str(self.root), *args])
        return code, output.getvalue()

    def snapshot(self):
        return {p.relative_to(self.root).as_posix(): digest(p.read_bytes())
                for p in self.root.rglob("*") if p.is_file() and ".git" not in p.relative_to(self.root).parts}

    def record(self, key):
        return next(r for r in self.memory["records"] if r["id"] == key)

    @staticmethod
    def binding(key, source_ref, path=..., *, role="context", use="evidence", revision=None, sha256=None, basis=None, locator=None):
        return {"id": key, "source_ref": source_ref, "role": role, "path": source_ref.split("#", 1)[0] if path is ... else path,
                "revision": revision, "sha256": sha256, "byte_basis": basis, "locator": locator, "use": use}


class LegacyCatalogTests(ProjectFixture):
    """MEM-AC-02: version-1 catalogs, exact copies of the pre-migration bytes, stay readable."""

    def install_legacy(self):
        # The legacy catalogs cite files in earlier task directories; the fixture keeps its own task elsewhere.
        self.registry["task_root"] = "records/tasks"
        self.save()
        for name in ("memory", "knowledge"):
            data = (FIXTURES / f"{name}-v1.json").read_bytes()
            self.assertEqual(digest(data), PRE_MIGRATION_SHA256[f"{name}-v1.json"], "The fixture is no longer the pre-migration copy.")
            self.write(f"docs/workflow/{name}.json", data)
        cited = set()
        memory = json.loads((FIXTURES / "memory-v1.json").read_text())
        knowledge = json.loads((FIXTURES / "knowledge-v1.json").read_text())
        for record in memory["records"]:
            cited.update(record["sources"])
        for term in knowledge["terms"]:
            cited.update(term["authority"])
        for capability in knowledge["capabilities"]:
            cited.update(capability["sources"])
        cited.update(relation["source"] for relation in knowledge["relationships"])
        for citation in cited:
            if not citation.startswith("https://") and not (self.root / citation.split("#", 1)[0]).exists():
                self.write(citation.split("#", 1)[0], "Cited file of the legacy fixture.\n")
        return memory, knowledge

    def test_legacy_fixtures_load_validate_and_are_not_rewritten(self):
        memory, knowledge = self.install_legacy()
        before = self.snapshot()
        report = Project(self.root).validate()
        self.assertTrue(report["passed"], report)
        for args in (("check", "--json"), ("brief", "--json"), ("lookup", "hinge", "--json")):
            with self.subTest(args=args):
                code, output = self.run_cli(*args)
                self.assertEqual(code, 0, output)
                self.assertEqual(self.snapshot(), before, "Reading version-1 data wrote a file.")
        project = Project(self.root)
        project.validate()
        self.assertEqual(project.memory, memory)
        self.assertEqual(project.knowledge, knowledge)
        self.assertNotIn("claim_class", json.dumps(project.memory), "Reading invented version-2 evidence.")

    def test_legacy_lookup_keeps_its_four_keys(self):
        self.install_legacy()
        code, output = self.run_cli("lookup", "hinge admission", "--json")
        self.assertEqual(code, 0, output)
        result = json.loads(output)
        self.assertEqual(set(result), {"query", "matches", "method", "notice"})
        # Observed with the helper of the pre-migration revision 816a668b on the real catalogs.
        self.assertEqual([m["record"]["id"] for m in result["matches"]],
                         ["MEM-005", "memory-c265-next-interface", "memory-c266-input-binding", "source-hinge-observation",
                          "hinge-source-artifact-comparison", "hinge-historical-admission", "hinge-input-binding"])


class RejectionTests(ProjectFixture):
    """MEM-AC-03 in both schemas: each rejection names the offending field or record."""

    def as_version_1(self):
        self.memory["schema_version"] = self.knowledge["schema_version"] = 1
        for record in self.memory["records"]:
            for key in V2_MEMORY_DEFAULTS:
                record.pop(key)
        for entry in self.knowledge["terms"] + self.knowledge["capabilities"]:
            for key in V2_KNOWLEDGE_DEFAULTS:
                entry.pop(key)

    def each_version(self):
        for version in (1, 2):
            with self.subTest(version=version):
                self.setUp()
                if version == 1:
                    self.as_version_1()
                self.assertTrue(self.check()["passed"])
                yield version

    def test_malformed_schema_and_unknown_version(self):
        for version in self.each_version():
            for value, fragment in (("{bad", "invalid UTF-8 JSON"), ("[]", "expected an object"),
                                    ('{"records": []}', "unsupported schema_version")):
                self.write("docs/workflow/memory.json", value)
                report = Project(self.root).validate()
                self.assertFalse(report["passed"])
                self.assertIn(fragment, "\n".join(report["errors"]))
                self.assertIn("docs/workflow/memory.json", "\n".join(report["errors"]))
            for value in (0, 3, "2", True, None):
                self.memory["schema_version"] = value
                self.rejected("docs/workflow/memory.json: unsupported schema_version; expected 1 or 2")
            self.memory["schema_version"] = version

    def test_duplicate_keys_and_ids(self):
        for version in self.each_version():
            self.save()
            raw = (self.root / "docs/workflow/knowledge.json").read_text()
            self.write("docs/workflow/knowledge.json", raw.replace('"terms":', '"schema_version": 1, "terms":', 1))
            report = Project(self.root).validate()
            self.assertIn("docs/workflow/knowledge.json: duplicate JSON key schema_version", "\n".join(report["errors"]))
            self.memory["records"].append(deepcopy(self.memory["records"][0]))
            self.rejected("memory.records: duplicate id M01")
            self.memory["records"].pop()

    def test_unsafe_paths(self):
        for version in self.each_version():
            for value in ("../outside.md", "/etc/passwd", "docs/../AGENTS.md", "docs\\AGENTS.md", "docs//decision.md"):
                self.record("M02")["sources"] = [value]
                self.rejected("memory M02.sources[0]")
            outside = self.base / "outside.md"
            outside.write_text("outside")
            link = self.root / "escape.md"
            if not link.is_symlink():
                link.symlink_to(outside)
            self.record("M02")["sources"] = ["escape.md"]
            self.rejected("memory M02.sources[0]: path escapes repository")
            self.record("M02")["sources"] = ["src/missing.py"]
            self.rejected("memory M02.sources[0]: missing file src/missing.py")

    def test_replacement_links(self):
        for version in self.each_version():
            self.record("M02")["supersedes"] = "M02"
            self.rejected("memory M02.supersedes: must name another existing record or null")
            self.record("M02")["supersedes"] = "M99"
            self.rejected("memory M02.supersedes: must name another existing record or null")
            self.record("M02")["supersedes"] = "M01"
            self.record("M01")["supersedes"] = "M02"
            self.rejected("supersedes cycle")
            self.record("M01")["supersedes"] = None
            self.record("M02")["supersedes"] = None
            self.record("M02")["superseded_by"] = "M01"
            self.rejected("memory M02.superseded_by: not stored; the successor is computed from supersedes")


class SchemaTwoTests(ProjectFixture):
    """The version-2 contract: vocabularies, null rules, bindings and the links between the catalogs."""

    def test_claim_classes_and_null_rules(self):
        for value in sorted(workflow_memory.CLAIM_CLASSES):
            self.record("M01")["claim_class"] = value
            self.assertTrue(self.check()["passed"], value)
        for value in ("high_confidence", None, 3):
            self.record("M01")["claim_class"] = value
            self.rejected("memory M01.claim_class: expected one of")
        self.record("M01")["claim_class"] = "accepted_decision"
        for value in (None, [], ["Finite profile only"]):
            self.record("M01")["limitations"] = value
            self.assertTrue(self.check()["passed"], value)
        for value in ("Finite", [""], [3]):
            self.record("M01")["limitations"] = value
            self.rejected("memory M01.limitations")
        self.record("M01")["limitations"] = None
        del self.record("M01")["origin"]
        self.rejected("memory M01.origin: required in schema 2, null or empty when unknown")

    def test_tags_and_capabilities(self):
        self.record("M01")["tags"] = ["authority", "semantics"]
        self.record("M01")["related_capabilities"] = ["feature"]
        self.assertTrue(self.check()["passed"])
        self.record("M01")["tags"] = ["authority", "authority"]
        self.rejected("memory M01.tags: repeated value")
        self.record("M01")["tags"] = ["confidence"]
        self.rejected("memory M01.tags[0]: expected one of")
        self.record("M01")["tags"] = []
        self.record("M01")["related_capabilities"] = ["missing-capability"]
        self.rejected("catalog_inconsistent: memory M01.related_capabilities names unknown capability missing-capability")

    def test_bindings_correspond_to_citations(self):
        record = self.record("M01")
        record["source_bindings"] = [self.binding("b1", "docs/decision.md", role="decision", use="both", revision="a" * 40,
                                                  sha256="b" * 64, basis="git_blob"),
                                     self.binding("b2", "AGENTS.md#preservation", role="context", locator="#preservation")]
        record["applicability"] = {"conditions": [], "execution_modes": ["local"], "environments": [], "check_bindings": ["b1"]}
        self.assertTrue(self.check()["passed"])
        for change, fragment in (
                (lambda b: b.update(source_ref="docs/other.md"), "memory M01 binding b1.source_ref: matches no citation of the record"),
                (lambda b: b.update(path="src/feature.py"), "memory M01 binding b1.path: identifies another source than its citation names"),
                (lambda b: b.update(byte_basis=None), "memory M01 binding b1: a digest needs its byte basis"),
                (lambda b: b.update(revision=None), "memory M01 binding b1: a git_blob digest needs the revision of its blob"),
                (lambda b: b.update(role="proof"), "memory M01 binding b1.role: expected one of"),
                (lambda b: b.update(use="always"), "memory M01 binding b1.use: expected one of"),
                (lambda b: b.update(sha256="B" * 64), "memory M01 binding b1.sha256"),
                (lambda b: b.update(receipt=None), "memory M01 binding b1.receipt: only a binding with role receipt has one"),
                (lambda b: b.update(extra=True), "memory M01.source_bindings[0].extra: not a field of schema 2"),
                (lambda b: b.pop("locator"), "memory M01.source_bindings[0].locator: required, null when unknown")):
            with self.subTest(fragment=fragment):
                kept = deepcopy(record["source_bindings"][0])
                change(record["source_bindings"][0])
                report = self.check()
                record["source_bindings"][0] = kept
                self.assertFalse(report["passed"])
                self.assertIn(fragment, "\n".join(report["errors"]))
        record["source_bindings"].append(deepcopy(record["source_bindings"][1]))
        self.rejected("memory M01.source_bindings: duplicate binding id b2")

    def test_partial_coverage_and_unknown_values_are_valid(self):
        record = self.record("M02")
        record["source_bindings"] = [self.binding("impl", "src/feature.py", role="implementation", use="input")]
        record["applicability"] = {"conditions": ["Feature profile"], "execution_modes": [], "environments": [], "check_bindings": ["impl"]}
        self.assertTrue(self.check()["passed"], "One unbound citation and an unknown digest are allowed.")
        record["applicability"]["check_bindings"] = []
        self.rejected("check_bindings: must list exactly the bindings whose use is input or both")
        record["applicability"]["check_bindings"] = ["impl", "nothing"]
        self.rejected("check_bindings: unknown binding nothing")

    def test_external_citations_are_never_given_invented_bytes(self):
        record = self.record("M02")
        url = "https://example.invalid/report"
        pinned = "https://github.com/Omegapy/OntoKin/blob/" + "c" * 40 + "/src/feature.py"
        record["sources"] = ["src/feature.py", url, pinned]
        record["source_bindings"] = [self.binding("ext", url, path=None), self.binding("pin", pinned, path="src/feature.py",
                                                                                      revision="c" * 40, sha256="d" * 64, basis="git_blob")]
        self.assertTrue(self.check()["passed"])
        record["source_bindings"][0]["path"] = None
        record["source_bindings"][0]["sha256"], record["source_bindings"][0]["byte_basis"] = "e" * 64, "working_tree"
        self.rejected("memory M02 binding ext: an external citation without local bytes carries no revision or digest")
        record["source_bindings"][0].update(sha256=None, byte_basis=None)
        record["source_bindings"][1]["revision"] = "f" * 40
        self.rejected("memory M02 binding pin.path: identifies another source than its citation names")

    def test_missing_cited_path_needs_a_pinned_binding(self):
        record = self.record("M02")
        record["sources"] = ["src/feature.py", "src/removed.py"]
        self.rejected("memory M02.sources[1]: missing file src/removed.py")
        record["source_bindings"] = [self.binding("gone", "src/removed.py", role="implementation", use="evidence",
                                                  revision="a" * 40, sha256="b" * 64, basis="git_blob")]
        self.assertTrue(self.check()["passed"], "A pinned historical version keeps the citation valid; the audit reports it.")
        record["source_bindings"][0]["revision"] = None
        record["source_bindings"][0].update(sha256=None, byte_basis=None)
        self.rejected("memory M02.sources[1]: missing file src/removed.py")

    def test_review_receipt_and_origin_shapes(self):
        record = self.record("M02")
        record["review"] = {"reviewed_at": "2026-11-28T12:00:00Z", "reviewer": None, "inspected_revision": "a" * 40,
                            "record_sha256": workflow_memory.record_digest(record), "support": "supported",
                            "applicability": "current", "rationale": "Checked against the source."}
        record["origin"] = {"task": "T1", "work_ref": None}
        record["sources"] = ["src/feature.py", "evidence/result.json"]
        record["source_bindings"] = [dict(self.binding("receipt", "evidence/result.json", role="receipt"),
                                          receipt={"command": "run", "observed_at": "2026-11-28T11:00:00Z", "tested_revision": "a" * 40,
                                                   "tested_base": None, "tested_dirty": False, "tested_patch_sha256": None,
                                                   "environment": "CPython 3.12", "outcome": "passed",
                                                   "outputs": [{"path": "evidence/run.log", "sha256": "1" * 64}],
                                                   "scope": "One test", "known_baseline_failures": []})]
        self.assertTrue(self.check()["passed"])
        for change, fragment in ((lambda: record["review"].update(support="likely"), "memory M02.review.support"),
                                 (lambda: record["review"].update(reviewed_at="2026-11-28"), "memory M02.review.reviewed_at"),
                                 (lambda: record["review"].pop("rationale"), "memory M02.review.rationale: required"),
                                 (lambda: record["origin"].update(task=None), "memory M02.origin: use null when both are unknown"),
                                 (lambda: record["source_bindings"][0]["receipt"].update(outcome="green"), "receipt.outcome"),
                                 (lambda: record["source_bindings"][0]["receipt"].update(tested_dirty="no"), "receipt.tested_dirty")):
            with self.subTest(fragment=fragment):
                kept = deepcopy(record)
                change()
                report = self.check()
                self.memory["records"][1] = record = kept
                self.assertFalse(report["passed"])
                self.assertIn(fragment, "\n".join(report["errors"]))

    def test_knowledge_entries_and_closed_schema(self):
        self.knowledge["capabilities"][0]["status"] = "verified"
        self.rejected("capability feature.status: expected one of deferred, documented, partial, unimplemented")
        self.knowledge["capabilities"][0]["status"] = "documented"
        self.knowledge["terms"][0]["source_bindings"] = [self.binding("auth", "docs/decision.md", role="decision")]
        self.assertTrue(self.check()["passed"])
        self.knowledge["terms"][0]["source_bindings"][0]["source_ref"] = "AGENTS.md"
        self.rejected("term source binding auth.source_ref: matches no citation of the record")
        self.knowledge["terms"][0]["source_bindings"] = []
        self.knowledge["relationships"][0]["id"] = "R1"
        self.rejected("knowledge.relationships.id: not a field of schema 2")
        del self.knowledge["relationships"][0]["id"]
        self.record("M01")["confidence"] = 0.9
        self.rejected("memory M01.confidence: not a field of schema 2")

    def test_both_catalogs_use_one_schema(self):
        self.knowledge["schema_version"] = 1
        for entry in self.knowledge["terms"] + self.knowledge["capabilities"]:
            for key in V2_KNOWLEDGE_DEFAULTS:
                entry.pop(key)
        self.rejected("catalog_inconsistent: memory has schema_version 2 and knowledge 1")

    def test_helper_runs_as_a_script_in_isolated_mode_and_as_a_module(self):
        self.save()
        done = subprocess.run([sys.executable, "-I", "-B", str(HELPER), "--root", str(self.root), "check", "--json"],
                              capture_output=True, text=True, timeout=60)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertTrue(json.loads(done.stdout)["passed"])
        self.assertIs(chat_workflow.Invalid, workflow_memory.Invalid)
        self.assertTrue(Project(self.root).validate()["passed"])


if __name__ == "__main__":
    unittest.main()
