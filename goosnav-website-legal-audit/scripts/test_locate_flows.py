"""Offline behavior checks. Never run a fixture's JavaScript or contact a vendor."""
from pathlib import Path
import json
import tempfile
import unittest

from locate_flows import locate, MAX_BYTES, MAX_HITS

FIXTURES = Path(__file__).resolve().parents[1] / "evals" / "fixtures"


class LocatorTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_real_fixture_locations(self):
        areas = locate(FIXTURES)["areas"]
        self.assertIn("index.html:6", areas["fonts"]["locations"])
        self.assertIn("replay.js:2", areas["replay"]["locations"])
        # A local preview listener is a lead too. Its presence cannot prove recording.
        self.assertIn("privacy-site/index.html:9", areas["replay"]["locations"])

    def test_all_flows_without_source_disclosure(self):
        samples = dict(privacy="Privacy Policy", children="createAccount()",
                       fonts="next/font/google", replay="rrweb.record()",
                       email="sendEmail()", renewals="stripe.checkout.sessions.create",
                       uploads="getPresignedUrl()")
        (self.root / "app.ts").write_text("\n".join(s + " // private-value" for s in samples.values()))
        report = locate(self.root)
        self.assertEqual(set(report["areas"]), set(samples))
        for number, area in enumerate(samples, 1):
            self.assertEqual(report["areas"][area]["locations"], [f"app.ts:{number}"])
        self.assertNotIn("private-value", json.dumps(report))

    def test_incomplete_scan_and_truncation(self):
        (self.root / "large.js").write_bytes(b" " * (MAX_BYTES + 1))
        (self.root / "bad.js").write_bytes(b"\xff")
        (self.root / "page.js").write_text("checkout\n" * (MAX_HITS + 2))
        report = locate(self.root)
        self.assertEqual(report["files_read"], 1)
        self.assertEqual(report["skipped"]["oversize"], 1)
        self.assertEqual(report["skipped"]["unreadable"], 1)
        self.assertEqual(report["areas"]["renewals"]["additional_lines"], 2)

    def test_skip_hidden_dependencies_and_links(self):
        for folder in (".agents", "node_modules"):
            (self.root / folder).mkdir()
            (self.root / folder / "example.js").write_text("rrweb")
        (self.root / "app.js").write_text("const example = 1")
        try:
            (self.root / "linked.js").symlink_to(self.root / ".agents/example.js")
            (self.root / "linked").symlink_to(self.root / "node_modules", target_is_directory=True)
        except OSError:
            pass  # Some Windows setups disallow symlinks.
        report = locate(self.root)
        self.assertEqual(report["files_read"], 1)
        self.assertFalse(any(area["locations"] for area in report["areas"].values()))


if __name__ == "__main__":
    unittest.main()
