#!/usr/bin/env python3
"""Validate a Software Architecture Maestro JSON artifact."""
from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "assets" / "schemas"
REGISTRY = json.loads((SCHEMA_DIR / "registry.json").read_text(encoding="utf-8"))["artifacts"]


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read valid JSON from {path}: {exc}") from exc


def semantic_errors(data: dict) -> list[str]:
    errors: list[str] = []
    artifact_type = data.get("artifact_type")
    if artifact_type == "architecture-quality-review":
        critical = [d for d in data.get("dimensions", []) if d.get("rating") == "critical"]
        high_readiness = {"decision_ready", "architecture_approved", "implementation_ready", "migration_ready", "production_ready"}
        if critical and data.get("readiness_level") in high_readiness:
            errors.append("critical ratings prohibit decision_ready or higher")
        if data.get("critical_gaps") and data.get("readiness_level") in high_readiness:
            errors.append("critical_gaps must be empty for decision_ready or higher")
    elif artifact_type == "delivery-modality-assessment":
        for cap in data.get("capabilities", []):
            if cap.get("selected_modality") in {"no_code", "low_code", "saas_configuration", "workflow_automation", "rpa"} and not cap.get("exit_strategy"):
                errors.append(f"{cap.get('id')}: platform-backed capability requires exit_strategy")
            if not cap.get("rejected_modalities"):
                errors.append(f"{cap.get('id')}: at least one rejected modality is required")
    elif artifact_type == "architecture-decision":
        options = {o.get("name") for o in data.get("options", [])}
        if data.get("selected_option") not in options:
            errors.append("selected_option must match an option name")
        rejected = {r.get("option") for r in data.get("rejected_reasons", [])}
        if not (options - {data.get('selected_option')}).issubset(rejected):
            errors.append("every unselected option requires a rejected reason")
    elif artifact_type == "companion-skill-plan":
        expected = {
            "airtable-skills": "he8um/airtable-skills",
            "clickup-skills": "he8um/clickup-skills",
            "n8n-skills": "he8um/n8n-skills",
        }
        for item in data.get("companions", []):
            if expected.get(item.get("skill")) != item.get("repository"):
                errors.append(f"{item.get('skill')}: repository is not the verified companion repository")
            if item.get("installation_status") == "installed" and item.get("consent_status") != "granted":
                errors.append(f"{item.get('skill')}: installed status requires granted consent")
    elif artifact_type == "system-architecture":
        component_ids = {c.get("id") for c in data.get("components", [])}
        for interface in data.get("interfaces", []):
            if interface.get("source_component") not in component_ids or interface.get("target_component") not in component_ids:
                errors.append(f"{interface.get('id')}: interface references an unknown component")
        for record in data.get("systems_of_record", []):
            if record.get("component_id") not in component_ids:
                errors.append(f"system of record for {record.get('concept')} references an unknown component")
    return errors


def validate(path: Path) -> list[str]:
    data = load_json(path)
    artifact_type = data.get("artifact_type")
    if artifact_type not in REGISTRY:
        return [f"unsupported artifact_type: {artifact_type!r}"]
    schema = load_json(SCHEMA_DIR / REGISTRY[artifact_type])
    validator = Draft202012Validator(schema)
    errors = [f"{'.'.join(str(x) for x in err.absolute_path) or '<root>'}: {err.message}" for err in sorted(validator.iter_errors(data), key=lambda e: list(e.absolute_path))]
    errors.extend(semantic_errors(data))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact", type=Path)
    args = parser.parse_args()
    errors = validate(args.artifact)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print(f"VALID: {args.artifact}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
