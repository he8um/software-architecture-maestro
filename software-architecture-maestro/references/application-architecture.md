# Application Architecture

## Module model

For each module define responsibility, public interface, owned data, invariants, dependencies, configuration, errors, telemetry, tests, and owner.

## Dependency policy

Keep domain logic independent from UI, transport, database, and vendor SDKs. Prevent cycles and broad shared utility modules. Prefer explicit ports for external dependencies.

## Transactions and state

Define transaction boundaries, state machines, concurrency behavior, validation, and error semantics. Avoid distributed transactions unless the operational environment and failure model justify them.

## Cross-cutting concerns

Centralize only what is truly cross-cutting: identity context, telemetry, configuration, feature flags, resilience policies, and error mapping. Avoid global mutable state.

## Repository structure

Choose single repository, monorepo, or multi-repository based on ownership, release independence, dependency management, and tooling. Repository boundaries should follow operational and ownership boundaries, not fashion.
