---
name: dictator-backend-api-engineering
description: Design, implement and review secure backend services and HTTP APIs with clear contracts, authorization, validation, reliability and observability.
---

# Dictator Backend and API Engineering

Use for backend endpoints, serverless functions, webhooks, background jobs and service integrations.

## Inspect
- Identify runtime, framework, deployment target, routes, middleware, data stores, authentication and existing API conventions.
- Map trust boundaries, caller identity, sensitive data and external dependencies.
- Read API contracts and current clients before changing request or response shapes.

## Design
- Define method, path, request schema, response schema, status codes and error format.
- Validate all untrusted input at the boundary; normalize and bound sizes.
- Authenticate callers and authorize every object/action server-side.
- Make retries safe with idempotency where duplicate requests could cause damage.
- Set timeouts, bounded retries with backoff, rate limits and resource limits.
- Avoid leaking stack traces, internal IDs, secrets or personal data in errors.
- Version breaking contracts and document compatibility expectations.

## Implementation
- Keep handlers thin; separate domain logic and persistence.
- Use parameterized queries and least-privilege service credentials.
- Verify webhook signatures and replay protections when supported.
- Never trust client-supplied role, price, owner ID or permission claims without server verification.
- Keep secrets in the platform secret manager, not source or client bundles.

## Verification
Test valid, invalid, unauthorized, forbidden, duplicate, expired, oversized, timeout and dependency-failure cases. Add contract and regression tests. Report exact tests and untested deployment assumptions.
