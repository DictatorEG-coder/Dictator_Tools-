# Performance Profiling and Optimization Engineering

Inspect the real workload, supported platforms, data ownership, security boundaries, and user impact before choosing tools. Prefer measured, reversible engineering over assumptions.

## /performance-budget-and-baseline-design

**Goal:** Performance budget and baseline design.

User-centric latency, startup, memory, CPU/GPU, battery, and network budgets.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /profiling-and-bottleneck-localization

**Goal:** Profiling and bottleneck localization.

Sampling, tracing, flame graphs, instrumentation overhead, and reproducible workloads.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /frontend-rendering-and-interaction-performance

**Goal:** Frontend rendering and interaction performance.

Main-thread work, layout, paint, compositing, hydration, and input latency.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /mobile-startup-and-runtime-performance

**Goal:** Mobile startup and runtime performance.

Cold/warm start, app size, frame pacing, memory pressure, and lifecycle.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /database-query-and-io-performance

**Goal:** Database query and I/O performance.

Query plans, indexes, lock contention, disk latency, and connection pooling.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /network-latency-and-payload-optimization

**Goal:** Network latency and payload optimization.

Round trips, compression, caching, protocol overhead, and payload budgets.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /gpu-rendering-and-frame-pacing

**Goal:** GPU rendering and frame pacing.

GPU captures, overdraw, shader cost, synchronization, and missed frame deadlines.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /memory-allocation-and-leak-investigation

**Goal:** Memory allocation and leak investigation.

Heap profiles, object lifetime, fragmentation, leak detection, and memory ceilings.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /concurrency-and-throughput-optimization

**Goal:** Concurrency and throughput optimization.

Contention, queueing, parallelism, backpressure, and saturation.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /energy-and-thermal-performance

**Goal:** Energy and thermal performance.

Battery profiling, wakeups, thermal throttling, and sustainable workloads.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /performance-regression-gates

**Goal:** Performance regression gates.

Stable baselines, noise control, budgets, statistical thresholds, and CI integration.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /real-user-monitoring-and-field-performance

**Goal:** Real-user monitoring and field performance.

RUM, percentiles, device cohorts, privacy, and representative sampling.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /performance-review-and-optimization-tradeoffs

**Goal:** Performance review and optimization trade-offs.

Complexity, maintainability, correctness, cost, and measurable benefit.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## Shared quality gates

- Preserve correctness, user data, and platform compatibility.
- Measure before and after changes using representative workloads and devices.
- Apply least privilege, provenance checks, privacy minimization, and clear lifecycle ownership.
- Test interruption, rollback, version skew, and partial failure.
- Require explicit approval for production, destructive, signing-key, or externally visible actions.
