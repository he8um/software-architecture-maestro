# Diagnostics, Architecture Drivers, and Constraints

## Diagnose before redesign

Common symptoms include slow delivery, incident frequency, unpredictable latency, scaling limits, integration failures, data inconsistency, expensive change, excessive platform cost, security boundary confusion, and ownerless workflows. Do not equate a symptom with a cause.

## Candidate causes

Evaluate boundary quality, dependency direction, data ownership, synchronous coupling, shared databases, missing idempotency, insufficient capacity, unsuitable delivery modality, team cognitive load, weak release controls, platform limits, and architecture drift.

## Quality-attribute scenarios

Express each important attribute with:

- source of stimulus,
- stimulus,
- environment,
- affected artifact,
- expected response,
- measurable response measure.

Example: During a regional dependency outage, checkout requests must enter a bounded degraded mode within 2 seconds, preserve accepted orders durably, and recover without duplicate fulfillment.

## Constraint types

Separate hard constraints from preferences:

- legal and regulatory,
- contractual and licensing,
- data residency,
- security policy,
- budget and deadline,
- team capability,
- existing platform commitments,
- compatibility and migration,
- physical or device constraints.

Challenge preferences that masquerade as constraints.
