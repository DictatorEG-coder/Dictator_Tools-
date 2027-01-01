# Data and Distributed Systems Engineering

Inspect the real workload before selecting infrastructure. Prefer measurable guarantees over fashionable components.

## /data-modeling
Derive entities, ownership, cardinality, invariants, lifecycle, retention, and access patterns from requirements. Compare relational/document/graph/time-series models only where justified. Produce ERD, constraints, indexes, migration plan, sample queries, tenant isolation, auditability, and deletion policy. Normalize first; denormalize only for measured read paths.

## /postgresql-engineering
Review PostgreSQL schema, query plans, cardinality, index selectivity, locks, vacuum/bloat, connection pooling, transaction isolation, partitioning, JSONB, and migration safety. Recommend indexes only with query evidence and estimate write amplification. Never run destructive production SQL without explicit approval and tested recovery.

## /event-driven-systems
Define producers, consumers, contracts, ownership, ordering, delivery semantics, replay, retention, schema evolution, and dead-letter handling. Use transactional outbox/inbox where database writes and publication must agree. Make consumers idempotent; bound retries and document poison-message recovery.

## /distributed-consistency
Specify consistency per operation: linearizability, serializability, read-your-writes, eventual consistency, quorum, conflict resolution, and clock assumptions. Identify invariants requiring strong consistency. Do not claim exactly-once delivery without an end-to-end proof. Include concurrency and recovery tests.

## /queue-and-stream-processing
Choose queues/logs/streams from fan-out, ordering, replay, throughput, latency, retention, and consumer coordination. Define backpressure, bounded concurrency, retry jitter, leases, idempotency, dead-letter policy, schema compatibility, and lag alerts. Model overload and provider outages.

## /search-platform
Design search with analyzers, tokenization, language handling, typo tolerance, ranking, filters, facets, freshness, permissions, deletion propagation, and rebuild strategy. Prevent stale or unauthorized results. Benchmark realistic multilingual queries and compare quality, latency, and operating cost.

## /database-reliability
Audit connection limits, pool saturation, failover, replication lag, lock contention, long transactions, backups, restore time, integrity checks, and capacity. Define SLOs and alerts. Distinguish high availability from disaster recovery; provide a tested runbook.

## /api-gateway
Design routing, authentication propagation, validation, quotas, timeouts, retries, versioning, CORS, and observability. Prevent retry amplification and unsafe retries of non-idempotent operations. Keep resource authorization in trusted services.

## /rate-limiting
Implement limits by identity, tenant, route, resource, and cost. Compare token bucket, leaky bucket, fixed and sliding windows. Define distributed coordination, bursts, trusted identity derivation, response headers, and degradation. Test concurrency; never trust a client-supplied user ID as the sole key.

## /backup-dr-drills
Define RPO/RTO, scope, encryption, immutable/off-site copies, retention, restore ordering, secrets recovery, and dependency maps. Run isolated restore drills, verify integrity and application behavior, record measured times, and document failover authority.

## /data-pipeline-observability
Instrument freshness, volume, schema drift, null/uniqueness constraints, lag, retries, dead letters, lineage, cost, and consumer impact. Check data quality at ingestion/publication boundaries. Alert on user-impacting freshness breaches, not just process uptime.

Deliver architecture/data-flow diagrams, schema/contracts, migration sequence, capacity/consistency assumptions, failure matrix, observability, recovery runbook, and concurrency/replay/restore tests.
