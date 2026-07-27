# Diagrams and C4

## Diagram selection

Use the smallest diagram that answers the decision question.

- C4 context: people and external systems.
- C4 container: applications, data stores, and major runtimes.
- C4 component: internal components for one container.
- deployment: nodes, regions, zones, environments, and runtime placement.
- sequence: critical journeys and failure paths.
- data flow: data classification, transformations, stores, and trust boundaries.
- state: lifecycle and workflow transitions.
- event flow: producers, brokers, schemas, consumers, retries, and dead letters.
- dependency graph: code or service dependencies.

## Formats

Prefer version-controlled Mermaid, PlantUML, Structurizr DSL, or Graphviz DOT. Include a legend, scope, assumptions, owners, and last-reviewed date.

## Accuracy

Keep diagrams consistent with artifact identifiers. Do not imply redundancy, security, or data movement that is not described in the architecture.
