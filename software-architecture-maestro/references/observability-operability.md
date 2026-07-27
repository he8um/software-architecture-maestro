# Observability and Operability

## Telemetry design

Define logs, metrics, traces, profiles, events, business telemetry, cost telemetry, audit logs, and correlation identifiers at system boundaries. Avoid collecting sensitive data by default.

## Health

Differentiate process liveness, dependency readiness, functional health, and business health. Do not make liveness depend on remote systems in a way that causes restart storms.

## Debuggability

Record request paths, state transitions, retries, queue age, external dependency outcomes, configuration versions, deployment versions, tenant context, and workflow execution identifiers.

## Operations

Define runbooks, on-call, alert ownership, maintenance, feature flags, rollback, data repair, capacity alerts, dependency dashboards, and support escalation.

## Low-code and SaaS

Capture platform audit logs, connector failures, execution history, rate limits, change history, ownership, and manual recovery procedures.
