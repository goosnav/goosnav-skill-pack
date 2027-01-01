#!/usr/bin/env python3
"""Reconcile a frozen module inventory with observations. Never execute reviewed code."""
import argparse
import json
import sys
from pathlib import Path

GROUPS = ("modules", "connections", "outcomes")
METHODS = {"modules": {"contract"}, "connections": {"integration"}}
OUTCOMES = {"output", "interaction", "visual", "play", "playback"}
STATES = ("passed", "failed", "unverified")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def present(value):
    return isinstance(value, str) and bool(value.strip())


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate key {key!r}")
        result[key] = value
    return result


def read(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs)


def check(scope, results):
    """Return a report and a nonzero status for incomplete or failing evidence."""
    issues = []
    for document in (scope, results):
        require(isinstance(document, dict) and present(document.get("candidate")), "missing candidate")
        for group in GROUPS:
            table = document.get(group)
            require(isinstance(table, dict) and all(map(present, table)), f"invalid {group} table")
    require(scope["candidate"] == results["candidate"], "different candidates")
    require(type(scope.get("complete")) is bool, "complete must be a boolean")
    if not scope["complete"]:
        issues.append("inventory partial")
    files, modules = scope.get("files"), scope["modules"]
    require(isinstance(files, list) and files and all(map(present, files)), "missing file inventory")
    require(len(set(files)) == len(files), "duplicate file")
    require(modules and scope["outcomes"], "define modules and outcomes")
    assigned = set()
    for name, paths in modules.items():
        require(isinstance(paths, list) and paths and all(map(present, paths)), f"missing sources for {name}")
        assigned.update(paths)
    for path in sorted(set(files) - assigned):
        issues.append(f"unmapped file {path}")
    for path in sorted(assigned - set(files)):
        issues.append(f"unlisted file {path}")
    for name, pair in scope["connections"].items():
        require(isinstance(pair, list) and len(pair) == 2 and
                all(present(end) and end in modules for end in pair), f"invalid endpoints for {name}")
    for name, method in scope["outcomes"].items():
        require(present(method) and method in OUTCOMES, f"unknown observation method for {name}")

    totals = {}
    for group in GROUPS:
        expected, recorded = scope[group], results[group]
        counts = dict.fromkeys(STATES, 0)
        for name in sorted(recorded.keys() - expected.keys()):
            issues.append(f"unexpected {group}/{name}")
        for name in expected:
            key = f"{group}/{name}"
            row = recorded.get(name)
            if row is None:
                issues.append(f"{key} missing")
                continue
            require(isinstance(row, dict) and row.get("status") in STATES, f"invalid status for {key}")
            state = row["status"]
            counts[state] += 1
            if state == "unverified":
                require(present(row.get("reason")), f"{key} needs a reason")
                issues.append(f"{key} unverified")
                continue
            allowed = METHODS[group] if group in METHODS else {expected[name]}
            if not present(row.get("method")) or row["method"] not in allowed:
                issues.append(f"{key} needs {next(iter(allowed))} evidence")
            for field in ("expected", "observed", "evidence"):
                if not present(row.get(field)):
                    issues.append(f"{key} missing {field}")
            if state == "passed" and not present(row.get("rejected")):
                issues.append(f"{key} missing rejected counterexample")
        totals[group] = {"required": len(expected), **counts}
    failed = any(counts["failed"] for counts in totals.values())
    return {"coverage_gaps": issues, "declared_results": totals}, int(bool(issues) or failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("results", type=Path)
    args = parser.parse_args()
    try:
        report, status = check(read(args.inventory), read(args.results))
    except (ValueError, OSError) as error:
        print(f"Invalid review: {error}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return status


if __name__ == "__main__":
    sys.exit(main())
