# Companion Skill Orchestration

## Purpose

Keep tool-specific expertise outside this Skill while providing a precise handoff when architecture selects Airtable, ClickUp, or n8n.

## Verified companions

- `he8um/airtable-skills`: delegate Airtable base schemas, linked records, views, interfaces, forms, permissions, automations, and implementation blueprints.
- `he8um/clickup-skills`: delegate ClickUp hierarchy, statuses, fields, views, dashboards, permissions, automations, API, and webhook details.
- `he8um/n8n-skills`: delegate n8n workflow specs, credential-safe nodes, retries, sub-workflows, audits, and import-ready workflow JSON.

Each repository exposes an installable archive at `dist/skill.zip`.

## Recommendation protocol

For each companion state the reason, delegated scope, expected output, optional or required status, current installation status, and fallback. Recommend only when the architecture actually selects the platform.

## Installation protocol

1. Check whether the Skill is already installed.
2. Explain why it is recommended.
3. Obtain explicit user permission.
4. Verify exact owner and repository.
5. Retrieve and validate `dist/skill.zip` when the environment supports it.
6. Inspect for one `SKILL.md`, expected name, package size, unexpected executables, and secrets.
7. Install through a supported action.
8. Verify the installed name and version.
9. Continue the delegated implementation.

When direct installation is unavailable, provide the exact repository and `dist/skill.zip` path. Do not claim installation occurred.

## Independence

Continue architecture work without companions. Do not claim tool-specific implementation readiness when the specialist Skill is unavailable. Never copy companion content into this package or treat it as a mandatory dependency.
