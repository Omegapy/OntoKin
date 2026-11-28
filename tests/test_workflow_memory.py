"""Controls for development memory: catalog schema 2, source assessment, the audit, the migration,
ranked recall, the generated capability summary and the digest-guarded catalog update.

Each evidence test builds a fixture project, changes real bytes of a file or a Git object and
runs the helper's own reader, as MEMORY-POLICY.md and the requirements document ask.
"""

from contextlib import redirect_stdout
from copy import deepcopy
import hashlib
import inspect
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import socket
import tempfile
import unittest
from unittest.mock import patch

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


class LegacyMixin:
    """Installs exact copies of the pre-migration catalogs, with a placeholder at every path they cite."""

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


class LegacyCatalogTests(LegacyMixin, ProjectFixture):
    """MEM-AC-02: version-1 catalogs, exact copies of the pre-migration bytes, stay readable."""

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
        record["source_bindings"] = [dict(self.binding("receipt", "evidence/result.json", role="receipt", revision="a" * 40),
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
                                 (lambda: record["source_bindings"][0]["receipt"].update(tested_dirty="no"), "receipt.tested_dirty"),
                                 (lambda: record["source_bindings"][0].update(revision=None),
                                  "binding receipt.revision: a receipt names the commit that publishes it")):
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



class GitFixture(ProjectFixture):
    """The fixture project as a real Git repository; bindings pin its actual commits and blobs."""

    def setUp(self):
        super().setUp()
        self.git("init", "--quiet", "--template=", "-b", "main")
        self.first = self.commit("Fixture project")

    def git(self, *args, root=None, extra=None):
        environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        environment.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", **(extra or {}))
        done = subprocess.run(["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false",
                               "-C", str(root or self.root), *args], env=environment, capture_output=True)
        if done.returncode != 0:
            raise AssertionError(f"git {' '.join(args)} failed: {done.stderr.decode()}")
        return done.stdout.decode("utf-8", "replace").strip()

    def commit(self, message, root=None):
        self.save()
        self.git("add", "-A", root=root)
        self.git("commit", "--quiet", "--no-verify", "--allow-empty", "-m", message, root=root)
        return self.git("rev-parse", "HEAD", root=root)

    def blob_digest(self, revision, path, root=None):
        environment = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        data = subprocess.run(["git", "-C", str(root or self.root), "cat-file", "blob", f"{revision}:{path}"], env=environment,
                              capture_output=True, check=True).stdout
        return digest(data)

    def audit(self, *args, root=None, expect=0):
        output = io.StringIO()
        with redirect_stdout(output):
            code = main(["--root", str(root or self.root), "memory-audit", *args])
        result = json.loads(output.getvalue())
        self.assertEqual(code, expect, result)
        return result

    @staticmethod
    def entry(result, key):
        return next(r for r in result["records"] if r["key"] == key)

    @staticmethod
    def codes(entry):
        return sorted({d["code"] for d in entry["diagnostics"]})

    def full_snapshot(self, root=None):
        base = root or self.root
        return {p.relative_to(base).as_posix(): digest(p.read_bytes()) for p in base.rglob("*") if p.is_file() and not p.is_symlink()}

    def reviewed(self, record, revision, support="supported", applicability="current", modes=(), conditions=("Fixture profile",)):
        """Give a record a review of its bindings as they are now; inputs are the bindings whose use is input or both."""
        inputs = [b["id"] for b in record["source_bindings"] if b["use"] in {"input", "both"}]
        record["applicability"] = {"conditions": list(conditions), "execution_modes": list(modes), "environments": [],
                                   "check_bindings": inputs}
        record["review"] = None
        record["review"] = {"reviewed_at": "2026-11-28T12:00:00Z", "reviewer": "fixture reviewer", "inspected_revision": revision,
                            "record_sha256": workflow_memory.record_digest(record), "support": support,
                            "applicability": applicability, "rationale": "Inspected the bound versions."}
        return record

    def bind_feature(self, revision):
        """M02, an implementation observation bound to its implementation, its test and its retained result."""
        record = self.record("M02")
        record["claim_class"] = "implementation_observation"
        record["limitations"] = ["Fixture feature only"]
        record["sources"] = ["src/feature.py", "tests/test_feature.py", "evidence/result.json"]
        record["source_bindings"] = [
            self.binding("impl", "src/feature.py", role="implementation", use="both", revision=revision,
                         sha256=self.blob_digest(revision, "src/feature.py"), basis="git_blob"),
            self.binding("test", "tests/test_feature.py", role="test", use="both", revision=revision,
                         sha256=self.blob_digest(revision, "tests/test_feature.py"), basis="git_blob"),
            self.binding("result", "evidence/result.json", role="artifact", use="evidence", revision=revision,
                         sha256=self.blob_digest(revision, "evidence/result.json"), basis="git_blob")]
        return self.reviewed(record, revision)


class ByteCheckTests(GitFixture):
    """TASK-009: digests with a named byte basis, pinned revisions without fetching, external and oversized sources."""

    def test_digest_is_compared_only_with_bytes_of_its_basis(self):
        # A real line-ending conversion: the blob holds LF, the checkout writes CRLF.
        self.write(".gitattributes", "src/feature.py text eol=crlf\n")
        base = self.commit("Convert line endings in checkouts")
        (self.root / "src/feature.py").unlink()
        self.git("checkout", "--", "src/feature.py")
        self.assertEqual((self.root / "src/feature.py").read_bytes(), b"VALUE = 1\r\n")
        self.assertEqual(self.git("status", "--porcelain"), "", "The conversion is no change to Git.")
        record = self.record("M02")
        record["claim_class"] = "implementation_observation"
        record["source_bindings"] = [self.binding("impl", "src/feature.py", role="implementation", use="both", revision=base,
                                                  sha256=self.blob_digest(base, "src/feature.py"), basis="git_blob")]
        self.reviewed(record, base)
        head = self.commit("Bind the implementation")
        (self.root / "src/feature.py").unlink()
        self.git("checkout", "--", "src/feature.py")
        # The git_blob digest is compared with git_blob bytes, through HEAD, and matches.
        working = self.entry(self.audit(), "memory:M02")
        self.assertEqual(working["binding_checks"][0]["input"], "matches")
        self.assertIn("blob at HEAD", working["binding_checks"][0]["compared"])
        self.assertEqual(working["current_applicability"], "reviewed_current")
        # A working-tree digest of the converted bytes cannot be compared with blob bytes: a basis difference, no change.
        record["source_bindings"][0].update(revision=None, sha256=digest(b"VALUE = 1\r\n"), byte_basis="working_tree")
        self.reviewed(record, head)
        recorded = self.commit("Bind the working-tree bytes")
        (self.root / "src/feature.py").unlink()
        self.git("checkout", "--", "src/feature.py")
        self.assertEqual(self.entry(self.audit(), "memory:M02")["binding_checks"][0]["input"], "matches")
        committed = self.entry(self.audit("--ref", recorded), "memory:M02")
        self.assertEqual(committed["binding_checks"][0]["input"], "unknown")
        self.assertIn("basis_differs", self.codes(committed))
        self.assertNotIn("source_changed", self.codes(committed), "A basis difference is not a changed source.")
        # A real change is a change on either basis.
        self.write("src/feature.py", b"VALUE = 2\r\n")
        self.assertIn("source_changed", self.codes(self.entry(self.audit(), "memory:M02")))
        record["source_bindings"][0].update(revision=head, sha256=self.blob_digest(head, "src/feature.py"), byte_basis="git_blob")
        self.reviewed(record, head)
        self.save()
        self.assertIn("source_changed", self.codes(self.entry(self.audit(), "memory:M02")))

    def test_pinned_revision_is_read_locally_without_the_callers_git_variables(self):
        revision = self.first
        self.bind_feature(revision)
        self.commit("Bind")
        other = self.base / "other"
        other.mkdir()
        self.git("init", "--quiet", "--template=", root=other)
        calls = []
        real = subprocess.run

        def record(argv, *arguments, **options):
            calls.append((list(argv), dict(options.get("env") or {})))
            return real(argv, *arguments, **options)

        with patch.dict(os.environ, {"GIT_DIR": str(other / ".git"), "GIT_WORK_TREE": str(other), "GIT_NO_LAZY_FETCH": "0"}), \
                patch.object(workflow_memory.subprocess, "run", record):
            entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(entry["historical_support"], "supported")
        self.assertTrue(calls)
        for argv, environment in calls:
            self.assertEqual(argv[0], "git")
            self.assertIn("protocol.allow=never", argv)
            self.assertEqual(environment.get("GIT_NO_LAZY_FETCH"), "1")
            self.assertNotIn("GIT_DIR", environment)
            self.assertNotIn("GIT_WORK_TREE", environment)
            self.assertIn(argv[argv.index("-C") + 2], {"cat-file", "config", "ls-files", "ls-tree", "rev-parse", "status", "symbolic-ref"})

    def test_external_and_lfs_sources_are_never_reported_as_retained(self):
        pointer = b"version https://git-lfs.github.com/spec/v1\noid sha256:" + b"a" * 64 + b"\nsize 1048576\n"
        self.write("evidence/model.glb", pointer)
        revision = self.commit("Add an LFS pointer")
        record = self.record("M01")
        url = "https://example.invalid/report"
        record["sources"] = ["docs/decision.md", url, "evidence/model.glb"]
        record["source_bindings"] = [self.binding("ext", url, path=None, role="context"),
                                     self.binding("glb", "evidence/model.glb", role="artifact", revision=revision,
                                                  sha256=digest(pointer), basis="git_blob")]
        self.reviewed(record, revision)
        self.commit("Bind")
        with patch.object(socket.socket, "connect", side_effect=AssertionError("network")), \
                patch.object(socket, "create_connection", side_effect=AssertionError("network")):
            entry = self.entry(self.audit(), "memory:M01")
        self.assertIn("external_uninspected", self.codes(entry))
        self.assertIn("lfs_pointer_only", self.codes(entry))
        self.assertEqual(entry["retention"], "unconfirmed")
        self.assertEqual(next(b for b in entry["binding_checks"] if b["id"] == "ext")["evidence"], "uninspected")

    def test_coverage_counts_and_unrecorded_or_oversized_bytes(self):
        self.write("evidence/large.bin", b"0" * (workflow_memory.LIMIT + 1))
        revision = self.commit("Add a large artifact")
        record = self.record("M02")
        record["sources"] = ["src/feature.py", "tests/test_feature.py", "evidence/large.bin", "evidence/result.json"]
        record["source_bindings"] = [
            self.binding("impl", "src/feature.py", role="implementation", use="evidence", revision=revision,
                         sha256=self.blob_digest(revision, "src/feature.py"), basis="git_blob"),
            self.binding("nodigest", "tests/test_feature.py", role="test", use="both"),
            self.binding("large", "evidence/large.bin", role="artifact", use="both", revision=revision, sha256="0" * 64, basis="git_blob")]
        self.commit("Bind")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(entry["coverage"], {"citations": 4, "bound_citations": 3, "bindings": 3, "verified_bindings": 1,
                                             "unbound_citations": ["evidence/result.json"]})
        self.assertIn("digest_unrecorded", self.codes(entry))
        self.assertIn("input_too_large", self.codes(entry))
        nodigest = next(b for b in entry["binding_checks"] if b["id"] == "nodigest")
        self.assertEqual((nodigest["evidence"], nodigest["input"]), ("unverified", "unknown"), "No digest is never a byte match.")


class AssessmentTests(GitFixture):
    """TASK-010: one shared assessment for memory and knowledge; MEM-AC-04 to MEM-AC-09 on real bytes."""

    def test_changed_bound_input_marks_only_its_dependents(self):
        self.bind_feature(self.first)
        capability = self.knowledge["capabilities"][0]
        capability["source_bindings"] = [self.binding("impl", "src/feature.py", role="implementation", use="input",
                                                      revision=self.first, sha256=self.blob_digest(self.first, "src/feature.py"),
                                                      basis="git_blob")]
        self.reviewed(capability, self.first)
        self.commit("Bind and review")
        before = self.audit()
        self.assertEqual(self.entry(before, "memory:M02")["current_applicability"], "reviewed_current")
        catalogs = {name: (self.root / f"docs/workflow/{name}.json").read_bytes() for name in ("memory", "knowledge")}
        for path, changed in (("src/feature.py", "VALUE = 2\n"), ("tests/test_feature.py", "assert 1 == 1\n")):
            with self.subTest(path=path):
                self.write(path, changed)
                after = self.audit()
                entry = self.entry(after, "memory:M02")
                changed_binding = next(b for b in entry["binding_checks"] if b["path"] == path)
                self.assertEqual(changed_binding["input"], "changed")
                self.assertIn("source_changed", self.codes(entry))
                self.assertEqual(entry["current_applicability"], "needs_review")
                self.assertEqual(entry["historical_support"], "supported", "The recorded evidence keeps its pinned bytes.")
                self.assertEqual(self.entry(after, "memory:M01"), self.entry(before, "memory:M01"))
                self.git("checkout", "--", path)
        self.write("src/feature.py", "VALUE = 2\n")
        knowledge = self.entry(self.audit(), "capability:feature")
        self.assertIn("source_changed", self.codes(knowledge), "Knowledge entries use the same assessment and codes.")
        for name, data in catalogs.items():
            self.assertEqual((self.root / f"docs/workflow/{name}.json").read_bytes(), data, "An assessment was written.")

    def test_unrelated_change_and_a_new_head_change_no_assessment(self):
        self.bind_feature(self.first)
        self.commit("Bind and review")
        before = self.audit()
        self.write("docs/unrelated.md", "Unrelated work.\n")
        self.commit("Unrelated commit")
        after = self.audit()
        self.assertNotEqual(before["snapshot"]["head"], after["snapshot"]["head"])
        def assessments(result):
            # The target revision and the note on the HEAD comparison name the new head; nothing else may change.
            return [dict({k: v for k, v in r.items() if k not in {"applicability_target", "binding_checks"}},
                         binding_checks=[{k: v for k, v in b.items() if k != "compared"} for b in r["binding_checks"]])
                    for r in result["records"]]
        self.assertEqual(assessments(before), assessments(after))
        self.assertEqual(self.entry(after, "memory:M02")["current_applicability"], "reviewed_current")

    def test_deleted_path_keeps_historical_support(self):
        self.bind_feature(self.first)
        capability = self.knowledge["capabilities"][0]
        capability["source_bindings"] = [self.binding("impl", "src/feature.py", role="implementation", use="evidence",
                                                      revision=self.first, sha256=self.blob_digest(self.first, "src/feature.py"),
                                                      basis="git_blob")]
        self.commit("Bind and review")
        (self.root / "src/feature.py").unlink()
        head = self.commit("Remove the implementation")
        self.assertTrue(Project(self.root).validate()["passed"], "A pinned citation stays valid when its path is gone.")
        for result in (self.audit(), self.audit("--ref", head)):
            entry = self.entry(result, "memory:M02")
            self.assertEqual(entry["historical_support"], "supported")
            self.assertIn("missing_at_target", self.codes(entry))
            self.assertEqual(entry["current_applicability"], "needs_review")

    def test_pinned_object_unavailable_in_shallow_and_partial_clones(self):
        self.bind_feature(self.first)
        self.write("src/feature.py", "VALUE = 2\n")
        record = self.record("M02")
        record["source_bindings"][0]["use"] = "evidence"
        self.reviewed(record, self.first)
        self.commit("Change the implementation after the pinned version")
        self.git("config", "uploadpack.allowfilter", "true")
        missing_blob = self.git("rev-parse", f"{self.first}:src/feature.py")
        source = "file://" + str(self.root)
        for name, options in (("shallow", ["--depth", "1"]), ("partial", ["--filter=blob:none"])):
            with self.subTest(clone=name):
                clone = self.base / name
                self.git("clone", "--quiet", *options, source, str(clone), root=self.base)
                probe = ["cat-file", "-e", missing_blob]
                with self.assertRaises(AssertionError, msg="The pinned blob must be absent before the audit."):
                    self.git(*probe, root=clone, extra={"GIT_NO_LAZY_FETCH": "1"})
                before = self.full_snapshot(clone)
                entry = self.entry(self.audit(root=clone), "memory:M02")
                self.assertEqual(entry["historical_support"], "unavailable")
                self.assertNotEqual(entry["historical_support"], "mismatch", "Unavailable evidence is no disproved claim.")
                explanation = " ".join(d["explanation"] for d in entry["diagnostics"] if d["code"] == "pinned_source_unavailable")
                self.assertIn(self.first if name == "shallow" else missing_blob, explanation)
                self.assertIn("nothing was fetched", explanation)
                with self.assertRaises(AssertionError, msg="The audit fetched the pinned blob."):
                    self.git(*probe, root=clone, extra={"GIT_NO_LAZY_FETCH": "1"})
                self.assertEqual(self.full_snapshot(clone), before)

    def test_altered_or_lost_evidence_is_reported_although_the_report_matches(self):
        self.write(".gitignore", "*.log\n")
        self.write("evidence/check.log", "checks passed\n")
        revision = self.commit("Ignore logs")
        self.assertNotIn("evidence/check.log", self.git("ls-files"), "The log is ignored and never committed.")
        record = self.record("M02")
        record["claim_class"] = "failure_observation"
        record["sources"] = ["src/feature.py", "evidence/result.json", "evidence/run.log", "evidence/check.log"]
        record["source_bindings"] = [
            self.binding("report", "evidence/result.json", role="artifact", revision=revision,
                         sha256=self.blob_digest(revision, "evidence/result.json"), basis="git_blob"),
            self.binding("runlog", "evidence/run.log", role="artifact", sha256=digest(b"run log\n"), basis="working_tree"),
            self.binding("checklog", "evidence/check.log", role="artifact", revision=revision,
                         sha256=digest(b"checks passed\n"), basis="git_blob")]
        self.reviewed(record, revision)
        self.commit("Bind the evidence")
        entry = self.entry(self.audit(), "memory:M02")
        report = next(b for b in entry["binding_checks"] if b["id"] == "report")
        self.assertEqual(report["evidence"], "verified", "The narrative report still matches its own digest.")
        lost = next(b for b in entry["binding_checks"] if b["id"] == "checklog")
        self.assertEqual(lost["evidence"], "mismatch", "The pinned revision never held the ignored log.")
        self.assertEqual(entry["historical_support"], "mismatch")
        self.write("evidence/run.log", "run log, edited later\n")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(next(b for b in entry["binding_checks"] if b["id"] == "runlog")["evidence"], "mismatch")
        self.assertIn("evidence_mismatch", self.codes(entry))
        self.assertEqual(entry["retention"], "unconfirmed")

    def test_test_source_without_a_passing_receipt_is_no_observed_result(self):
        record = self.record("M02")
        record["claim_class"] = "execution_result"
        record["sources"] = ["src/feature.py", "tests/test_feature.py", "evidence/result.json"]
        record["source_bindings"] = [self.binding("test", "tests/test_feature.py", role="test", use="evidence", revision=self.first,
                                                  sha256=self.blob_digest(self.first, "tests/test_feature.py"), basis="git_blob")]
        self.reviewed(record, self.first)
        self.commit("Bind the test only")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(entry["identity_check"], "passed")
        self.assertEqual(entry["historical_support"], "unverified")
        self.assertIn("receipt_required", self.codes(entry))
        self.assertIsNone(entry["execution"]["observed"])
        receipt = {"command": "python -m unittest tests/test_feature.py", "observed_at": "2026-11-28T11:00:00Z",
                   "tested_revision": self.first, "tested_base": None, "tested_dirty": False, "tested_patch_sha256": None,
                   "environment": "CPython 3.12.13, macOS arm64", "outcome": "passed",
                   "outputs": [{"path": "evidence/run.log", "sha256": digest(b"run log\n")}], "scope": None,
                   "known_baseline_failures": []}
        record["source_bindings"].append(dict(self.binding("receipt", "evidence/result.json", role="receipt", revision=self.first,
                                                           sha256=self.blob_digest(self.first, "evidence/result.json"),
                                                           basis="git_blob"), receipt=receipt))
        self.reviewed(record, self.first)
        self.commit("Bind an incomplete receipt")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(entry["historical_support"], "unverified")
        self.assertIn("scope", next(d["explanation"] for d in entry["diagnostics"] if d["code"] == "receipt_required"))
        receipt["scope"] = "One fixture test; no baseline failure"
        self.reviewed(record, self.first)
        self.commit("Complete the receipt")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(entry["historical_support"], "supported")
        self.assertEqual(entry["execution"]["observed"]["passing"], True)
        self.assertEqual(entry["execution"]["observed"]["tested_revision"], self.first)
        receipt["outcome"] = "failed"
        self.reviewed(record, self.first)
        self.commit("A failed run")
        self.assertFalse(self.entry(self.audit(), "memory:M02")["execution"]["observed"]["passing"])

    def test_matching_bytes_without_review_are_unverified(self):
        self.bind_feature(self.first)
        self.record("M02")["review"] = None
        self.commit("Bindings without a review")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual((entry["identity_check"], entry["historical_support"], entry["current_applicability"]),
                         ("passed", "unverified", "unknown"))
        self.assertIn("review_required", self.codes(entry))
        self.assertEqual(entry["retention"], "retained")

    def test_reviewed_current_is_withdrawn_when_record_or_supersession_changes(self):
        self.bind_feature(self.first)
        self.commit("Review")
        self.record("M02")["summary"] = "The feature value is two."
        self.commit("Edit the claim without a new review")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(entry["current_applicability"], "needs_review")
        self.assertIn("the record changed after its review", " ".join(d["explanation"] for d in entry["diagnostics"]))
        self.setUp()
        self.bind_feature(self.first)
        self.memory["records"].append(dict(deepcopy(self.record("M01")), id="M03", supersedes="M02",
                                           summary="The feature value is decided elsewhere."))
        self.memory["records"][-1].update(deepcopy(V2_MEMORY_DEFAULTS))
        self.commit("Supersede M02 without marking it")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(entry["navigation"]["successors"], ["M03"])
        self.assertEqual(entry["current_applicability"], "needs_review")
        self.record("M02")["status"] = "superseded"
        self.commit("Mark it superseded")
        self.assertEqual(self.entry(self.audit(), "memory:M02")["current_applicability"], "historical_only")

    def test_reverse_map_is_computed_from_the_catalogs(self):
        self.bind_feature(self.first)
        self.record("M01")["related_capabilities"] = ["feature"]
        self.commit("Link")
        result = self.audit()
        self.assertEqual(result["reverse_map"]["paths"]["src/feature.py"], ["capability:feature", "memory:M02"])
        self.assertEqual(result["reverse_map"]["capabilities"]["feature"], ["capability:feature", "memory:M01"])
        affected = self.audit("--path", "src/feature.py")
        self.assertEqual([r["key"] for r in affected["records"]], ["memory:M02", "capability:feature"])
        self.assertEqual(self.audit("--capability", "feature")["filter"]["matched"], 2)


class AuditCommandTests(GitFixture):
    """TASK-011: the audit's output, one snapshot for both catalogs, and the read-only, offline rule."""

    def test_output_schema_totals_and_notice(self):
        result = self.audit()
        self.assertEqual(result["output_schema"], "ontokin.memory-audit/1")
        self.assertEqual(result["totals"]["entries"], {"capability": 1, "memory": 2, "term": 1})
        self.assertEqual(result["totals"]["diagnostics"], {"legacy_unverified": 4})
        self.assertEqual(result["totals"]["relationships_not_assessed"], 1)
        for entry in result["records"]:
            for key in ("coverage", "historical_support", "current_applicability", "retention", "diagnostics"):
                self.assertIn(key, entry)
        self.assertIn("Local structural check only", result["notice"])
        self.assertTrue(Project(self.root).validate()["passed"], "Unverified records do not make check fail.")

    def test_ref_reads_both_catalogs_from_the_named_commit(self):
        committed = self.first
        self.memory["records"].append(dict(deepcopy(self.record("M01")), id="M09", summary="Only in the working tree."))
        self.save()
        working = self.audit()
        self.assertEqual(working["snapshot"]["snapshot_kind"], "working_tree")
        self.assertTrue(working["snapshot"]["provisional"])
        self.assertTrue(working["snapshot"]["dirty"])
        self.assertIn("memory:M09", [r["key"] for r in working["records"]])
        at_commit = self.audit("--ref", committed)
        self.assertEqual({k: at_commit["snapshot"][k] for k in ("snapshot_kind", "provisional", "revision")},
                         {"snapshot_kind": "commit", "provisional": False, "revision": committed})
        self.assertEqual(at_commit["snapshot"]["object_store"], {"shallow": False, "partial": False})
        self.assertNotIn("memory:M09", [r["key"] for r in at_commit["records"]])
        self.assertEqual(at_commit["catalogs"]["memory"]["sha256"], self.blob_digest(committed, "docs/workflow/memory.json"))

    def test_unavailable_commit_and_inconsistent_working_tree(self):
        result = self.audit("--ref", "9" * 40, expect=1)
        self.assertIn("9" * 40, result["errors"][0])
        self.assertIn("nothing was fetched", result["errors"][0])
        self.record("M01")["related_capabilities"] = ["planned-capability"]
        self.save()
        working = self.audit(expect=1)
        self.assertIn("catalog_inconsistent", " ".join(working["errors"]))
        self.assertEqual(self.audit("--ref", self.first)["snapshot"]["revision"], self.first)

    def test_recorded_observed_main_never_selects_the_snapshot(self):
        self.write("docs/later.md", "Later.\n")
        later = self.commit("Later")
        self.current["observed_main"] = self.first
        self.save()
        result = self.audit()
        self.assertEqual(result["snapshot"]["head"], later)
        for code in (inspect.getsource(workflow_memory), inspect.getsource(Project.memory_audit),
                     inspect.getsource(Project.validate_catalogs), inspect.getsource(chat_workflow.main)):
            self.assertNotIn("observed_main", code)

    def test_audit_writes_nothing_contacts_nothing_and_runs_no_record_text(self):
        self.bind_feature(self.first)
        canary = self.base / "canary"
        self.record("M01")["summary"] = f"$(touch {canary}); rm -rf {self.root}"
        self.record("M02")["source_bindings"][0]["locator"] = f"`touch {canary}`"
        self.reviewed(self.record("M02"), self.first)
        head = self.commit("Hostile text")
        before = self.full_snapshot()
        calls = []
        real = subprocess.run

        def record(argv, *arguments, **options):
            calls.append(list(argv))
            return real(argv, *arguments, **options)

        with patch.object(socket.socket, "connect", side_effect=AssertionError("network")), \
                patch.object(socket, "create_connection", side_effect=AssertionError("network")), \
                patch.object(workflow_memory.subprocess, "run", record):
            for args in ((), ("--ref", head), ("--path", "src/feature.py")):
                self.audit(*args)
        self.assertEqual(self.full_snapshot(), before, "The audit changed a file, the index or a ref.")
        self.assertFalse(canary.exists())
        self.assertTrue(all(argv[0] == "git" and "-c" in argv for argv in calls))
        self.assertTrue(all(argv[argv.index("-C") + 2] in {"cat-file", "config", "ls-files", "ls-tree", "rev-parse", "status", "symbolic-ref"} for argv in calls))



class MigrationTests(LegacyMixin, GitFixture):
    """TASK-012: the explicit migration, its conservative defaults, its guarded write and MEM-AC-01."""

    def setUp(self):
        super().setUp()
        self.legacy_memory, self.legacy_knowledge = self.install_legacy()
        # The migration names the revision of its contract, so the project holds the contract document.
        self.write("docs/workflow/MEMORY-SCHEMA-MAPPING.md", (HERE.parent / "docs/workflow/MEMORY-SCHEMA-MAPPING.md").read_bytes())
        self.baseline = self.git_commit_files("Pre-migration catalogs")

    def git_commit_files(self, message):
        self.git("add", "-A")
        self.git("commit", "--quiet", "--no-verify", "-m", message)
        return self.git("rev-parse", "HEAD")

    def migrate(self, *args, expect=0):
        code, output = self.run_cli("memory-migrate", *args)
        result = json.loads(output)
        self.assertEqual(code, expect, result)
        return result

    def test_candidate_is_written_only_outside_the_checkout(self):
        before = self.full_snapshot()
        result = self.migrate("--output-dir", str(self.base / "candidate"))
        self.assertEqual((result["mode"], result["written"]), ("candidate", []))
        self.assertEqual(sorted(p.name for p in (self.base / "candidate").iterdir()), ["MAPPING-REPORT.json", "knowledge.json", "memory.json"])
        self.assertEqual(self.full_snapshot(), before, "A candidate run changed the checkout.")
        for target, fragment in ((self.root / "build" / "candidate", "must be outside the checkout"),
                                 (self.base / "candidate", "must be new or empty")):
            refused = self.migrate("--output-dir", str(target), expect=1)
            self.assertIn(fragment, refused["errors"][0])
        self.assertIn("give --output-dir for a candidate", self.migrate(expect=1)["errors"][0])
        self.assertEqual(self.full_snapshot(), before)

    def test_every_field_is_kept_and_only_conservative_defaults_are_added(self):
        self.migrate("--output-dir", str(self.base / "candidate"))
        memory = json.loads((self.base / "candidate/memory.json").read_text())
        knowledge = json.loads((self.base / "candidate/knowledge.json").read_text())
        self.assertEqual((memory["schema_version"], knowledge["schema_version"]), (2, 2))
        for old, new in zip(self.legacy_memory["records"], memory["records"], strict=True):
            self.assertEqual(list(new)[:len(old)], list(old), "The order of the version-1 fields changed.")
            self.assertEqual({k: new[k] for k in old}, old)
            self.assertEqual({k: new[k] for k in new if k not in old}, V2_MEMORY_DEFAULTS)
        for group in ("terms", "capabilities"):
            for old, new in zip(self.legacy_knowledge[group], knowledge[group], strict=True):
                self.assertEqual({k: new[k] for k in old}, old)
                self.assertEqual({k: new[k] for k in new if k not in old}, V2_KNOWLEDGE_DEFAULTS)
        self.assertEqual(knowledge["relationships"], self.legacy_knowledge["relationships"])
        report = json.loads((self.base / "candidate/MAPPING-REPORT.json").read_text())
        self.assertEqual(report["contract"]["path"], "docs/workflow/MEMORY-SCHEMA-MAPPING.md")
        self.assertEqual(len(report["entries"]), 19 + 12 + 9)
        first = report["entries"][0]
        self.assertEqual(first["carried_over"], list(self.legacy_memory["records"][0]))
        self.assertEqual({a["field"]: a["value"] for a in first["added"]}, V2_MEMORY_DEFAULTS)
        self.assertTrue(all(a["reason"] for entry in report["entries"] for a in entry["added"]))
        # The diff is the new fields, a comma after each former last field and the schema line; nothing is reformatted.
        for name in ("memory", "knowledge"):
            old_lines = (FIXTURES / f"{name}-v1.json").read_text().splitlines()
            new_lines = (self.base / f"candidate/{name}.json").read_text().splitlines()
            import difflib
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old_lines, new_lines, autojunk=False).get_opcodes():
                self.assertNotEqual(tag, "delete", name)
                if tag == "replace":
                    for a, b in zip(old_lines[i1:i2], new_lines[j1:j1 + i2 - i1]):
                        self.assertTrue(b == a + "," or ('"schema_version": 1' in a and '"schema_version": 2' in b), (a, b))

    def test_write_needs_the_expected_digests_and_a_second_run_changes_nothing(self):
        memory_file, knowledge_file = (self.root / "docs/workflow/memory.json"), (self.root / "docs/workflow/knowledge.json")
        digests = {name: digest(f.read_bytes()) for name, f in (("memory", memory_file), ("knowledge", knowledge_file))}
        before = self.full_snapshot()
        stale = self.migrate("--write", "--expect-memory-sha256", "0" * 64, "--expect-knowledge-sha256", digests["knowledge"], expect=1)
        self.assertIn("differs from the expected SHA-256; nothing was written", stale["errors"][0])
        self.assertEqual(self.full_snapshot(), before)
        result = self.migrate("--write", "--expect-memory-sha256", digests["memory"], "--expect-knowledge-sha256", digests["knowledge"])
        self.assertEqual(result["written"], ["docs/workflow/memory.json", "docs/workflow/knowledge.json"])
        self.assertTrue(Project(self.root).validate()["passed"], "The migrated catalogs validate as schema 2.")
        migrated = {name: f.read_bytes() for name, f in (("memory", memory_file), ("knowledge", knowledge_file))}
        again = self.migrate("--write", "--expect-memory-sha256", digest(migrated["memory"]),
                             "--expect-knowledge-sha256", digest(migrated["knowledge"]))
        self.assertEqual(again["written"], [])
        self.assertFalse(again["report"]["changed"])
        self.assertTrue(all(not entry["added"] for entry in again["report"]["entries"]))
        self.assertEqual({name: f.read_bytes() for name, f in (("memory", memory_file), ("knowledge", knowledge_file))}, migrated)

    def test_comparison_reads_the_pre_migration_bytes_from_git_history(self):
        files = {name: self.root / f"docs/workflow/{name}.json" for name in ("memory", "knowledge")}
        self.migrate("--write", "--expect-memory-sha256", digest(files["memory"].read_bytes()),
                     "--expect-knowledge-sha256", digest(files["knowledge"].read_bytes()))
        result = self.migrate("--compare-to", self.baseline)
        self.assertTrue(result["passed"], result["differences"])
        self.assertEqual(result["baseline"]["memory"]["sha256"], PRE_MIGRATION_SHA256["memory-v1.json"])
        self.assertEqual(result["baseline"]["memory"]["git_blob"], "826f3980917f5b23a3b4cfbdb711370e8eeb4f8f")
        self.assertEqual((result["sections"]["memory"]["unchanged"], result["sections"]["terms"]["unchanged"],
                          result["sections"]["capabilities"]["unchanged"], result["sections"]["relationships"]["unchanged"]),
                         (19, 12, 9, 9))
        migrated = json.loads(files["memory"].read_text())
        migrated["records"][4]["summary"] += " Reworded."
        migrated["records"][10]["supersedes"] = None
        files["memory"].write_bytes(workflow_memory.serialize(migrated))
        changed = self.migrate("--compare-to", self.baseline, expect=1)
        self.assertEqual({(d["id"], d["field"]) for d in changed["differences"]},
                         {("MEM-005", "summary"), ("memory-c265-next-interface", "supersedes")})

    def test_interrupted_write_names_what_was_replaced(self):
        files = {name: self.root / f"docs/workflow/{name}.json" for name in ("memory", "knowledge")}
        digests = {name: digest(f.read_bytes()) for name, f in files.items()}
        real = workflow_memory.replace_file

        def fail_on_knowledge(target, data):
            if target.name == "knowledge.json":
                raise OSError("disk full")
            real(target, data)

        with patch.object(workflow_memory, "replace_file", fail_on_knowledge):
            result = self.migrate("--write", "--expect-memory-sha256", digests["memory"], "--expect-knowledge-sha256", digests["knowledge"],
                                  expect=1)
        self.assertIn("already replaced: docs/workflow/memory.json", result["errors"][0])
        self.assertIn("catalog_inconsistent", " ".join(Project(self.root).validate()["errors"]), "The reader reports the mixed state.")

    def test_malformed_candidate_is_refused_without_a_traceback(self):
        self.migrate("--output-dir", str(self.base / "candidate"))
        candidate = json.loads((self.base / "candidate/memory.json").read_text())
        candidate["records"].append(deepcopy(candidate["records"][0]))
        (self.base / "candidate/memory.json").write_text(json.dumps(candidate))
        result = self.migrate("--compare-to", self.baseline, "--candidate-dir", str(self.base / "candidate"), expect=1)
        self.assertIn("records: duplicate id MEM-001", result["errors"][0])

    def test_no_read_command_calls_the_migration(self):
        with patch.object(workflow_memory, "migrate", side_effect=AssertionError("migration called")), \
                patch.object(workflow_memory, "replace_file", side_effect=AssertionError("write called")):
            for args in (("check", "--json"), ("brief", "--json"), ("lookup", "hinge", "--json"), ("memory-audit",)):
                code, output = self.run_cli(*args)
                self.assertEqual(code, 0, output)



