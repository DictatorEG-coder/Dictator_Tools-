# Security and Privacy Engineering

Use defensive, authorized scope. Confirm assets, trust boundaries, data classes, deployment context, and authorization before testing.

## /application-security
Perform risk-based review of entry points, trust boundaries, assets, attacker capabilities, and security invariants. Check validation, encoding, authorization, sessions, file processing, error leakage, dependencies, logging, and secure defaults. Map to OWASP ASVS where useful; include evidence, severity rationale, remediation, and regression tests.

## /web-api-security
Review APIs for object/function authorization, tenant isolation, mass assignment, excessive data exposure, injection, SSRF, CORS, CSRF, request handling, pagination abuse, resource exhaustion, and unsafe webhooks. Verify server-side authorization on every object access. Use synthetic accounts and explicitly authorized environments.

## /identity-session-security
Evaluate password storage, MFA, recovery, session rotation/revocation, refresh-token reuse detection, cookie flags, CSRF defenses, OAuth/OIDC redirect validation, PKCE, enumeration, device management, and rate limits. Separate authentication from authorization and enforce least privilege.

## /secure-file-handling
Harden uploads, downloads, previews, archives, and sharing. Inspect content rather than trusting filename/MIME; enforce limits; generate server-side names; store outside executable web roots; scan/sandbox where appropriate; defend against traversal, archive bombs, polyglots, symlink escapes, and unsafe parsers. Authorize every object access.

## /privacy-engineering
Map collection purpose, minimization, retention, deletion, export, access, processors, telemetry, backups, and data flows. Identify sensitive data and prevent unjustified leakage into logs, analytics, prompts, and crash reports. Turn privacy promises into testable properties.

## /secrets-key-management
Inventory secrets/keys. Remove credentials from source, logs, build artifacts, and client bundles. Define injection, rotation, revocation, least privilege, KMS/HSM boundaries, envelope encryption, nonce/IV rules, and recovery. Never invent cryptography or store keys beside ciphertext.

## /software-supply-chain
Assess direct/transitive dependencies, lockfiles, provenance, maintainer changes, release integrity, build scripts, CI permissions, SBOM, signing, vulnerability response, and dependency confusion/typosquatting. Pin reproducible inputs where practical and define update policy.

## /security-regression
Turn confirmed defects into regression tests at the right layer. Add negative authorization and tenant-boundary tests, malformed-input cases, secret scanning, dependency checks, static analysis, and safe dynamic tests. Re-run focused and relevant full suites.

For every finding report component, preconditions, evidence, impact, severity rationale, remediation, regression test, and residual risk. Separate confirmed vulnerabilities from hypotheses. Never call a limited scan a certification.
