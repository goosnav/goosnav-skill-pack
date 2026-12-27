#!/usr/bin/env python3
from __future__ import annotations
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skill = root / 'SKILL.md'
text = skill.read_text()
errors = []
if not text.startswith('---\n'): errors.append('frontmatter must start at byte 0')
if '\n---\n' not in text[4:]: errors.append('frontmatter closing delimiter missing')
if len(text) > 100_000: errors.append('SKILL.md exceeds 100000 characters')
for heading in ('## Overview','## When to Use','## Workflow','## Common Pitfalls','## Verification Checklist'):
    if heading not in text: errors.append(f'missing {heading}')
if not re.search(r'^name:\s+[a-z0-9-]+$', text, re.M): errors.append('name frontmatter missing/invalid')
if not re.search(r'^description:\s+.{1,1024}$', text, re.M): errors.append('description missing/too long')
for rel in ('install.sh','install.ps1','scripts/architecture_flow.py'):
    if not (root / rel).exists(): errors.append(f'missing {rel}')
if errors:
    for e in errors: print('ERROR:', e)
    raise SystemExit(1)
print(f'PASS: {root.name} ({len(text)} characters)')
