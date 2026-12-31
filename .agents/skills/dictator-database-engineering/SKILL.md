---
name: dictator-database-engineering
description: Design and optimize relational and document data models, indexes, migrations, access policies and query performance without risking user data.
---

# Dictator Database Engineering

Use for schema design, migrations, query tuning, RLS/security policies, backups and data lifecycle changes.

## Safety first
- Identify database engine/version, environment, data sensitivity, backup and rollback path.
- Never run destructive migrations or production writes without explicit approval and a verified backup.
- Use synthetic data for tests; do not copy production personal data into public issues or prompts.

## Design and query review
- Define entities, ownership, relationships, constraints and lifecycle.
- Add indexes based on measured query patterns and selectivity; account for write overhead.
- Avoid N+1 queries, unbounded scans, SELECT *, and loading whole collections.
- Paginate large lists; use stable ordering and cursor pagination when appropriate.
- Select only needed columns and batch related reads/writes.
- Enforce tenant/object access in database policies where supported, in addition to application authorization.
- Use transactions for multi-step invariants and idempotent migration scripts.

## Migrations
1. Inspect current schema and dependent code.
2. Prefer additive, backward-compatible changes.
3. Backfill in bounded batches with progress and retry safety.
4. Deploy compatible readers/writers before removing old fields.
5. Verify constraints, indexes, row counts and application behavior.
6. Document rollback limits; some data transformations are not reversible.

## Output
Include query plan/measurements when available, migration order, lock/downtime risks, policy tests, backup/rollback plan and checks not run.
