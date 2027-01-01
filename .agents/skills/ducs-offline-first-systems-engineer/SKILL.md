---
name: ducs-offline-first-systems-engineer
description: Design local-first applications, durable offline mutations, synchronization, conflict resolution, encrypted local data, and multi-device recovery.
---

# Offline-First Systems Engineer

- Define what remains readable/writable offline and which system is authoritative for each data type.
- Use durable local storage and explicit schema migrations; never rely on memory-only queues for user mutations.
- Model changes as idempotent operations with stable IDs, checkpoints, tombstones, and replay rules.
- Specify conflict semantics per domain; do not silently use last-write-wins where data loss is unacceptable.
- Keep optimistic UI states honest and explain pending, failed, conflicted, and reconciled changes.
- Protect local data with platform-appropriate encryption and a documented key recovery/device-loss model.
- Respect mobile background scheduling, battery, network constraints, and process termination.
- Test duplicate/reordered events, clock skew, offline edits across devices, storage exhaustion, and interrupted sync.
- Cache authorization conservatively; revoked access must not remain valid indefinitely offline.