class ReviewFindingTests(GitFixture):
    """Negative cases from the independent review of a048bb3e (M1 to M5, O1, O3 to O6), on real bytes."""

    RECEIPT = {"command": "python -m unittest tests/test_feature.py", "observed_at": "2026-11-28T11:00:00Z",
               "tested_revision": None, "tested_base": None, "tested_dirty": False, "tested_patch_sha256": None,
               "environment": "CPython 3.12.13, macOS arm64", "outcome": "passed",
               "outputs": [{"path": "evidence/run.log", "sha256": "1" * 64}], "scope": "One fixture test", "known_baseline_failures": []}

    def test_support_needs_the_unchanged_reviewed_record(self):
        self.bind_feature(self.first)
        self.commit("Review")
        self.assertEqual(self.entry(self.audit(), "memory:M02")["historical_support"], "supported")
        record = self.record("M02")
        record["summary"] = "The feature value is one on every platform and in every release."
        record["limitations"] = []
        self.commit("Broaden the claim after its review")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual((entry["identity_check"], entry["historical_support"], entry["current_applicability"]),
                         ("passed", "unverified", "needs_review"))
        self.assertIn("changed after its review", " ".join(d["explanation"] for d in entry["diagnostics"]))
        self.setUp()
        self.bind_feature(self.first)
        self.write("evidence/other.json", '{"outcome": "unrelated"}\n')
        revision = self.commit("Another file")
        record = self.record("M02")
        record["sources"][2] = "evidence/other.json"
        record["source_bindings"][2] = self.binding("result", "evidence/other.json", role="artifact", revision=revision,
                                                    sha256=self.blob_digest(revision, "evidence/other.json"), basis="git_blob")
        self.commit("Replace the reviewed evidence without a review")
        self.assertEqual(self.entry(self.audit(), "memory:M02")["historical_support"], "unverified")

    def test_lfs_pointer_is_no_evidence_and_no_receipt(self):
        pointer = b"version https://git-lfs.github.com/spec/v1\noid sha256:" + b"b" * 64 + b"\nsize 2048\n"
        self.write("evidence/archive.zip", pointer)
        revision = self.commit("An LFS pointer")
        record = self.record("M02")
        record["claim_class"] = "implementation_observation"
        record["sources"] = ["src/feature.py", "evidence/archive.zip"]
        record["source_bindings"] = [self.binding("archive", "evidence/archive.zip", role="artifact", revision=revision,
                                                  sha256=digest(pointer), basis="git_blob")]
        self.reviewed(record, revision)
        self.commit("Pointer as the only evidence")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(entry["historical_support"], "unverified")
        self.assertEqual((entry["binding_checks"][0]["evidence"], entry["binding_checks"][0]["pointer_matches"]), ("unverified", True))
        self.assertIn("lfs_pointer_only", self.codes(entry))
        record["claim_class"] = "execution_result"
        record["source_bindings"] = [dict(self.binding("receipt", "evidence/archive.zip", role="receipt", revision=revision,
                                                       sha256=digest(pointer), basis="git_blob"),
                                          receipt=dict(self.RECEIPT, tested_revision=revision))]
        self.reviewed(record, revision)
        self.commit("Pointer as the receipt")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertIsNone(entry["execution"]["observed"])
        self.assertIn("receipt_required", self.codes(entry))

    def test_altered_lfs_pointer_is_a_mismatch(self):
        pointer = b"version https://git-lfs.github.com/spec/v1\noid sha256:" + b"b" * 64 + b"\nsize 2048\n"
        other = b"version https://git-lfs.github.com/spec/v1\noid sha256:" + b"c" * 64 + b"\nsize 4096\n"
        self.write("evidence/archive.zip", pointer)
        revision = self.commit("An LFS pointer")
        record = self.record("M02")
        record["claim_class"] = "implementation_observation"
        record["sources"] = ["src/feature.py", "evidence/archive.zip"]
        for key, pinned, recorded in (("unpinned", None, pointer), ("pinned", revision, other)):
            with self.subTest(binding=key):
                record["source_bindings"] = [self.binding("archive", "evidence/archive.zip", role="artifact", revision=pinned,
                                                          sha256=digest(recorded), basis="git_blob" if pinned else "working_tree")]
                self.reviewed(record, revision)
                self.commit(f"Bind the pointer ({key})")
                if pinned is None:
                    self.write("evidence/archive.zip", other)
                entry = self.entry(self.audit(), "memory:M02")
                self.assertEqual((entry["binding_checks"][0]["evidence"], entry["historical_support"], entry["identity_check"]),
                                 ("mismatch", "mismatch", "failed"))
                self.assertEqual(entry["binding_checks"][0]["pointer_matches"], False)
                self.assertIn("evidence_mismatch", self.codes(entry))
                self.git("checkout", "--", "evidence/archive.zip")

    def test_unusable_review_gives_no_applicability_verdict(self):
        self.bind_feature(self.first)
        self.reviewed(self.record("M02"), self.first, applicability="not_applicable")
        self.commit("A not-applicable verdict")
        self.assertEqual(self.entry(self.audit(), "memory:M02")["current_applicability"], "not_applicable")
        self.record("M02")["summary"] = "The feature value is three."
        self.commit("Change the record after its review")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(entry["current_applicability"], "needs_review")
        self.assertIn("cannot be used", " ".join(d["explanation"] for d in entry["diagnostics"]))

    def test_receipt_needs_its_pinned_commit_also_at_a_commit(self):
        record = self.record("M02")
        record["claim_class"] = "execution_result"
        record["sources"] = ["src/feature.py", "evidence/result.json"]
        record["source_bindings"] = [dict(self.binding("receipt", "evidence/result.json", role="receipt",
                                                       sha256=digest(b'{"outcome": "passed"}\n'), basis="working_tree"),
                                          receipt=dict(self.RECEIPT, tested_revision=self.first))]
        self.reviewed(record, self.first)
        head = self.commit("An unpinned receipt, committed without check")
        fragment = "a receipt names the commit that publishes it"
        self.assertIn(fragment, " ".join(self.audit("--ref", head, expect=1)["errors"]))
        self.assertIn(fragment, " ".join(self.audit(expect=1)["errors"]))

    def test_audit_entries_carry_the_recorded_sources_bindings_and_review(self):
        self.bind_feature(self.first)
        self.record("M02")["source_bindings"][0]["locator"] = "VALUE"
        self.reviewed(self.record("M02"), self.first)
        self.commit("Review")
        entry = self.entry(self.audit(), "memory:M02")
        record = self.record("M02")
        self.assertEqual(entry["sources"], record["sources"])
        self.assertEqual(entry["source_bindings"], record["source_bindings"])
        self.assertEqual(entry["review"], record["review"])
        self.assertEqual(entry["review"]["reviewer"], "fixture reviewer")

    def test_deleted_evidence_only_citation_is_reported(self):
        self.bind_feature(self.first)
        self.commit("Review")
        (self.root / "evidence/result.json").unlink()
        head = self.commit("Delete the retained result")
        self.assertTrue(Project(self.root).validate()["passed"])
        for result in (self.audit(), self.audit("--ref", head)):
            entry = self.entry(result, "memory:M02")
            missing = [d for d in entry["diagnostics"] if d["code"] == "missing_at_target"]
            self.assertTrue(missing and "evidence/result.json" in missing[0]["source"], entry["diagnostics"])
            self.assertEqual(entry["historical_support"], "supported", "The pinned bytes remain the evidence.")

    def test_reviewed_current_needs_established_support(self):
        self.bind_feature(self.first)
        record = self.record("M02")
        record["claim_class"] = "legacy_unclassified"
        self.reviewed(record, self.first)
        self.commit("A review of an unclassified record")
        self.assertEqual(self.entry(self.audit(), "memory:M02")["current_applicability"], "needs_review")
        record["claim_class"] = "implementation_observation"
        self.reviewed(record, self.first, support="insufficient")
        self.commit("A current verdict on insufficient support")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertEqual(entry["current_applicability"], "needs_review")
        self.assertIn("historical support is unverified", " ".join(d["explanation"] for d in entry["diagnostics"]))

    def test_index_flags_do_not_hide_a_changed_input(self):
        self.bind_feature(self.first)
        self.commit("Review")
        self.git("update-index", "--assume-unchanged", "src/feature.py")
        self.write("src/feature.py", "VALUE = 2\n")
        self.assertEqual(self.git("status", "--porcelain"), "", "Git itself no longer sees the change.")
        result = self.audit()
        entry = self.entry(result, "memory:M02")
        self.assertIn("source_changed", self.codes(entry))
        self.assertEqual(entry["current_applicability"], "needs_review")
        self.assertEqual(result["snapshot"]["paths_with_hiding_index_flags"], ["src/feature.py"])

    def test_absent_commit_is_explained_by_the_object_store(self):
        record = self.record("M02")
        record["claim_class"] = "implementation_observation"
        record["sources"] = ["src/feature.py", "src/never.py"]
        record["source_bindings"] = [self.binding("never", "src/never.py", role="implementation", revision="7" * 40,
                                                  sha256="8" * 64, basis="git_blob")]
        self.commit("A pin to a commit that never existed here")
        result = self.audit()
        self.assertEqual(result["snapshot"]["object_store"], {"shallow": False, "partial": False})
        entry = self.entry(result, "memory:M02")
        self.assertEqual(entry["historical_support"], "unavailable")
        self.assertIn("neither shallow nor partial", " ".join(d["explanation"] for d in entry["diagnostics"]))

    def test_review_metadata_is_checked(self):
        for change, fragment in ((lambda review: review.update(reviewed_at="2099-01-01T00:00:00Z"), "after the time of this assessment"),
                                 (lambda review: review.update(inspected_revision="6" * 40), "not in the local object store")):
            with self.subTest(fragment=fragment):
                self.setUp()
                self.bind_feature(self.first)
                change(self.record("M02")["review"])
                self.commit("Questionable review metadata")
                entry = self.entry(self.audit(), "memory:M02")
                self.assertEqual((entry["historical_support"], entry["current_applicability"]), ("unverified", "needs_review"))
                self.assertIn(fragment, " ".join(d["explanation"] for d in entry["diagnostics"]))

    def test_receipt_with_two_tested_identities_is_insufficient(self):
        record = self.record("M02")
        record["claim_class"] = "execution_result"
        record["sources"] = ["src/feature.py", "evidence/result.json"]
        record["source_bindings"] = [dict(self.binding("receipt", "evidence/result.json", role="receipt", revision=self.first,
                                                       sha256=self.blob_digest(self.first, "evidence/result.json"), basis="git_blob"),
                                          receipt=dict(self.RECEIPT, tested_revision=self.first, tested_base=self.first,
                                                       tested_patch_sha256="9" * 64))]
        self.reviewed(record, self.first)
        self.commit("Two identities")
        entry = self.entry(self.audit(), "memory:M02")
        self.assertIsNone(entry["execution"]["observed"])
        self.assertIn("one tested code identity", " ".join(d["explanation"] for d in entry["diagnostics"]))


