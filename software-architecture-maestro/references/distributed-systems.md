# Distributed Systems Architecture

## Assume partial failure

Every remote call can be slow, fail, succeed after timeout, or produce an ambiguous outcome. Define timeout budgets, retries with backoff and jitter, circuit breakers, bulkheads, load shedding, and fallback.

## Delivery semantics

Treat exactly-once delivery as a system property that requires transactional boundaries and deduplication, not a broker setting. Specify at-most-once, at-least-once, or effectively-once behavior.

## Idempotency

Define idempotency keys, deduplication stores, replay windows, side-effect guards, and response reuse for retried commands.

## Consistency

Choose consistency per invariant and user journey. Document linearizable, serializable, causal, monotonic, read-your-writes, or eventual behavior. Use CAP and PACELC as reasoning aids, not slogans.

## Coordination

Use locks, leases, leader election, consensus, and quorums only when needed. Define clock assumptions, fencing tokens, split-brain behavior, and recovery.

## Flow control

Model queue depth, consumer capacity, backpressure, admission control, poison messages, dead letters, replay, and operational ownership.
