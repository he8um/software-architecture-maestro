# Architecture Readiness Model

## not_ready

Use when scope, ownership, evidence, or decision objective is unclear. Required next action: complete intake and resolve blocking unknowns.

## diagnosis_ready

Require a bounded problem, observed symptoms, candidate root causes, impact, confidence, and investigation plan. Do not prescribe a target architecture as settled.

## option_ready

Require ranked drivers, constraints, workload classification, modality assessment, and at least two viable options with trade-offs.

## decision_ready

Require a named decision owner, evidence traceability, selected option, rejected alternatives, consequences, risks, confidence, and revisit triggers. Critical quality gaps are prohibited.

## architecture_approved

Require target architecture, boundaries, ownership, data and integration design, security, reliability, operability, governance, and approved ADRs.

## implementation_ready

Require component contracts, schemas or interface contracts, deployment units, configuration boundaries, work packages, acceptance criteria, test strategy, observability, rollout, rollback, and team capacity.

## migration_ready

Require current and target inventories, transition architecture, dependency sequencing, data reconciliation, coexistence rules, cutover, rollback, communication, and exit criteria.

## production_ready

Require validated security controls, recovery tests, operational runbooks, SLOs, on-call ownership, deployment gates, capacity evidence, monitoring, backup and restore verification, and no unresolved critical findings.
