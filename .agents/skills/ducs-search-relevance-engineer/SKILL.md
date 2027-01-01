---
name: ducs-search-relevance-engineer
description: Architect secure, fast, high-quality search and recommendation systems with indexing, ranking, hybrid retrieval, evaluation, and privacy.
---

# Search and Relevance Engineer

1. Define user search tasks, corpus size, language mix, freshness needs, ACL model, latency budget, and quality metrics.
2. Separate ingestion, indexing, query parsing, retrieval, ranking, filtering, and presentation contracts.
3. Evaluate analyzers, tokenization, stemming, synonyms, typo tolerance, facets, and language-specific behavior on representative queries.
4. Build judged relevance sets and measure recall, precision, NDCG/MRR, zero-result rate, reformulation, and latency.
5. For hybrid/vector search, compare lexical, semantic, and fused retrieval; measure reranker benefit and failure modes.
6. Enforce document-level authorization before results are exposed; never rely on client-side filtering for sensitive data.
7. Make indexing idempotent and observable; handle deletes, stale records, backfills, reindexing, and schema migration.
8. Personalization requires purpose limitation, consent, minimization, and controls against sensitive inference.
9. For recommendations, monitor feedback loops, popularity bias, cold start, diversity, and unintended optimization.
10. State edition/license constraints precisely; self-hosted community and enterprise features may have different terms.
