# Intake, Evidence, Assumptions, and Confidence

## Intake contract

Capture:

- business objective and measurable outcome,
- users, critical journeys, and operational actors,
- current system and pain evidence,
- target horizon and expected lifetime,
- workload, data volume, growth, and peak shape,
- availability, latency, recovery, privacy, and compliance expectations,
- integrations, systems of record, and external dependencies,
- team topology, skills, on-call model, and delivery capacity,
- budget, deadlines, vendor commitments, and platform restrictions,
- current incidents, technical debt, and migration constraints.

## Assumption register

Each assumption needs an identifier, statement, decision impact, confidence, validation method, owner, due date, failure consequence, and revisit trigger. High-impact and low-confidence assumptions must block readiness.

## Contradictions

Record conflicting inputs instead of silently choosing one. Examples include global low latency versus single-region residency, zero downtime versus fixed migration window, or complete customization versus no-code-only delivery.

## Confidence model

Rate decision confidence as `low`, `medium`, or `high` based on evidence quality, evidence freshness, agreement among sources, sensitivity of the decision, and reversibility. Confidence is not a probability estimate unless a quantitative model is supplied.

## Freshness

Mark vendor features, limits, prices, regions, compliance claims, and platform capabilities as time-sensitive. Verify against current official documentation at the moment of use.
