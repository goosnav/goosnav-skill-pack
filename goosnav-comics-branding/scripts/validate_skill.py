#!/usr/bin/env python3
"""Dependency-free structural validation for goosnav-comics-branding."""

from __future__ import annotations

import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
text = (root / "SKILL.md").read_text(encoding="utf-8")
errors: list[str] = []

if not text.startswith("---\n"):
    errors.append("SKILL.md frontmatter must start at byte 0")
end = text.find("\n---\n", 4)
raw = text[4:end] if end >= 0 else ""
body = text[end + 5 :] if end >= 0 else ""

values: dict[str, str] = {}
for line in raw.splitlines():
    if line and not line[0].isspace() and ":" in line:
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip()

if set(values) != {"name", "description"}:
    errors.append("frontmatter must contain only name and description")
if values.get("name") != root.name:
    errors.append("frontmatter name must match the directory")

description = raw.split("description:", 1)[-1].strip()
if not description or len(description) > 1024:
    errors.append("description must contain 1-1024 characters")

for heading in (
    "# Goosnav Comics Branding",
    "## The five invariants",
    "## Web and screen design",
    "## Color",
    "## Advertising and marketing",
    "## Voice and copy",
    "## Run these tests before shipping",
):
    if heading not in body:
        errors.append(f"missing heading {heading}")

# The brand PDFs are the source of truth; the skill is wrong without them.
for reference in (
    "references/Goosnav-Comics-Brand-Bible-v3.pdf",
    "references/Goosnav-Comics-Brand-One-Pager-v3.pdf",
    "install.sh",
    "install.ps1",
    "install.command",
    "agents/openai.yaml",
):
    if not (root / reference).is_file():
        errors.append(f"missing {reference}")

for error in errors:
    print(f"ERROR: {error}", file=sys.stderr)
if errors:
    raise SystemExit(1)
print(f"PASS: {root.name} is structurally valid")
