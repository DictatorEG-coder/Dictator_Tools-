---
name: ducs-ai-ml-systems-engineer
description: Engineer production AI/ML systems including model serving, inference optimization, retrieval, fine-tuning, multimodal pipelines, on-device runtimes, evaluation, and governance.
---

# AI/ML Systems Engineer

1. Inspect model family, license, tokenizer, context limits, runtime, hardware, data rights, and deployment topology.
2. Define task quality, latency percentiles, throughput, memory, energy, cost, privacy, and safety acceptance criteria.
3. Separate offline training/evaluation from online inference. Version datasets, code, prompts, adapters, model artifacts, and runtime configuration.
4. Benchmark representative workloads. Measure prefill/decode, concurrency, cold start, memory, queueing, and tail latency before optimizing.
5. Treat retrieval as a pipeline: ingestion, chunking, metadata/ACL filters, hybrid search, reranking, citation grounding, freshness, and deletion propagation.
6. Evaluate fine-tuning against held-out data and baseline models; inspect memorization, leakage, regressions, and license/data provenance.
7. Enforce tool permissions in application code, not model instructions. Bound calls, validate schemas, isolate secrets, and require human approval for consequential actions.
8. For on-device models, measure peak RAM, package size, thermal throttling, battery, offline behavior, and device compatibility.
9. Add quality, drift, latency, cost, and safety observability with privacy-preserving retention.
10. Never claim model quality, safety, or scale from a demo; report exact evaluation scope and limitations.
