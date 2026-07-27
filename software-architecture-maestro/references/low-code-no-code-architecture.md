# Low-Code and No-Code Architecture

Low-code and no-code systems still require architecture. The architecture moves from source code into platform configuration, data models, connectors, expressions, environments, permissions, and governance.

## Required design areas

Define workspaces, environments, application boundaries, data ownership, systems of record, connectors, custom extensions, identity, permissions, secrets, configuration, release promotion, error handling, monitoring, backup or export, recovery, and retirement.

## ALM

Require development, test, staging where risk warrants, and production separation. Define solution packaging, environment variables, source or export control, versioning, release approval, rollback, and change history.

## Testing

Test expressions, validations, permissions, connector failures, retry behavior, negative paths, duplicate events, manual recovery, and cross-boundary contracts. Do not rely only on visual inspection.

## Data

Do not promote a platform data store to enterprise system of record merely because it is convenient. Evaluate relational integrity, transaction support, API access, exportability, retention, audit history, residency, limits, and migration feasibility.

## Governance

Classify applications by risk. Govern maker access, approved connectors, publishing rights, credential ownership, support, audit, lifecycle, and deprecation. Use a center of excellence or managed self-service when citizen development is material.
