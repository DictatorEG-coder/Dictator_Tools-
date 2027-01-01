# API Design, Contracts, and Governance Engineering

Inspect the actual platform, versions, lifecycle, trust boundaries, licensing, and operational requirements before selecting tools. These prompts are engineering guides, not a substitute for platform policy or legal review.

## /api-resource-and-domain-modeling

**Goal:** API resource and domain modeling.

Resource boundaries, domain semantics, identifiers, relationships, and lifecycle.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /rest-api-design-and-consistency

**Goal:** REST API design and consistency.

HTTP semantics, status codes, pagination, filtering, idempotency, and error contracts.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /graphql-schema-and-resolver-engineering

**Goal:** GraphQL schema and resolver engineering.

Schema evolution, resolver isolation, N+1 prevention, authorization, and query limits.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /grpc-and-protobuf-contract-design

**Goal:** gRPC and Protobuf contract design.

Message evolution, field numbering, compatibility, deadlines, and streaming semantics.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /openapi-and-api-description-governance

**Goal:** OpenAPI and API description governance.

Schema-first workflows, examples, validation, generated clients, and drift detection.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /api-versioning-and-deprecation-policy

**Goal:** API versioning and deprecation policy.

Compatibility windows, sunset notices, migration guides, and consumer telemetry.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /api-authentication-and-authorization-design

**Goal:** API authentication and authorization design.

OAuth/OIDC, API keys, service identity, scopes, object-level checks, and tenant boundaries.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /api-rate-limits-and-quota-contracts

**Goal:** API rate limits and quota contracts.

Fair use, burst limits, retry hints, cost-based quotas, and abuse protection.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /api-error-model-and-problem-details

**Goal:** API error model and problem details.

Stable error codes, machine-readable details, correlation IDs, and safe messages.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /api-pagination-filtering-and-sorting

**Goal:** API pagination, filtering, and sorting.

Cursor semantics, stable ordering, bounded queries, and index-aware filters.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /webhook-delivery-and-signature-validation

**Goal:** Webhook delivery and signature validation.

HMAC verification, timestamp tolerance, replay prevention, retries, and event IDs.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /api-consumer-driven-contract-testing

**Goal:** API consumer-driven contract testing.

Consumer expectations, provider verification, schema drift, and release gates.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /api-documentation-and-developer-experience

**Goal:** API documentation and developer experience.

Quickstarts, SDK examples, sandboxing, changelogs, and supportability.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## Shared quality gates

- Use least privilege and explicit user consent for OS integration and data collection.
- Keep schemas, manifests, artifacts, and update paths verifiable and versioned.
- Test interruption, rollback, compatibility, and partial failure—not only successful installation or requests.
- Separate runtime licenses, plugins, assets, patents, hosted services, and distribution terms.
- Require explicit approval for destructive, production, signing-key, or externally visible operations.
