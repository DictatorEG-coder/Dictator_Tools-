# Defensive Security and Assurance Engineering

These commands are implementation briefs. Inspect the target stack and constraints before selecting libraries or techniques. Do not copy source code or assets from reference projects without checking their exact licenses.

## /secure-architecture-and-trust-boundaries

**Goal:** Secure architecture and trust boundaries.

Assets, actors, boundaries, data flows, abuse cases, and least-privilege design.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /application-threat-modeling

**Goal:** Application threat modeling.

STRIDE-style analysis, attack surfaces, mitigations, residual risk, and review cadence.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /secure-code-audit-and-remediation

**Goal:** Secure code audit and remediation.

Evidence-led source review, exploitability triage, safe fixes, regression tests, and disclosure.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /fuzzing-and-property-based-assurance

**Goal:** Fuzzing and property-based assurance.

Harness design, corpus quality, invariants, sanitizers, minimization, and bounded execution.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /authentication-session-and-recovery-security

**Goal:** Authentication, session, and recovery security.

Credential lifecycle, MFA, session rotation, recovery abuse, device binding, and secure cookies.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /authorization-and-tenant-isolation

**Goal:** Authorization and tenant isolation.

Server-side policy, object ownership, IDOR prevention, role matrices, and cross-tenant tests.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /api-security-and-abuse-resistance

**Goal:** API security and abuse resistance.

Input validation, rate limits, quotas, replay defense, schema validation, and safe errors.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /cryptographic-implementation-review

**Goal:** Cryptographic implementation review.

Standard primitives, key lifecycle, nonce discipline, TLS validation, and avoiding custom crypto.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /software-supply-chain-assurance

**Goal:** Software supply-chain assurance.

Dependency provenance, SBOM, signatures, lockfiles, build isolation, and vulnerability response.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /sandbox-and-runtime-hardening

**Goal:** Sandbox and runtime hardening.

Privilege separation, filesystem/network boundaries, process limits, secrets, and escape resistance.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /privacy-engineering-and-data-minimization

**Goal:** Privacy engineering and data minimization.

Purpose limitation, minimization, retention, deletion, consent, telemetry, and privacy threat review.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /incident-response-and-forensic-readiness

**Goal:** Incident response and forensic readiness.

Triage, containment, evidence integrity, recovery, communication, and post-incident learning.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /secure-release-and-configuration-assurance

**Goal:** Secure release and configuration assurance.

Secure defaults, signing, secrets scanning, provenance, rollback, and release gate evidence.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## Shared engineering gates

- Pin versions and record platform, hardware, runtime, and dependency assumptions.
- Treat external data, model output, plugins, automation targets, and downloaded assets as untrusted.
- Preserve user data and existing behavior; make destructive or production-facing actions require explicit approval.
- Prefer measured evidence over visual plausibility, benchmark claims, or repository popularity.
- Include failure modes, cancellation, resource limits, and recovery behavior in the design.
- Distinguish documentation, static checks, unit tests, integration tests, hardware tests, and production validation.
