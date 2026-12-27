#!/usr/bin/env python3
"""Validate the vendored audit skill and its local install entry points."""
from pathlib import Path
import json
import subprocess
root = Path(__file__).resolve().parents[1]
assert "name: security-audit" in (root / "SKILL.md").read_text()
assert len(json.loads((root / "UPSTREAM.json").read_text())["commit"]) == 40
for name in ("LICENSE", "RECONNAISSANCE.md", "HUNTING.md", "VALIDATION-AND-REPORTING.md", "WEBSITE-RISK-AND-HARDENING.md", "report-schema.json", "validate-findings.cjs", "validate-coverage-ledger.cjs", "install.ps1"):
    assert (root / name).is_file(), name
for name in ("install.sh", "install.command"):
    subprocess.run(["bash", "-n", str(root / name)], check=True)
print("PASS: security-audit files, provenance, and shell syntax")
