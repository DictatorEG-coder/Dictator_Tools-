# Search, Discovery, and Relevance Engineering

These prompts guide engineering work; they do not replace platform documentation, security review, or measured validation. Inspect the actual workload, environment, versions, ownership, and constraints first.

## /search-system-architecture

**Goal:** Search system architecture.

Indexing topology, query paths, freshness, consistency, scaling, and failure isolation.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /full-text-indexing-and-analysis

**Goal:** Full-text indexing and analysis.

Tokenization, analyzers, stemming, synonyms, language handling, and index mapping.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /search-ranking-and-relevance-tuning

**Goal:** Search ranking and relevance tuning.

BM25, field boosts, freshness, business signals, evaluation sets, and ranking trade-offs.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /faceted-search-and-filter-design

**Goal:** Faceted search and filter design.

Facet counts, filters, range queries, nested fields, and predictable UI semantics.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /semantic-and-hybrid-search

**Goal:** Semantic and hybrid search.

Vector retrieval, lexical fusion, reranking, query rewriting, and relevance evaluation.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /search-autocomplete-and-query-suggestions

**Goal:** Search autocomplete and query suggestions.

Prefix indexes, typo tolerance, query completion, caching, and abuse controls.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /search-indexing-and-data-freshness

**Goal:** Search indexing and data freshness.

Incremental updates, CDC, reindexing, tombstones, backfills, and stale document handling.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /search-personalization-and-privacy

**Goal:** Search personalization and privacy.

Context signals, consent, minimization, explainability, and user-level isolation.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /recommendation-system-architecture

**Goal:** Recommendation system architecture.

Candidate generation, ranking, feedback loops, cold start, and serving architecture.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /recommendation-evaluation-and-experimentation

**Goal:** Recommendation evaluation and experimentation.

Offline metrics, online experiments, counterfactual bias, guardrails, and novelty.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /search-security-and-access-control

**Goal:** Search security and access control.

Document-level ACLs, tenant filters, leakage prevention, and secure index rebuilds.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /search-performance-and-capacity

**Goal:** Search performance and capacity.

P50/P95/P99 latency, shard sizing, caching, concurrency, and query cost.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /search-quality-monitoring

**Goal:** Search quality monitoring.

Zero-result rate, reformulation, click signals, relevance drift, and feedback governance.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## Shared quality gates

- Pin versions and document provider, platform, runtime, and hardware assumptions.
- Preserve data and service availability; destructive or production changes require explicit authorization.
- Apply least privilege, privacy minimization, auditability, and secure defaults.
- Test failure, recovery, compatibility, and realistic workload behavior—not only the happy path.
- Distinguish static checks, automated tests, staging validation, production observation, and formal certification.
