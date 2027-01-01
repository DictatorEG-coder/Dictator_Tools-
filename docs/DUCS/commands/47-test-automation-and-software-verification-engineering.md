# Test Automation and Software Verification Engineering

These prompts guide engineering work; they do not replace platform documentation, security review, or measured validation. Inspect the actual workload, environment, versions, ownership, and constraints first.

## /test-strategy-and-risk-coverage

**Goal:** Test strategy and risk coverage.

Risk models, test pyramid, critical paths, coverage gaps, and release confidence.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /contract-testing-and-schema-compatibility

**Goal:** Contract testing and schema compatibility.

Consumer/provider contracts, schema evolution, compatibility matrices, and breaking changes.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /visual-regression-and-screenshot-testing

**Goal:** Visual regression and screenshot testing.

Deterministic rendering, baselines, tolerances, font/platform variance, and review workflow.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /mutation-testing-and-test-strength

**Goal:** Mutation testing and test strength.

Mutation operators, surviving mutants, test gaps, runtime cost, and meaningful thresholds.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /property-based-and-model-based-testing

**Goal:** Property-based and model-based testing.

Invariants, generators, state machines, shrinking, and reproducible seeds.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /end-to-end-test-reliability

**Goal:** End-to-end test reliability.

Stable selectors, isolation, cleanup, retries policy, diagnostics, and flake reduction.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /performance-load-and-capacity-testing

**Goal:** Performance, load, and capacity testing.

Workload models, arrival rates, saturation, latency distributions, and capacity limits.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /chaos-and-fault-injection-testing

**Goal:** Chaos and fault injection testing.

Controlled failure hypotheses, blast radius, steady-state metrics, and rollback.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /mobile-device-matrix-testing

**Goal:** Mobile device matrix testing.

OS/API coverage, hardware tiers, OEM variation, lifecycle, and real-device sampling.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /cross-browser-and-platform-compatibility

**Goal:** Cross-browser and platform compatibility.

Browser engines, OS versions, input modes, rendering differences, and support policy.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /test-data-and-environment-management

**Goal:** Test data and environment management.

Synthetic data, privacy, fixture lifecycle, environment isolation, and reproducibility.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /release-gates-and-quality-evidence

**Goal:** Release gates and quality evidence.

Required checks, flake budgets, signed artifacts, risk acceptance, and rollback criteria.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /production-validation-and-canary-analysis

**Goal:** Production validation and canary analysis.

Health signals, cohort comparisons, anomaly thresholds, abort rules, and post-release review.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## Shared quality gates

- Pin versions and document provider, platform, runtime, and hardware assumptions.
- Preserve data and service availability; destructive or production changes require explicit authorization.
- Apply least privilege, privacy minimization, auditability, and secure defaults.
- Test failure, recovery, compatibility, and realistic workload behavior—not only the happy path.
- Distinguish static checks, automated tests, staging validation, production observation, and formal certification.
