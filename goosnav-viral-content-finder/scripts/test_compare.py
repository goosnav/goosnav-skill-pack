"""Offline checks against fictional post snapshots."""

from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import compare


NOW = datetime(2026, 12, 25, tzinfo=timezone.utc)


def post(key, value=10, days=10, observed=NOW, **fields):
    return {
        "platform": "example", "creator": "artist", "source": "public",
        "format": "short", "metric": "views", "value": value,
        "url": f"https://example.com/post/{key}",
        "published": (observed - timedelta(days=days)).isoformat(),
        "observed": observed.isoformat(), **fields,
    }


def result(rows, before=()):
    """Look up the first input post regardless of output order."""
    return next(p for group in compare.compare(rows, before) for p in group["posts"]
                if p["url"] == rows[0]["url"] and p["metric"] == rows[0]["metric"])


class CompareTests(unittest.TestCase):
    def test_recent_window_keeps_older_controls_out_of_awards(self):
        near = post("near", 100, days=7)
        peers = [post(i, v, days=8) for i, v in enumerate((20, 22, 20, 20, 10000))]
        items = [near, *peers, post("undated", 20000, published=None)]
        group, = compare.compare(items, days=7)
        self.assertEqual(group["highest_count"], near["url"])
        selected, = group["posts"]
        self.assertEqual(selected["multiple"], 5)
        self.assertEqual(compare.compare(items, days=6), [])

    def test_equivalent_zone_spellings_are_same_post(self):
        now = post("item")
        utc = dict(now, published=now["published"].replace("+00:00", "Z"))
        group, = compare.compare([now, utc])
        self.assertEqual(len(group["posts"]), 1)
        earlier = dict(utc, observed=(NOW - timedelta(hours=6)).isoformat(), value=7)
        self.assertEqual(result([now], [earlier])["interval"]["change"], 3)

    def test_x_permalink(self):
        self.assertEqual(compare.identity("https://x.com/user/status/123?s=82"),
                         compare.identity("https://twitter.com/user/status/123"))

    def test_creator_multiple_and_absolute_winner_are_separate(self):
        rows = [post("hit", 200)] + [post(i, v) for i, v in enumerate([0, 5, 10, 20, 30])]
        big = post("popular", 10000, creator="other")
        group, = compare.compare([big, *rows])
        self.assertEqual(group["highest_count"], big["url"])
        hit = group["posts"][0]
        self.assertEqual(hit["url"], rows[0]["url"])
        self.assertEqual((hit["median"], hit["multiple"], hit["reason"]), (10, 20, None))
        self.assertEqual(hit["peers"], [{"url": p["url"], "value": p["value"]} for p in rows[1:]])
        self.assertEqual(group["posts"][-2]["multiple"], 0)
        self.assertIsNone(group["posts"][-1]["multiple"])

    def test_only_comparable_measurements_count_towards_five_peers(self):
        rows = [post(i) for i in range(5)]
        rows.extend([post("author", creator="guest"), post("network", platform="other"),
                     post("image", format="image"), post("owned", source="owned"),
                     post(0, metric="likes")])
        groups = compare.compare(rows)
        self.assertEqual(len(groups), 5)
        for group in groups:
            for item in group["posts"]:
                self.assertEqual(item["reason"], "fewer than five peers")
                self.assertIsNone(item["median"])
                self.assertIsNone(item["multiple"])
        self.assertEqual(len(result(rows)["peers"]), 4)

    def test_missing_and_young_rows_never_enter_baseline(self):
        rows = [post("target"), post("unknown", None), post("undated", published=None),
                post("young", days=2 - 1 / 86400), post("old-enough", days=2)]
        group, = compare.compare(rows)
        by_url = {p["url"]: p for p in group["posts"]}
        for row, expected in zip(rows[1:], ["missing count", "missing date", "under 48 hours",
                                           "fewer than five peers"]):
            self.assertEqual(by_url[row["url"]]["reason"], expected)
        self.assertIsNone(by_url[rows[1]["url"]]["value"])
        self.assertEqual(result([post("two", days=2), *rows[1:]])["peers"],
                         [{"url": rows[-1]["url"], "value": 10}])

    def test_zero_median_and_separate_evidence_have_no_multiple(self):
        zero = result([post("target")] + [post(i, 0) for i in range(5)])
        self.assertEqual((zero["median"], zero["multiple"], zero["reason"]), (0, None, "zero median"))
        for source in ("ad", "lead"):
            group, = compare.compare([post(i, source=source) for i in range(6)])
            self.assertIsNone(group["highest_count"])
            for item in group["posts"]:
                self.assertEqual(item["reason"], "separate evidence")
                self.assertEqual(item["peers"], [])
                self.assertIsNone(item["multiple"])

    def test_relative_age_absolute_age_and_observation_boundaries(self):
        day = timedelta(days=1)
        for days, accepted, rejected in [(10, [5, 20], [4, 21]), (80, [49, 111], [48, 112])]:
            with self.subTest(days=days):
                valid = [post(i, days=i) for i in accepted] + [post("day", days=days, observed=NOW - day)]
                invalid = [post(i, days=i) for i in rejected] + [
                    post("stale", days=days, observed=NOW - day - timedelta(seconds=1))]
                row = result([post("target", days=days), *valid, *invalid])
                self.assertCountEqual([p["url"] for p in row["peers"]], [p["url"] for p in valid])

    def test_nearest_ten_by_age_even_when_more_distant_peer_is_popular(self):
        peers = [post(i, i, days=10 + i) for i in range(11)]
        peers[-1]["value"] = 1000000
        row = result([post("target", 9), *reversed(peers)])
        self.assertEqual([p["value"] for p in row["peers"]], list(range(10)))
        self.assertEqual((row["median"], row["multiple"]), (4.5, 2))

    def test_dedup_keeps_distinct_posts_and_rejects_conflicts(self):
        item = post("a", url="https://example.com/post?a=1&b=2")
        copy = dict(item, url="https://EXAMPLE.com/post/?b=2&si=abc&utm_source=app&a=1#x")
        other = dict(item, url="https://example.com/post?a=1&b=3")
        group, = compare.compare([item, copy, other])
        self.assertEqual(len(group["posts"]), 2)
        for changed in ({"value": 0}, {"source": "owned"}, {"creator": "other"}):
            with self.assertRaisesRegex(ValueError, "Conflicting"):
                compare.compare([item, dict(copy, **changed)])

    def test_same_youtube_video_on_three_link_forms_counts_once(self):
        urls = ["https://www.youtube.com/shorts/Abc_123-xyz",
                "https://www.youtube.com/watch?v=Abc_123-xyz",
                "https://youtu.be/Abc_123-xyz?si=share"]
        group, = compare.compare([post(i, platform="youtube", url=url) for i, url in enumerate(urls)])
        self.assertEqual(len(group["posts"]), 1)
        self.assertEqual(group["posts"][0]["peers"], [])

    def test_interval_compares_real_snapshots_including_corrections(self):
        current = post("x", 10)
        previous = dict(current, observed="2026-12-24T14:30:00-08:00", value=0)
        self.assertEqual(result([current], [previous])["interval"],
                         {"change": 10, "hours": 1.5, "per_hour": 6.667})
        self.assertEqual(result([current], [dict(previous, value=20)])["interval"],
                         {"change": -10, "hours": 1.5, "per_hour": None})
        for older in (dict(previous, value=None), dict(previous, metric="likes"), post("y")):
            self.assertIsNone(result([current], [older])["interval"])
        self.assertIsNone(result([dict(current, value=None)], [previous])["interval"])

    def test_short_or_cached_interval_does_not_estimate_an_hourly_rate(self):
        current = post("x", 26)
        earlier = dict(current, observed=(NOW - timedelta(seconds=31)).isoformat(), value=25)
        change = result([current], [earlier])["interval"]
        self.assertEqual(change["change"], 1)
        self.assertIsNone(change["per_hour"])
        self.assertIsNone(result([current], [dict(current)])["interval"])

    def test_incompatible_or_unordered_snapshots_are_rejected(self):
        current = post("x")
        for change in ({"creator": "other"}, {"format": "video"}, {"source": "owned"},
                       {"published": None}, {"observed": NOW.isoformat(), "value": 99},
                       {"observed": (NOW + timedelta(hours=1)).isoformat()}):
            previous = {**current, "observed": (NOW - timedelta(days=1)).isoformat(), **change}
            with self.subTest(change=change), self.assertRaises(ValueError):
                compare.compare([current], [previous])

    def test_invalid_rows_name_the_position(self):
        for fields in ({"value": False}, {"value": -1}, {"value": 1.5}, {"creator": " "},
                       {"format": "candidate"}, {"observed": "2026-12-25T00:00:00"},
                       {"source": "guessed"}, {"url": "http://example.com/post"},
                       {"url": "https://a@example.com/post"}, {"url": "https://bad host/post"},
                       {"url": "https://example.com:bad/post"}, {"url": "https://example.com:99999/post"},
                       {"published": "2026-12-26T00:00:00Z"}):
            with self.subTest(fields=fields), self.assertRaisesRegex(ValueError, "Post 2"):
                compare.compare([post(1), dict(post(2), **fields)])

    def test_cli_merges_files_and_reports_bad_inputs(self):
        with TemporaryDirectory() as folder:
            first, second, old = [Path(folder, name) for name in ("one.json", "two.json", "before.json")]
            first.write_text(json.dumps([post(1)]), encoding="utf-8-sig")
            second.write_text(json.dumps([post(1), post(2)]), encoding="utf-8")
            old.write_text(json.dumps([dict(post(1), observed="2026-12-24T00:00:00Z", value=6)]),
                           encoding="utf-8")
            with redirect_stdout(io.StringIO()) as out:
                compare.main([str(first), str(second), "--before", str(old)])
            group, = json.loads(out.getvalue())
            self.assertEqual(len(group["posts"]), 2)
            self.assertEqual(group["posts"][0]["interval"]["change"], 4)
            for bad in ("[]", "{}", "broken"):
                first.write_text(bad, encoding="utf-8")
                with redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()) as out:
                    with self.assertRaises(SystemExit) as error:
                        compare.main([str(first)])
                self.assertEqual(error.exception.code, 2)
                self.assertEqual(out.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
