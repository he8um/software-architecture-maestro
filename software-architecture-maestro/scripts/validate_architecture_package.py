#!/usr/bin/env python3
"""Validate a complete architecture package and its cross-artifact readiness."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from validate_artifact import validate


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    package = args.package.resolve()
    manifest_path = package / "architecture-package-manifest.json"
    if not manifest_path.exists():
        print("ERROR: missing architecture-package-manifest.json")
        return 1
    errors = validate(manifest_path)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    seen_types: set[str] = set()
    for item in manifest.get("artifacts", []):
        path = package / item["path"]
        if not path.exists():
            if item.get("required"):
                errors.append(f"missing required artifact: {item['path']}")
            continue
        artifact = json.loads(path.read_text(encoding="utf-8"))
        if artifact.get("artifact_type") != item.get("artifact_type"):
            errors.append(f"{item['path']}: manifest artifact_type mismatch")
        seen_types.add(artifact.get("artifact_type", ""))
        errors.extend(f"{item['path']}: {e}" for e in validate(path))
    quality_path = package / "architecture-quality-review.json"
    if quality_path.exists():
        quality = json.loads(quality_path.read_text(encoding="utf-8"))
        if quality.get("readiness_level") != manifest.get("readiness_level"):
            errors.append("manifest readiness_level must match architecture-quality-review")
        if quality.get("critical_gaps") != manifest.get("critical_gaps"):
            errors.append("manifest critical_gaps must match architecture-quality-review")
    required_for_full = {
        "architecture-intake", "architecture-diagnosis", "architecture-routing",
        "architecture-drivers", "delivery-modality-assessment", "system-architecture",
        "architecture-decision", "architecture-scenario-test", "companion-skill-plan",
        "implementation-architecture", "architecture-quality-review", "architecture-package-manifest"
    }
    missing = required_for_full - seen_types
    if manifest.get("readiness_level") in {"implementation_ready", "migration_ready", "production_ready"} and missing:
        errors.append("high-readiness package is missing artifact types: " + ", ".join(sorted(missing)))
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"VALID PACKAGE: {package} ({len(seen_types)} artifact types)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
