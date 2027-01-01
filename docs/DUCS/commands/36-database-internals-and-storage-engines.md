# Database Internals and Storage Engine Engineering

Use these prompts for database architecture, query execution, storage engines, transactions, indexing, and database operations. Treat durability and correctness as primary requirements.

## /database-architecture-and-workload-model

Act as a principal database architect. Characterize read/write mix, query shapes, data volume, growth, consistency, latency, retention, and recovery objectives. Choose relational, document, key-value, graph, time-series, or analytical storage based on workload evidence. Define ownership, schema boundaries, migration strategy, and operational cost.

## /query-planner-and-execution-engine

Design or optimize query planning and execution. Inspect cardinality estimates, statistics, join order, access paths, predicate pushdown, sorting, aggregation, and parallel execution. Compare estimated and actual plans. Avoid hint-driven fixes until statistics and query shape are understood. Build representative benchmarks and regression thresholds.

## /btree-lsm-and-index-engineering

Choose B-tree, LSM-tree, hash, inverted, spatial, or specialized indexes according to workload. Define write amplification, read amplification, compaction, page layout, bloom filters, cache behavior, and index maintenance. Measure storage overhead and update costs. Do not add indexes without validating query benefit and write impact.

## /transaction-and-isolation-engineering

Specify transaction boundaries, atomicity, isolation level, locking/MVCC behavior, deadlock handling, retry semantics, and consistency requirements. Test lost updates, write skew, phantom reads, dirty reads, and serialization failures. Make transaction retries safe and bounded. Document which guarantees the selected database actually provides.

## /write-ahead-log-and-crash-recovery

Design or audit WAL, checkpoints, redo/undo, fsync policy, replication logs, and crash recovery. Define durability promises under process crash, OS crash, and power loss. Use disposable datasets and fault injection. Verify recovery idempotency and corruption detection. Never claim durability from successful in-memory commits.

## /database-schema-and-migration-engineering

Design schemas, constraints, generated columns, partitioning, and online migrations. Use expand-migrate-contract patterns where availability requires it. Preserve backward compatibility during rolling deploys. Include backfills, validation queries, rollback strategy, lock analysis, and migration observability. Never drop or rewrite production data without explicit approval and a verified backup.

## /database-connection-pooling-and-backpressure

Engineer pools with connection budgets, queue limits, acquisition timeouts, transaction pinning, health checks, and graceful shutdown. Account for total connections across replicas and background workers. Prevent pool exhaustion and retry amplification. Test burst traffic, slow queries, failover, and deploy overlap.

## /database-replication-and-consistency

Design synchronous/asynchronous replication, quorum behavior, read replicas, lag monitoring, failover, and split-brain prevention. Define read-after-write expectations and stale-read policy. Test leader loss, network partitions, replica lag, and promotion. Never route critical reads to replicas without understanding freshness guarantees.

## /database-partitioning-and-sharding

Choose partition keys and shard boundaries based on access patterns, cardinality, skew, and growth. Define rebalancing, cross-shard queries, global uniqueness, transactions, and hotspot mitigation. Model migration from unsharded to sharded storage. Benchmark skewed and adversarial keys, not only uniform synthetic data.

## /database-security-and-tenant-isolation

Apply least-privilege roles, row/column controls, parameterized queries, encryption, audit trails, secret rotation, and tenant isolation. Test cross-tenant access at query, cache, export, and background-job boundaries. Treat database dumps and diagnostics as sensitive. Avoid embedding privileged credentials in clients.

## /database-observability-and-performance

Track query latency, plans, lock waits, deadlocks, cache hit ratios, I/O, WAL volume, replication lag, pool saturation, and storage growth. Correlate application traces with database spans. Define actionable alerts and safe diagnostic sampling. Separate database saturation from application connection misuse.

## /database-backup-restore-and-dr-validation

Define backup type, frequency, retention, encryption, offsite copies, point-in-time recovery, and restore ownership. Perform timed restore drills in isolated environments. Verify data integrity and application compatibility after restore. Measure actual RPO/RTO; a successful backup job alone is not proof of recoverability.
