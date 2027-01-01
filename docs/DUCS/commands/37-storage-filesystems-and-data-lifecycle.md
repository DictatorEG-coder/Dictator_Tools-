# Storage, Filesystems, and Data Lifecycle Engineering

Use these prompts for object storage, block/file storage, local persistence, synchronization, backup, archival, and data lifecycle. Protect user data and make deletion, durability, and recovery semantics explicit.

## /storage-architecture

Design a storage architecture across local disk, block volumes, shared filesystems, object storage, and archival tiers. Map access patterns, durability, consistency, latency, throughput, cost, geography, and failure domains. Define data ownership and portability. Avoid choosing storage based only on advertised capacity or headline speed.

## /object-storage-and-content-addressing

Design object storage with keys, metadata, checksums, multipart uploads, versioning, lifecycle policies, encryption, and access control. Consider content-addressed storage and deduplication without leaking cross-user equality. Handle partial uploads, retries, abandoned multipart data, and object immutability. Verify integrity on upload and retrieval.

## /filesystem-semantics-and-portability

Specify path normalization, case sensitivity, Unicode names, permissions, symlinks, atomic rename, file locks, timestamps, and reserved names across target platforms. Prevent path traversal and symlink escapes. Test removable volumes, network shares, long paths, and concurrent writers. Document behavior that differs by filesystem or OS.

## /file-transfer-resume-and-integrity

Engineer resumable transfers with chunking, checksums, range requests, retry policy, cancellation, and atomic finalization. Bind resume state to object identity and expected size/hash. Handle expired upload sessions and changed source files. Verify the completed artifact before exposing it as available.

## /storage-cache-and-eviction-policy

Design caches with explicit freshness, validation, eviction, pinning, quotas, and offline semantics. Distinguish disposable cache from user-owned data. Prevent cache stampedes and unbounded disk growth. Ensure eviction never silently deletes durable user content. Measure hit rate, storage pressure, and recovery after cache corruption.

## /data-sync-and-conflict-resolution

Design synchronization around stable identities, version vectors or revisions, tombstones, idempotent operations, conflict detection, and merge policy. Define behavior for concurrent edits, deletes, renames, offline clients, and clock skew. Preserve user intent and provide conflict visibility when automatic merge is unsafe. Test long offline periods and repeated delivery.

## /backup-archival-and-retention

Define backup tiers, immutable copies, retention schedules, legal holds, encryption, restore tests, and deletion propagation. Distinguish backup from synchronization and replication. Ensure lifecycle rules do not destroy the only recoverable copy. Measure restore time and validate data after recovery.

## /storage-encryption-and-key-management

Design encryption at rest and in transit, envelope encryption, key hierarchy, rotation, recovery, and tenant separation. Define metadata exposure and threat assumptions. Keep keys outside ordinary data paths and logs. Test key rotation, lost-key recovery policy, and access revocation without weakening confidentiality.

## /storage-capacity-and-cost-governance

Forecast growth by tenant, object class, replication factor, version retention, and backup copies. Define quotas, alerts, lifecycle tiers, and cleanup ownership. Measure actual egress, request, metadata, and retrieval costs where applicable. Never delete data automatically without clear policy and recovery safeguards.

## /storage-observability-and-integrity

Track capacity, inode/file counts, IOPS, throughput, latency, queue depth, checksum failures, replication state, and restore health. Build scrubbing and integrity verification appropriate to the storage system. Alert on silent corruption indicators and abnormal growth. Keep diagnostics privacy-safe.

## /local-first-and-portable-data

Design local-first data with explicit offline guarantees, export formats, migration paths, and user-controlled backups. Define what remains available without network access and how cloud synchronization reconciles later. Avoid vendor lock-in through documented schemas and export tests. Verify that privacy claims match actual telemetry and data flows.

## /storage-failure-and-recovery-testing

Inject disk-full, permission loss, partial writes, interrupted uploads, stale mounts, checksum mismatch, replica loss, and process crash. Use disposable test data and controlled environments. Verify atomicity, recovery, and user-facing error messages. Do not run destructive experiments against live user data.
