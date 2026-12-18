#!/usr/bin/env python3
"""Stage static discovery files from reviewed paths in a new directory. No crawl or deploy."""
import argparse
import json
from pathlib import Path
import re
from urllib.parse import quote
import xml.etree.ElementTree as ET

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "robots.txt"
NAMESPACE = "http://www.sitemaps.org/schemas/sitemap/0.9"
LABEL = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"


def paths(policy, key):
    values = policy.get(key)
    if not isinstance(values, list):
        raise ValueError(f"{key} must be an explicit array of root-relative paths")
    for path in values:
        if (not isinstance(path, str) or not path.startswith("/") or "//" in path
                or re.search(r"[\\?#%\x00-\x1f\x7f]", path)
                or any(part in {".", ".."} for part in path.split("/"))):
            raise ValueError(f"Use plain, unescaped absolute paths in {key}")
    return values


def build(policy, output, public_default=False):
    if not isinstance(policy, dict):
        raise ValueError("Expected a policy object")
    origin = policy.get("production_origin")
    if not isinstance(origin, str) or not re.fullmatch(rf"https://(?:{LABEL}\.)+[a-z]{{2,63}}", origin):
        raise ValueError("Use a lowercase HTTPS origin with a DNS hostname and no trailing slash")
    public = paths(policy, "public_indexable_paths")
    excluded = paths(policy, "private_paths")
    if not 1 <= len(public) <= 50_000 or len(set(public)) != len(public):
        raise ValueError("Expected 1 to 50,000 unique public paths")
    root = ET.Element("urlset", xmlns=NAMESPACE)
    for path in public:
        clean = path.rstrip("/").casefold()
        for prefix in excluded:
            base = prefix.rstrip("/").casefold()
            if clean == base or clean.startswith(base + "/"):
                raise ValueError("A public URL overlaps a private path")
        url = origin + quote(path, safe="/-._~!$&'()*+,;=:@")
        if len(url) >= 2048:
            raise ValueError("Sitemap URL too long")
        ET.SubElement(ET.SubElement(root, "url"), "loc").text = url
    xml = ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"
    if len(xml) > 52_428_800:
        raise ValueError("Sitemap exceeds 50 MiB. Use a sitemap index.")
    if public_default:
        robots = TEMPLATE.read_text(encoding="utf-8").replace("https://example.com", origin)
    output.mkdir()  # Never overwrite existing site files or a previous draft.
    (output / "sitemap.xml").write_bytes(xml)
    if public_default:
        (output / "robots.txt").write_text(robots, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", type=Path)
    parser.add_argument("output", type=Path, help="new draft directory outside the published tree")
    parser.add_argument("--public-default", action="store_true",
                        help="also draft robots.txt allowing all crawlers on all paths, including training bots")
    args = parser.parse_args()
    try:
        build(json.loads(args.policy.read_text(encoding="utf-8")), args.output, args.public_default)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Staged in {args.output}. Review policy and verify served responses before submission.")
