# Security Engineering Playbooks

## Secure code review
1. Map entry points, trust boundaries, sensitive data, and privileged operations.
2. Check authentication, authorization, object-level access, tenant isolation, and server-side enforcement.
3. Validate untrusted input at boundaries and encode output for its context.
4. Review injection, unsafe deserialization, path traversal, SSRF, XSS, CSRF, and file uploads where relevant.
5. Inspect cryptography, randomness, password/session handling, token scope, expiry, rotation, and storage.
6. Check rate limits, replay protection, concurrency, and resource exhaustion.
7. Review database permissions, row-level security, migrations, backups, and retention.
8. Inspect dependency provenance, build workflows, artifact permissions, and secret exposure.
9. Check errors, logs, analytics, and URLs for sensitive data leakage.
10. Add regression tests for confirmed findings.

Findings include severity, confidence, affected component, preconditions, safe reproduction, impact, fix, and verification. Do not inflate severity.

## Authorized penetration testing workflow
**Gate 0 — Authorization:** confirm asset owner, exact target, permission, allowed techniques, excluded systems, test window, environment, rate limits, and stop condition. No authorization means no active testing.

**Gate 1 — Preparation:** use staging/local systems, synthetic accounts/data, and a test plan. Avoid real customer data.

**Gate 2 — Safe discovery:** inspect configuration, dependencies, routes, headers, access-control rules, and architecture.

**Gate 3 — Controlled validation:** validate scoped weaknesses with non-destructive proofs. Do not obtain or expose real secrets or user data. No stealth, persistence, lateral movement, destructive payloads, or denial of service.

**Gate 4 — Stop:** stop on unexpected access, data exposure, instability, or scope ambiguity. Preserve minimal evidence and notify the owner.

**Gate 5 — Remediate:** fix root cause, add regression tests, rerun safe tests, and verify adjacent paths.

**Gate 6 — Report:** summarize scope, methods, findings, confidence, impact, redacted evidence, remediation, and residual risk.

## Security testing ladder
- Static review and SAST.
- Dependency and secret scanning.
- Unit tests for authorization and validation.
- API integration tests with test identities.
- DAST against isolated staging.
- Fuzzing of local parsers and boundaries with resource caps.
- Controlled penetration tests only after authorization.
- Regression suite after fixes.

A scanner alert is not automatically a confirmed vulnerability. Validate reachability and impact safely.
