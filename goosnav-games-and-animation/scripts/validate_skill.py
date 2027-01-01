#!/usr/bin/env python3
"""Validate the installable Goosnav Games and Animation skill with stdlib only."""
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
    "SKILL.md", "agents/openai.yaml", "install.sh", "install.ps1", "install.command",
    "references/project-guide.md", "references/dependency-review.md", "references/prop-animation.md",
    "references/rendering.md", "references/worked-examples.md", "scripts/validate_skill.py",
)
for item in required:
    check((ROOT / item).is_file(), f"missing {item}")
for path in ROOT.rglob("*"):
    relative = path.relative_to(ROOT).as_posix()
    check(not path.is_symlink(), f"linked path: {relative}")
    if not path.is_dir() and path.name != ".DS_Store" and "__pycache__" not in path.parts:
        check(relative in required, f"unexpected skill file: {relative}")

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
    projects = set()
    for file in (ROOT / "SKILL.md", *sorted((ROOT / "references").glob("*.md"))):
        body = file.read_text(encoding="utf-8")
        check("![" not in body, f"unexpected embedded media in {file.name}")
        for dest in re.findall(r"\]\(([^)]+)\)", body):
            if dest.startswith(("https://docs.github.com/", "https://docs.npmjs.com/", "https://x.com/",
                                "https://threejs.org/docs/pages/", "https://dev.epicgames.com/documentation/", "#")):
                continue
            if dest.startswith("https://github.com/"):
                source = re.fullmatch(r"https://github\.com/([\w.-]+/[\w.-]+)/tree/[a-f0-9]{40}", dest)
                check(source is not None, f"expected a fixed project revision: {dest}")
                if source:
                    projects.add(source[1].lower())
                continue
            path = (file.parent / dest.split("#")[0]).resolve()
            check(path.is_relative_to(ROOT) and path.is_file(), f"bad link in {file.name}: {dest}")
    check(len(projects) == 20, "expected the 20 distinct source projects")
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

for issue in ERRORS:
    print(f"ERROR: {issue}", file=sys.stderr)
if ERRORS:
    raise SystemExit(1)
print(f"PASS: {ROOT.name} files, metadata, links, source pin format and Bash syntax when available")
