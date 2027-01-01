"""Offline CLI tests. All requests use fictional API responses."""

from contextlib import ExitStack, redirect_stderr, redirect_stdout
from datetime import datetime, timezone
import io
import json
import os
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

import youtube_search


def reply(data, status=200):
    response = io.BytesIO(json.dumps(data).encode())
    response.status = status
    return response


def page(*ids):
    return reply({"items": [{"id": {"videoId": i}} for i in ids], "nextPageToken": "skip"})


def video(identifier, duration="PT15S", published="2026-12-23T07:00:00-08:00"):
    return {
        "id": identifier, "contentDetails": {"duration": duration},
        "snippet": {"publishedAt": published, "channelId": "UC" + "x" * 22,
                    "channelTitle": "Paper Lab", "title": "Ink & paper"},
    }


class SearchTests(unittest.TestCase):
    def setUp(self):
        stack = ExitStack()
        self.addCleanup(stack.close)
        self.out, self.err = io.StringIO(), io.StringIO()
        stack.enter_context(redirect_stdout(self.out))
        stack.enter_context(redirect_stderr(self.err))
        stack.enter_context(patch.dict(os.environ, {"YOUTUBE_API_KEY": "fake-key"}))
        clock = stack.enter_context(patch.object(youtube_search, "datetime", wraps=datetime))
        clock.now.return_value = datetime(2026, 12, 25, tzinfo=timezone.utc)
        self.connect = stack.enter_context(patch("http.client.HTTPSConnection"))
        self.conn = self.connect.return_value

    def reject(self, *args):
        with self.assertRaises(SystemExit) as error:
            youtube_search.main(list(args))
        self.assertNotEqual(error.exception.code, 0)
        self.assertEqual(self.out.getvalue(), "")
        self.assertNotIn("fake-key", self.err.getvalue())

    def test_offline_even_with_key_and_no_run_without_key(self):
        youtube_search.main(["craft"])
        self.assertIn("Offline", self.err.getvalue())
        self.assertIn("1 search.list", self.err.getvalue())
        del os.environ["YOUTUBE_API_KEY"]
        self.reject("craft", "--run")
        self.connect.assert_not_called()

    def test_bad_search_never_uses_quota(self):
        for flags in (["--limit", "51"], ["--limit", "0"], ["--days", "0"],
                      ["--region", "USA"], ["--language", " "], ["--order", "score"]):
            self.reject("craft", "--run", *flags)
        self.reject(" ", "--run")
        self.reject("craft", "--ru")
        self.connect.assert_not_called()

    def test_single_page_key_in_header_filters_utc_and_search_order(self):
        first = video("a", "PT3M")
        first["statistics"] = {"viewCount": "123456789"}
        self.conn.getresponse.side_effect = [page("a", "b", "a", "c"), reply({
            "items": [video("other"), video("b", "PT1M4S"), first],
        })]
        query = "pincel & papel | 手"
        youtube_search.main([query, "--run", "--days", "3", "--region", "mx",
                             "--language", "es", "--limit", "4"])
        calls = self.conn.request.call_args_list
        self.assertEqual(len(calls), 2)
        for call in self.connect.call_args_list:
            self.assertEqual(call.args, ("youtube.googleapis.com",))
        for call, method in zip(calls, ("search", "videos")):
            self.assertEqual(call.args[0], "GET")
            self.assertEqual(urlsplit(call.args[1]).path, "/youtube/v3/" + method)
            self.assertNotIn("fake-key", call.args[1])
            self.assertEqual(call.kwargs["headers"], {"X-Goog-Api-Key": "fake-key"})
        params, details = [parse_qs(urlsplit(call.args[1]).query) for call in calls]
        for key, value in {"type": "video", "videoDuration": "short", "order": "viewCount",
                           "q": query, "regionCode": "MX", "relevanceLanguage": "es", "maxResults": "4",
                           "publishedAfter": "2026-12-22T00:00:00Z", "publishedBefore": "2026-12-25T00:00:00Z"}.items():
            self.assertEqual(params[key], [value])
        self.assertEqual(details["id"], ["a,b,c"])
        self.assertEqual(details["part"], ["snippet,contentDetails,statistics"])
        row, other = json.loads(self.out.getvalue())
        self.assertEqual(row, {
            "url": "https://www.youtube.com/watch?v=a", "creator": "UC" + "x" * 22,
            "name": "Paper Lab", "title": "Ink & paper", "published": "2026-12-23T15:00:00Z",
            "seconds": 180, "views": 123456789, "format": "candidate",
        })
        self.assertIsNone(other["views"])
        self.assertEqual(other["seconds"], 64)

    def test_skip_unusable_durations_dates_and_live_but_keep_zero_views(self):
        live, short, malformed = video("live"), video("short"), video("invalid")
        live["snippet"]["liveBroadcastContent"] = "live"
        short["statistics"] = {"viewCount": "0"}
        malformed["snippet"]["channelId"] = "not-a-channel"
        items = [video("long", "PT3M1S"), video("zero", "P0D"), video("missing", ""),
                 video("old", published="2020-01-01T00:00:00Z"), live, short, malformed]
        self.conn.getresponse.side_effect = [page(*(v["id"] for v in items)), reply({"items": items})]
        youtube_search.main(["craft", "--run", "--order", "date"])
        self.assertIn("order=date", self.conn.request.call_args_list[0].args[1])
        row, = json.loads(self.out.getvalue())
        self.assertEqual(row["views"], 0)

    def test_no_hits_skips_details(self):
        self.conn.getresponse.return_value = reply({"pageInfo": {"totalResults": 0}})
        youtube_search.main(["craft", "--run"])
        self.assertEqual(json.loads(self.out.getvalue()), [])
        self.conn.request.assert_called_once()

    def test_failed_details_does_not_look_like_empty_search(self):
        self.conn.getresponse.side_effect = [page("a"), reply("fake-key", 429)]
        self.reject("craft", "--run")
        self.assertIn("videos.list returned HTTP 429", self.err.getvalue())
        self.assertEqual(self.conn.request.call_count, 2)

    def test_no_redirects_retries_or_error_body_echo(self):
        for error in (reply("fake-key", 302), reply("fake-key", 403),
                      reply({"error": "fake-key"}), OSError("fake-key")):
            self.conn.reset_mock()
            self.conn.getresponse.side_effect = [error]
            self.reject("craft", "--run")
            self.conn.request.assert_called_once()
            self.conn.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
