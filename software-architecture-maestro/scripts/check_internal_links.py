#!/usr/bin/env python3
from pathlib import Path
import re
import sys
root = Path(__file__).resolve().parents[1]
errors = []
for md in root.rglob("*.md"):
    text = md.read_text(encoding="utf-8")
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if "://" in link or link.startswith("#"):
            continue
        target = (md.parent / link.split("#",1)[0]).resolve()
        if not target.exists():
            errors.append(f"{md.relative_to(root)} -> {link}")
for item in errors:
    print("BROKEN:", item)
print(f"checked markdown links; broken={len(errors)}")
sys.exit(1 if errors else 0)
