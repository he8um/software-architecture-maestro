# End-to-End Architecture Workflow

## 1. Frame

Identify the business decision, system boundary, intended users, affected outcomes, lifecycle horizon, and requested deliverable. Stop if the request is actually an implementation-only task with an already approved architecture.

## 2. Intake and evidence

Capture current state, target outcome, critical journeys, workload, data, quality requirements, integrations, teams, deadlines, budget, policies, and existing commitments. Mark missing and contradictory evidence.

## 3. Diagnose

Separate symptoms from causes. Map each candidate cause to affected quality attributes, business impact, technical evidence, and confidence. Recommend investigation before solutioning when root-cause confidence is low.

## 4. Classify context

Classify workload archetypes, lifecycle stage, criticality, regulated status, tenancy, geographic scope, delivery urgency, and operating maturity.

## 5. Route roles and ownership

Select primary architecture roles. Identify business, technical, data, security, operational, and budget owners. Test whether team boundaries can support the proposed system boundaries.

## 6. Extract drivers

Write measurable quality-attribute scenarios. Rank drivers and constraints. Resolve contradictory objectives through explicit trade-offs.

## 7. Select delivery modality

Evaluate each capability independently across manual work, SaaS configuration, no-code, workflow automation, RPA, low-code, composable services, hybrid, and full-code. Include TCO, exit, governance, and testability.

## 8. Model domains and data

Define business capabilities, bounded contexts, aggregates, systems of record, data ownership, contracts, and lifecycle rules. Avoid service-per-table decomposition.

## 9. Generate options

Create the smallest set of viable options. Include a conservative option, a target option, and a transition option when modernization is involved.

## 10. Evaluate trade-offs

Evaluate quality attributes, economics, team cognitive load, delivery risk, operations, security, vendor dependency, migration, and reversibility.

## 11. Design target and transition architecture

Define components, interfaces, runtime dependencies, data flow, state, consistency, deployment, trust boundaries, telemetry, ownership, and failure behavior.

## 12. Test scenarios

Test normal load, peak load, dependency failure, duplicate delivery, region failure, operator error, team reduction, vendor price or limit changes, data relocation, and migration rollback.

## 13. Prepare implementation

Create ADRs, component contracts, work packages, sequencing, acceptance criteria, fitness functions, rollout, rollback, and governance.

## 14. Review readiness

Run the quality harness. Assign the lowest readiness level supported by evidence. List critical gaps and revisit triggers.