if __name__ == "__main__":
    unittest.main()


# --- M2: ranked recall, the generated summary and the catalog update sequence -----------------------

REPOSITORY = HERE.parent
RANKED_KEYS = {"output_schema", "query", "mode", "method", "terms", "alias_table", "snapshot", "limits", "lifecycle", "filters",
               "counts", "matches", "omitted", "notices", "notice", "catalogs"}


def literal_reference(memory, knowledge, query):
    """The literal search as it was before M2, restated independently: every word in the listed fields."""
    words = query.casefold().split()
    found = []
    for kind, records in (("memory", memory["records"]), ("term", knowledge["terms"]), ("capability", knowledge["capabilities"])):
        for record in records:
            corpus = " ".join(str(record.get(k, "")) for k in
                              ("id", "summary", "scope", "term", "definition", "name", "description", "limits")).casefold()
            if all(word in corpus for word in words):
                found.append({"kind": kind, "record": record})
    return found


class RankedFixture(GitFixture):
    """A fixture project with a superseded pair, a browser-scoped record, a capability link and a reviewed record."""

    def setUp(self):
        super().setUp()
        self.memory["records"] += [
            dict({"id": "M03", "kind": "open_question", "status": "superseded", "supersedes": None,
                  "summary": "Historical hinge admission remains unfinished.", "scope": "Queued hinge work",
                  "sources": ["docs/decision.md"], "recorded_at": "2026-11-18"}, **deepcopy(V2_MEMORY_DEFAULTS)),
            dict({"id": "M04", "kind": "lesson", "status": "current", "supersedes": "M03",
                  "summary": "Historical hinge admission is implemented within finite limits.", "scope": "Hinge work",
                  "sources": ["docs/decision.md"], "recorded_at": "2026-11-20"}, **deepcopy(V2_MEMORY_DEFAULTS)),
            dict({"id": "M05", "kind": "decision", "status": "current", "supersedes": None,
                  "summary": "Browser sessions require a saved handoff ZIP.", "scope": "Browser workflow",
                  "sources": ["docs/workflow/HANDOFF.md"], "recorded_at": "2026-11-18"}, **deepcopy(V2_MEMORY_DEFAULTS))]
        self.record("M04")["related_capabilities"] = ["admission"]
        self.record("M04")["limitations"] = ["Finite profile only"]
        self.record("M05")["tags"] = ["browser-handoff"]
        self.record("M05")["applicability"] = {"conditions": ["Browser threads"], "execution_modes": ["browser"],
                                               "environments": [], "check_bindings": []}
        self.knowledge["capabilities"].append(dict({"id": "admission", "name": "Historical hinge admission",
                                                    "description": "Admits exact original bytes", "status": "partial",
                                                    "sources": ["docs/decision.md"], "limits": "Finite profile only"},
                                                   **deepcopy(V2_KNOWLEDGE_DEFAULTS)))
        self.base_commit = self.commit("Ranked fixture")

    def ranked(self, query, *options, expect=0, root=None):
        output = io.StringIO()
        with redirect_stdout(output):
            code = main(["--root", str(root or self.root), "lookup", query, "--mode", "ranked", "--json", *options])
        result = json.loads(output.getvalue())
        self.assertEqual(code, expect, result)
        return result

    @staticmethod
    def ids(result):
        return [m["id"] for m in result["matches"]]


