"""Behavior checks for the artifact auditor; no product/platform claims."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from audit_static_build import audit


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="dual-release-audit-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.web = self.root / "web"
        self.web.mkdir()
        (self.web / "index.html").write_bytes(b"<html>App</html>")
        (self.web / "assets").mkdir()
        self.payload = bytes(range(256)) * 5
        (self.web / "assets/engine.wasm").write_bytes(self.payload)
        self.local = self.root / "local"
        shutil.copytree(self.web, self.local)

    def test_identical_complete_tree_and_hashes(self):
        result = audit(self.web, self.local)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["inventories"]["web"], result["inventories"]["local"])
        engine = next(x for x in result["inventories"]["web"] if x["path"].endswith(".wasm"))
        self.assertEqual(engine["bytes"], len(self.payload))
        self.assertEqual(engine["sha256"], hashlib.sha256(self.payload).hexdigest())

    def test_same_size_corruption_is_detected(self):
        (self.local / "assets/engine.wasm").write_bytes(b"x" * len(self.payload))
        result = audit(self.web, self.local)
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("different asset bytes: assets/engine.wasm", result["issues"])

    def test_missing_and_extra_files_are_detected(self):
        (self.local / "assets/engine.wasm").unlink()
        (self.local / "extra.js").write_text("old build", encoding="utf-8")
        result = audit(self.web, self.local)
        self.assertEqual(result["status"], "FAIL")
        self.assertIn("missing local asset: assets/engine.wasm", result["issues"])
        self.assertIn("local-only asset: extra.js", result["issues"])

    def test_size_limit_uses_bytes_and_inclusive_boundary(self):
        self.assertEqual(audit(self.web, self.local, len(self.payload))["status"], "PASS")
        result = audit(self.web, self.local, len(self.payload) - 1)
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(len(result["issues"]), 2)

    def test_missing_or_empty_entry_and_missing_root_fail(self):
        (self.local / "index.html").write_bytes(b"")
        self.assertEqual(audit(self.web, self.local)["status"], "FAIL")
        self.assertEqual(audit(self.web, self.root / "missing")["status"], "FAIL")

    def test_symlink_asset_or_root_fails(self):
        try:
            (self.local / "escape").symlink_to(self.web, target_is_directory=True)
            alias = self.root / "alias"
            alias.symlink_to(self.web, target_is_directory=True)
        except (OSError, NotImplementedError) as error:
            self.skipTest(f"symlinks unavailable: {error}")
        self.assertEqual(audit(self.web, self.local)["status"], "FAIL")
        self.assertEqual(audit(alias, self.web)["status"], "FAIL")

    def test_invalid_limit_is_rejected(self):
        for limit in (0, -1):
            with self.assertRaises(ValueError):
                audit(self.web, self.local, limit)

    def test_same_directory_is_not_a_packaged_copy(self):
        self.assertEqual(audit(self.web, self.web)["status"], "FAIL")

    def cli(self, *args):
        return subprocess.run(
            [sys.executable, str(Path(__file__).with_name("audit_static_build.py")),
             "--web", str(self.web), "--local-web", str(self.local), *args],
            capture_output=True, text=True,
        )

    def test_cli_writes_valid_report_outside_payload(self):
        report = self.root / "evidence/audit.json"
        process = self.cli("--report", str(report))
        self.assertEqual(process.returncode, 0, process.stderr)
        self.assertEqual(json.loads(report.read_text()), json.loads(process.stdout))

    def test_cli_failure_reports_nonzero(self):
        (self.local / "index.html").write_text("changed", encoding="utf-8")
        process = self.cli()
        self.assertEqual(process.returncode, 1)
        self.assertEqual(json.loads(process.stdout)["status"], "FAIL")

    def test_report_cannot_modify_either_static_tree(self):
        for root in (self.web, self.local):
            before = (root / "index.html").read_bytes()
            process = self.cli("--report", str(root / "index.html"))
            self.assertEqual(process.returncode, 2)
            self.assertEqual((root / "index.html").read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
