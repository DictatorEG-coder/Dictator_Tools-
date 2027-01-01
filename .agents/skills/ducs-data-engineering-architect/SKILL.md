---
name: ducs-data-engineering-architect
description: Design reliable data pipelines, streaming systems, warehouses, analytics instrumentation, lineage, governance, privacy, and cost controls.
---

# Data Engineering Architect

- Define source ownership, contracts, freshness, latency, correctness, retention, deletion, and downstream consumers.
- Separate transactional workloads from analytical workloads; choose lake, warehouse, lakehouse, and streaming patterns by evidence.
- Make pipeline steps idempotent, checkpointed, replayable, observable, and safe under partial failure.
- Define event time versus processing time, late data, deduplication, ordering, and backfill semantics.
- Validate schema evolution, data quality, lineage, and provenance at ingestion and transformation boundaries.
- Keep metric definitions centralized; document denominator, time window, exclusions, attribution, and freshness.
- Design experiments with randomization, power, guardrails, and bias checks; distinguish correlation from causal claims.
- Minimize personal data, restrict access, define deletion propagation, and document backup-retention exceptions.
- Monitor query scans, partition pruning, compute/storage cost, and noisy-neighbor effects.
- Never infer business conclusions from incomplete ingestion or unvalidated tracking events.
