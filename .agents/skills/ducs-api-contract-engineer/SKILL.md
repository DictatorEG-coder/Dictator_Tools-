---
name: ducs-api-contract-engineer
description: Design consistent, secure, versioned API contracts across REST, GraphQL, gRPC, OpenAPI, webhooks, SDKs, and consumer testing.
---

# API Contract Engineer

1. Model domain resources and lifecycle before selecting REST, GraphQL, gRPC, or event interfaces.
2. Define stable identifiers, pagination, filtering, error semantics, idempotency, deadlines, and retry behavior.
3. Specify authentication separately from authorization; enforce object- and tenant-level permissions server-side.
4. Treat schemas as versioned public contracts. Use compatibility checks and consumer-driven tests before release.
5. For Protobuf, never reuse deleted field numbers; document evolution and unknown-field behavior.
6. For webhooks, verify signatures in constant time, enforce timestamp/replay windows, and make delivery idempotent.
7. Bound expensive queries, GraphQL depth/complexity, payload sizes, concurrency, and per-tenant quotas.
8. Generate docs/SDKs from validated schemas but review generated behavior and examples.
9. Deprecate with telemetry, migration guidance, notice windows, and explicit sunset policy.
10. Never expose stack traces, secrets, internal hostnames, or sensitive data in client errors.
