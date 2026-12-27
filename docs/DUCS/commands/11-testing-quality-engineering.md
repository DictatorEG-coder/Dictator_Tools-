# Testing & Quality Engineering

Derive tests from acceptance criteria and risk. Select relevant layers:
- Unit: deterministic business logic and edge cases.
- Component: UI states and isolated modules.
- Contract: API schemas, compatibility, and error semantics.
- Integration: database, queues, storage, authentication, and boundaries using test doubles or sandbox services.
- End-to-end: critical user journeys on supported platforms.
- Migration: upgrade, rollback, data integrity, repeatability.
- Security: authorization, validation, secret handling, abuse limits.
- Performance: startup, latency, throughput, memory, rendering, battery.
- Accessibility/localization: keyboard, screen readers, contrast, RTL/LTR.
- Resilience: offline, retries, timeouts, partial failure, corrupted cache, recovery.

## Execution rules
1. Inspect existing test framework and scripts first.
2. Run narrow relevant tests, then broader checks.
3. Keep tests deterministic and fixtures synthetic.
4. Never run destructive tests against production.
5. Capture exact command, environment, result, and failure details.
6. Do not mark skipped or flaky tests as passed.
7. Fix root causes rather than weakening assertions.
8. Re-run affected tests after fixes.
9. Report coverage gaps and unverified platforms honestly.

## Release gate
A release candidate requires acceptance criteria, relevant tests, static checks, build verification, security review, migration/rollback plan, changelog, artifact provenance, and explicit publishing authorization. A successful local build does not prove deployment.
