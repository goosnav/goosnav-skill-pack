#!/usr/bin/env python3
"""Find Bluesky accounts or sample one page of their public original posts."""

import argparse
from datetime import datetime, timezone
import http.client
import json
import re
import sys
from urllib.parse import urlencode


def fetch(method, field, **params):
    connection = http.client.HTTPSConnection("public.api.bsky.app", timeout=20)
    try:
        connection.request("GET", f"/xrpc/app.bsky.{method}?{urlencode(params)}")
        response = connection.getresponse()
        if response.status != 200:
            raise RuntimeError(f"Bluesky returned HTTP {response.status}. Check access and the query.")
        data = json.load(response)
    finally:
        connection.close()
    if not isinstance(data, dict) or not isinstance(data.get(field), list):
        raise ValueError(f"Expected a Bluesky {field} list.")
    return data[field]


def visible(item):
    return not any(label.get("val") in {"!no-unauthenticated", "!hide"}
                   for label in item.get("labels", []))


def count(value):
    return value if type(value) is int and value >= 0 else None


def utc_text(value):
    return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def post_format(post):
    record = post["record"]
    if any(feature.get("$type") == "app.bsky.richtext.facet#link"
           for facet in record.get("facets", []) for feature in facet.get("features", [])):
        return None
    if re.search(r"(?i)\b(?:https?://|www\.)", record["text"]):
        return None
    embed = post.get("embed", record.get("embed"))
    if not embed:
        return "text" if record["text"].strip() else None
    kind = embed["$type"].removesuffix("#view")
    if kind == "app.bsky.embed.video" and embed.get("presentation") != "gif":
        return "video"
    if kind == "app.bsky.embed.images" and embed.get("images"):
        return "gallery" if len(embed["images"]) > 1 else "image"
    if kind == "app.bsky.embed.gallery" and embed.get("items") and all(
        item["$type"] in {"app.bsky.embed.gallery#image", "app.bsky.embed.gallery#viewImage"}
        for item in embed["items"]
    ):
        return "gallery"
    return None


def posts(actor, limit, media):
    feed = fetch("feed.getAuthorFeed", "feed", actor=actor, limit=limit,
                 filter="posts_with_media" if media else "posts_no_replies")
    observed = datetime.now(timezone.utc)
    seen = set()
    for item in feed:
        if "reason" in item or "reply" in item:
            continue
        post = item["post"]
        author, record = post["author"], post["record"]
        did, handle = author["did"], author["handle"]
        if "reply" in record or actor not in (did, handle) or not visible(author) or not visible(post):
            continue
        kind = post_format(post)
        if not kind or (media and kind == "text"):
            continue
        uri = post["uri"]
        prefix = f"at://{did}/app.bsky.feed.post/"
        key = uri.removeprefix(prefix)
        if uri in seen or not uri.startswith(prefix) or not re.fullmatch(r"[A-Za-z0-9_~-]+", key):
            continue
        seen.add(uri)
        # Python 3.10 accepts only millisecond or microsecond fractions.
        stamp = re.sub(r"\.(\d+)", lambda m: "." + m[1][:6].ljust(6, "0"), record["createdAt"])
        created = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        if not created.tzinfo or created > observed:
            continue
        embed = post.get("embed", record.get("embed", {}))
        first = (embed.get("images") or embed.get("items") or [embed])[0]
        title = record["text"].strip() or first.get("alt", "")
        yield {
            "platform": "bluesky", "creator": did, "name": handle,
            "url": f"https://bsky.app/profile/{did}/post/{key}",
            "title": " ".join(title.split())[:120],
            "published": utc_text(created), "observed": utc_text(observed),
            "format": kind, "metric": "reposts", "value": count(post.get("repostCount")),
            "source": "public", "likes": count(post.get("likeCount")),
        }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--search", help="Find accounts by keyword, e.g. webcomics")
    mode.add_argument("--actor", help="Sample a handle or DID")
    parser.add_argument("--media", action="store_true", help="Request media posts only with --actor")
    parser.add_argument("--limit", type=int, default=50, help="Page size before filtering (1–100, default 50)")
    args = parser.parse_args(argv)
    query = (args.search if args.search is not None else args.actor).strip()
    if not query or query == "@" or not 1 <= args.limit <= 100:
        parser.error("Supply a nonempty query and a limit from 1 to 100.")
    if args.search and args.media:
        parser.error("--media requires --actor.")
    try:
        if args.search:
            actors = fetch("actor.searchActors", "actors", q=query, limit=args.limit)
            return [{"handle": a["handle"], "did": a["did"], "displayName": a.get("displayName", "")}
                    for a in actors if visible(a)]
        actor = query if query.startswith("did:") else query.removeprefix("@").lower()
        return list(posts(actor, args.limit, args.media))
    except RuntimeError as exc:
        parser.exit(1, f"{exc}\n")
    except (OSError, http.client.HTTPException, ValueError, KeyError, TypeError, AttributeError):
        parser.exit(1, "Bluesky request failed or returned unexpected data. Check access and the query.\n")


if __name__ == "__main__":
    sys.stdout.buffer.write((json.dumps(main(), ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