class LiteralCompatibilityTests(LegacyMixin, RankedFixture):
    """MEM-AC-22: lookup without a mode keeps its keys, records and semantics for both catalog versions."""

    QUERIES = ("hinge admission", "accepted source", "Browser", "feature", "nothing-like-this")

    def check_literal(self):
        project = Project(self.root)
        self.assertTrue(project.validate()["passed"])
        for query in self.QUERIES:
            with self.subTest(query=query):
                code, default = self.run_cli("lookup", query)
                self.assertEqual(code, 0, default)
                _, explicit = self.run_cli("lookup", query, "--mode", "literal")
                _, json_flag = self.run_cli("lookup", query, "--json")
                self.assertEqual(default, explicit)
                self.assertEqual(default, json_flag)
                result = json.loads(default)
                self.assertEqual(set(result), {"query", "matches", "method", "notice"})
                self.assertEqual(result["method"], "literal case-insensitive AND search; no inference")
                self.assertEqual(result["matches"], literal_reference(project.memory, project.knowledge, query))

    def test_version_two_catalogs(self):
        self.check_literal()

    def test_version_one_catalogs(self):
        self.install_legacy()
        self.check_literal()

    def test_ranked_options_are_refused_without_the_ranked_mode(self):
        for option in (("--limit", "3"), ("--include-history",), ("--ref", self.base_commit), ("--tag", "workflow")):
            with self.subTest(option=option), redirect_stdout(io.StringIO()), patch("sys.stderr", io.StringIO()):
                with self.assertRaises(SystemExit) as raised:
                    main(["--root", str(self.root), "lookup", "hinge", *option])
                self.assertEqual(raised.exception.code, 2)


