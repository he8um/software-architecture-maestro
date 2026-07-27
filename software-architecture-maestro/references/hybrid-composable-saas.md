# Hybrid, Composable, and SaaS Architecture

## Common patterns

- low-code frontend with full-code domain services,
- no-code intake with validated backend processing,
- SaaS system of engagement with a full-code system of record,
- workflow orchestrator calling typed domain APIs,
- no-code prototype replaced incrementally after validation,
- governed APIs supporting citizen-development applications,
- composable best-of-breed services behind an integration and identity layer.

## Boundary rules

Keep strategic rules, authoritative data, security-sensitive decisions, and high-scale processing in governed components. Use SaaS and low-code for commodity workflows, operational interfaces, and configurable process where their limits are accepted.

## Integration rules

Define system of record, ownership, data contract, synchronization direction, latency, retries, idempotency, reconciliation, and failure ownership for every cross-system flow.

## Exit design

Document data export, workflow replacement, API completeness, identity migration, custom-extension portability, contract termination, business continuity, and replacement sequencing.
