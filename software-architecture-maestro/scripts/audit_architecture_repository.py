#!/usr/bin/env python3
"""Audit a Skill repository or architecture package for structural risks."""
from __future__ import annotations
import argparse
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]{8,}['\"]"),
]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    root = args.path.resolve()
    errors: list[str] = []
    warnings: list[str] = []
    skill_files = list(root.rglob("SKILL.md"))
    if root.name == "software-architecture-maestro" and len(skill_files) != 1:
        errors.append(f"expected exactly one SKILL.md, found {len(skill_files)}")
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() in {".zip", ".png", ".jpg", ".jpeg", ".webp"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            warnings.append(f"binary or non-UTF8 file: {path.relative_to(root)}")
            continue
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                errors.append(f"possible secret in {path.relative_to(root)}")
    for skill_file in skill_files:
        text = skill_file.read_text(encoding="utf-8")
        if len(text.splitlines()) > 500:
            errors.append(f"{skill_file.relative_to(root)} exceeds 500 lines")
        for link in re.findall(r"\]\((references/[^)]+)\)", text):
            if not (skill_file.parent / link).exists():
                errors.append(f"missing reference linked from SKILL.md: {link}")
    print(f"AUDIT: {root}")
    print(f"ERRORS: {len(errors)}")
    print(f"WARNINGS: {len(warnings)}")
    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARNING: {item}")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
