# Architecture Styles

Evaluate styles as trade-off bundles, not maturity levels.

## Modular monolith

Prefer for cohesive domains, small or medium teams, strong transactional needs, and modest independent scaling. Require enforceable module boundaries and internal contracts.

## Layered, hexagonal, clean, and vertical-slice

Use to control dependency direction and isolate domain logic. Avoid ceremonial layers that add indirection without protecting change.

## Microservices and service-based architecture

Use when independent deployment, ownership, scaling, fault isolation, or regulatory boundaries justify distributed complexity. Reject when team, platform, observability, and data maturity are insufficient.

## Event-driven architecture

Use for decoupled reactions, buffering, integration, and asynchronous workflows. Require schemas, ownership, delivery semantics, ordering, replay, idempotency, and observability.

## CQRS and event sourcing

Use only when read-write asymmetry, audit history, temporal reconstruction, or complex domain behavior justifies model and operational cost.

## Serverless

Use for event-driven, bursty, or managed workloads when runtime limits, cold starts, observability, portability, and cost behavior are accepted.

## Cell-based and multi-tenant styles

Use to limit blast radius and scale organizationally. Account for routing, data placement, tenant movement, fleet operations, and uneven utilization.
