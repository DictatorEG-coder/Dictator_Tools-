# Automation, Workflow, and Orchestration Engineering

These commands are implementation briefs. Inspect the target stack and constraints before selecting libraries or techniques. Do not copy source code or assets from reference projects without checking their exact licenses.

## /workflow-engine-architecture

**Goal:** Workflow engine architecture.

Durable state, workflow definitions, execution history, versioning, and recovery.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /event-driven-automation-design

**Goal:** Event-driven automation design.

Triggers, event contracts, filtering, routing, deduplication, and replay.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /scheduler-and-job-orchestration

**Goal:** Scheduler and job orchestration.

Cron semantics, time zones, misfires, concurrency policies, leases, and distributed scheduling.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /browser-automation-engineering

**Goal:** Browser automation engineering.

Stable selectors, navigation waits, session isolation, downloads, retries, and anti-flake design.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /desktop-automation-and-computer-use

**Goal:** Desktop automation and computer use.

Accessibility trees, focus, window state, coordinate fallback, screenshots, and safe action scopes.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /mobile-ui-automation-engineering

**Goal:** Mobile UI automation engineering.

Device farms, app lifecycle, permission dialogs, deep links, and deterministic test setup.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /workflow-retries-and-idempotency

**Goal:** Workflow retries and idempotency.

Retry classification, backoff, deduplication keys, checkpoints, and exactly-once boundaries.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /human-approval-and-risk-gates

**Goal:** Human approval and risk gates.

Approval UX, policy checks, irreversible action boundaries, expiry, and audit records.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /automation-secrets-and-identity

**Goal:** Automation secrets and identity.

Scoped credentials, delegated identity, rotation, vault integration, and redaction.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /automation-observability-and-recovery

**Goal:** Automation observability and recovery.

Run traces, logs, metrics, stuck-job detection, replay, compensation, and operator controls.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /integration-contracts-and-connectors

**Goal:** Integration contracts and connectors.

Schema mapping, pagination, rate limits, webhooks, versioning, and connector isolation.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /workflow-testing-and-simulation

**Goal:** Workflow testing and simulation.

Fake clocks, deterministic fixtures, failure injection, replay tests, and sandbox environments.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /automation-capacity-and-cost-control

**Goal:** Automation capacity and cost control.

Concurrency caps, queue fairness, quotas, budgets, backpressure, and runaway-loop prevention.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## Shared engineering gates

- Pin versions and record platform, hardware, runtime, and dependency assumptions.
- Treat external data, model output, plugins, automation targets, and downloaded assets as untrusted.
- Preserve user data and existing behavior; make destructive or production-facing actions require explicit approval.
- Prefer measured evidence over visual plausibility, benchmark claims, or repository popularity.
- Include failure modes, cancellation, resource limits, and recovery behavior in the design.
- Distinguish documentation, static checks, unit tests, integration tests, hardware tests, and production validation.
