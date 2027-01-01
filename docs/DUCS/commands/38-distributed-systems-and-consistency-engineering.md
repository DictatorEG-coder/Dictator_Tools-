# Distributed Systems and Consistency Engineering

Use these prompts to design distributed applications and services that remain understandable under partial failure. Assume networks fail, clocks drift, messages duplicate, and dependencies become unavailable.

## /distributed-system-modeling

Model nodes, trust boundaries, communication channels, state ownership, failure modes, and consistency requirements. State assumptions about crash faults, partitions, clock drift, and Byzantine behavior only when relevant. Define invariants and service-level objectives before selecting architecture. Deliver sequence diagrams and failure-state tables.

## /consensus-and-leader-election

Evaluate consensus and leader-election requirements. Define quorum, membership changes, term/epoch handling, fencing tokens, split-brain prevention, and recovery. Use established, reviewed protocols and libraries rather than inventing consensus. Test partitions, delayed messages, node restarts, and membership churn.

## /event-driven-and-message-delivery

Design event-driven systems with event identity, schema versioning, ordering scope, delivery semantics, replay, retention, and dead-letter handling. Assume at-least-once delivery unless proven otherwise. Make consumers idempotent and observable. Test duplicates, out-of-order delivery, poison messages, and consumer restarts.

## /idempotency-and-exactly-once-boundaries

Define idempotency keys, deduplication windows, transactional outbox/inbox, and side-effect boundaries. Explain what "exactly once" means in the chosen system and where it cannot be guaranteed. Use durable operation identity and bounded deduplication retention. Test retry after timeout when the original operation may have succeeded.

## /distributed-transactions-and-sagas

Choose between local transactions, two-phase commit, sagas, and compensating actions based on consistency and availability needs. Define state transitions, timeout, retry, compensation failure, and manual repair. Make workflows observable and resumable. Never assume a compensation perfectly reverses an external side effect.

## /clock-ordering-and-time-semantics

Design time handling with monotonic clocks, wall clocks, logical clocks, timestamps, and causal ordering. Account for skew, leap seconds, timezone changes, and delayed events. Do not use wall-clock timestamps as a universal total order. Define expiry and timeout semantics explicitly.

## /distributed-cache-and-invalidation

Design cache consistency, key ownership, TTL, invalidation, stampede protection, negative caching, and regional behavior. Define acceptable staleness and fallback. Handle partial cache outage and hot keys. Test invalidation races and cache poisoning; keep correctness independent of cache availability.

## /multi-region-architecture-and-failover

Design multi-region deployment with data residency, replication mode, routing, failover authority, conflict policy, and recovery objectives. Define active-active versus active-passive tradeoffs. Test region isolation and failback. Avoid claiming seamless failover without measured RTO, RPO, and data-consistency evidence.

## /queue-stream-and-backpressure

Engineer queues and streams with partitioning, consumer groups, offsets, retention, replay, backpressure, and poison-message policy. Bound queues and retry budgets. Monitor lag and processing age, not only depth. Test slow consumers, rebalance, broker loss, and replay after deploy.

## /distributed-rate-limits-and-admission

Design global or regional rate limits, token buckets, quotas, concurrency limits, and admission control. Define behavior during coordinator or datastore failure. Avoid synchronized retry storms and unfair tenant impact. Test bursts, hot partitions, clock drift, and fail-open/fail-closed policy.

## /service-discovery-and-control-plane

Design control-plane APIs for registration, health, configuration, rollout, and membership. Separate desired state from observed state. Use versioned configuration, reconciliation, audit, and safe rollback. Prevent stale controllers from overwriting newer state with epochs or compare-and-swap.

## /distributed-tracing-and-slo-engineering

Instrument traces, metrics, and structured logs with stable correlation context and privacy-safe attributes. Define service and dependency SLOs, error budgets, saturation indicators, and alert ownership. Avoid high-cardinality labels and leaking payloads. Correlate traces across async boundaries and message queues.

## /chaos-engineering-and-game-days

Create controlled resilience experiments with hypotheses, blast-radius limits, abort conditions, and rollback. Test dependency outage, network partition, queue backlog, storage degradation, and region loss. Record detection, mitigation, recovery, and user impact. Do not run chaos experiments against production without explicit approval and safeguards.
