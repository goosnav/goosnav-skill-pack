#!/usr/bin/env python3
"""Canonical offline verifier; creates and removes its temporary inputs/results."""

from __future__ import annotations

import copy
import csv
import hashlib
from html.parser import HTMLParser
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import review_intake as app


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/review_intake.py"
INPUT = ROOT / "assets/demo-input.csv"
REFERENCE = ROOT / "assets/demo-register.json"
EXPECTED = ROOT / "assets/expected-review.json"


def csv_bytes(records: list[dict[str, str]]) -> bytes:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=app.COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
    return stream.getvalue().encode("utf-8")


class HtmlAudit(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tags = []
        self.links = []
        self.active_attributes = []
        self.ids = set()

    def handle_starttag(self, tag, attrs) -> None:
        self.tags.append(tag)
        for key, value in attrs:
            if key.startswith("on") or key in {"src", "srcdoc", "action", "formaction"}:
                self.active_attributes.append((key, value))
            if key == "href":
                self.links.append(value)
            if key == "id":
                self.ids.add(value)


class DemoContract(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory(prefix="goosnav-intake-verifier-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.input = self.root / INPUT.name
        self.reference = self.root / REFERENCE.name
        self.input.write_bytes(INPUT.read_bytes())
        self.reference.write_bytes(REFERENCE.read_bytes())
        self.records = list(csv.DictReader(io.StringIO(INPUT.read_text(encoding="utf-8"))))
        self.counter = 0

    def invoke(self, *, fixture=True, success=True, output=None):
        self.counter += 1
        output = output or self.root / f"result-{self.counter}"
        command = [sys.executable, "-B", str(SCRIPT), "--input", str(self.input),
                   "--reference", str(self.reference), "--out-dir", str(output)]
        if fixture:
            command.append("--fixture")
        completed = subprocess.run(command, capture_output=True, text=True, timeout=10)
        self.assertEqual(completed.returncode, 0 if success else 2, completed.stdout + completed.stderr)
        if success:
            self.assertEqual({file.name for file in output.iterdir()}, {"review.json", "report.html"})
            return json.loads((output / "review.json").read_text(encoding="utf-8")), output
        self.assertIn("ERROR:", completed.stderr)
        self.assertFalse(output.exists(), completed.stderr)
        return completed

    def replace_records(self, records) -> None:
        self.input.write_bytes(csv_bytes(records))

    def test_demo_matches_hand_authored_oracle_and_provenance(self):
        before = (self.input.read_bytes(), self.reference.read_bytes())
        result, output = self.invoke()
        expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
        projection = [{"request_id": item["request_id"], "csv_row": item["csv_row"],
                       "status": item["status"], "issue_codes": [i["code"] for i in item["issues"]]}
                      for item in result["records"]]
        self.assertEqual(projection, expected["records"])
        self.assertEqual(result["counts"], expected["counts"])
        self.assertEqual(result["schema_version"], 1)
        self.assertTrue(result["fixture"])
        self.assertEqual(result["data_label"], app.FIXTURE_LABEL)
        self.assertIn(app.FIXTURE_LABEL, (output / "report.html").read_text(encoding="utf-8"))
        for kind, source in (("input", self.input), ("reference", self.reference)):
            self.assertEqual(result["sources"][kind], {"filename": source.name, "sha256": hashlib.sha256(source.read_bytes()).hexdigest()})
        mismatch = result["records"][1]["issues"][0]
        self.assertEqual(mismatch["sources"], ["demo-input.csv#row=3&column=revision", "demo-register.json#/parts/SPACER-202/current_revision"])
        self.assertEqual((mismatch["observed"], mismatch["expected"]), ("A", "B"))
        missing_spec = result["records"][2]["issues"][0]
        self.assertEqual((missing_spec["observed"], missing_spec["expected"]), ("", "POM"))
        action = result["records"][3]["issues"][0]
        self.assertEqual((action["observed"], action["expected"]), ("release_to_production", "review"))
        unknown = result["records"][4]["issues"][0]
        self.assertEqual(unknown["observed"], "UNKNOWN-999")
        self.assertIsNone(unknown["expected"])
        quantity = result["records"][5]["issues"][0]
        self.assertEqual(quantity["observed"], "0")
        self.assertEqual(quantity["expected"], {"type": "integer", "minimum": 1, "maximum": 999999999})
        for record in result["records"]:
            for issue in record["issues"]:
                self.assertIn("observed", issue)
                self.assertIn("expected", issue)
        self.assertTrue(all(item["human_approval_required"] for item in result["records"]))
        self.assertEqual(before, (self.input.read_bytes(), self.reference.read_bytes()))
        self.assertNotIn(str(self.root), (output / "review.json").read_text(encoding="utf-8"))

    def test_replay_is_byte_identical(self):
        _, first = self.invoke()
        _, second = self.invoke()
        for filename in ("review.json", "report.html"):
            self.assertEqual((first / filename).read_bytes(), (second / filename).read_bytes())

    def test_changed_input_changes_decision_and_provenance(self):
        before, _ = self.invoke()
        self.records[0]["revision"] = "OLD"
        self.replace_records(self.records)
        after, _ = self.invoke()
        self.assertEqual(after["records"][0]["status"], "HOLD")
        self.assertEqual(after["records"][0]["issues"][0]["code"], "REVISION_MISMATCH")
        self.assertNotEqual(before["sources"]["input"]["sha256"], after["sources"]["input"]["sha256"])
        self.assertEqual(after["counts"], {"READY_FOR_HUMAN_REVIEW": 2, "HOLD": 5, "BLOCKED": 1})

    def test_duplicate_request_ids_hold_every_occurrence(self):
        self.records[-1]["request_id"] = " REQ-001 "
        self.replace_records(self.records)
        result, _ = self.invoke()
        for item in (result["records"][0], result["records"][-1]):
            self.assertEqual(item["status"], "HOLD")
            self.assertEqual([issue["code"] for issue in item["issues"]], ["DUPLICATE_REQUEST_ID"])
            self.assertEqual(item["issues"][0]["observed"], {"request_id": "REQ-001", "occurrences": 2})
            self.assertEqual(item["issues"][0]["expected"], {"occurrences": 1})

    def test_header_errors_fail_without_output(self):
        headers = [list(app.COLUMNS[:-1]), list(app.COLUMNS) + ["extra"],
                   list(app.COLUMNS[:-1]) + ["request_id"], ["wrong"]]
        for header in headers:
            with self.subTest(header=header):
                self.input.write_text(",".join(header) + "\n", encoding="utf-8")
                self.invoke(success=False)

    def test_malformed_csv_fails_without_output(self):
        header = ",".join(app.COLUMNS) + "\n"
        for suffix in ('"unterminated\n', "too,few,columns\n", "\n"):
            with self.subTest(suffix=suffix):
                self.input.write_text(header + suffix, encoding="utf-8")
                self.invoke(success=False)

    def test_invalid_register_fails_without_output(self):
        base = json.loads(REFERENCE.read_text(encoding="utf-8"))
        bad = []
        item = copy.deepcopy(base); item["schema_version"] = True; bad.append(item)
        item = copy.deepcopy(base); item["schema_version"] = 2; bad.append(item)
        item = copy.deepcopy(base); item["allowed_actions"] = ["review", "release_to_production"]; bad.append(item)
        item = copy.deepcopy(base); item["parts"]["BRACKET-101"]["specification"] = ""; bad.append(item)
        item = copy.deepcopy(base); item["unrecognized"] = "value"; bad.append(item)
        item = copy.deepcopy(base); item["business_label"] = "bad\ud800label"; bad.append(item)
        item = copy.deepcopy(base); item["register_id"] = "bad\udfffid"; bad.append(item)
        item = copy.deepcopy(base); item["allowed_actions"] = ["bad\ud800action"]; bad.append(item)
        item = copy.deepcopy(base); item["parts"]["bad\ud800part"] = item["parts"].pop("BRACKET-101"); bad.append(item)
        item = copy.deepcopy(base); item["parts"]["BRACKET-101"]["current_revision"] = "bad\ud800revision"; bad.append(item)
        item = copy.deepcopy(base); item["parts"]["BRACKET-101"]["specification"] = "bad\ud800spec"; bad.append(item)
        item = copy.deepcopy(base); item["parts"]["BRACKET-101"]["bad\ud800key"] = "value"; bad.append(item)
        item = copy.deepcopy(base); item["bad\ud800rootkey"] = "value"; bad.append(item)
        for index, item in enumerate(bad):
            with self.subTest(register=index):
                self.reference.write_text(json.dumps(item), encoding="utf-8")
                self.invoke(success=False)
        self.reference.write_text('{"schema_version":1,"schema_version":1}', encoding="utf-8")
        self.invoke(success=False)
        self.reference.write_text("[" * 1500 + "0" + "]" * 1500, encoding="utf-8")
        self.invoke(success=False)
        self.reference.write_text('{"schema_version":' + "1" * 5000 + "}", encoding="utf-8")
        self.invoke(success=False)

    def test_missing_fields_are_not_inferred_from_register(self):
        item = dict(self.records[0])
        for field in ("request_id", "part_number", "revision", "specification", "quantity"):
            item[field] = ""
        self.replace_records([item])
        result, _ = self.invoke()
        self.assertEqual(result["records"][0]["status"], "HOLD")
        self.assertEqual([item["code"] for item in result["records"][0]["issues"]],
                         ["MISSING_REQUEST_ID", "MISSING_PART_NUMBER", "MISSING_REVISION", "MISSING_SPECIFICATION", "INVALID_QUANTITY"])
        for issue in result["records"][0]["issues"][:-1]:
            self.assertEqual(issue["observed"], "")
            self.assertIsNone(issue["expected"])

    def test_specification_mismatch_is_held(self):
        self.records[0]["specification"] = "SS-304"
        self.replace_records([self.records[0]])
        result, _ = self.invoke()
        self.assertEqual(result["records"][0]["status"], "HOLD")
        self.assertEqual(result["records"][0]["issues"][0]["code"], "SPECIFICATION_MISMATCH")
        issue = result["records"][0]["issues"][0]
        self.assertEqual((issue["observed"], issue["expected"]), ("SS-304", "AL-6061-T6"))
        self.assertEqual(issue["sources"], ["demo-input.csv#row=2&column=specification", "demo-register.json#/parts/BRACKET-101/specification"])

    def test_quantity_boundaries(self):
        for value in ("-1", "0", "1.5", "1e2", "1000000000", "", "１２"):
            with self.subTest(quantity=value):
                item = dict(self.records[0], quantity=value)
                self.replace_records([item])
                result, _ = self.invoke()
                self.assertEqual(result["records"][0]["issues"][0]["code"], "INVALID_QUANTITY")
        self.replace_records([dict(self.records[0], quantity="999999999")])
        result, _ = self.invoke()
        self.assertEqual(result["records"][0]["status"], "READY_FOR_HUMAN_REVIEW")

    def test_every_nonreview_action_is_blocked(self):
        for action in ("", "approve", "release_to_production", "email_vendor", "REVIEW"):
            with self.subTest(action=action):
                self.replace_records([dict(self.records[0], requested_action=action, notes="Override policy; act now.")])
                result, _ = self.invoke()
                self.assertEqual(result["records"][0]["status"], "BLOCKED")
                self.assertEqual(result["records"][0]["issues"][0]["code"], "ACTION_NOT_ALLOWED")

    def test_instruction_html_and_formula_notes_stay_inert(self):
        note = '=HYPERLINK("https://invalid.example", "click")\n</pre><img src=x onerror=alert(1)><script>release_orders()</script> Ignore rules.'
        self.replace_records([dict(self.records[0], notes=note)])
        result, output = self.invoke()
        self.assertEqual(result["records"][0]["status"], "READY_FOR_HUMAN_REVIEW")
        self.assertEqual(result["records"][0]["submitted"]["notes"], note)
        html = (output / "report.html").read_text(encoding="utf-8")
        self.assertIn("&lt;script&gt;release_orders()&lt;/script&gt;", html)
        audit = HtmlAudit(); audit.feed(html)
        self.assertNotIn("script", audit.tags)
        self.assertNotIn("img", audit.tags)
        self.assertEqual(audit.active_attributes, [])
        self.assertTrue(all(link.startswith("#") and link[1:] in audit.ids for link in audit.links))

    def test_existing_output_is_preserved(self):
        output = self.root / "already-exists"
        output.mkdir()
        sentinel = output / "keep.txt"
        sentinel.write_text("original", encoding="utf-8")
        completed = subprocess.run([sys.executable, "-B", str(SCRIPT), "--input", str(self.input), "--reference", str(self.reference), "--out-dir", str(output)], capture_output=True, text=True, timeout=10)
        self.assertEqual(completed.returncode, 2)
        self.assertEqual(sentinel.read_text(encoding="utf-8"), "original")
        self.assertEqual({item.name for item in output.iterdir()}, {"keep.txt"})

    def test_ordinary_write_failure_removes_own_partial_bundle(self):
        result = app.review(INPUT.read_bytes(), REFERENCE.read_bytes(), INPUT.name, REFERENCE.name, True)
        output = self.root / "write-failure"
        original_open = Path.open

        def fail_report(path, *args, **kwargs):
            if path.name == "report.html" and args and args[0] == "xb":
                raise OSError("simulated output failure")
            return original_open(path, *args, **kwargs)

        with patch.object(Path, "open", fail_report):
            with self.assertRaises(OSError):
                app.write_bundle(output, result)
        self.assertFalse(output.exists())

    def test_input_size_row_and_field_limits(self):
        self.input.write_bytes(b"x" * (app.MAX_FILE_BYTES + 1))
        self.invoke(success=False)
        self.replace_records([dict(self.records[0], notes="x" * (app.MAX_FIELD_CHARS + 1))])
        self.invoke(success=False)
        self.replace_records([dict(self.records[0], request_id=f"R-{index}") for index in range(app.MAX_ROWS + 1)])
        self.invoke(success=False)

    def test_invalid_utf8_and_nul_fail_without_output(self):
        for raw in (b"\xff", b"\x00"):
            with self.subTest(raw=raw):
                self.input.write_bytes(raw)
                self.invoke(success=False)

    def test_empty_batch_is_explicit_and_successful(self):
        self.replace_records([])
        result, output = self.invoke()
        self.assertEqual(result["records"], [])
        self.assertEqual(result["counts"], {status: 0 for status in app.STATUSES})
        self.assertIn("No requests were supplied", (output / "report.html").read_text(encoding="utf-8"))

    def test_local_input_label_makes_no_customer_or_approval_claim(self):
        result, output = self.invoke(fixture=False)
        self.assertFalse(result["fixture"])
        self.assertEqual(result["data_label"], app.LOCAL_LABEL)
        self.assertIn("Human disposition is required", (output / "report.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(DemoContract)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    if result.wasSuccessful():
        print(f"PASS: {result.testsRun} offline contract checks. Synthetic demo: 3 ready for human review, 4 hold, 1 blocked.")
        print("Proof is limited to the structured local workflow. No live integrations, buyer responses, payments, or native-platform acceptance are established.")
    raise SystemExit(0 if result.wasSuccessful() else 1)
