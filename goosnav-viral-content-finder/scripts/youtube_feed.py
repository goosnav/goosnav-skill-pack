#!/usr/bin/env python3
"""Read recent Shorts explicitly linked from public YouTube channel feeds. No API key."""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from urllib.error import HTTPError
from urllib.request import build_opener, HTTPRedirectHandler
import xml.etree.ElementTree as ET


FEED = "https://www.youtube.com/feeds/videos.xml?channel_id="
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "m": "http://search.yahoo.com/mrss/"}


class Direct(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def fetch(channel):
    with build_opener(Direct).open(FEED + channel, timeout=15) as response:
        data = response.read(2_000_001)
        if len(data) > 2_000_000 or b"<!DOCTYPE" in data.upper():
            raise ValueError("unexpected XML size or type")
        observed = datetime.now(timezone.utc)
        if response.headers.get("Date"):
            stamped = parsedate_to_datetime(response.headers["Date"])
            if stamped.tzinfo and stamped < observed:
                observed = stamped
        return parse_feed(data, channel, observed.isoformat(timespec="seconds"))


def parse_feed(data, channel, observed):
    root = ET.fromstring(data)
    if root.tag != "{" + NS["a"] + "}feed":
        raise ValueError("expected an Atom feed")
    # Some current feeds omit the initial UC on the channelId field.
    if root.findtext("yt:channelId", namespaces=NS) not in (channel, channel[2:]):
        raise ValueError("unexpected channel")
    name = root.findtext("a:title", default="", namespaces=NS)
    rows = []
    entries = root.findall("a:entry", NS)
    for entry in entries:
        if entry.findtext("yt:channelId", namespaces=NS) not in (None, channel, channel[2:]):
            raise ValueError("unexpected channel on entry")
        key = entry.findtext("yt:videoId", default="", namespaces=NS)
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", key):
            raise ValueError("invalid video ID")
        url = "https://www.youtube.com/shorts/" + key
        if not any(link.get("href", "").partition("?")[0] == url for link in entry.findall("a:link", NS)):
            continue
        info = entry.find("m:group/m:community/m:statistics", NS)
        views = info.get("views", "") if info is not None else ""
        stamp = entry.findtext("a:published", namespaces=NS)
        try:
            published = datetime.fromisoformat(stamp.replace("Z", "+00:00")) if stamp else None
            if not published or not published.tzinfo or published > datetime.fromisoformat(observed.replace("Z", "+00:00")):
                stamp = None
        except ValueError:
            stamp = None
        rows.append(dict(platform="youtube", format="short", metric="views", source="public",
                         creator=channel, name=name, url=url, observed=observed,
                         published=stamp,
                         title=entry.findtext("a:title", default="", namespaces=NS),
                         value=int(views) if views.isdecimal() else None))
        description = entry.findtext("m:group/m:description", default="", namespaces=NS)
        # A sponsorship label warrants review, but cannot prove paid distribution.
        marker = re.search(r"(?<!\w)#(?:ad|sponsored|paidpartnership|advertisement)\b",
                           rows[-1]["title"] + " " + description, re.I)
        if marker:
            rows[-1].update(source="lead", review=f"Check possible disclosure {marker[0]}")
    return rows, len(entries)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("channel", nargs="+", help="1–10 public UC… channel IDs")
    args = parser.parse_args(argv)
    channels = list(dict.fromkeys(args.channel))
    if len(channels) > 10 or not all(re.fullmatch(r"UC[\w-]{22}", c, re.ASCII) for c in channels):
        parser.error("Use up to 10 distinct 24-character UC channel IDs.")
    results = []
    failures = 0
    for channel in channels:
        try:
            found, total = fetch(channel)
            results.extend(found)
            print(f"{channel} · {len(found)} explicit Shorts in {total} recent entries", file=sys.stderr)
        except (HTTPError, OSError, ValueError, ET.ParseError, TypeError) as exc:
            failures += 1
            print(f"Unavailable {channel} ({exc}). Check the channel manually.", file=sys.stderr)
    print(json.dumps(results, ensure_ascii=False, indent=2))
    if failures:
        parser.exit(1, "Incomplete coverage. Output contains successful feeds only.\n")


if __name__ == "__main__":
    main()
