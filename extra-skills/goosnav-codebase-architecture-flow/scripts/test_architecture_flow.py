"""Run with python3 scripts/test_architecture_flow.py."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

import architecture_flow as flow


class CoverageTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "repo"
        self.repo.mkdir()
        self.manifest = self.repo.parent / "map.json"

    def scan(self, *options):
        result = subprocess.check_output([
            sys.executable, flow.__file__, "scan", "--repo", str(self.repo),
            "--out", str(self.manifest), *options])
        manifest = json.loads(self.manifest.read_text())
        self.assertEqual(json.loads(result), manifest["summary"])
        return manifest

    def test_file_boundary_filters_and_module_fallback(self):
        for i in reversed(range(1201)):
            (self.repo / f"m{i:04}.py").touch()
        for name in ("credentials.py", "readme.md", "build/a.py", ".git/b.py"):
            path = self.repo / name
            path.parent.mkdir(exist_ok=True)
            path.touch()
        short = self.scan()
        self.assertNotIn("credentials.py", self.manifest.read_text())
        scope = short["summary"]["coverage"]
        self.assertEqual(scope["files"], dict(selected=1200, eligible=1201, limit=1200,
                                              omitted=1, truncated=True))
        self.assertEqual(scope["excluded"]["directories"], 2)
        self.assertEqual(scope["excluded"]["sensitive"], 1)
        self.assertEqual(scope["excluded"]["unsupported"], 1)
        self.assertEqual(scope["flow"]["source"], "module")
        self.assertEqual(scope["flow"]["omitted"], 1197)
        self.assertEqual(short["nodes"][-1]["path"], "m1199.py")
        full = self.scan("--max-files", "1201", "--max-steps", "1201")
        for key in ("files", "flow"):
            self.assertFalse(full["summary"]["coverage"][key]["truncated"])

    def test_inferred_imports_and_distinct_symbols(self):
        (self.repo / "main.py").write_text(
            "import widget\nclass A:\n    def run(self): pass\nclass B:\n    def run(self): pass\n")
        (self.repo / "widget.py").touch()
        (self.repo / "index.js").write_text("import '.'")
        (self.repo / "unsupported.py").write_bytes(b"\xff")
        result = self.scan()
        self.assertEqual(result["summary"]["coverage"]["errors"]["read"], 1)
        methods = [n["id"] for n in result["nodes"] if n["label"] == "run"]
        self.assertEqual(len(set(methods)), 2)
        imports = [e for e in result["edges"] if e["relation"] == "imports"]
        self.assertEqual([e["confidence"] for e in imports], ["inferred"])

    def test_errors_and_filtered_files_are_separate(self):
        (self.repo / "app.py").write_text("def invalid(")
        (self.repo / "token.py").touch()
        scope = self.scan()["summary"]["coverage"]
        self.assertEqual(scope["errors"]["parse"], 1)
        self.assertEqual(scope["excluded"]["sensitive"], 1)
        self.assertFalse(scope["files"]["truncated"])
        with patch.object(Path, "read_text", side_effect=PermissionError):
            summary = flow.scan(self.repo)["summary"]
        self.assertEqual(summary["files_scanned"], 0)
        self.assertEqual(summary["coverage"]["errors"]["read"], 1)

    @patch.object(flow, "pdf_or_handoff", return_value="handoff")
    def test_entry_points_and_legacy_render(self, _pdf):
        for i in reversed(range(10)):
            path = self.repo / str(i)
            path.mkdir()
            (path / "app.py").touch()
        sample = self.scan("--max-files", "9")
        self.assertEqual(sample["summary"]["coverage"]["flow"],
                         dict(source="entrypoint", selected=8, eligible=9, limit=8,
                              omitted=1, truncated=True))
        self.assertEqual(sample["flows"][0]["confidence"], "inferred")
        out = self.repo.parent / "out"
        result = flow.render(self.manifest, out)
        self.assertEqual(result["summary"], sample["summary"])
        for name in ("architecture-flow.html", "architecture-flow.svg", "ARCHITECTURE_FLOW.md"):
            text = (out / name).read_text()
            for note in ("9/10", "8/9", "truncated", "Excluded"):
                self.assertIn(note, text)
        ET.parse(out / "architecture-flow.svg")
        full = self.scan("--max-steps", "10")
        self.assertEqual(len(full["flows"][0]["steps"]), 10)
        self.assertFalse(full["summary"]["coverage"]["flow"]["truncated"])
        positions, _, _ = flow.layout(full)
        self.assertEqual(len(set(positions.values())), len(full["nodes"]))
        del full["summary"]["coverage"]
        self.manifest.write_text(json.dumps(full))
        self.assertIsNone(flow.render(self.manifest, out)["summary"]["coverage"])
        self.assertIn("unknown", (out / "ARCHITECTURE_FLOW.md").read_text())
        self.assertEqual(json.loads((out / "architecture-flow.json").read_text()), full)


if __name__ == "__main__":
    unittest.main()
