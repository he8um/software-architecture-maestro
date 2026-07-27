# Full-Code Architecture

Use full-code when differentiation, complexity, scale, control, testability, portability, or regulation justifies ownership of implementation.

## Boundaries

Define domain modules, application services, ports, adapters, infrastructure integrations, transaction boundaries, configuration, and deployment units. Keep dependency direction explicit and enforceable.

## Codebase options

Compare modular monolith, service-based architecture, and microservices using team size, deployment independence, scaling asymmetry, fault isolation, data ownership, and operational maturity. Prefer a modular monolith when independent deployment and scaling are not proven needs.

## Contracts

Specify typed interfaces, error contracts, idempotency, versioning, timeouts, authorization, observability, and compatibility. Avoid hidden coupling through shared libraries and shared databases.

## Lifecycle

Define build, test, release, rollback, deprecation, migration, and ownership. Full-code is not automatically portable or maintainable; prove these through module boundaries, tests, automation, and documentation.
