# Plugin SDK and Extensibility Platform Engineering

Inspect the real workload, supported platforms, data ownership, security boundaries, and user impact before choosing tools. Prefer measured, reversible engineering over assumptions.

## /plugin-platform-architecture

**Goal:** Plugin platform architecture.

Host/plugin boundaries, lifecycle, discovery, and capability contracts.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-sdk-and-developer-contracts

**Goal:** Plugin SDK and developer contracts.

Stable APIs, typed interfaces, versioning, examples, and compatibility guarantees.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-permissions-and-capability-model

**Goal:** Plugin permissions and capability model.

Explicit grants, scopes, user consent, revocation, and audit.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-sandbox-and-isolation

**Goal:** Plugin sandbox and isolation.

Process boundaries, WASM/runtime sandboxing, resource quotas, and escape resistance.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-signing-and-trust-verification

**Goal:** Plugin signing and trust verification.

Publisher identity, signed manifests, integrity checks, and revocation.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-marketplace-and-discovery

**Goal:** Plugin marketplace and discovery.

Metadata, search, trust signals, review, moderation, and update channels.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-install-update-and-removal-lifecycle

**Goal:** Plugin install, update, and removal lifecycle.

Atomic updates, dependency resolution, rollback, data retention, and uninstall.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-versioning-and-host-compatibility

**Goal:** Plugin versioning and host compatibility.

SemVer policy, API ranges, capability negotiation, and migration.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-resource-and-performance-governance

**Goal:** Plugin resource and performance governance.

CPU/memory quotas, startup cost, rate limits, and noisy-neighbor control.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-observability-and-failure-containment

**Goal:** Plugin observability and failure containment.

Crash isolation, health checks, diagnostics, disablement, and user recovery.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-data-boundaries-and-privacy

**Goal:** Plugin data boundaries and privacy.

Data minimization, tenant isolation, secret access, and external egress.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-review-and-supply-chain-security

**Goal:** Plugin review and supply-chain security.

Static analysis, dependency scanning, provenance, malware review, and policy.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /plugin-sample-apps-and-extension-documentation

**Goal:** Plugin sample apps and extension documentation.

Starter templates, test harnesses, API reference, and publication checklist.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## Shared quality gates

- Preserve correctness, user data, and platform compatibility.
- Measure before and after changes using representative workloads and devices.
- Apply least privilege, provenance checks, privacy minimization, and clear lifecycle ownership.
- Test interruption, rollback, version skew, and partial failure.
- Require explicit approval for production, destructive, signing-key, or externally visible actions.
