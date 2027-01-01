# Data Engineering, Analytics, and Governance

These prompts guide engineering work; they do not replace platform documentation, security review, or measured validation. Inspect the actual workload, environment, versions, ownership, and constraints first.

## /data-platform-architecture

**Goal:** Data platform architecture.

Operational versus analytical stores, lakehouse patterns, ownership, and data contracts.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /etl-elt-and-pipeline-orchestration

**Goal:** ETL/ELT and pipeline orchestration.

Incremental loads, checkpoints, retries, backfills, idempotency, and scheduling.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /stream-processing-and-event-time

**Goal:** Stream processing and event time.

Watermarks, windows, late events, ordering, state stores, and replay.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /data-warehouse-and-lakehouse-modeling

**Goal:** Data warehouse and lakehouse modeling.

Dimensional models, facts/dimensions, medallion layers, partitioning, and table formats.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /data-quality-and-contract-validation

**Goal:** Data quality and contract validation.

Schema contracts, null/range checks, freshness, uniqueness, anomaly detection, and quarantine.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /data-lineage-and-provenance

**Goal:** Data lineage and provenance.

Column-level lineage, source mapping, transformations, ownership, and impact analysis.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /analytics-instrumentation-and-event-taxonomy

**Goal:** Analytics instrumentation and event taxonomy.

Event naming, identity, consent, schema versions, deduplication, and tracking plans.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /product-analytics-and-funnel-analysis

**Goal:** Product analytics and funnel analysis.

Cohorts, funnels, retention, attribution, segmentation, and metric definitions.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /experimentation-and-causal-inference

**Goal:** Experimentation and causal inference.

Randomization, power, guardrails, confounding, sequential testing, and interpretation.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /privacy-preserving-analytics

**Goal:** Privacy-preserving analytics.

Minimization, aggregation, retention, access control, and differential privacy trade-offs.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /business-intelligence-and-dashboard-integrity

**Goal:** Business intelligence and dashboard integrity.

Metric layers, semantic definitions, filters, freshness labels, and misleading chart prevention.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /data-retention-and-deletion-propagation

**Goal:** Data retention and deletion propagation.

Retention schedules, tombstones, downstream deletion, backups, and audit evidence.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /data-platform-cost-and-performance

**Goal:** Data platform cost and performance.

Scan efficiency, partition pruning, storage tiers, compute budgets, and workload isolation.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## Shared quality gates

- Pin versions and document provider, platform, runtime, and hardware assumptions.
- Preserve data and service availability; destructive or production changes require explicit authorization.
- Apply least privilege, privacy minimization, auditability, and secure defaults.
- Test failure, recovery, compatibility, and realistic workload behavior—not only the happy path.
- Distinguish static checks, automated tests, staging validation, production observation, and formal certification.
