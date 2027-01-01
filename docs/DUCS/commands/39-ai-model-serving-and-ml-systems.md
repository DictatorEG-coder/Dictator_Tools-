# AI Model Serving and ML Systems Engineering

These commands are implementation briefs. Inspect the target stack and constraints before selecting libraries or techniques. Do not copy source code or assets from reference projects without checking their exact licenses.

## /model-serving-architecture

**Goal:** Model serving architecture.

Serving topology, model lifecycle, replicas, health, rollout, autoscaling, tenancy, and isolation.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /inference-performance-engineering

**Goal:** Inference performance engineering.

Prefill/decode latency, throughput, concurrency, batching, memory bandwidth, and profiling.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /gpu-accelerator-runtime

**Goal:** GPU and accelerator runtime.

Device selection, kernels, memory transfer, streams, precision, fallback, and hardware compatibility.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /llm-quantization-and-compression

**Goal:** LLM quantization and compression.

Quantization formats, calibration, accuracy drift, weight compression, and measured trade-offs.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /kv-cache-and-continuous-batching

**Goal:** KV cache and continuous batching.

Cache layout, paging, eviction, request scheduling, admission, and memory-pressure control.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /model-registry-and-versioning

**Goal:** Model registry and versioning.

Artifact provenance, immutable versions, metadata, signatures, promotion, rollback, and compatibility.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /dataset-governance-and-lineage

**Goal:** Dataset governance and lineage.

Consent, provenance, quality, deduplication, leakage checks, retention, and reproducible splits.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /rag-retrieval-and-reranking

**Goal:** RAG retrieval and reranking.

Chunking, hybrid retrieval, filters, rerankers, citations, freshness, and retrieval evaluation.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /embedding-and-vector-search

**Goal:** Embeddings and vector search.

Embedding lifecycle, distance metrics, indexes, recall/latency, tenant filters, and reindexing.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /llm-finetuning-and-adapters

**Goal:** LLM fine-tuning and adapters.

SFT, preference data, LoRA/QLoRA, eval splits, checkpointing, and regression controls.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /multimodal-ai-pipelines

**Goal:** Multimodal AI pipelines.

Image/audio/video ingestion, modality alignment, preprocessing, streaming, and privacy boundaries.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /on-device-model-runtime

**Goal:** On-device model runtime.

Quantized local inference, model packaging, memory budgets, thermal behavior, and offline UX.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /ai-evaluation-and-observability

**Goal:** AI evaluation and observability.

Task suites, golden sets, online signals, drift, tracing, cost, latency, and safety metrics.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## Shared engineering gates

- Pin versions and record platform, hardware, runtime, and dependency assumptions.
- Treat external data, model output, plugins, automation targets, and downloaded assets as untrusted.
- Preserve user data and existing behavior; make destructive or production-facing actions require explicit approval.
- Prefer measured evidence over visual plausibility, benchmark claims, or repository popularity.
- Include failure modes, cancellation, resource limits, and recovery behavior in the design.
- Distinguish documentation, static checks, unit tests, integration tests, hardware tests, and production validation.
