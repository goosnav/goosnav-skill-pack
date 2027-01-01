#!/usr/bin/env python3
"""Validate the installable Goosnav AI UGC skill with stdlib only."""
from __future__ import annotations
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent.parent
ERRORS: list[str] = []

def check(ok: bool, message: str) -> None:
    if not ok:
        ERRORS.append(message)

required = (
    "SKILL.md", "agents/openai.yaml", "install.sh", "install.ps1", "install.command",
    "assets/after-you.blend",
    "assets/after-you.mp4",
    "assets/after-you.txt",
    "assets/doorframe.json",
    "assets/over.json",
    "assets/pockets.json",
    "assets/turn.json",
    "references/casting.md",
    "references/directions.md",
    "references/finishing.md",
    "references/matching.md",
    "references/models.md",
    "references/motion.md",
    "references/performance.md",
    "references/presenter.md",
    "references/production.md",
    "references/source-study.md",
    "references/studio.md",
    "references/writing.md",
    "scripts/cues.py",
    "scripts/eleven.py",
    "scripts/finish.py",
    "scripts/mix.py",
    "scripts/muse.py",
    "scripts/omni.py",
    "scripts/review.py",
    "scripts/take.py",
    "scripts/test_cues.py",
    "scripts/test_eleven.py",
    "scripts/test_finish.py",
    "scripts/test_mix.py",
    "scripts/test_muse.py",
    "scripts/test_omni.py",
    "scripts/test_review.py",
    "scripts/test_take.py",
    "scripts/validate_skill.py",
    "scripts/video_request.py",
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
    with TemporaryDirectory() as folder:
        out = Path(folder) / "new take"
        silent = Path(folder) / "silent take"
        emotion = Path(folder) / "emotion"
        dance = Path(folder) / "continuous"
        for command in (
            ["scripts/take.py", "assets/turn.json", "--out", str(dance)],
            ["scripts/muse.py", str(dance / "prompt.txt"), "--duration", "26",
             "--ratio", "9:16", "--out", str(dance / "take.mp4"), "--max-usd", "2.08"],
            ["scripts/take.py", "assets/doorframe.json", "--out", str(emotion)],
            ["scripts/muse.py", str(emotion / "prompt.txt"), "--duration", "15",
             "--ratio", "9:16", "--out", str(emotion / "take.mp4"), "--max-usd", "1.20"],
            ["scripts/take.py", "assets/over.json", "--out", str(out)],
            ["scripts/take.py", "assets/pockets.json", "--out", str(silent)],
            ["scripts/muse.py", str(out / "prompt.txt"), "--duration", "13",
             "--ratio", "9:16", "--out", str(out / "take.mp4"), "--max-usd", "1.04"],
            ["scripts/omni.py", str(out / "prompt.txt"), "--duration", "13",
             "--out", str(out / "take.mp4"), "--max-usd", "1.00", "--extras-usd", "0.05"],
            ["scripts/eleven.py", "assets/over.json", "--voice", "Sam=voiceID",
             "--out", str(out / "voice.mp3"), "--max-usd", "0.02"],
        ):
            process = subprocess.run([sys.executable, "-B", *command], cwd=ROOT, capture_output=True, text=True)
            if process.returncode:
                ERRORS.append(f"{command[0]}: {process.stderr.strip()}")
                break
        if not ERRORS:
            for filename in ("actions.txt", "overlay.srt"):
                file = silent / filename
                check(file.is_file() and file.stat().st_size, f"missing silent take output {filename}")
        check(not any(p.suffix in {".mp4", ".mp3"} for p in Path(folder).rglob("*")), "offline preflight created media")

for issue in ERRORS:
    print(f"ERROR: {issue}", file=sys.stderr)
if ERRORS:
    raise SystemExit(1)
print(f"PASS: {ROOT.name} metadata, links, installer syntax and offline examples")
