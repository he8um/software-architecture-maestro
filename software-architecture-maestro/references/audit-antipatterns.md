# Architecture Audit and Anti-Patterns

## Audit evidence

Inspect repository structure, dependency graph, service inventory, data ownership, deployment, configuration, workflows, incidents, telemetry, and documentation where available. Separate confirmed findings from inferred risks.

## Common anti-patterns

- big ball of mud,
- distributed monolith,
- premature microservices,
- service per table,
- shared database coupling,
- chatty services,
- god service,
- integration spaghetti,
- event soup,
- retry storm,
- cache as source of truth,
- unsafe dual writes,
- accidental platform,
- spreadsheet as critical database,
- no-code system without owner,
- workflow without recovery,
- low-code logic trap,
- shadow architecture.

## Severity

Use critical, high, medium, low, or observation. Include evidence, affected drivers, impact, likelihood, remediation, owner, validation, and sequencing.

## Remediation

Prioritize containment, evidence improvement, ownership, boundary correction, failure control, and gradual modernization. Do not prescribe rewrites by default.
