"""Offline marketing operations. Read a UTF-8 CSV and write a new CSV. Python 3.10+."""
import argparse
import csv
import io
import os
from pathlib import Path
import re
from urllib.parse import parse_qsl, urlencode, urlsplit

WEIGHTS = dict(pain=30, value=20, fit=15, urgency=15, access=10, proximity=10)
COSTS = "cogs fulfillment fees spend".split()
UTM = ("source", "medium", "campaign", "content")


def read_rows(path, required):
    if not path.is_file() or path.is_symlink():
        raise ValueError("Use a regular file")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        fields = reader.fieldnames or []
        if len(set(fields)) != len(fields) or not all(fields):
            raise ValueError("Duplicate or blank header")
        missing = set(required).difference(fields)
        if missing:
            raise ValueError("Missing columns: " + ", ".join(sorted(missing)))
        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Malformed CSV line {reader.line_num}")
            rows.append({k: v.strip() for k, v in row.items()})
    if not rows:
        raise ValueError("No observations")
    return rows


def web_url(raw):
    url = urlsplit(raw)
    if url.scheme not in ("https", "http") or not url.hostname or url.username is not None:
        raise ValueError("Use a public HTTP(S) URL without credentials")
    return url


def domain(row):
    return web_url(row["website"]).hostname.lower().removeprefix("www.").rstrip(".")


def rank(args):
    fields = "company website observed source_urls stage do_not_contact".split()
    rows = read_rows(args.input, fields)
    blocked, counts = set(), {}
    for row in rows:
        key = domain(row)
        counts[key] = counts.get(key, 0) + 1
        if row["do_not_contact"].lower() not in ("", "0", "false", "no"):
            blocked.add(key)
    result = []
    for row in rows:
        key = domain(row)
        if key in blocked:
            continue
        ratings = [row.get(field, "") for field in WEIGHTS]
        if any(r not in ("", "0", "1", "2") for r in ratings):
            raise ValueError("Ratings must be blank, 0, 1 or 2")
        reasons = []
        if counts[key] > 1:
            reasons.append("resolve duplicates")
        if row["stage"].lower() not in ("new", "uncontacted") or row.get("last_touch"):
            reasons.append("check history")
        if row.get("tier", "").lower() == "review":
            reasons.append("manual review")
        if not all(row[k] for k in ("observed", "company", "source_urls")):
            reasons.append("missing evidence")
        else:
            for source in row["source_urls"].split(";"):
                web_url(source.strip())
        if "" in ratings:
            reasons.append("rate evidence")
        if row.get("fit") == "0" or row.get("pain") == "0":
            reasons.append("weak fit or pain")
        if row.get("screen", "").lower() != "clear":
            reasons.append("screen exclusions")
        score = "" if reasons else sum(w * int(row[k]) for k, w in WEIGHTS.items()) / 2
        result.append(dict(domain=key, company=row["company"], score=score,
                           status=", ".join(reasons) or "research shortlist",
                           observed=row["observed"], source_urls=row["source_urls"],
                           opening_question=row.get("opening_question", "")))
    # Keep unresolved accounts visible, outside the ranked shortlist.
    result.sort(key=lambda r: (r["score"] == "", -(r["score"] or 0), r["domain"]))
    return result


def brief(args):
    fields = "campaign source medium destination angle asset".split()
    rows = read_rows(args.input, fields)
    seen = set()
    result = []
    for row in rows:
        if any(not re.fullmatch("[a-z0-9_-]+", row[k]) for k in fields if k != "destination"):
            raise ValueError("Use lowercase slugs for campaign, source, medium, angle and asset")
        url = web_url(row["destination"])
        existing = parse_qsl(url.query, keep_blank_values=True)
        if any(k.lower().startswith("utm_") for k, _ in existing):
            raise ValueError("Remove existing UTM tags from destination")
        variant = "--".join(row[k] for k in ("campaign", "source", "medium", "angle", "asset"))
        if variant in seen:
            raise ValueError("Duplicate variant ID")
        seen.add(variant)
        tags = [("utm_" + key, row[key] if key != "content" else variant) for key in UTM]
        result.append(dict(variant=variant, angle=row["angle"], asset=row["asset"],
                           url=url._replace(query=urlencode(existing + tags)).geturl(),
                           status="draft"))
    return result


def integer(text):
    if not re.fullmatch(r"[0-9]+", text):
        raise ValueError("Use nonnegative integer counts and integer cents")
    return int(text)


def review(args):
    fields = ["variant", "visits", "orders", "net_sales", *COSTS]
    rows = read_rows(args.input, fields)
    if args.min_visits <= 0 or args.min_orders <= 0:
        raise ValueError("Require positive sample floors")
    seen = set()
    result = []
    for row in rows:
        key = row["variant"]
        if not key or key in seen:
            raise ValueError("Require one aggregate row per distinct variant")
        seen.add(key)
        values = {k: integer(row[k]) for k in fields[1:]}
        visits, orders = values["visits"], values["orders"]
        if orders > visits or (not orders and values["net_sales"]):
            raise ValueError("Check order, visit and revenue attribution")
        profit = values["net_sales"] - sum(values[k] for k in COSTS)
        if visits < args.min_visits:
            decision = "insufficient visits"
        elif orders < args.min_orders:
            decision = "inspect funnel"
        elif profit <= 0:
            decision = "review loss or break-even"
        else:
            decision = "candidate for retest"
        result.append(dict(variant=key, visits=visits, orders=orders,
                           conversion_pct=round(100 * orders / visits, 3) if visits else "",
                           contribution_cents=profit,
                           cents_per_visit=round(profit / visits, 2) if visits else "",
                           decision=decision))
    return result


def main():
    os.umask(0o077)
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(required=True)
    for func, help_text in [(rank, "Score screened accounts"), (brief, "Tag creative variants"),
                             (review, "Review one mature commerce cohort in cents")]:
        cmd = commands.add_parser(func.__name__, help=help_text)
        cmd.set_defaults(run=func)
        cmd.add_argument("input", type=Path)
        cmd.add_argument("output", type=Path)
        if func == review:
            cmd.add_argument("--min-visits", type=integer, required=True)
            cmd.add_argument("--min-orders", type=integer, required=True)
    args = cli.parse_args()
    try:
        result = args.run(args)
        if not result:
            raise ValueError("All accounts suppressed. No output written")
        buffer = io.StringIO(newline="")
        writer = csv.DictWriter(buffer, fieldnames=list(result[0]))
        writer.writeheader()
        for row in result:
            # Treat untrusted strings as text in spreadsheet applications.
            writer.writerow({k: "'" + v if isinstance(v, str) and v.startswith(("=", "+", "-", "@"))
                             else v for k, v in row.items()})
        with args.output.open("x", encoding="utf-8", newline="") as dest:
            dest.write(buffer.getvalue())
        print(f"{len(result)} rows written. No external actions.")
    except (OSError, ValueError, csv.Error) as error:
        cli.error(str(error))


if __name__ == "__main__":
    main()
