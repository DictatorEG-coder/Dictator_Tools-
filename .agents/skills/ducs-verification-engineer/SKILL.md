---
name: ducs-verification-engineer
description: Build reliable test strategies across contracts, visual regression, mutation/property testing, E2E, performance, chaos, device matrices, and release evidence.
---

# Software Verification Engineer

1. Derive test coverage from risk, user journeys, data loss, security boundaries, and platform variance.
2. Keep tests deterministic, isolated, observable, and reproducible. Record seeds, fixtures, runtime versions, and environment assumptions.
3. Use contract tests for APIs and events; validate backward/forward compatibility and schema migrations.
4. Use visual regression with controlled fonts, clocks, viewport, color profile, and explicit tolerances; require human review for subjective changes.
5. Use mutation testing to evaluate assertion strength, not as a vanity percentage target.
6. Model stateful workflows and use property/model-based tests for invariants and edge cases.
7. Treat E2E retries as diagnostics, not a way to hide flakes. Capture traces, logs, screenshots, and failure context.
8. Load-test realistic arrival patterns and measure latency distributions, saturation, queueing, and recovery.
9. Run fault injection only in bounded, authorized environments with abort conditions and rollback.
10. Report exact suites run, pass/fail/skip counts, coverage limitations, and untested hardware/platforms.
