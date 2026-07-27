# n8n Architecture Pack

Use n8n for workflow orchestration, system synchronization, scheduled operations, webhook processing, approvals, and integration where domain invariants remain in authoritative systems or services.

## Architecture checks

Define trigger, input contract, validation, state, conditions, actions, credentials, timeouts, retries, idempotency, deduplication, compensation, error workflow, dead-letter handling, manual intervention, audit, monitoring, and queue or execution mode.

## Avoid

Avoid hiding strategic domain logic in opaque nodes, storing secrets in exports, unbounded retries, personal credentials, direct dual writes without reconciliation, and workflows without owner or recovery.

## Companion delegation

When n8n is selected, recommend `he8um/n8n-skills`. Delegate node-level specification, credential placeholders, import-ready JSON, retry and error paths, sub-workflows, queue-mode details, tests, and audit. Obtain permission before installation.

Verify current n8n node behavior, product features, version compatibility, and deployment requirements from official documentation.
