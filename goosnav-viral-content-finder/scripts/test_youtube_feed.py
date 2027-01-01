"""Fictional Atom feeds only. All HTTP access is mocked."""

from contextlib import redirect_stderr, redirect_stdout
import io
import json
import unittest
from unittest.mock import call, patch

import youtube_feed


CHANNEL = "UC" + "a" * 22
OTHER = "UC" + "b" * 22
VIDEO = "Abc_123-xyz"
OBSERVED = "2025-01-08T12:00:00+00:00"
PUBLISHED = "2025-01-01T00:00:00Z"
SHORT = "https://www.youtube.com/shorts/"


def entry(key=VIDEO, views="23", link=None, creator=None):
    href = SHORT + key if link is None else link
    channel = f"<yt:channelId>{creator}</yt:channelId>" if creator else ""
    stats = f'<media:statistics views="{views}"/>' if views is not None else ""
    return f"""<entry>
      <yt:videoId>{key}</yt:videoId>{channel}
      <title>Ink &amp; 紙 #shorts</title><published>{PUBLISHED}</published>
      <link rel="alternate" href="{href}"/>
      <media:group><media:community>{stats}</media:community></media:group>
    </entry>"""


def feed(*entries, channel=CHANNEL):
    return f"""<feed xmlns="http://www.w3.org/2005/Atom"
                     xmlns:yt="http://www.youtube.com/xml/schemas/2015"
                     xmlns:media="http://search.yahoo.com/mrss/">
      <yt:channelId>{channel}</yt:channelId><title>Artist</title>
      {''.join(entries)}
    </feed>""".encode()


def response(data):
    stream = io.BytesIO(data)
    stream.headers = {"Date": "Wed, 08 Jan 2025 12:00:00 GMT"}
    return stream


class FeedTests(unittest.TestCase):
    def test_missing_or_invalid_publication_time_cannot_enter_a_baseline(self):
        for stamp in ["", "2025-01-01", "2026-03-01T00:00:00Z", "no date"]:
            rows, _ = youtube_feed.parse_feed(feed(entry().replace(PUBLISHED, stamp)), CHANNEL, OBSERVED)
            self.assertIsNone(rows[0]["published"])

    def setUp(self):
        opener = patch.object(youtube_feed, "build_opener")
        self.open = opener.start().return_value.open
        self.addCleanup(opener.stop)

    def test_only_matching_short_links_even_when_all_titles_say_shorts(self):
        data = feed(entry(link=SHORT + VIDEO + "?feature=share", creator=CHANNEL),
                    entry("b" * 11, link="https://www.youtube.com/watch?v=" + "b" * 11),
                    entry("c" * 11, link=SHORT + "d" * 11),
                    entry("e" * 11, link="https://example.com/shorts/" + "e" * 11),
                    channel=CHANNEL[2:])
        rows, total = youtube_feed.parse_feed(data, CHANNEL, OBSERVED)
        self.assertEqual(total, 4)
        self.assertEqual(rows, [{
            "platform": "youtube", "source": "public", "creator": CHANNEL, "name": "Artist",
            "metric": "views", "format": "short", "value": 23, "url": SHORT + VIDEO,
            "title": "Ink & 紙 #shorts", "published": PUBLISHED, "observed": OBSERVED,
        }])

    def test_disclosures_require_review_without_guessing_paid_distribution(self):
        labels = feed(entry().replace("#shorts", "#Ad!"),
                      entry("b" * 11).replace("<media:group>", "<media:group><media:description>"
                                              "#Sponsored</media:description>"),
                      entry("c" * 11).replace("#shorts", "#adventure #Adobe"))
        rows, _ = youtube_feed.parse_feed(labels, CHANNEL, OBSERVED)
        self.assertEqual([r["source"] for r in rows], ["lead", "lead", "public"])
        self.assertIn("#Ad", rows[0]["review"])

    def test_missing_or_unparseable_counts_are_distinct_from_zero(self):
        data = feed(entry(views="0"), entry("b" * 11, None), entry("c" * 11, "1K"), entry("d" * 11, "-2"))
        rows, total = youtube_feed.parse_feed(data, CHANNEL, OBSERVED)
        self.assertEqual(total, 4)
        self.assertEqual([p["value"] for p in rows], [0, None, None, None])

    def test_wrong_feed_creator_or_id_is_an_error(self):
        for data in (b"<html/>", feed(entry(), channel=OTHER), feed(entry(creator=OTHER)),
                     feed(entry("bad"))):
            with self.subTest(data=data), self.assertRaises(ValueError):
                youtube_feed.parse_feed(data, CHANNEL, OBSERVED)

    def test_cli_counts_all_entries_and_preserves_older_response_time(self):
        self.open.side_effect = [
            response(feed(entry(), entry("b" * 11, link="https://www.youtube.com/watch?v=" + "b" * 11))),
            response(feed(channel=OTHER)),
        ]
        with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()) as err:
            youtube_feed.main([CHANNEL, CHANNEL, OTHER])
        self.assertEqual(self.open.call_args_list, [
            call("https://www.youtube.com/feeds/videos.xml?channel_id=" + channel, timeout=15)
            for channel in (CHANNEL, OTHER)])
        row, = json.loads(out.getvalue())
        self.assertEqual((row["creator"], row["observed"]), (CHANNEL, OBSERVED))
        self.assertIn("1 explicit Shorts in 2 recent entries", err.getvalue())
        self.assertIn("0 explicit Shorts in 0 recent entries", err.getvalue())

    def test_cli_keeps_successes_and_exits_nonzero_after_partial_failure(self):
        for failure in (OSError("offline"), response(b"<broken"), response(b"<!DOCTYPE feed>" + feed()),
                        response(feed() + b" " * 2_000_000)):
            self.open.side_effect = [failure, response(feed(entry(), channel=OTHER))]
            with redirect_stdout(io.StringIO()) as out, redirect_stderr(io.StringIO()) as err:
                with self.assertRaises(SystemExit) as error:
                    youtube_feed.main([CHANNEL, OTHER])
            self.assertEqual(error.exception.code, 1)
            row, = json.loads(out.getvalue())
            self.assertEqual(row["creator"], OTHER)
            self.assertIn("Unavailable " + CHANNEL, err.getvalue())
            self.assertIn("Incomplete coverage", err.getvalue())

    def test_cli_rejects_invalid_channel_or_too_many_before_fetch(self):
        for args in ([], ["@example"], [CHANNEL, CHANNEL[:-1]], ["UC" + "é" * 22],
                     ["UC" + str(i).zfill(22) for i in range(11)]):
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                youtube_feed.main(args)
            self.assertEqual(error.exception.code, 2)
        self.open.assert_not_called()


if __name__ == "__main__":
    unittest.main()
