#!/usr/bin/env python3
"""Find YouTube candidates up to 180 seconds. Verify Shorts on YouTube."""

import argparse
from datetime import datetime, timedelta, timezone
import http.client
import json
import os
import re
import sys
from urllib.parse import urlencode


class YouTubeError(Exception):
    pass


def request(key, resource, params):
    # Direct HTTPS keeps the key out of URLs and never follows a redirect.
    connection = http.client.HTTPSConnection("youtube.googleapis.com", timeout=20)
    try:
        path = f"/youtube/v3/{resource}?{urlencode(params)}"
        connection.request("GET", path, headers={"X-Goog-Api-Key": key})
        response = connection.getresponse()
        if response.status != 200:
            raise YouTubeError(f"{resource}.list returned HTTP {response.status}. Check API access and quota.")
        data = json.load(response)
        if "items" not in data and data.get("pageInfo", {}).get("totalResults") == 0:
            return []
        items = data["items"]
        if not isinstance(items, list) or not all(isinstance(item, dict) for item in items):
            raise ValueError
        return items
    finally:
        connection.close()


def utc_text(value):
    return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def candidate(video, start, end):
    duration = video.get("contentDetails", {}).get("duration", "")
    match = re.fullmatch(r"PT(?:0H)?(?:(\d+)M)?(?:(\d+)S)?", duration)
    if not match:
        return None
    minutes, seconds = map(int, match.groups("0"))
    seconds += minutes * 60
    info = video["snippet"]
    if not 1 <= seconds <= 180 or info.get("liveBroadcastContent", "none") != "none":
        return None
    if not re.fullmatch(r"UC[A-Za-z0-9_-]{22}", info["channelId"]):
        return None
    published = datetime.fromisoformat(info["publishedAt"].replace("Z", "+00:00"))
    if published.tzinfo is None or not start <= published <= end:
        return None
    count = video.get("statistics", {}).get("viewCount")
    return {
        "url": f"https://www.youtube.com/watch?v={video['id']}",
        "creator": info["channelId"],
        "name": info["channelTitle"],
        "title": info["title"],
        "published": utc_text(published),
        "seconds": seconds,
        "views": int(count) if re.fullmatch(r"[0-9]+", str(count)) else None,
        "format": "candidate",
    }


def search(key, args, start, end):
    params = {
        "part": "snippet", "fields": "pageInfo/totalResults,items(id/videoId)", "type": "video",
        "q": args.query.strip(), "videoDuration": "short", "maxResults": args.limit,
        "order": "viewCount" if args.order == "views" else "date",
        "publishedAfter": utc_text(start), "publishedBefore": utc_text(end),
    }
    if args.region:
        params["regionCode"] = args.region.upper()
    if args.language:
        params["relevanceLanguage"] = args.language
    hits = request(key, "search", params)
    ids = dict.fromkeys(hit["id"]["videoId"] for hit in hits[:args.limit])
    if not ids:
        return []
    if not all(re.fullmatch(r"[A-Za-z0-9_-]+", identifier) for identifier in ids):
        raise ValueError
    videos = request(key, "videos", {
        "id": ",".join(ids), "part": "snippet,contentDetails,statistics",
        "fields": "pageInfo/totalResults,items(id,"
                  "snippet(publishedAt,title,channelId,channelTitle,liveBroadcastContent),"
                  "contentDetails/duration,statistics/viewCount)",
    })
    # A lookup can omit inaccessible videos or return them out of search order.
    by_id = {video["id"]: video for video in videos}
    rows = [candidate(by_id[i], start, end) for i in ids if i in by_id]
    return [row for row in rows if row is not None]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("query")
    parser.add_argument("--days", type=int, default=14, help="look back this many days (default 14)")
    parser.add_argument("--order", choices=("views", "date"), default="views")
    parser.add_argument("--region", help="viewer country, e.g. US")
    parser.add_argument("--language", help="relevance language, e.g. en")
    parser.add_argument("--limit", type=int, default=50, help="search page size before filtering (1–50)")
    parser.add_argument("--run", action="store_true", help="query YouTube with YOUTUBE_API_KEY and print JSON")
    args = parser.parse_args(argv)
    if not args.query.strip() or args.days < 1 or not 1 <= args.limit <= 50:
        parser.error("Supply a query, positive days and a limit between 1 and 50.")
    if args.region is not None and not re.fullmatch("[A-Za-z]{2}", args.region):
        parser.error("Use a two-letter region code.")
    if args.language is not None and not re.fullmatch("[a-z]{2}|zh-Han[st]", args.language):
        parser.error("Use a two-letter language code, zh-Hans or zh-Hant.")
    end = datetime.now(timezone.utc).replace(microsecond=0)
    try:
        start = end - timedelta(days=args.days)
    except OverflowError:
        parser.error("Choose a shorter date range.")
    print(f"{utc_text(start)} to {utc_text(end)} | up to {args.limit} hits by {args.order} | "
          "quota per run: 1 search.list call and at most 1 videos.list unit", file=sys.stderr)
    if not args.run:
        print("Offline preview. Add --run to send this search to YouTube.", file=sys.stderr)
        return
    key = os.environ.get("YOUTUBE_API_KEY", "").strip()
    if not key or not key.isascii() or not key.isprintable():
        parser.exit(1, "Set YOUTUBE_API_KEY in the environment for live searches.\n")
    try:
        rows = search(key, args, start, end)
    except YouTubeError as exc:
        parser.exit(1, f"{exc}\n")
    except (http.client.HTTPException, OSError, ValueError, KeyError, TypeError, AttributeError):
        parser.exit(1, "YouTube request failed or returned unexpected data. Check connectivity and quota.\n")
    print("YouTube Data API results. The candidate label is local. Verify Shorts on YouTube.", file=sys.stderr)
    print(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
