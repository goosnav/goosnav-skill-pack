#!/usr/bin/env python3
"""Check the standalone skill, local links, metadata and evaluation inputs."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
text = (root / "SKILL.md").read_text(encoding="utf-8")
errors: list[str] = []

if not text.startswith("---\n"):
    errors.append("SKILL.md frontmatter must start at byte 0")
end = text.find("\n---\n", 4)
raw = text[4:end] if end >= 0 else ""
values: dict[str, str] = {}
for line in raw.splitlines():
    if line and not line[0].isspace() and ":" in line:
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")

if values.get("name") != root.name:
    errors.append("frontmatter name must match the directory")
description = values.get("description", "")
if not 1 <= len(description) <= 1024:
    errors.append("description must contain 1-1024 characters")

for path in ("install.sh", "install.ps1", "install.command", "agents/openai.yaml",
             "assets/robots.txt", "scripts/build_discovery.py", "scripts/summarize_answers.py",
             "scripts/test_seo.py", "evals/evals.json"):
    if not (root / path).is_file():
        errors.append(f"missing {path}")

for page in (root / "SKILL.md", *sorted((root / "references").glob("*.md"))):
    for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
        if link.startswith(("https://", "http://")):
            continue
        name, _, anchor = link.partition("#")
        target = (page.parent / name).resolve() if name else page
        if not target.is_relative_to(root) or not target.is_file():
            errors.append(f"{page.name}: missing or external local link {link}")
        elif anchor:
            headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
            if anchor not in {h.lower().replace(" ", "-") for h in headings}:
                errors.append(f"{page.name}: missing section {link}")

if not errors:
    if "$" + root.name not in (root / "agents/openai.yaml").read_text(encoding="utf-8"):
        errors.append("default prompt must invoke the installed skill")
    suite = json.loads((root / "evals/evals.json").read_text(encoding="utf-8"))
    if suite["skill_name"] != root.name or not suite["evals"]:
        errors.append("missing or mismatched evaluation suite")
    for case in suite["evals"]:
        for name in case["files"]:
            fixture = (root / name).resolve()
            if not fixture.is_relative_to(root / "evals/fixtures") or not fixture.is_file():
                errors.append(f"invalid fixture {name}")

for error in errors:
    print(f"ERROR: {error}", file=sys.stderr)
if errors:
    raise SystemExit(1)
print(f"PASS: {root.name} ({len(text)} characters)")
