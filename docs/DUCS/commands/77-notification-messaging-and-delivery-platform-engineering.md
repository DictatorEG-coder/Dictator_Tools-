# Notification, Messaging, and Delivery Platform Engineering

Use these prompts to build robust, user-centered platforms. Establish business scope, data classification, jurisdiction, reliability targets, and acceptance criteria before implementation.

## /notification-domain-and-template-modeling

**Goal:** Notification domain and template modeling.

Notification intent, channel, recipient, template version, locale, and delivery policy.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /notification-preference-and-consent-management

**Goal:** Notification preference and consent management.

Per-channel preferences, quiet hours, opt-out, critical exceptions, and audit.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /notification-routing-and-channel-fallback

**Goal:** Notification routing and channel fallback.

Email, push, SMS, in-app, provider routing, fallback, and user preference precedence.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /notification-queue-and-delivery-orchestration

**Goal:** Notification queue and delivery orchestration.

Durable queues, scheduling, retries, backoff, dead-letter handling, and rate limits.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /notification-provider-adapter-and-failover

**Goal:** Notification provider adapter and failover.

Provider contracts, capability normalization, health checks, failover, and duplicate suppression.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /email-deliverability-and-domain-authentication

**Goal:** Email deliverability and domain authentication.

SPF, DKIM, DMARC, bounce classification, reputation, and unsubscribe compliance.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /push-notification-token-and-device-lifecycle

**Goal:** Push notification token and device lifecycle.

Token rotation, invalidation, multiple devices, permission state, and platform delivery.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /notification-template-localization-and-rendering

**Goal:** Notification template localization and rendering.

Locale negotiation, RTL layout, escaping, previews, variable validation, and version rollout.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /notification-deduplication-and-idempotent-delivery

**Goal:** Notification deduplication and idempotent delivery.

Stable event keys, delivery attempts, provider idempotency, and duplicate windows.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /notification-delivery-analytics-and-provider-observability

**Goal:** Notification analytics and delivery observability.

Accepted/sent/delivered/opened semantics, privacy-safe metrics, tracing, and provider latency.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /notification-security-and-abuse-prevention

**Goal:** Notification security and abuse prevention.

Template injection, account enumeration, phishing resistance, abuse quotas, and sender authorization.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /notification-accessibility-and-user-control

**Goal:** Notification accessibility and user control.

Actionable content, accessible urgency, quiet hours, reduced interruption, and clear controls.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /notification-testing-and-provider-sandboxing

**Goal:** Notification testing and provider sandboxing.

Fake transports, contract tests, deterministic retries, provider sandbox, and delivery simulation.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## Shared quality gates

- Make state transitions explicit and idempotent where retries or duplicate events are possible.
- Keep secrets and sensitive payloads out of logs, client bundles, and analytics.
- Provide accessible, localized interfaces and graceful behavior under degraded connectivity.
- Use sandbox/fake integrations for tests; do not trigger real charges, shipments, or unsolicited messages.
- Require explicit authorization for production changes and external publication.