class RankingTests(RankedFixture):
    """REQ-029 and MEM-AC-12: a deterministic keyword ranking over the curated entries."""

    def test_output_carries_schema_records_bindings_reasons_and_notice(self):
        self.bind_feature(self.base_commit)
        self.commit("Bind M02")
        result = self.ranked("feature value")
        self.assertEqual(set(result), RANKED_KEYS)
        self.assertEqual(result["output_schema"], "ontokin.memory-lookup/1")
        self.assertIn(chat_workflow.NOTICE, result["notice"])
        first = result["matches"][0]
        self.assertEqual(first["id"], "M02")
        self.assertEqual(first["record"], self.record("M02"), "The original record must be returned unchanged.")
        self.assertEqual(first["record"]["source_bindings"], self.record("M02")["source_bindings"])
        self.assertEqual(first["limitations"], ["Fixture feature only"])
        self.assertTrue(first["reasons"])
        self.assertEqual(first["assessment"]["historical_support"], "supported")
        self.assertIn("diagnostics", first)

    def test_any_informative_term_matches_and_strong_signals_weigh_more(self):
        # One informative word is enough, unlike the literal AND search.
        self.assertIn("M04", self.ids(self.ranked("Is admission finished yet?")))
        self.assertEqual(sorted(self.ids(self.ranked("Can I find the admission rules, please?"))), ["M04", "admission"])
        # An exact ID outranks every text match.
        self.assertEqual(self.ids(self.ranked("M05"))[0], "M05")
        # Case and punctuation do not matter; the technical token stays whole.
        self.assertEqual(self.ids(self.ranked("HISTORICAL, hinge; admission!")), self.ids(self.ranked("historical hinge admission")))
        tokens = workflow_memory.query_terms("Read docs/workflow/HANDOFF.md and sign-equivalence")
        self.assertIn("docs/workflow/handoff.md", tokens)
        self.assertIn("sign-equivalence", tokens)
        # Tags, limitations and source paths are searched.
        self.assertEqual(self.ids(self.ranked("browser-handoff"))[0], "M05")
        self.assertIn("M04", self.ids(self.ranked("finite profile")))
        self.assertIn("M05", self.ids(self.ranked("docs/workflow/HANDOFF.md")))
        # Word forms are normalized, not words replaced by other words.
        self.assertEqual(workflow_memory.stem("committed"), workflow_memory.stem("commit"))
        self.assertEqual(workflow_memory.stem("logs"), workflow_memory.stem("log"))
        self.assertNotEqual(workflow_memory.stem("timeout"), workflow_memory.stem("timed"))

    def test_several_terms_and_a_phrase_outrank_one_term(self):
        result = self.ranked("saved handoff ZIP browser")
        self.assertEqual(result["matches"][0]["id"], "M05")
        scores = {m["id"]: m["score"] for m in result["matches"]}
        self.assertTrue(all(scores["M05"] > score for key, score in scores.items() if key != "M05"))
        self.assertTrue(any(reason.startswith("phrase") for reason in result["matches"][0]["reasons"]))

    def test_evidence_breaks_ties_only_and_ids_break_the_rest(self):
        twin = dict(deepcopy(self.record("M02")), id="M00")
        self.memory["records"].append(twin)
        self.bind_feature(self.base_commit)
        self.commit("A reviewed record and an unreviewed twin with the same text")
        result = self.ranked("feature value")
        self.assertEqual(self.ids(result)[:2], ["M02", "M00"], "Equal relevance: the reviewed record first.")
        self.assertEqual(result["matches"][0]["score"], result["matches"][1]["score"])
        # A reviewed record that is less relevant never rises above a more relevant one.
        self.assertEqual(self.ids(self.ranked("accepted source object meaning value"))[0], "M01")
        # Without any difference the record ID decides.
        self.record("M02")["review"] = None
        self.record("M02")["applicability"] = None
        self.save()
        self.assertEqual(self.ids(self.ranked("feature value"))[:2], ["M00", "M02"])

    def test_identical_query_gives_identical_bytes(self):
        outputs = set()
        for _ in range(3):
            code, output = self.run_cli("lookup", "hinge admission source", "--mode", "ranked", "--json")
            self.assertEqual(code, 0)
            outputs.add(output)
        self.assertEqual(len(outputs), 1)

    def test_filters_restrict_as_named(self):
        self.assertEqual(self.ids(self.ranked("hinge admission", "--kind", "capability")), ["admission"])
        self.assertEqual(self.ids(self.ranked("hinge admission", "--kind", "lesson")), ["M04"])
        self.assertEqual(self.ids(self.ranked("hinge admission", "--capability", "admission")), ["M04", "admission"])
        self.assertEqual(self.ids(self.ranked("browser", "--tag", "browser-handoff")), ["M05"])
        self.assertEqual(self.ids(self.ranked("hinge admission", "--status", "superseded")), ["M03"])
        self.assertIn("unknown-capability", " ".join(self.ranked("hinge", "--capability", "unknown-capability", expect=1)["errors"]))
        self.assertIn("lookup --tag", " ".join(self.ranked("hinge", "--tag", "not-a-tag", expect=1)["errors"]))

    def test_search_text_comes_from_the_catalogs_only(self):
        self.write("docs/decision.md", "The accepted decision mentions zebra.\n")
        self.commit("A cited file with a word that no catalog holds")
        result = self.ranked("zebra")
        self.assertEqual(result["matches"], [])
        self.assertEqual(result["counts"]["candidates"], 0)
        for code in (inspect.getsource(workflow_memory.search_fields), inspect.getsource(workflow_memory.ranked_lookup)):
            self.assertNotIn("read_bytes", code)
            self.assertNotIn("open(", code)


