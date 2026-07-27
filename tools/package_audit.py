#!/usr/bin/env python3
from pathlib import Path
import hashlib
import json
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "software-architecture-maestro"
DIST = ROOT / "dist" / "skill.zip"

checks = [
    [sys.executable, str(SKILL / "scripts" / "audit_architecture_repository.py"), str(SKILL)],
    [sys.executable, str(SKILL / "scripts" / "check_internal_links.py")],
    [sys.executable, str(SKILL / "scripts" / "validate_architecture_package.py"), str(ROOT / "examples" / "hybrid-vendor-operations")],
    [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
]
for command in checks:
    result = subprocess.run(command, cwd=ROOT)
    if result.returncode:
        raise SystemExit(result.returncode)

summary = {
    "skill_entrypoints": len(list(SKILL.rglob("SKILL.md"))),
    "skill_files": len([p for p in SKILL.rglob("*") if p.is_file()]),
    "skill_md_lines": len((SKILL / "SKILL.md").read_text().splitlines()),
    "schemas": len(list((SKILL / "assets" / "schemas").glob("*.schema.json"))),
    "references": len(list((SKILL / "references").glob("*.md"))),
}
if DIST.exists():
    summary["skill_zip_bytes"] = DIST.stat().st_size
    summary["skill_zip_sha256"] = hashlib.sha256(DIST.read_bytes()).hexdigest()
    with zipfile.ZipFile(DIST) as zf:
        summary["skill_zip_entries"] = len(zf.namelist())
print(json.dumps(summary, indent=2))
