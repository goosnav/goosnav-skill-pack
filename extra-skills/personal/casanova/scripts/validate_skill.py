#!/usr/bin/env python3
"""Check Casanova's standalone files, links, metadata and installer manifests."""
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "SKILL.md", "agents/openai.yaml", "install.sh", "install.command", "install.ps1",
    "references/voice.md", "references/threads.md", "scripts/validate_skill.py",
}
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


def validate():
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT).as_posix()
        check(not path.is_symlink(), f"linked path: {relative}")
        if path.is_file() and path.name != ".DS_Store" and "__pycache__" not in path.parts:
            check(relative in REQUIRED, f"unexpected file: {relative}")
    for name in REQUIRED:
        check((ROOT / name).is_file(), f"missing {name}")
    if errors:
        return

    content = {name: (ROOT / name).read_text(encoding="utf-8") for name in REQUIRED}
    skill = content["SKILL.md"]
    header = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
    fields = {}
    if header:
        for line in header[1].splitlines():
            key, sep, value = line.partition(":")
            check(sep and key not in fields, f"invalid frontmatter field: {key}")
            fields[key] = value.strip().strip("\"'")
    check(set(fields) == {"name", "description"}, "expected name and description frontmatter")
    check(fields.get("name") == ROOT.name == "casanova", "skill name or folder mismatch")
    check(1 <= len(fields.get("description", "")) <= 1024, "invalid description length")
    check(len(skill.splitlines()) <= 500, "SKILL.md exceeds 500 lines")

    for name, body in content.items():
        if not name.endswith(".md"):
            continue
        if name.startswith("references/"):
            check(f"]({name}" in skill, f"unlinked reference: {name}")
        for target in re.findall(r"\]\(([^)]+)\)", body):
            path = target.partition("#")[0]
            if path:
                linked = ((ROOT / name).parent / path).resolve()
                check(not Path(path).is_absolute() and linked.is_relative_to(ROOT) and linked.is_file(),
                      f"bad local link in {name}: {target}")

    ui = dict(re.findall(r'^  (\w+): "(.+)"$', content["agents/openai.yaml"], re.M))
    check(ui.get("display_name") == "Casanova", "invalid display name")
    check(25 <= len(ui.get("short_description", "")) <= 64, "invalid short description")
    check("$casanova" in ui.get("default_prompt", ""), "default prompt must invoke $casanova")

    for name, start in (("install.sh", "files=("), ("install.ps1", "$Files = @(")):
        script = content[name]
        check('"casanova"' in script, f"wrong skill name in {name}")
        manifest = script.partition(start)[2].partition("\n)")[0]
        files = manifest.replace('"', "").replace(",", " ").split()
        check(sorted(files) == sorted(REQUIRED), f"unexpected file list in {name}")
    if shutil.which("bash"):
        for name in ("install.sh", "install.command"):
            result = subprocess.run(["bash", "-n", str(ROOT / name)], capture_output=True, text=True)
            check(result.returncode == 0, f"{name}: {result.stderr.strip()}")


if __name__ == "__main__":
    validate()
    for issue in errors:
        print(f"ERROR: {issue}", file=sys.stderr)
    if errors:
        raise SystemExit(1)
    print("PASS: Casanova package, metadata, links and installer manifests")
