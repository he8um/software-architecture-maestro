# Delivery Modality Decision Engine

## Capability-level decision

Choose modality for each capability, not for the whole product. A system may combine manual review, SaaS configuration, no-code intake, low-code operations, workflow automation, and full-code core services.

## Modalities

- `manual`: retain human execution when volume, uncertainty, or exception density makes automation premature.
- `saas_configuration`: configure a mature product for a commodity capability.
- `no_code`: use configuration, forms, records, and simple automations for bounded low-risk capabilities.
- `workflow_automation`: orchestrate triggers, APIs, schedules, and human approvals.
- `rpa`: bridge systems lacking reliable APIs; treat as temporary and operationally fragile.
- `low_code`: use visual application platforms with governed custom extensions.
- `composable`: combine specialized API-first services.
- `hybrid`: separate strategic core, operational surfaces, and orchestration across modalities.
- `full_code`: build differentiated, complex, high-scale, regulated, or deeply integrated capabilities.

## Decision criteria

Evaluate strategic differentiation, business criticality, rule complexity, transactionality, scale, latency, availability, security, privacy, compliance, data ownership, integration complexity, UX differentiation, change frequency, testability, portability, vendor dependency, team skills, operating maturity, urgency, lifetime, and total lifecycle cost.

## Required output

For every capability state the selected modality, rationale, rejected modalities, assumptions, limits, owner, data ownership, integration contracts, lifecycle, exit strategy, and revisit triggers.

## Red flags

Treat these as critical: core domain logic trapped in an opaque platform, sensitive data in an unapproved tool, no export path, no environment separation, shared credentials, unowned workflows, no failure recovery, and no exit strategy.