class RecallBoundsTests(RankedFixture):
    """REQ-030, REQ-032 and MEM-AC-11/12: bounded default recall, warnings, counts and exact-ID navigation."""

    def test_default_returns_current_guidance_and_counts_the_predecessor(self):
        result = self.ranked("historical hinge admission")
        self.assertIn("M04", self.ids(result))
        self.assertNotIn("M03", self.ids(result))
        self.assertEqual(result["counts"]["excluded_statuses"], {"superseded": 1})
        history = self.ranked("historical hinge admission", "--include-history")
        old = next(m for m in history["matches"] if m["id"] == "M03")
        self.assertEqual(old["status"], "superseded")
        self.assertEqual(old["warnings"][0]["code"], "status_superseded")
        self.assertIn("M04", old["warnings"][0]["message"])
        self.assertEqual(old["navigation"]["successors"], ["M04"])

    def test_exact_id_shows_status_and_both_directions(self):
        result = self.ranked("M03")
        self.assertEqual(self.ids(result)[0], "M03")
        self.assertEqual(result["matches"][0]["status"], "superseded")
        self.assertEqual(result["matches"][0]["navigation"]["successor_chain"], ["M04"])
        newer = self.ranked("M04")["matches"][0]
        self.assertEqual(newer["navigation"]["predecessor_chain"], ["M03"])

    def test_real_catalogs_navigate_the_mem_005_chain(self):
        # The repository's own catalogs, read directly: a copy of the source made for a check run need not
        # hold every file that the task records cite, and this case concerns the catalogs only.
        memory, knowledge = (workflow_memory.parse_json((REPOSITORY / f"docs/workflow/{name}.json").read_bytes(), name)
                             for name in ("memory", "knowledge"))
        snapshot = workflow_memory.WorkingTree(REPOSITORY)
        first = workflow_memory.ranked_lookup(memory, knowledge, snapshot, "MEM-005")["matches"][0]
        self.assertEqual((first["id"], first["status"]), ("MEM-005", "superseded"))
        self.assertEqual(first["navigation"]["successors"], ["memory-c265-next-interface"])
        self.assertEqual(first["navigation"]["successor_chain"], ["memory-c265-next-interface", "memory-c266-input-binding"])
        words = workflow_memory.ranked_lookup(memory, knowledge, snapshot, "independent source hinge observation unfinished")
        self.assertNotIn("MEM-005", [m["id"] for m in words["matches"]], "Free text must not return superseded guidance by default.")
        self.assertEqual(words["counts"]["excluded_statuses"].get("superseded"), 2)

    def test_limit_budget_and_counts(self):
        for index in range(30):
            self.memory["records"].append(dict(deepcopy(self.record("M01")), id=f"N{index:02d}",
                                               summary=f"Accepted source note {index} on object meaning."))
        self.save()
        default = self.ranked("accepted source")
        self.assertEqual(len(default["matches"]), 5)
        self.assertEqual(default["limits"]["limit"], 5)
        self.assertEqual(default["limits"]["budget_chars"], 20_000)
        self.assertIn("characters", default["limits"]["unit"])
        self.assertGreater(default["counts"]["beyond_limit"], 0)
        reduced = self.ranked("accepted source", "--limit", "50", "--budget-chars", "200000")
        self.assertEqual(len(reduced["matches"]), 20)
        self.assertIn("reduced to the maximum of 20", " ".join(reduced["notices"]))
        self.assertIn("--limit", " ".join(self.ranked("accepted source", "--limit", "0", expect=1)["errors"]))
        for key in ("candidates", "returned", "excluded_statuses", "with_diagnostics", "budget_omitted"):
            self.assertIn(key, default["counts"])
        tight = self.ranked("accepted source", "--budget-chars", "2500")
        self.assertLessEqual(tight["limits"]["used_chars"], 2500)
        self.assertTrue(tight["counts"]["compact_references"] + tight["counts"]["budget_omitted"] > 0)
        for match in tight["matches"]:
            self.assertIn("limitations", match)
            self.assertIn("warnings", match)
            self.assertIn("sources", match["record"])
            self.assertIn("source_bindings", match["record"])
        none = self.ranked("accepted source", "--budget-chars", "10")
        self.assertEqual(none["matches"], [])
        self.assertEqual(none["counts"]["budget_omitted"], len(none["omitted"]))
        self.assertTrue(all("budget" in item["reason"] for item in none["omitted"]))

    def test_review_warning_and_strict_mode(self):
        self.bind_feature(self.base_commit)
        self.commit("Bind M02")
        self.assertEqual(self.ids(self.ranked("feature value", "--applicable-only")), ["M02"])
        self.write("src/feature.py", "VALUE = 2\n")
        result = self.ranked("feature value")
        entry = next(m for m in result["matches"] if m["id"] == "M02")
        self.assertEqual(entry["assessment"]["current_applicability"], "needs_review")
        warning = next(w for w in entry["warnings"] if w["code"] == "needs_review")
        self.assertIn("impl", warning["message"])
        strict = self.ranked("feature value", "--applicable-only")
        self.assertEqual(strict["matches"], [])
        self.assertGreater(strict["counts"]["excluded_not_applicable"], 0)

    def test_no_match_is_an_empty_result(self):
        result = self.ranked("zebra quartz")
        self.assertEqual(result["matches"], [])
        self.assertEqual(result["counts"]["candidates"], 0)
        self.assertIn("nothing was generated", " ".join(result["notices"]))

    def test_execution_mode_scope_is_shown_and_never_a_local_rule(self):
        default = next(m for m in self.ranked("Do local sessions require the old browser ZIP?")["matches"] if m["id"] == "M05")
        self.assertEqual(default["record"]["applicability"]["execution_modes"], ["browser"])
        self.assertIn("execution_mode_scope", [w["code"] for w in default["warnings"]])
        local = self.ranked("browser handoff ZIP", "--execution-mode", "local")
        self.assertNotIn("M05", self.ids(local))
        self.assertEqual(local["counts"]["excluded_execution_mode"], 1)
        marked = next(m for m in self.ranked("browser handoff ZIP", "--execution-mode", "local", "--include-history")["matches"]
                      if m["id"] == "M05")
        self.assertIn("other_execution_mode", [w["code"] for w in marked["warnings"]])
        self.assertNotEqual(marked["assessment"]["current_applicability"], "reviewed_current")


