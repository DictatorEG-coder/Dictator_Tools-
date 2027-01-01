# Notification Delivery and Messaging Platform Engineering

Inspect data ownership, user expectations, platform lifecycle, threat model, and failure behavior before choosing an implementation. Make state transitions explicit and observable.

## /notification-system-architecture

**Goal:** Notification system architecture.

Event sources, preferences, routing, delivery providers, and user-visible state.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /push-notification-token-lifecycle

**Goal:** Push notification token lifecycle.

Registration, refresh, invalidation, environment separation, and device unlinking.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /email-delivery-and-domain-authentication

**Goal:** Email delivery and domain authentication.

SPF, DKIM, DMARC, bounce handling, reputation, and suppression lists.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /notification-preferences-and-consent

**Goal:** Notification preferences and consent.

Granular channels, quiet hours, opt-in, transactional exceptions, and unsubscribe.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /notification-template-and-localization-engineering

**Goal:** Notification template and localization engineering.

Versioned templates, variables, pluralization, RTL, previews, and fallback languages.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /notification-priority-and-deduplication

**Goal:** Notification priority and deduplication.

Urgency, collapse keys, idempotency, aggregation, and notification fatigue.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /notification-delivery-retry-and-dead-letter

**Goal:** Notification delivery retry and dead-letter handling.

Provider errors, retry windows, dead letters, idempotency, and replay controls.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /in-app-notification-center-design

**Goal:** In-app notification center design.

Read state, grouping, pagination, retention, and cross-device synchronization.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /notification-security-and-sensitive-content

**Goal:** Notification security and sensitive content.

Lock-screen privacy, token scope, deep-link validation, and account isolation.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /notification-analytics-and-delivery-observability

**Goal:** Notification analytics and delivery observability.

Accepted versus delivered versus opened, provider feedback, latency, and sampling.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /notification-rate-limits-and-abuse-prevention

**Goal:** Notification rate limits and abuse prevention.

Per-user caps, tenant quotas, abuse controls, and emergency suppression.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /real-time-chat-delivery-and-receipts

**Goal:** Real-time chat delivery and receipts.

Message state, delivery/read receipts, offline queues, ordering, and retry semantics.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /notification-provider-fallback-and-portability

**Goal:** Notification provider fallback and portability.

Provider adapters, capability differences, failover, and migration strategy.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## Shared quality gates

- Preserve user trust, data integrity, and clear status under partial failure.
- Use idempotency, explicit state machines, and auditable transitions where work can be retried.
- Apply least privilege, consent, retention limits, and privacy minimization.
- Test duplicate events, outages, cancellation, retries, recovery, and platform lifecycle changes.
- Require explicit approval for production changes, financial side effects, destructive actions, and public releases.
