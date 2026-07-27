# Architecture Fitness Functions and Testing

## Purpose

Convert critical architecture characteristics into executable or objectively reviewable controls.

## Types

- static dependency and layering checks,
- schema and contract compatibility checks,
- policy-as-code,
- security and permission tests,
- deployment topology checks,
- runtime SLO and resilience assertions,
- cost and resource thresholds,
- data quality and lineage checks,
- low-code environment and connector checks.

## Examples

- domain modules must not import infrastructure adapters,
- every public event must include schema version and owner,
- production workflows must not use personal credentials,
- all external calls must define timeout and retry policy,
- every authoritative dataset must have retention and deletion rules,
- no tenant identifier may be absent from tenant-scoped telemetry.

## Quality

Each fitness function needs a driver, scope, test method, threshold, execution cadence, owner, failure action, exception process, and evidence location.
