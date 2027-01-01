# API, SDK, and Developer Experience Engineering

Use these prompts to build robust, user-centered platforms. Establish business scope, data classification, jurisdiction, reliability targets, and acceptance criteria before implementation.

## /api-domain-boundary-and-resource-modeling

**Goal:** API domain boundary and resource modeling.

Resource identity, ownership, lifecycle, relationship modeling, and bounded contexts.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /api-contract-first-and-openapi-governance

**Goal:** API contract-first and OpenAPI governance.

OpenAPI schemas, examples, linting, compatibility, and generated documentation.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /api-versioning-and-backward-compatibility

**Goal:** API versioning and backward compatibility.

Additive evolution, deprecation windows, sunset communication, and migration paths.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /api-authentication-authorization-and-scopes

**Goal:** API authentication, authorization, and scopes.

OAuth/OIDC, API keys, delegated access, scopes, tenant isolation, and revocation.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /api-cursor-pagination-filtering-and-sorting

**Goal:** API pagination, filtering, and sorting.

Cursor semantics, stable ordering, filter grammar, limits, and query-cost controls.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /api-rate-limits-quotas-and-fair-use

**Goal:** API rate limits, quotas, and fair use.

Token buckets, burst handling, per-tenant quotas, retry headers, and abuse policy.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /api-error-modeling-and-problem-details

**Goal:** API error modeling and problem details.

Stable error codes, problem details, validation pointers, retryability, and correlation IDs.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /api-webhook-signatures-and-event-contracts

**Goal:** API webhook signatures and event contracts.

Signing, timestamp tolerance, replay protection, delivery retries, and schema evolution.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /sdk-generation-and-language-parity

**Goal:** SDK generation and language parity.

OpenAPI generators, idiomatic clients, pagination helpers, retries, and parity testing.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /developer-portal-and-api-onboarding

**Goal:** Developer portal and API onboarding.

Quickstarts, credentials, sandbox projects, examples, changelogs, and support workflows.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /api-observability-and-consumer-debugging

**Goal:** API observability and consumer debugging.

Request IDs, traces, redaction, latency budgets, status pages, and actionable diagnostics.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /api-client-resilience-and-retry-safety

**Goal:** API client resilience and retry safety.

Timeouts, bounded retries, jitter, idempotency keys, circuit breakers, and cancellation.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /api-contract-testing-and-consumer-driven-validation

**Goal:** API contract testing and consumer-driven validation.

Schema tests, consumer contracts, compatibility gates, fuzzing, and generated fixtures.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## Shared quality gates

- Make state transitions explicit and idempotent where retries or duplicate events are possible.
- Keep secrets and sensitive payloads out of logs, client bundles, and analytics.
- Provide accessible, localized interfaces and graceful behavior under degraded connectivity.
- Use sandbox/fake integrations for tests; do not trigger real charges, shipments, or unsolicited messages.
- Require explicit authorization for production changes and external publication.
