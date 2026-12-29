"""Exercise the actual marketing commands with fictional, private inputs."""
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import parse_qs, urlsplit

PACK = Path(__file__).resolve().parent
OPS = PACK / "goosnav-marketing/scripts/marketing.py"
DATA = PACK / "goosnav-marketing-infrastructure/scripts/workspace.py"
IDEAS = ("campaign,source,medium,destination,angle,asset\n"
         "edition,ig,social,https://store.example/book?edition=2#buy,craft,page\n")
COHORT = "variant,visits,orders,net_sales,cogs,fulfillment,fees,spend\n"


class MarketingTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "in.csv"
        self.output = self.root / "out.csv"

    def call(self, *args, fail=False):
        p = subprocess.run([sys.executable, *args], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(p.returncode, 2 if fail else 0, p.stderr)
        return p.stdout

    def data(self, *args, fail=False):
        out = self.call(DATA, "private", *args, fail=fail)
        if not fail:
            return json.loads(out)

    def ops(self, action, raw, fail=False):
        self.source.write_text(raw, encoding="utf-8")
        flags = ["--min-visits", "200", "--min-orders", "5"] if action == "review" else []
        self.call(OPS, action, self.source, self.output, *flags, fail=fail)
        if fail:
            self.assertFalse(self.output.exists())
            return
        with self.output.open(encoding="utf-8", newline="") as stream:
            return list(csv.DictReader(stream))

    def test_snapshot_to_campaign(self):
        self.data("init")
        self.data("init", fail=True)
        self.source.write_bytes(IDEAS.replace("\n", "\r\n").encode("utf-8-sig"))
        args = ("import", "ideas_v1", "manual", self.source)
        self.assertFalse(self.data(*args)["replayed"])
        self.assertTrue(self.data(*args)["replayed"])
        entry, = self.data("check")["verified"]
        self.assertEqual(entry["row_count"], 1)
        export = self.data("export", "1")
        self.assertEqual(export["sha256"], entry["digest"])
        exported = self.root / "private" / export["exported"]
        self.assertEqual(exported.read_bytes(), self.source.read_bytes())
        self.data("export", "1", fail=True)
        self.call(OPS, "brief", exported, self.output)
        with self.output.open() as stream:
            result, = csv.DictReader(stream)
        url = urlsplit(result["url"])
        self.assertEqual(url.fragment, "buy")
        self.assertEqual(parse_qs(url.query)["edition"], ["2"])
        self.assertEqual(parse_qs(url.query)["utm_content"], [result["variant"]])
        self.assertEqual(result["status"], "draft")
        self.call(OPS, "brief", exported, self.output, fail=True)

    def test_drift_replay_and_recovery(self):
        self.data("init")
        args = ("import", "accounts", "manual", self.source)
        for raw in ("a,b\n1,2\n", "a,b\n2,3\n", "a,b\n1,2\n"):
            self.source.write_text(raw)
            entry = self.data(*args)
        self.assertEqual(entry["snapshot"], 1)
        for raw in ("a,c\n1,2\n", "a,a\n1,2\n", "a,b\n1\n", "a,b\n"):
            self.source.write_text(raw)
            self.data(*args, fail=True)
        self.assertEqual(len(self.data("check")["verified"]), 2)
        self.data("export", "3", fail=True)

    def test_no_git_destination(self):
        (self.root / ".git").mkdir()
        self.data("init", fail=True)
        self.assertFalse((self.root / "private").exists())

    def test_suppression_before_ranking(self):
        raw = ("company,website,observed,source_urls,stage,do_not_contact,screen,"
               "pain,value,fit,urgency,access,proximity\n")
        for name, flag, pain in [("hidden", "", 2), ("www.HIDDEN", "yes", 1),
                                 ("open", "", 1), ("unknown", "", ""), ("best", "", 2)]:
            raw += (f"{name},https://{name}.example,=A1,https://sample.example/jobs,"
                    f"new,{flag},clear,{pain},2,2,2,2,2\n")
        result = self.ops("rank", raw)
        self.assertEqual([r["company"] for r in result], ["best", "open", "unknown"])
        self.assertEqual([r["score"] for r in result], ["100.0", "85.0", ""])
        self.assertEqual(result[0]["observed"], "'=A1")

    def test_existing_list_held_without_screen(self):
        raw = ("company,website,observed,source_urls,stage,do_not_contact\n"
               "Shop,https://shop.example,intake,https://shop.example,Uncontacted,\n")
        record, = self.ops("rank", raw)
        self.assertEqual(record["score"], "")
        self.assertIn("screen exclusions", record["status"])

    def test_reject_bad_links(self):
        for raw in [IDEAS.replace("edition=2", "utm_content=other"),
                    IDEAS.replace("https:", "file:"), IDEAS + IDEAS.splitlines()[1]]:
            self.ops("brief", raw, fail=True)

    def test_profits_and_floors(self):
        data = COHORT + ("a,500,10,40000,10000,5500,1500,25000\n"
                         "b,110,6,24000,6000,3000,800,3000\n"
                         "c,200,5,20000,5000,2000,600,5000\n"
                         "d,0,0,0,0,0,0,0\n"
                         "e,350,0,0,0,0,0,3000\n")
        a, b, c, d, e = self.ops("review", data)
        self.assertEqual(a["contribution_cents"], "-2000")
        self.assertEqual(b["contribution_cents"], "11200")
        self.assertEqual(a["decision"], "review loss or break-even")
        self.assertEqual(b["decision"], "insufficient visits")
        self.assertEqual(c["decision"], "candidate for retest")
        self.assertEqual(d["conversion_pct"], "")
        self.assertEqual(e["decision"], "inspect funnel")

    def test_reject_incomplete_economics(self):
        for bad in ["a,20,2,4000,,500,100,500\n", "a,20,21,4000,500,500,100,500\n",
                    "a,20,2,4000,500,100,50,500\n" * 2]:
            self.ops("review", COHORT + bad, fail=True)


if __name__ == "__main__":
    unittest.main()
