# Integration and Event-Driven Architecture

## Interface selection

Use request-response for immediate bounded interactions, messaging for buffering and asynchronous work, event streams for ordered facts and replay, webhooks for external notifications, and batch or file transfer for high-volume or legacy exchange.

## Contract requirements

Define authentication, authorization, schema, versioning, idempotency, timeout, retry, rate limit, pagination, error model, correlation, observability, privacy, and support ownership.

## Event patterns

Differentiate event notification, event-carried state transfer, domain events, integration events, commands, and work queues. Do not expose internal domain events without a stable integration contract.

## Transactional patterns

Use outbox, inbox, saga, orchestration, choreography, compensating actions, and reconciliation deliberately. Record the source of truth for process state.

## Connector governance

For SaaS, low-code, and no-code connectors record credential ownership, permission scope, API limits, pagination, schema drift, retries, data residency, vendor access, and replacement plan.
