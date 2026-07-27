# Skill Architecture

## Control plane

`software-architecture-maestro/SKILL.md` is the only entrypoint. It contains the operating sequence, non-negotiable rules, readiness model, artifact contract, companion policy, and direct links to all references.

## Progressive loading

All detailed references are directly under `references/` and are loaded only when their topic is relevant. The Skill avoids nested reference folders to keep navigation predictable.

## Deterministic layer

JSON Schemas define core architecture artifacts. Python validators enforce schema and selected semantic rules, including readiness blocking, verified companion repositories, selected ADR options, and component-reference integrity.

## Semantic layer

The model performs diagnosis, option analysis, trade-off reasoning, and quality scoring. Deterministic validators verify structure and explicit invariants; they do not prove that business assumptions or architecture choices are true.

## Independence

Airtable, ClickUp, and n8n companion Skills are not bundled. The companion plan defines optional delegation and consent-aware installation.
