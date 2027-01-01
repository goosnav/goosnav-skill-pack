"""Offline tests of the public Bluesky collector."""

from contextlib import redirect_stderr
import io
import json
import unittest
from unittest.mock import patch

import bluesky


AUTHOR = {"did": "did:plc:abc", "handle": "bird.example"}
HIDDEN = {"labels": [{"val": "!no-unauthenticated"}]}


def entry(key="a", text="Blue\nheron", **fields):
    return {"post": {
        "uri": f"at://did:plc:abc/app.bsky.feed.post/{key}", "author": AUTHOR,
        "record": {"text": text, "createdAt": "2025-01-01T05:00:00.1-05:00"}, **fields,
    }}


class BlueskyTests(unittest.TestCase):
    def setUp(self):
        mock = patch.object(bluesky.http.client, "HTTPSConnection")
        self.connect = mock.start()
        self.addCleanup(mock.stop)
        self.conn = self.connect.return_value

    def respond(self, data, status=200):
        response = io.BytesIO(json.dumps(data).encode())
        response.status = status
        self.conn.getresponse.return_value = response

    def test_actor_search_no_post_search_or_pagination(self):
        self.respond({"actors": [AUTHOR, {**AUTHOR, **HIDDEN}], "cursor": "next"})
        rows = bluesky.main(["--search", "a & b", "--limit", "2"])
        self.assertEqual(rows, [{**AUTHOR, "displayName": ""}])
        self.connect.assert_called_once_with("public.api.bsky.app", timeout=20)
        self.conn.request.assert_called_once_with("GET", "/xrpc/app.bsky.actor.searchActors?q=a+%26+b&limit=2")

    def test_original_post_schema_and_deduplication(self):
        original = entry(repostCount=0, likeCount=50)
        self.respond({"feed": [original, original]})
        row, = bluesky.main(["--actor", "@Bird.Example"])
        self.assertTrue(row["observed"].endswith("Z"))
        self.assertEqual(row, {
            "platform": "bluesky", "creator": "did:plc:abc", "name": "bird.example",
            "url": "https://bsky.app/profile/did:plc:abc/post/a", "title": "Blue heron",
            "published": "2025-01-01T10:00:00.100000Z", "observed": row["observed"],
            "format": "text", "metric": "reposts", "value": 0, "source": "public", "likes": 50,
        })

    def test_media_and_unavailable_metrics(self):
        image = {"$type": "app.bsky.embed.images#view", "images": [{"alt": "Héron"}]}
        self.respond({"feed": [
            entry("a", "", embed=image), entry("b", embed={**image, "images": [{}, {}]}),
            entry("c", embed={"$type": "app.bsky.embed.video#view"}, likeCount=-1, repostCount=True),
            entry("d", embed={"$type": "app.bsky.embed.gallery#view",
                              "items": [{"$type": "app.bsky.embed.gallery#viewImage"}] * 5}),
            entry("e"),
        ]})
        rows = bluesky.main(["--actor", AUTHOR["did"], "--media", "--limit", "100"])
        self.assertIn("filter=posts_with_media", self.conn.request.call_args.args[1])
        self.assertEqual([r["format"] for r in rows], ["image", "gallery", "video", "gallery"])
        self.assertEqual(rows[0]["title"], "Héron")
        self.assertTrue(all(r["likes"] is None and r["value"] is None for r in rows))

    def test_exclude_replies_reposts_quotes_links_gifs_and_hidden_authors(self):
        self.respond({"feed": [
            {**entry(), "reason": {"$type": "app.bsky.feed.defs#reasonRepost"}},
            {**entry(), "reply": {}}, entry(record={"reply": {}}),
            entry(author={**AUTHOR, "handle": "other.example"}), entry(author={**AUTHOR, **HIDDEN}),
            entry(embed={"$type": "app.bsky.embed.recordWithMedia#view"}),
            entry(embed={"$type": "app.bsky.embed.external#view"}),
            entry(embed={"$type": "app.bsky.embed.video#view", "presentation": "gif"}),
            entry(text="https://bird.example"), entry(record={"facets": [
                {"features": [{"$type": "app.bsky.richtext.facet#link"}]}]}),
        ]})
        self.assertEqual(bluesky.main(["--actor", AUTHOR["handle"]]), [])

    def test_no_redirect_or_malformed_success(self):
        for status in (302, 403, 429, 200):
            self.respond({}, status)
            self.conn.reset_mock()
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exc:
                bluesky.main(["--search", "birds"])
            self.assertEqual(exc.exception.code, 1)
            self.conn.request.assert_called_once()
            self.conn.close.assert_called_once()

    def test_invalid_inputs_stay_offline(self):
        for args in ([], ["--actor", " "], ["--search", "birds", "--media"],
                     ["--actor", "a", "--limit", "101"], ["--actor", "a", "--limit", "0"]):
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                bluesky.main(args)
        self.connect.assert_not_called()


if __name__ == "__main__":
    unittest.main()
