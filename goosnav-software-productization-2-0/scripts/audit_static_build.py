#!/usr/bin/env python3
"""Compare frozen local/web static trees and optionally enforce a per-file limit.

No packages, network access, or source-tree changes are required. This checks
artifact identity and bytes only, not runtime behavior or deployment success.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys


def inventory(root: Path) -> list[dict]:
    if root.is_symlink() or not root.is_dir():
        raise ValueError("static root must be a real directory, not a symlink")
    entries = []
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root).as_posix()
        if path.is_symlink():
            raise ValueError(f"symlink in static tree: {relative}")
        if path.is_dir():
            continue
        if not path.is_file():
            raise ValueError(f"non-regular static asset: {relative}")
        digest = hashlib.sha256()
        size = 0
        with path.open("rb") as stream:
            while chunk := stream.read(1024 * 1024):
                size += len(chunk)
                digest.update(chunk)
        entries.append({"path": relative, "bytes": size, "sha256": digest.hexdigest()})
    if not any(entry["path"] == "index.html" and entry["bytes"] > 0 for entry in entries):
        raise ValueError("static tree must contain a nonempty index.html")
    return entries


def audit(web: Path, local_web: Path, max_asset_bytes: int | None = None) -> dict:
    if max_asset_bytes is not None and max_asset_bytes <= 0:
        raise ValueError("asset limit must be a positive byte count")
    issues = []
    if web.resolve() == local_web.resolve():
        issues.append("web and local roots must be separate artifact directories")
    trees = {}
    for name, root in (("web", web), ("local", local_web)):
        try:
            trees[name] = inventory(root)
        except (OSError, ValueError) as error:
            issues.append(f"{name}: {error}")
    for name, entries in trees.items():
        if max_asset_bytes is not None:
            for entry in entries:
                if entry["bytes"] > max_asset_bytes:
                    issues.append(f"{name}: {entry['path']} exceeds {max_asset_bytes} bytes ({entry['bytes']})")
    if len(trees) == 2:
        web_map = {entry["path"]: entry for entry in trees["web"]}
        local_map = {entry["path"]: entry for entry in trees["local"]}
        for path in sorted(web_map.keys() | local_map.keys()):
            if path not in web_map:
                issues.append(f"local-only asset: {path}")
            elif path not in local_map:
                issues.append(f"missing local asset: {path}")
            elif web_map[path] != local_map[path]:
                issues.append(f"different asset bytes: {path}")
    return {
        "schema_version": 1,
        "status": "FAIL" if issues else "PASS",
        "max_asset_bytes": max_asset_bytes,
        "inventories": trees,
        "issues": issues,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--web", type=Path, required=True, help="frozen production static root")
    parser.add_argument("--local-web", type=Path, required=True, help="packaged copy of that static root")
    parser.add_argument("--max-asset-bytes", type=int, help="current chosen host's per-file limit")
    parser.add_argument("--report", type=Path, help="write JSON outside both audited trees")
    args = parser.parse_args()
    try:
        if args.report:
            report = args.report.resolve()
            if args.report.is_symlink() or any(
                report == root.resolve() or root.resolve() in report.parents
                for root in (args.web, args.local_web)
            ):
                raise ValueError("report must be a non-symlink path outside both static trees")
        result = audit(args.web, args.local_web, args.max_asset_bytes)
        output = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
        if args.report:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(output, encoding="utf-8")
        print(output, end="")
        return 0 if result["status"] == "PASS" else 1
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
