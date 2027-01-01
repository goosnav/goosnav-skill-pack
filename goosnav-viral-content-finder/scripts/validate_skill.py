#!/usr/bin/env python3
"""Validate the installable Goosnav Viral Content Finder skill with stdlib only."""
from __future__ import annotations
from pathlib import Path
import re
import shutil
import subprocess
import sys
import json

ROOT = Path(__file__).resolve().parent.parent
ERRORS: list[str] = []

def check(ok: bool, message: str) -> None:
    if not ok:
        ERRORS.append(message)

required = (
    "SKILL.md", "agents/openai.yaml", "install.sh", "install.ps1", "install.command",
    "assets/sample.json",
    "references/ads.md",
    "references/evidence.md",
    "references/field-test.md",
    "references/routes.md",
    "references/tools.md",
    "references/virality.md",
    "scripts/bluesky.py",
    "scripts/compare.py",
    "scripts/test_bluesky.py",
    "scripts/test_compare.py",
    "scripts/test_youtube_feed.py",
    "scripts/test_youtube_search.py",
    "scripts/youtube_feed.py",
    "scripts/youtube_search.py",
    "scripts/validate_skill.py",
)
for item in required:
    check((ROOT / item).is_file(), f"missing {item}")

if not ERRORS:
    content = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    header = re.match(r"\A---\n(.*?)\n---\n", content, re.S)
    check(header is not None, "SKILL.md needs closed YAML frontmatter")
    fields = {}
    if header:
        for line in header.group(1).splitlines():
            key, separator, value = line.partition(":")
            check(bool(separator and key and not key.startswith(" ")), "scalar frontmatter required")
            check(key not in fields, f"duplicate frontmatter {key}")
            fields[key] = value.strip().strip('"').strip("'")
    check(set(fields) == {"name", "description"}, "frontmatter must contain name and description only")
    check(fields.get("name") == ROOT.name, "frontmatter name != folder")
    check(bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ROOT.name)), "invalid skill name")
    check(1 <= len(fields.get("description", "")) <= 1024, "description length invalid")
    check(len(content.splitlines()) <= 500, "SKILL.md exceeds 500 lines")
    for file in (ROOT / "SKILL.md", *sorted((ROOT / "references").glob("*.md"))):
        body = file.read_text(encoding="utf-8")
        for dest in re.findall(r"\]\(([^)]+)\)", body):
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", dest) or dest.startswith("#"):
                continue
            path = (file.parent / dest.split("#")[0]).resolve()
            check(path.is_relative_to(ROOT) and path.is_file(), f"bad link in {file.name}: {dest}")
    metadata = (ROOT / "agents/openai.yaml").read_text(encoding="utf-8")
    check("$" + ROOT.name in metadata, "default prompt must invoke skill")
    short = re.search(r'short_description:\s*"([^"]+)"', metadata)
    check(short is not None and 25 <= len(short.group(1)) <= 64, "short_description length invalid")
    for installer in ("install.sh", "install.ps1"):
        check('"' + ROOT.name + '"' in (ROOT / installer).read_text(encoding="utf-8"), f"{installer} lacks skill name")
    if shutil.which("bash"):
        for installer in ("install.sh", "install.command"):
            process = subprocess.run(["bash", "-n", str(ROOT / installer)], capture_output=True, text=True)
            check(process.returncode == 0, f"{installer}: {process.stderr.strip()}")
    else:
        print("NOTE: Bash unavailable; shell syntax not checked")

if not ERRORS:
    process = subprocess.run(
        [sys.executable, "-B", "scripts/compare.py", "assets/sample.json", "--days", "14"],
        cwd=ROOT, capture_output=True, text=True,
    )
    check(process.returncode == 0, "comparison failed")
    if process.returncode == 0:
        groups = {g["source"]: g for g in json.loads(process.stdout)}
        check(groups["public"]["highest_count"] == "https://example.org/post/giant", "raw leader changed")
        lead = groups["public"]["posts"][0]
        check(lead["multiple"] == 16 and lead["median"] == 200, "relative leader changed")
        check(groups["ad"]["highest_count"] is None, "ads entered public comparison")

for issue in ERRORS:
    print(f"ERROR: {issue}", file=sys.stderr)
if ERRORS:
    raise SystemExit(1)
print(f"PASS: {ROOT.name} metadata, links, installer syntax and offline example")
