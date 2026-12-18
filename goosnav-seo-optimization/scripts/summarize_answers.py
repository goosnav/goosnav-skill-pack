#!/usr/bin/env python3
"""Summarize recorded answer-engine observations. No requests, guesses or ranking score."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
from urllib.parse import urlsplit


def summarize(lines):
    groups = {}
    prompts = {}
    seen = set()
    coverage = defaultdict(set)
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        row = json.loads(line)
        required = ("run", "engine", "id", "question", "status", "evidence")
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str) or not row[k].strip()
                                            for k in required):
            raise ValueError(f"Line {number}: expected nonempty strings for {required}")
        run, engine, qid, question, status, _ = (row[k].strip() for k in required)
        key = run, engine, qid
        if key in seen or prompts.setdefault(qid, question) != question:
            raise ValueError(f"Line {number}: duplicate observation or changed question ID")
        seen.add(key)
        group = groups.setdefault((run, engine), {
            "answered": 0, "unavailable": 0, "recommended": Counter(),
            "mentioned": Counter(), "cited_urls": Counter(), "cited_hosts": Counter()})
        fields = ("recommended", "mentioned", "citations")
        if status == "unavailable":
            if any(row.get(k) for k in fields):
                raise ValueError(f"Line {number}: unavailable answer has results")
            group["unavailable"] += 1
            continue
        if status != "answered":
            raise ValueError(f"Line {number}: expected answered or unavailable")
        for field in fields:
            if not isinstance(row.get(field), list) or any(
                    not isinstance(v, str) or not v.strip() for v in row[field]):
                raise ValueError(f"Line {number}: expected an array of strings for {field}")
        group["answered"] += 1
        recommended = {name.strip().casefold() for name in row["recommended"]}
        mentioned = {name.strip().casefold() for name in row["mentioned"]}
        group["recommended"].update(recommended)
        group["mentioned"].update(mentioned | recommended)
        hosts = set()
        for url in {s.strip().split("#")[0] for s in row["citations"]}:
            parsed = urlsplit(url)
            if parsed.scheme not in ("http", "https") or not parsed.hostname or parsed.username is not None:
                raise ValueError(f"Line {number}: expected public HTTP(S) citations")
            hosts.add(parsed.hostname)
            group["cited_urls"][url] += 1
            coverage[(run, url)].add(qid)
        group["cited_hosts"].update(hosts)
    if not groups:
        raise ValueError("No observations")
    return {
        "samples": [dict(run=run, engine=engine, **data)
                    for (run, engine), data in sorted(groups.items())],
        "source_reach": [dict(run=run, url=url, question_ids=sorted(ids))
                         for (run, url), ids in sorted(coverage.items())],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("observations", type=Path, help="one JSON object per line")
    args = parser.parse_args()
    try:
        with args.observations.open(encoding="utf-8") as stream:
            print(json.dumps(summarize(stream), indent=2, sort_keys=True))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
