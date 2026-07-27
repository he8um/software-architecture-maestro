# Domain-Driven Architecture

## Start from business capability

Map outcomes, actors, policies, information, and decisions before naming services or tables. Separate core, supporting, and generic subdomains.

## Bounded contexts

Define language, model, invariants, data ownership, APIs or events, team ownership, and relationships. Use context maps to identify customer-supplier, conformist, anti-corruption, partnership, shared-kernel, and published-language relationships.

## Aggregates and transactions

Use aggregates to protect invariants within a transaction boundary. Avoid large aggregates and cross-context transactions. Define eventual consistency and compensation explicitly where atomicity is unavailable.

## Domain events

Name events as facts that occurred. Define producer ownership, schema, versioning, ordering needs, privacy, retention, replay, and consumer expectations. Do not use an event bus as a substitute for unclear boundaries.

## Decomposition quality

Reject service-per-table, service-per-entity, and organization-chart decomposition. Validate boundaries through change coupling, vocabulary, invariants, ownership, scaling, security, and deployment needs.
