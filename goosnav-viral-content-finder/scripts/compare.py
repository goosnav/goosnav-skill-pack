#!/usr/bin/env python3
"""Compare public or owned post counters, keeping unlike formats and measures apart."""

import argparse
from collections import defaultdict
from datetime import datetime
import json
import re
from pathlib import Path
from statistics import median
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit


def instant(value):
    if not isinstance(value, str):
        raise ValueError("expected ISO date and time with UTC offset")
    stamp = datetime.fromisoformat(value.removesuffix("Z") + ("+00:00" if value.endswith("Z") else ""))
    if stamp.tzinfo is None:
        raise ValueError("time zone missing")
    return stamp


def identity(url):
    if any(c.isspace() or ord(c) < 32 for c in url) or "\\" in url:
        raise ValueError("invalid permalink")
    parts = urlsplit(url)
    if parts.port is not None and parts.port != 443:
        raise ValueError("use a standard HTTPS permalink")
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.password:
        raise ValueError("use a public HTTPS permalink")
    query = sorted((k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
                   if not k.lower().startswith("utm_") and k.lower() not in {"si", "igsh", "fbclid"})
    if parts.hostname in {"youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be"}:
        path = parts.path.rstrip("/")
        key = path[1:] if parts.hostname == "youtu.be" else (
            dict(query).get("v", "") if path == "/watch" else path.removeprefix("/shorts/"))
        if re.fullmatch(r"[a-zA-Z0-9_-]{11}", key):
            return "https://www.youtube.com/watch?v=" + key
    if parts.hostname in {"x.com", "www.x.com", "twitter.com", "www.twitter.com"}:
        status = re.fullmatch(r"/[^/]+/status/(\d+)/?", parts.path)
        if status:
            return "https://x.com/i/status/" + status[1]
    return urlunsplit(("https", parts.netloc.lower(), parts.path.rstrip("/"), urlencode(query), ""))


def group(row):
    return tuple(row[k] for k in ("platform", "format", "source", "metric"))


def validate(row):
    if not isinstance(row, dict):
        raise ValueError("each post must be an object")
    for key in ("platform", "creator", "url", "format", "source", "metric"):
        if not isinstance(row.get(key), str) or not row[key].strip():
            raise ValueError(f"missing {key}")
    if row["source"] not in ("public", "owned", "ad", "lead"):
        raise ValueError("source must be public, owned, ad or lead")
    if row["format"] == "candidate":
        raise ValueError("verify post format before comparing")
    if "value" not in row or (row["value"] is not None and
                              (type(row["value"]) is not int or row["value"] < 0)):
        raise ValueError("value must be a nonnegative integer or null")
    now = instant(row["observed"])
    if row.get("published") is not None and now < instant(row["published"]):
        raise ValueError("observation predates publication")
    return (row["platform"], identity(row["url"]), row["metric"])


def timestamp(row, key):
    return instant(row[key]) if row.get(key) is not None else None


def indexed(rows):
    out = {}
    for i, row in enumerate(rows, 1):
        try:
            key = validate(row)
        except (KeyError, ValueError) as ex:
            raise ValueError(f"Post {i}: {ex}") from None
        if key in out:
            old = out[key]
            if (any(old[k] != row[k] for k in ("creator", "source", "format", "value"))
                    or any(timestamp(old, k) != timestamp(row, k) for k in ("published", "observed"))):
                raise ValueError(f"Conflicting snapshots for post {i}. Use --before for older counts.")
            continue
        out[key] = row
    return out


def age(row):
    return (instant(row["observed"]) - instant(row["published"])).total_seconds() / 86400


def eligible(row):
    if row["source"] in ("ad", "lead"):
        return "separate evidence"
    if row["value"] is None:
        return "missing count"
    if row.get("published") is None:
        return "missing date"
    if age(row) < 2:
        return "under 48 hours"
    return None


def peers(row, pool):
    """Take the nearest ten by age at this observation. Never select by popularity."""
    days = age(row)
    choices = []
    for other in pool:
        if row is other or eligible(other):
            continue
        other_days = age(other)
        gap = abs((instant(other["observed"]) - instant(row["observed"])).total_seconds())
        if gap <= 86400 and days / 2 <= other_days <= 2 * days and abs(other_days - days) <= 31:
            choices.append((abs(other_days - days), other["url"], other["value"]))
    return sorted(choices)[:10]


def movement(row, previous):
    if previous is None or previous["value"] is None or row["value"] is None:
        return None
    if (group(row) != group(previous) or row["creator"] != previous["creator"]
            or timestamp(row, "published") != timestamp(previous, "published")):
        raise ValueError("Mismatched measurement, creator or publication time across snapshots.")
    hours = (instant(row["observed"]) - instant(previous["observed"])).total_seconds() / 3600
    if hours == 0 and row["value"] == previous["value"]:
        return None  # A cached response is not a new interval.
    if hours <= 0:
        raise ValueError("Each matching --before observation must be earlier.")
    delta = row["value"] - previous["value"]
    return {"hours": round(hours, 4), "change": delta,
            "per_hour": round(delta / hours, 3) if delta >= 0 and hours >= 1 else None}


def compare(rows, before=(), days=None):
    current, prior = indexed(rows), indexed(before)
    pools = defaultdict(list)
    for row in current.values():
        pools[group(row), row["creator"]].append(row)
    sets = defaultdict(list)
    for key, row in current.items():
        if days is not None and (row.get("published") is None or age(row) > days):
            continue
        reason = eligible(row)
        candidates = [] if reason else peers(row, pools[group(row), row["creator"]])
        baseline = multiple = None
        if not reason:
            if len(candidates) < 5:
                reason = "fewer than five peers"
            else:
                baseline = median(x[2] for x in candidates)
                if baseline:
                    multiple = round(row["value"] / baseline, 4)
                else:
                    reason = "zero median"
        sets[group(row)].append(dict(row, median=baseline, multiple=multiple, reason=reason,
                                     peers=[{"url": url, "value": v} for _, url, v in candidates],
                                     interval=movement(row, prior.get(key))))
    output = []
    for k, posts in sorted(sets.items()):
        key_info = dict(zip(("platform", "format", "source", "metric"), k))
        posts.sort(key=lambda x: (x["multiple"] is None, -(x["multiple"] or 0),
                                  x["value"] is None, -(x["value"] or 0), x["url"]))
        totals = [p for p in posts if p["value"] is not None and p["source"] in ("public", "owned")]
        output.append(dict(**key_info, highest_count=max(totals, key=lambda x: x["value"])["url"]
                           if totals else None, posts=posts))
    return output


def load(paths):
    rows = []
    for name in paths:
        batch = json.loads(Path(name).read_text(encoding="utf-8-sig"))
        if not isinstance(batch, list):
            raise ValueError("Expected an array of observations per file.")
        rows.extend(batch)
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("current", nargs="+", help="current JSON array files")
    parser.add_argument("--days", type=int, help="max age at observation for results, retain older peers")
    parser.add_argument("--before", action="append", default=[], help="earlier JSON array, repeatable")
    args = parser.parse_args(argv)
    if args.days is not None and args.days < 1:
        parser.error("Use a positive number of days.")
    try:
        rows = load(args.current)
        if not rows:
            parser.error("No posts in the sample. Check coverage and inputs.")
        report = compare(rows, load(args.before), args.days)
        if not report:
            parser.error("No dated posts in the requested window. Check coverage and dates.")
        print(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
