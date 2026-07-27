# Architecture Scenario and Stress Testing

## Required scenarios

Test at least relevant scenarios from:

- traffic or data volume increases by 10x,
- a primary database or queue is unavailable,
- an external API times out or rate-limits,
- a message is delivered twice or out of order,
- a region or provider fails,
- identity or secrets service fails,
- the owning team loses capacity,
- a vendor changes pricing, limits, or product direction,
- a low-code platform reaches a constraint,
- data must move to another region,
- a customer requests export or deletion,
- a migration must roll back,
- a production operator makes an error.

## Test record

For each scenario define preconditions, stimulus, expected behavior, data integrity, user impact, observability, owner action, recovery, pass criteria, residual risk, and architecture changes required.

## Critical failures

Classify unrecoverable data loss, uncontrolled cross-tenant access, silent corruption, unbounded spend, unsafe action, and absent rollback as critical unless the system is explicitly disposable.
