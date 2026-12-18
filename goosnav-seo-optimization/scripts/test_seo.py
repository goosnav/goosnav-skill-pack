"""Offline checks against synthetic pages and manually classified answers."""
from pathlib import Path
import json
import tempfile
import unittest
import xml.etree.ElementTree as ET

from build_discovery import build, NAMESPACE
from summarize_answers import summarize

FIXTURES = Path(__file__).resolve().parents[1] / "evals" / "fixtures"


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.output = Path(temporary.name) / "new draft"
        self.policy = json.loads((FIXTURES / "site-policy.json").read_text(encoding="utf-8"))

    def links(self):
        tree = ET.parse(self.output / "sitemap.xml")
        self.assertEqual(tree.getroot().tag, f"{{{NAMESPACE}}}urlset")
        return [node.text for node in tree.iter(f"{{{NAMESPACE}}}loc")]

    def test_static_inventory(self):
        self.policy["public_indexable_paths"].append("/café arts&crafts/")
        build(self.policy, self.output)
        origin = self.policy["production_origin"]
        self.assertEqual(self.links(), [origin + p for p in ("/", "/guide/", "/caf%C3%A9%20arts&crafts/")])
        self.assertFalse((self.output / "robots.txt").exists())

    def test_reviewed_public_default_and_no_overwrite(self):
        build(self.policy, self.output, True)
        robots = self.output / "robots.txt"
        self.assertEqual(robots.read_text().splitlines(), [
            "User-agent: *", "Allow: /", "", "Sitemap: https://seo-fixture.example.invalid/sitemap.xml"])
        robots.write_text("User-agent: GPTBot\nDisallow: /\n")
        with self.assertRaises(FileExistsError):
            build(self.policy, self.output, True)
        self.assertIn("GPTBot", robots.read_text())

    def test_reject_unsafe_inventory(self):
        for path in ["/dashboard", "/dashboard/files", "/Dashboard/", "//other.test", "/a/../b",
                     "/%2e", "/a#b", "/a?b", "/with\\slash", "/guide/", "/a\n"]:
            with self.subTest(path=path), self.assertRaises(ValueError):
                build(dict(self.policy, public_indexable_paths=["/guide/", path]), self.output)
            self.assertFalse(self.output.exists())

    def test_reject_invalid_origin_and_missing_policy(self):
        for origin in ["https://site.test/path", "https://me@site.test", "https://site.test\nAllow: /", ""]:
            with self.subTest(origin=origin), self.assertRaises(ValueError):
                build(dict(self.policy, production_origin=origin), self.output, True)
        del self.policy["private_paths"]
        with self.assertRaises(ValueError):
            build(self.policy, self.output)


class AnswerTests(unittest.TestCase):
    def setUp(self):
        self.lines = (FIXTURES / "answers.jsonl").read_text(encoding="utf-8").splitlines()

    def test_count_answers_and_distinct_question_reach(self):
        report = summarize(self.lines)
        first, second = report["samples"]
        self.assertEqual(first["recommended"], {"cedar": 1})
        self.assertEqual(first["mentioned"], {"cedar": 2, "oak": 1})
        self.assertEqual(first["cited_hosts"], {"press.example.invalid": 2})
        self.assertEqual(first["cited_urls"]["https://press.example.invalid/test"], 2)
        self.assertEqual((second["answered"], second["unavailable"]), (1, 1))
        self.assertEqual(report["source_reach"][1]["question_ids"], ["q1", "q2"])

    def test_reject_missing_evidence_changed_prompt_and_duplicate(self):
        row = json.loads(self.lines[0])
        for change in [{}, {"run": "repeat", "question": "different"}, {"id": "new", "evidence": ""},
                       {"id": "new", "status": "unavailable"}, {"id": "new", "citations": ["example"]}]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                summarize(self.lines + [json.dumps(dict(row, **change))])

    def test_separate_rerun(self):
        repeat = dict(json.loads(self.lines[0]), run="repeat")
        self.assertEqual(len(summarize(self.lines + [json.dumps(repeat)])["samples"]), 3)


if __name__ == "__main__":
    unittest.main()
