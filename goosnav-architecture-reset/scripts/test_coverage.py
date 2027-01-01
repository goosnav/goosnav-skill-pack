"""Contract checks for the standalone inventory reconciliation tool."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from check_coverage import check


class CoverageTests(unittest.TestCase):
    def setUp(self):
        self.scope = dict(candidate="build 4", complete=True, files=["a", "b"],
                          modules={"load": ["a"], "draw": ["b"]},
                          connections={"render": ["load", "draw"]}, outcomes={"phone": "visual"})
        self.results = {"candidate": "build 4"}
        for table, method in [("modules", "contract"), ("connections", "integration"), ("outcomes", "visual")]:
            self.results[table] = {key: dict(status="passed", method=method, expected="long title visible",
                                              observed="last word visible", evidence="controlled run 5",
                                              rejected="cropped title") for key in self.scope[table]}

    def test_complete_and_single_module(self):
        self.assertEqual(check(self.scope, self.results)[1], 0)
        self.scope.update(modules={"load": ["a", "b"]}, connections={})
        del self.results["modules"]["draw"]
        self.results["connections"].clear()
        self.assertEqual(check(self.scope, self.results)[1], 0)

    def test_omissions_and_truncation(self):
        self.scope.update(complete=False, files=["a", "b", "c"])
        del self.results["modules"]["draw"]
        self.results["connections"].clear()
        report, code = check(self.scope, self.results)
        self.assertEqual(code, 1)
        self.assertCountEqual(report["coverage_gaps"], ["inventory partial", "unmapped file c",
                                                        "modules/draw missing", "connections/render missing"])

    def test_unsupported_pass(self):
        row = self.results["outcomes"]["phone"]
        for key, wrong in [("method", "frame count"), ("evidence", " "), ("observed", None), ("rejected", "")]:
            old, row[key] = row[key], wrong
            self.assertEqual(check(self.scope, self.results)[1], 1)
            row[key] = old

    def test_failure_is_not_a_gap(self):
        self.results["modules"]["load"].update(status="failed", observed="missing label")
        report, code = check(self.scope, self.results)
        self.assertEqual(code, 1)
        self.assertEqual(report["coverage_gaps"], [])
        self.assertEqual(report["declared_results"]["modules"]["failed"], 1)

    def test_unknown_is_a_gap(self):
        self.results["modules"]["load"] = dict(status="unverified", reason="no runtime")
        self.assertEqual(check(self.scope, self.results)[1], 1)
        del self.results["modules"]["load"]["reason"]
        with self.assertRaises(ValueError):
            check(self.scope, self.results)

    def test_invalid_endpoints_and_stale_results(self):
        with self.assertRaises(ValueError):
            check(self.scope, dict(self.results, candidate="build 3"))
        self.scope["connections"]["render"][0] = "unknown"
        with self.assertRaises(ValueError):
            check(self.scope, self.results)

    def test_cli_rejects_duplicates_and_bad_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "scope.json"
            results = Path(tmp) / "results.json"
            results.write_text(json.dumps(self.results))
            for contents, status in [(json.dumps(self.scope), 0), ('{"x":1,"x":2}', 2), ("invalid", 2)]:
                path.write_text(contents)
                run = subprocess.run([sys.executable, Path(__file__).with_name("check_coverage.py"),
                                      path, results], capture_output=True)
                self.assertEqual(run.returncode, status, run.stderr)


if __name__ == "__main__":
    unittest.main()
