# Offline-First, Local-First, and Synchronization Engineering

Inspect data ownership, user expectations, platform lifecycle, threat model, and failure behavior before choosing an implementation. Make state transitions explicit and observable.

## /offline-first-application-architecture

**Goal:** Offline-first application architecture.

Local availability, remote authority, sync boundaries, and user-visible freshness.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /local-database-and-replica-design

**Goal:** Local database and replica design.

Embedded stores, replica identity, schema migration, and durable local state.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /sync-protocol-and-incremental-reconciliation

**Goal:** Sync protocol and incremental reconciliation.

Change cursors, checkpoints, tombstones, deltas, and replay safety.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /conflict-detection-and-resolution-ux

**Goal:** Conflict detection and resolution UX.

Concurrent edits, deterministic policies, user resolution, and conflict explanation.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /offline-queue-and-mutation-outbox

**Goal:** Offline queue and mutation outbox.

Durable commands, idempotency keys, retry scheduling, and dead-letter handling.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /optimistic-ui-and-rollback-design

**Goal:** Optimistic UI and rollback design.

Pending states, reconciliation, undo, rollback, and uncertainty communication.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /local-first-encryption-and-key-lifecycle

**Goal:** Local-first encryption and key lifecycle.

At-rest encryption, key derivation, unlock, rotation, recovery, and device loss.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /background-sync-and-mobile-lifecycle

**Goal:** Background sync and mobile lifecycle.

OS scheduling, constraints, battery, process death, and resumable work.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /multi-device-state-reconciliation

**Goal:** Multi-device state reconciliation.

Device identity, concurrent replicas, ordering, and stale-device recovery.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /offline-asset-cache-and-storage-budget

**Goal:** Offline asset cache and storage budget.

Cache eviction, pinning, quota, integrity, and user-managed downloads.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /sync-observability-and-debugging

**Goal:** Sync observability and debugging.

Sync lag, stuck cursors, conflict rates, retries, and safe diagnostics.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /offline-permissions-and-revocation

**Goal:** Offline permissions and revocation.

Cached authorization, expiring grants, revoked sessions, and secure offline policy.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /local-first-testing-and-chaos-scenarios

**Goal:** Local-first testing and chaos scenarios.

Network toggles, clock skew, duplicate delivery, crashes, storage exhaustion, and recovery.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## Shared quality gates

- Preserve user trust, data integrity, and clear status under partial failure.
- Use idempotency, explicit state machines, and auditable transitions where work can be retried.
- Apply least privilege, consent, retention limits, and privacy minimization.
- Test duplicate events, outages, cancellation, retries, recovery, and platform lifecycle changes.
- Require explicit approval for production changes, financial side effects, destructive actions, and public releases.