class RankedSnapshotTests(RankedFixture):
    """REQ-031 and REQ-033 for the ranked lookup: one snapshot, read-only, offline."""

    def test_ref_reads_both_catalogs_from_one_commit(self):
        self.memory["records"].append(dict(deepcopy(self.record("M01")), id="M09", summary="Only in the working tree, zebra."))
        self.save()
        working = self.ranked("zebra")
        self.assertEqual({k: working["snapshot"][k] for k in ("snapshot_kind", "provisional", "dirty")},
                         {"snapshot_kind": "working_tree", "provisional": True, "dirty": True})
        self.assertEqual(self.ids(working), ["M09"])
        committed = self.ranked("zebra", "--ref", self.base_commit)
        self.assertEqual({k: committed["snapshot"][k] for k in ("snapshot_kind", "provisional", "revision")},
                         {"snapshot_kind": "commit", "provisional": False, "revision": self.base_commit})
        self.assertEqual(committed["matches"], [])
        self.assertEqual(committed["catalogs"]["memory"]["sha256"], self.blob_digest(self.base_commit, "docs/workflow/memory.json"))
        missing = self.ranked("zebra", "--ref", "9" * 40, expect=1)
        self.assertIn("nothing was fetched", missing["errors"][0])
        self.record("M01")["related_capabilities"] = ["planned-capability"]
        self.save()
        self.assertIn("catalog_inconsistent", " ".join(self.ranked("zebra", expect=1)["errors"]))
        self.assertEqual(self.ranked("zebra", "--ref", self.base_commit)["snapshot"]["revision"], self.base_commit)

    def test_read_commands_write_nothing_contact_nothing_and_run_no_record_text(self):
        """MEM-AC-13 across check, brief, both lookup modes, the summary check and the audit, with and without --ref."""
        self.bind_feature(self.base_commit)
        canary = self.base / "canary"
        self.record("M01")["summary"] = f"Accepted $(touch {canary}) source; `rm -rf {self.root}`"
        self.write("docs/workflow/KNOWLEDGE.md", f"# Guide\n\n{workflow_memory.render_summary(self.knowledge)}\n")
        head = self.commit("Hostile text and a guide")
        before = self.full_snapshot()
        calls = []
        real = subprocess.run

        def record(argv, *arguments, **options):
            calls.append((list(argv), dict(options.get("env") or {})))
            return real(argv, *arguments, **options)

        commands = [("check",), ("brief",), ("lookup", "accepted source"), ("lookup", "accepted source", "--mode", "ranked"),
                    ("lookup", "accepted source", "--mode", "ranked", "--ref", head), ("memory-audit",), ("memory-audit", "--ref", head),
                    ("knowledge-summary", "--check")]
        with patch.object(socket.socket, "connect", side_effect=AssertionError("network")), \
                patch.object(socket, "create_connection", side_effect=AssertionError("network")), \
                patch.object(workflow_memory.subprocess, "run", record), \
                patch.dict(os.environ, {"GIT_DIR": str(self.base / "elsewhere"), "GIT_WORK_TREE": str(self.base)}):
            for args in commands:
                with self.subTest(args=args):
                    code, output = self.run_cli(*args)
                    self.assertEqual(code, 0, output)
        self.assertEqual(self.full_snapshot(), before, "A read command changed a file, the index or a ref.")
        self.assertFalse(canary.exists())
        self.assertTrue(calls)
        for argv, environment in calls:
            self.assertEqual(argv[0], "git")
            self.assertEqual(environment.get("GIT_NO_LAZY_FETCH"), "1")
            self.assertFalse({"GIT_DIR", "GIT_WORK_TREE"} & set(environment))

    def test_unavailable_object_is_reported_and_the_scan_still_returns(self):
        self.bind_feature(self.base_commit)
        record = self.record("M02")
        record["source_bindings"][0]["use"] = "evidence"
        self.reviewed(record, self.base_commit)
        self.write("src/feature.py", "VALUE = 2\n")
        self.commit("Change the implementation after the pinned version")
        self.git("config", "uploadpack.allowfilter", "true")
        clone = self.base / "partial"
        self.git("clone", "--quiet", "--filter=blob:none", "file://" + str(self.root), str(clone), root=self.base)
        before = self.full_snapshot(clone)
        result = self.ranked("feature value", root=clone)
        entry = next(m for m in result["matches"] if m["id"] == "M02")
        self.assertEqual(entry["assessment"]["historical_support"], "unavailable")
        self.assertIn("support_unavailable", [w["code"] for w in entry["warnings"]])
        self.assertEqual(self.full_snapshot(clone), before)


class KnowledgeSummaryTests(GitFixture):
    """REQ-038 and MEM-AC-17: the generated section, its markers and its drift check."""

    def setUp(self):
        super().setUp()
        self.guide = self.root / "docs/workflow/KNOWLEDGE.md"
        self.head = "# Guide\n\nHand-written introduction.\n\n"
        self.tail = "\n\n## Maintain\n\nHand-written closing text.\n"
        self.write("docs/workflow/KNOWLEDGE.md", f"{self.head}{workflow_memory.SUMMARY_BEGIN}\nstale\n{workflow_memory.SUMMARY_END}{self.tail}")

    def summary(self, flag, expect=0):
        code, output = self.run_cli("knowledge-summary", flag)
        self.assertEqual(code, expect, output)
        return json.loads(output)

    def test_write_renders_only_between_the_markers_and_is_stable(self):
        self.assertTrue(self.summary("--check", expect=1)["drift"])
        result = self.summary("--write")
        self.assertTrue(result["written"])
        text = self.guide.read_text()
        self.assertTrue(text.startswith(self.head) and text.endswith(self.tail))
        self.assertIn("| `feature`: Feature | `partial` | Finite |", text)
        self.assertIn("do not edit by hand", text)
        first = self.guide.read_bytes()
        self.assertFalse(self.summary("--write")["written"])
        self.assertEqual(self.guide.read_bytes(), first)
        self.assertFalse(self.summary("--check")["drift"])

    def test_altered_capability_is_reported_and_the_check_writes_nothing(self):
        self.summary("--write")
        self.knowledge["capabilities"][0]["limits"] = "Finite | now wider"
        self.save()
        before = self.full_snapshot()
        result = self.summary("--check", expect=1)
        self.assertTrue(result["drift"])
        self.assertTrue(any("Finite \\| now wider" in line for line in result["diff"]))
        self.assertEqual(self.full_snapshot(), before)
        for args in (("check",), ("brief",), ("lookup", "feature"), ("lookup", "feature", "--mode", "ranked"), ("memory-audit",)):
            self.run_cli(*args)
        self.assertEqual(self.full_snapshot(), before, "A read command rendered the summary.")

    def test_markers_are_required(self):
        self.write("docs/workflow/KNOWLEDGE.md", "# Guide without markers\n")
        result = self.summary("--check", expect=1)
        self.assertIn("begin marker", " ".join(result["errors"]))


class UpdateSequenceTests(GitFixture):
    """REQ-040, REQ-041, MEM-AC-14 and MEM-AC-15: digest-guarded catalog updates and an interrupted one."""

    def setUp(self):
        super().setUp()
        self.paths = {"memory": "docs/workflow/memory.json", "knowledge": "docs/workflow/knowledge.json"}
        self.base_digests = {name: digest((self.root / path).read_bytes()) for name, path in self.paths.items()}

    def candidate(self, name, memory=None, knowledge=None):
        directory = self.base / name
        directory.mkdir()
        for key, document in (("memory", memory or self.memory), ("knowledge", knowledge or self.knowledge)):
            (directory / f"{key}.json").write_text(json.dumps(document, indent=2) + "\n")
        return directory

    def apply(self, directory, digests, *flags, expect=0):
        code, output = self.run_cli("memory-apply", "--candidate-dir", str(directory), "--expect-memory-sha256", digests["memory"],
                                    "--expect-knowledge-sha256", digests["knowledge"], *flags)
        result = json.loads(output)
        self.assertEqual(code, expect, result)
        return result

    def with_record(self, key, summary):
        memory = deepcopy(self.memory)
        memory["records"].append(dict(deepcopy(memory["records"][0]), id=key, summary=summary))
        return memory

    def test_second_candidate_from_the_same_base_is_refused_and_both_survive(self):
        first = self.candidate("writer-a", self.with_record("M10", "Writer A's lesson."))
        second = self.candidate("writer-b", self.with_record("M11", "Writer B's lesson."))
        second_bytes = {p.name: p.read_bytes() for p in second.iterdir()}
        planned = self.apply(first, self.base_digests)
        self.assertEqual([step["action"] for step in planned["plan"]], ["replace", "already_applied"])
        self.assertEqual(planned["written"], [])
        self.assertEqual(self.apply(first, self.base_digests, "--write")["written"], ["docs/workflow/memory.json"])
        after_first = (self.root / self.paths["memory"]).read_bytes()
        refused = self.apply(second, self.base_digests, "--write", expect=1)
        self.assertIn("another writer changed it", " ".join(refused["errors"]))
        self.assertEqual((self.root / self.paths["memory"]).read_bytes(), after_first, "Writer A's change was overwritten.")
        self.assertEqual({p.name: p.read_bytes() for p in second.iterdir()}, second_bytes, "Writer B's proposal was lost.")
        merged = json.loads(after_first)
        merged["records"].append(json.loads(second_bytes["memory.json"])["records"][-1])
        reconciled = self.candidate("reconciled", merged)
        now = {name: digest((self.root / path).read_bytes()) for name, path in self.paths.items()}
        self.apply(reconciled, now, "--write")
        self.assertEqual([r["id"] for r in json.loads((self.root / self.paths["memory"]).read_text())["records"]][-2:], ["M10", "M11"])

    def test_interrupted_coordinated_update_and_its_recovery(self):
        knowledge = deepcopy(self.knowledge)
        knowledge["capabilities"].append(dict(deepcopy(knowledge["capabilities"][0]), id="later", name="Later capability"))
        memory = deepcopy(self.memory)
        memory["records"][0]["related_capabilities"] = ["later"]
        directory = self.candidate("linked", memory, knowledge)
        committed = self.first
        real = workflow_memory.replace_file

        def fail_on_knowledge(target, data):
            if target.name == "knowledge.json":
                raise OSError("simulated interruption")
            real(target, data)

        with patch.object(workflow_memory, "replace_file", fail_on_knowledge):
            interrupted = self.apply(directory, self.base_digests, "--write", expect=1)
        self.assertIn("already replaced: docs/workflow/memory.json", " ".join(interrupted["errors"]))
        # The working tree now holds a mixed pair; the reader diagnoses it.
        code, output = self.run_cli("memory-audit")
        self.assertEqual(code, 1)
        self.assertIn("catalog_inconsistent", output)
        # A reader of the last commit gets the committed pair.
        audit = self.audit("--ref", committed)
        self.assertEqual(audit["catalogs"]["memory"]["sha256"], self.blob_digest(committed, self.paths["memory"]))
        self.assertEqual(audit["catalogs"]["knowledge"]["sha256"], self.blob_digest(committed, self.paths["knowledge"]))
        self.assertEqual(self.git("rev-parse", "HEAD"), committed, "Recovery must keep the committed state.")
        # Recovery inspects the actual files: the written file is reused, the other is replaced.
        retried = self.apply(directory, self.base_digests, "--write")
        self.assertEqual([step["action"] for step in retried["plan"]], ["already_applied", "replace"])
        self.assertEqual(retried["written"], ["docs/workflow/knowledge.json"])
        self.assertEqual(self.run_cli("check")[0], 0)

    def test_apply_needs_digests_an_outside_directory_and_a_valid_candidate(self):
        inside = self.root / "candidate"
        inside.mkdir()
        for name in ("memory", "knowledge"):
            (inside / f"{name}.json").write_bytes((self.root / self.paths[name]).read_bytes())
        self.assertIn("outside the checkout", " ".join(self.apply(inside, self.base_digests, expect=1)["errors"]))
        broken = deepcopy(self.memory)
        broken["records"][0]["status"] = "endorsed"
        before = self.full_snapshot()
        refused = self.apply(self.candidate("broken", broken), self.base_digests, "--write", expect=1)
        self.assertIn("does not validate", " ".join(refused["errors"]))
        self.assertEqual(self.full_snapshot(), before)
        code, output = self.run_cli("memory-apply", "--candidate-dir", str(self.base / "broken"), "--write")
        self.assertEqual(code, 1)
        self.assertIn("--expect-memory-sha256", output)


