#!/usr/bin/env python3
"""Create a deterministic first-pass architecture route from a request."""
from __future__ import annotations
import argparse
import json
from pathlib import Path


def contains(text: str, words: list[str]) -> bool:
    return any(word in text for word in words)


def route(request: str) -> dict:
    text = request.lower()
    workloads = []
    refs = ["references/core-operating-contract.md", "references/intake-evidence-confidence.md", "references/diagnostics-drivers-constraints.md"]
    roles = ["solution architect"]
    artifacts = ["architecture-intake.json", "architecture-diagnosis.json", "architecture-routing.json", "architecture-drivers.json"]
    if contains(text, ["workflow", "approval", "automation", "n8n", "zapier", "make"]):
        workloads.append("workflow_centric")
        refs += ["references/delivery-modality.md", "references/integration-event-driven.md"]
        roles += ["integration architect", "low-code architect"]
    if contains(text, ["saas", "tenant", "subscription"]):
        workloads.append("multi_tenant_saas")
        refs += ["references/multi-tenancy.md", "references/data-architecture-governance.md"]
        roles += ["application architect", "data architect"]
    if contains(text, ["ai", "agent", "llm", "rag", "model"]):
        workloads.append("ai_native")
        refs += ["references/ai-native-systems.md", "references/security-trust-boundaries.md"]
        roles += ["AI systems architect", "security architect"]
    if contains(text, ["mobile", "offline", "edge", "sync"]):
        workloads.append("offline_first")
        refs += ["references/mobile-offline-edge.md"]
        roles += ["mobile systems architect"]
    if contains(text, ["iot", "device", "firmware", "sensor"]):
        workloads.append("iot")
        refs += ["references/iot-cyber-physical.md"]
        roles += ["IoT architect"]
    if contains(text, ["stream", "kafka", "event", "real-time"]):
        workloads.append("stream_processing")
        refs += ["references/distributed-systems.md", "references/integration-event-driven.md"]
        roles += ["distributed systems architect"]
    if not workloads:
        workloads.append("transactional_crud")
        refs += ["references/application-architecture.md", "references/data-architecture-governance.md"]
        roles += ["application architect"]
    if contains(text, ["airtable", "clickup", "n8n", "low-code", "low code", "no-code", "no code", "saas"]):
        refs += ["references/low-code-no-code-architecture.md", "references/companion-skills.md"]
        artifacts += ["delivery-modality-assessment.json", "companion-skill-plan.json"]
    mode = "system_design"
    if contains(text, ["audit", "review existing", "what is wrong"]):
        mode = "architecture_audit"
    elif contains(text, ["migrate", "modernize", "replace legacy"]):
        mode = "migration_plan"
    elif contains(text, ["compare", "versus", " vs ", "build or buy"]):
        mode = "option_comparison"
    elif contains(text, ["full package", "complete architecture", "implementation-ready"]):
        mode = "full_architecture_package"
    return {
        "schema_version":"1.0",
        "artifact_type":"architecture-routing",
        "deliverable_mode":mode,
        "workload_archetypes":sorted(set(workloads)),
        "lifecycle_stage":"unknown",
        "primary_role":roles[0],
        "supporting_roles":sorted(set(roles[1:])),
        "decision_owner":{"role":"architecture decision owner","name":""},
        "required_references":sorted(set(refs)),
        "required_artifacts":sorted(set(artifacts)),
        "quality_gates":["evidence classified", "drivers measurable", "ownership assigned", "critical gaps block readiness"]
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--request", required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = route(args.request)
    payload = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(payload + "\n", encoding="utf-8")
        print(args.output)
    else:
        print(payload)

if __name__ == "__main__":
    main()
