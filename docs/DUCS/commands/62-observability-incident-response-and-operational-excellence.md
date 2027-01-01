# Observability, Incident Response, and Operational Excellence

Inspect data ownership, user expectations, platform lifecycle, threat model, and failure behavior before choosing an implementation. Make state transitions explicit and observable.

## /observability-strategy-and-signal-design

**Goal:** Observability strategy and signal design.

Metrics, logs, traces, profiles, events, cardinality, and diagnostic questions.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /service-level-objectives-and-error-budgets

**Goal:** Service-level objectives and error budgets.

SLI selection, SLO windows, burn rates, error budgets, and release policy.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /incident-command-and-response-workflow

**Goal:** Incident command and response workflow.

Roles, severity, communications, timeline, containment, and decision logs.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /production-debugging-and-diagnostic-capture

**Goal:** Production debugging and diagnostic capture.

Correlation IDs, safe snapshots, traces, feature context, and privacy redaction.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /alert-design-and-noise-reduction

**Goal:** Alert design and noise reduction.

Actionable thresholds, routing, deduplication, paging policy, and alert fatigue.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /post-incident-review-and-learning

**Goal:** Post-incident review and learning.

Blameless analysis, contributing factors, corrective actions, and follow-through.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /capacity-planning-and-saturation-monitoring

**Goal:** Capacity planning and saturation monitoring.

Demand forecasts, queue depth, resource saturation, headroom, and scaling triggers.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /dependency-health-and-third-party-resilience

**Goal:** Dependency health and third-party resilience.

Dependency maps, timeouts, circuit breakers, status signals, and degraded modes.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /production-change-and-risk-management

**Goal:** Production change and risk management.

Change windows, blast radius, approvals, canaries, and rollback plans.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /data-retention-and-observability-cost-control

**Goal:** Data retention and observability cost control.

Sampling, tiered retention, cardinality budgets, redaction, and storage cost.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /disaster-recovery-exercise-and-game-day

**Goal:** Disaster recovery exercise and game day.

Recovery objectives, controlled drills, dependency failure, and evidence collection.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /customer-impact-and-status-communication

**Goal:** Customer impact and status communication.

Impact scope, accurate updates, status pages, support coordination, and closure.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /operational-readiness-review

**Goal:** Operational readiness review.

Runbooks, ownership, dashboards, on-call, capacity, security, and launch gates.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## Shared quality gates

- Preserve user trust, data integrity, and clear status under partial failure.
- Use idempotency, explicit state machines, and auditable transitions where work can be retried.
- Apply least privilege, consent, retention limits, and privacy minimization.
- Test duplicate events, outages, cancellation, retries, recovery, and platform lifecycle changes.
- Require explicit approval for production changes, financial side effects, destructive actions, and public releases.
