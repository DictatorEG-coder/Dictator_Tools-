# Identity, Access, and Account Security Engineering

Inspect target hardware, protocols, providers, data formats, and constraints before implementation. Use standards and maintained platform APIs; record exact versions and licensing boundaries.

## /identity-system-architecture

**Goal:** Identity system architecture.

Identity lifecycle, federation, trust domains, account linking, and architecture boundaries.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /oauth2-oidc-and-federation

**Goal:** OAuth 2.0, OIDC, and federation.

Authorization code with PKCE, scopes, claims, issuer validation, and token audience.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /passkeys-and-passwordless-authentication

**Goal:** Passkeys and passwordless authentication.

WebAuthn/FIDO2 concepts, credential lifecycle, recovery, and device portability.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /multi-factor-authentication-and-step-up

**Goal:** Multi-factor authentication and step-up.

Factor assurance, phishing resistance, risk-based prompts, and recovery safeguards.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /account-recovery-and-takeover-defense

**Goal:** Account recovery and takeover defense.

Recovery channels, abuse throttling, notifications, session revocation, and support controls.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /role-and-attribute-based-access-control

**Goal:** Role and attribute-based access control.

RBAC/ABAC policy modeling, role hierarchy, attributes, and least privilege.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /policy-engine-and-permission-evaluation

**Goal:** Policy engine and permission evaluation.

Central policy decisions, contextual authorization, caching, and auditability.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /service-to-service-identity

**Goal:** Service-to-service identity.

Workload identity, mutual TLS, short-lived credentials, and rotation.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /session-lifecycle-and-device-management

**Goal:** Session lifecycle and device management.

Session inventory, device revocation, expiry, refresh rotation, and anomaly handling.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /multi-tenant-identity-isolation

**Goal:** Multi-tenant identity isolation.

Tenant context, membership, cross-tenant access prevention, and organization lifecycle.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /identity-audit-and-compliance-evidence

**Goal:** Identity audit and compliance evidence.

Authentication events, permission changes, audit trails, retention, and export.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /account-security-ux-and-risk-signals

**Goal:** Account security UX and risk signals.

Clear security notices, suspicious activity flows, step-up UX, and user controls.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /identity-provider-migration-and-compatibility

**Goal:** Identity provider migration and compatibility.

Subject mapping, credential migration, federation cutover, rollback, and session invalidation.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## Shared quality gates

- Preserve data integrity and user control across failure, migration, and recovery.
- Apply least privilege, secure defaults, and privacy minimization.
- Test realistic devices, networks, formats, and lifecycle events—not only happy paths.
- Keep provider terms, data licenses, and runtime dependencies explicit.
- Require approval for destructive, production, or externally visible operations.