class CloseoutToolTests(GitFixture):
    """The tool parts of MEM-AC-10 and MEM-AC-16: the reverse map finds the affected capability, the
    summary check reports the needed update, and a repeated or empty closeout adds nothing."""

    def test_later_milestone_is_found_through_the_reverse_map_and_the_old_report_stays(self):
        self.write("evidence/report-old.md", "Milestone one: finite feature.\n")
        capability = self.knowledge["capabilities"][0]
        capability["sources"] = ["src/feature.py", "evidence/report-old.md"]
        self.write("docs/workflow/KNOWLEDGE.md", f"# Guide\n\n{workflow_memory.render_summary(self.knowledge)}\n")
        first = self.commit("Milestone one")
        old_report = (self.root / "evidence/report-old.md").read_bytes()
        self.write("src/feature.py", "VALUE = 1\nWIDER = True\n")
        self.write("evidence/report-two.md", "Milestone two: a wider feature.\n")
        self.commit("Milestone two")
        affected = self.audit("--path", "src/feature.py")
        self.assertIn("capability:feature", [r["key"] for r in affected["records"]])
        self.assertIn("capability:feature", [r["key"] for r in self.audit("--capability", "feature")["records"]])
        capability["sources"].append("evidence/report-two.md")
        capability["limits"] = "Finite; milestone two widens it"
        self.save()
        code, output = self.run_cli("knowledge-summary", "--check")
        self.assertEqual(code, 1)
        self.assertTrue(json.loads(output)["drift"])
        self.assertEqual(self.run_cli("knowledge-summary", "--write")[0], 0)
        self.assertEqual((self.root / "evidence/report-old.md").read_bytes(), old_report)
        self.assertEqual(self.blob_digest(first, "evidence/report-old.md"), digest(old_report))

    def test_empty_and_repeated_closeouts_add_no_record(self):
        before = {name: (self.root / f"docs/workflow/{name}.json").read_bytes() for name in ("memory", "knowledge")}
        digests = {name: digest(data) for name, data in before.items()}
        directory = self.base / "no-change"
        directory.mkdir()
        for name, data in before.items():
            (directory / f"{name}.json").write_bytes(data)
        for _ in range(2):
            code, output = self.run_cli("memory-apply", "--candidate-dir", str(directory), "--expect-memory-sha256", digests["memory"],
                                        "--expect-knowledge-sha256", digests["knowledge"], "--write")
            self.assertEqual(code, 0, output)
            result = json.loads(output)
            self.assertEqual([step["action"] for step in result["plan"]], ["already_applied", "already_applied"])
            self.assertEqual(result["written"], [])
        self.assertEqual({name: (self.root / f"docs/workflow/{name}.json").read_bytes() for name in before}, before)
        duplicate = deepcopy(self.memory)
        duplicate["records"].append(deepcopy(duplicate["records"][0]))
        self.memory = duplicate
        self.assertIn("duplicate id M01", "\n".join(self.check()["errors"]))


class WorkIdentityTests(GitFixture):
    """REQ-037: a repeated closeout searches by the identity of the work; the audit finds the records
    whose origin names the task and shows each record's origin."""

    def test_audit_selects_by_origin_task_and_carries_the_origin(self):
        self.record("M02")["origin"] = {"task": "T1", "work_ref": "evidence/result.json"}
        self.commit("M02 comes from T1")
        result = self.audit("--task", "T1")
        self.assertEqual([r["key"] for r in result["records"]], ["memory:M02"])
        self.assertEqual(result["filter"]["tasks"], ["T1"])
        self.assertEqual(result["records"][0]["origin"], {"task": "T1", "work_ref": "evidence/result.json"})
        self.assertEqual(result["reverse_map"]["tasks"], {"T1": ["memory:M02"]})
        self.assertEqual(self.audit("--task", "T9")["records"], [])
        self.assertIn("memory-audit.task", " ".join(self.audit("--task", "../T1", expect=1)["errors"]))

    def test_apply_names_the_summary_and_the_disposition_in_its_next_step(self):
        digests = {name: digest((self.root / f"docs/workflow/{name}.json").read_bytes()) for name in ("memory", "knowledge")}
        directory = self.base / "same"
        directory.mkdir()
        for name in ("memory", "knowledge"):
            (directory / f"{name}.json").write_bytes((self.root / f"docs/workflow/{name}.json").read_bytes())
        code, output = self.run_cli("memory-apply", "--candidate-dir", str(directory), "--expect-memory-sha256", digests["memory"],
                                    "--expect-knowledge-sha256", digests["knowledge"], "--write")
        self.assertEqual(code, 0, output)
        self.assertIn("knowledge-summary --write", json.loads(output)["next"])
        self.assertIn("disposition", json.loads(output)["next"])


class ReviewOneFindingTests(RankedFixture):
    """Findings M-1 and M-2 and observations O-1, O-2 and O-12 of the independent review of e0a982f1."""

    def test_review_verdicts_of_an_earlier_context_are_excluded_and_marked(self):
        """M-1 (a): a current record whose usable review says historical_only or not_applicable."""
        self.bind_feature(self.base_commit)
        for verdict in ("historical_only", "not_applicable"):
            with self.subTest(verdict=verdict):
                self.reviewed(self.record("M02"), self.base_commit, applicability=verdict)
                self.commit(f"M02 reviewed as {verdict}")
                default = self.ranked("feature value")
                self.assertNotIn("M02", self.ids(default))
                self.assertEqual(default["counts"]["excluded_by_review"], 1)
                marked = next(m for m in self.ranked("feature value", "--include-history")["matches"] if m["id"] == "M02")
                self.assertEqual(marked["assessment"]["current_applicability"], verdict)
                self.assertIn(f"review_{verdict}", [w["code"] for w in marked["warnings"]])
                named = self.ranked("M02")["matches"][0]
                self.assertIn(f"review_{verdict}", [w["code"] for w in named["warnings"]])

    def test_a_record_with_a_successor_is_excluded_and_marked_whatever_its_status(self):
        """M-1 (b): the predecessor's status was left current after its successor named it."""
        self.memory["records"].append(dict(deepcopy(self.record("M02")), id="M06", supersedes="M02",
                                           summary="The feature value is two now.", recorded_at="2026-11-28"))
        self.commit("A successor of M02 while M02 stays current")
        self.assertEqual(self.record("M02")["status"], "current")
        default = self.ranked("feature value")
        self.assertNotIn("M02", self.ids(default))
        self.assertIn("M06", self.ids(default))
        self.assertEqual(default["counts"]["excluded_with_successor"], 1)
        marked = next(m for m in self.ranked("feature value", "--include-history")["matches"] if m["id"] == "M02")
        warning = next(w for w in marked["warnings"] if w["code"] == "successor_exists")
        self.assertIn("M06", warning["message"])

    def test_compact_reference_keeps_scope_claim_class_and_review(self):
        """M-2: what the compact form keeps is what its output says it keeps."""
        self.bind_feature(self.base_commit)
        self.commit("Bind M02")
        full = self.ranked("feature value", "--budget-chars", "200000")["matches"][0]
        result = self.ranked("feature value", "--budget-chars", str(workflow_memory._size(full) - 1))
        compact = [m for m in result["matches"] if m.get("compact")]
        self.assertEqual(result["matches"][0]["id"], full["id"])
        self.assertTrue(compact, result["counts"])
        for match in compact:
            for field in ("scope", "claim_class", "review", "applicability", "limitations", "sources", "source_bindings"):
                if field in self.record_of(match):
                    self.assertIn(field, match["record"], field)
        self.assertIn("scope, claim class, review", result["limits"]["compact_reference"])

    def record_of(self, match):
        documents = (self.memory["records"], self.knowledge["terms"], self.knowledge["capabilities"])
        return next(r for group in documents for r in group if r["id"] == match["id"])

    def test_context_only_support_and_capability_statuses_are_noted(self):
        """O-1 and O-2."""
        self.bind_feature(self.base_commit)
        self.reviewed(self.record("M02"), self.base_commit, support="context_only")
        self.commit("M02 reviewed as context only")
        entry = next(m for m in self.ranked("feature value")["matches"] if m["id"] == "M02")
        self.assertIn("support_context_only", [w["code"] for w in entry["warnings"]])
        capability = next(m for m in self.ranked("Historical hinge admission")["matches"] if m["id"] == "admission")
        self.assertIn("capability_partial", [w["code"] for w in capability["warnings"]])

    def test_zero_valued_ranked_options_are_refused_in_the_literal_mode(self):
        """O-12."""
        for option in (("--limit", "0"), ("--budget-chars", "0")):
            with self.subTest(option=option), redirect_stdout(io.StringIO()), patch("sys.stderr", io.StringIO()):
                with self.assertRaises(SystemExit) as raised:
                    main(["--root", str(self.root), "lookup", "hinge", *option])
                self.assertEqual(raised.exception.code, 2)
