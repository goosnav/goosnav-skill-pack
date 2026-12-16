#!/usr/bin/env python3
"""Find possible website audit entry points without printing source or running the app."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys

# These deliberately match feature entry points as well as possible safeguards.
PATTERNS = {
    "privacy": r"privacy|consent|globalPrivacyControl|sec-gpc|cookie[-_ ]?banner",
    "children": r"sign[-_ ]?up|create[-_ ]?(?:account|user)|registerUser|oauth|birth|age[-_ ]?(?:gate|check)|coppa|parental",
    "fonts": r"fonts\.(?:googleapis|gstatic)\.com|@font-face|next/font|typekit\.net|google[-_ ]?fonts",
    "replay": r"replay|rrweb|hotjar|fullstory|logrocket|clarity\.ms|sessionRecording|googletagmanager|addEventListener\(\s*['\x22](?:input|keydown|keyup)",
    "email": r"unsubscribe|opt[-_ ]?out|suppress|newsletter|campaign|send[-_ ]?(?:mail|email)|sendgrid|mailchimp|postmark|resend\.emails",
    "renewals": r"checkout|subscri(?:be|ption)|recurring|auto[-_ ]?renew|trial[-_ ]?(?:end|period)|billingPortal|cancel_at_period_end",
    "uploads": r"upload|multipart/form-data|presign|putObject|type\s*=\s*['\x22]file|dmca|takedown|counter[-_ ]?notice",
}
RULES = {area: re.compile(pattern, re.I) for area, pattern in PATTERNS.items()}
SKIP = {"node_modules", "vendor", "dist", "build", "coverage", "venv", "target", "__pycache__"}
EXTENSIONS = set("""
    .html .htm .liquid .twig .erb .hbs .ejs .mjml .vue .svelte .astro .mdx
    .css .scss .less .js .jsx .ts .tsx .cjs .mjs .py .rb .php .go .rs .java
    .kt .cs .cshtml .razor .ex .exs .heex .sql .graphql .yaml .yml .toml .json
""".split())
MAX_BYTES = 2_000_000
MAX_HITS = 40


def locate(root: Path) -> dict:
    areas = {area: {"locations": [], "additional_lines": 0} for area in RULES}
    skipped = {"directories": 0, "excluded_files": 0, "oversize": 0, "unreadable": 0}
    scanned = 0

    def unreadable(_):
        skipped["unreadable"] += 1

    for base, dirs, files in os.walk(root, onerror=unreadable):
        directory = Path(base)
        keep = sorted(d for d in dirs if d not in SKIP and not d.startswith(".")
                      and not (directory / d).is_symlink())
        skipped["directories"] += len(dirs) - len(keep)
        dirs[:] = keep
        for name in sorted(files):
            path = directory / name
            if (name.startswith(".") or name.endswith((".min.js", ".min.css", "-lock.json"))
                    or path.suffix.lower() not in EXTENSIONS or path.is_symlink() or not path.is_file()):
                skipped["excluded_files"] += 1
                continue
            try:
                with path.open("rb") as source:
                    data = source.read(MAX_BYTES + 1)
                if len(data) > MAX_BYTES:
                    skipped["oversize"] += 1
                    continue
                lines = data.decode("utf-8").splitlines()
            except (OSError, UnicodeError) as exc:
                unreadable(exc)
                continue
            scanned += 1
            for number, line in enumerate(lines, 1):
                for area, pattern in RULES.items():
                    if pattern.search(line):
                        group = areas[area]
                        if len(group["locations"]) < MAX_HITS:
                            group["locations"].append(f"{path.relative_to(root)}:{number}")
                        else:
                            group["additional_lines"] += 1
    return {"scope": "Static leads only. Empty results do not establish absence or compliance.",
            "files_read": scanned, "skipped": skipped, "areas": areas}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="website source directory")
    root = parser.parse_args().directory
    if not root.is_dir():
        parser.error("expected a readable directory")
    report = locate(root)
    print(json.dumps(report, indent=2))
    if not report["files_read"]:
        sys.exit("No supported source files read. Check the directory and access.")
