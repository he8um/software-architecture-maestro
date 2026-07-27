# Data Architecture and Governance

## Ownership

Assign one authoritative owner and system of record for each governed concept. Separate operational ownership, stewardship, security ownership, and analytical consumption.

## Data contracts

Define producer, consumers, schema, semantics, identifiers, nullability, quality rules, versioning, compatibility, freshness, lineage, privacy, retention, and support.

## Storage decisions

Select persistence by access patterns, consistency, transactions, volume, lifecycle, and operational capability. Avoid polyglot persistence without clear value.

## Replication and analytics

Separate operational and analytical workloads. Define CDC, event, batch, or query-based movement; latency; reconciliation; deletion propagation; and failure recovery.

## Governance

Classify data, define access, residency, retention, deletion, legal hold, audit, lineage, master and reference data, and schema ownership. Ensure low-code and SaaS copies remain governed.

## Cache

Treat caches as derived state unless explicitly designed as authoritative. Define invalidation, TTL, consistency, warming, stampede protection, and failure behavior.
