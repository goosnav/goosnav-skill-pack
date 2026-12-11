#!/usr/bin/env python3
"""Validate the installable Goosnav Master skill with stdlib only."""
from __future__ import annotations
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
ERRORS: list[str] = []

def check(ok: bool, message: str) -> None:
    if not ok:
        ERRORS.append(message)

required = (
    "SKILL.md", "agents/openai.yaml",
    "install.sh", "install.ps1", "install.command",
    "references/skill-map.md",
    "references/project-contract.md",
    "references/review-cases.md",
    "scripts/catalog.py", "scripts/test_catalog.py",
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

if (ROOT / "references/skill-map.md").is_file() and (ROOT / "scripts/catalog.py").is_file():
    from catalog import validate_catalog
    pack_root = ROOT.parent if (ROOT.parent / "validate-pack.py").is_file() else None
    ERRORS.extend(validate_catalog((ROOT / "references/skill-map.md").read_text(encoding="utf-8"), pack_root))
    if pack_root is None:
        print("NOTE: standalone installation; catalog syntax checked, sibling coverage not checked")

for issue in ERRORS:
    print(f"ERROR: {issue}", file=sys.stderr)
if ERRORS:
    raise SystemExit(1)
print(f"PASS: {ROOT.name} metadata, links, installer syntax, and skill catalog")
