# Security, Testing & Reliability Commands

## /security-audit
**Use when:** reviewing application security.

```text
Perform a threat-informed security review of [AUTHORIZED SCOPE].
Inspect authentication, authorization, validation, secrets,
sessions, dependencies, file handling, APIs, data exposure,
logging, and trust boundaries. Prioritize by severity and exploitability.
Confirm findings manually and provide remediation and retest steps.
Do not perform active tests against systems without authorization.
```

## /threat-model
**Use when:** identifying attack paths before implementation.

```text
Create a threat model for [SYSTEM].
Identify assets, actors, trust boundaries, entry points,
data flows, abuse cases, and impacts. Use STRIDE where useful.
Recommend mitigations and residual-risk owners.
```

## /encryption
**Use when:** protecting sensitive data and communication.

```text
Review cryptographic requirements for [DATA/FLOW].
Use established, maintained cryptographic libraries and protocols.
Evaluate authenticated encryption, key generation, storage,
rotation, transport security, backup, and recovery.
Never invent cryptographic algorithms or hard-code keys.
```

## /auth
**Use when:** implementing identity and access control.

```text
Design authentication and authorization for [PRODUCT].
Evaluate password hashing, sessions, token lifetimes,
refresh/revocation, MFA, recovery, brute-force defenses,
role/permission models, and server-side enforcement.
Do not store plaintext passwords or trust client-side roles.
```

## /privacy
**Use when:** reviewing personal-data handling.

```text
Perform a privacy review of [FEATURE].
Map data collected, purpose, legal/consent basis where applicable,
access, sharing, retention, deletion, backups, telemetry,
and third-party processors. Minimize collection and document gaps.
```

## /dependency-audit
**Use when:** reviewing packages and supply-chain exposure.

```text
Audit direct and transitive dependencies for [PROJECT].
Check known vulnerabilities, maintenance, provenance,
license compatibility, integrity, and update risk.
Recommend compatible fixes and verify lockfile/build changes.
Do not blindly upgrade major versions.
```

## /test-all
**Use when:** verifying a milestone or release candidate.

```text
Run the available verification suite for [SCOPE].
Cover acceptance criteria, unit, integration, end-to-end,
regression, security, accessibility, and performance checks
where relevant. Report PASS, FAIL, BLOCKED, and NOT TESTED.
Include commands, evidence, environment, and limitations.
```

## /unit-test
**Use when:** testing isolated logic.

```text
Create focused unit tests for [MODULE].
Cover normal behavior, boundaries, invalid inputs,
exceptions, and important invariants. Keep tests deterministic
and avoid coupling them to private implementation details.
```

## /integration-test
**Use when:** verifying connected components.

```text
Test integration boundaries among [COMPONENTS].
Verify contracts, persistence, transactions, auth propagation,
timeouts, retries, partial failure, and cleanup.
Use isolated test dependencies and representative fixtures.
```

## /e2e
**Use when:** verifying complete user journeys.

```text
Create end-to-end tests for [CRITICAL USER JOURNEYS].
Exercise the UI/API through realistic workflows.
Verify final persisted outcomes, permissions, errors,
recovery, and accessibility-critical interactions.
Keep test data isolated and repeatable.
```

## /stress-test
**Use when:** understanding capacity and failure limits.

```text
Plan controlled load and stress testing for [AUTHORIZED TEST ENVIRONMENT].
Define workload, concurrency, ramp-up, duration, data volume,
and stop conditions. Measure throughput, latency percentiles,
errors, saturation, resource usage, and recovery.
Do not overload production or third-party systems.
```

## /debug
**Use when:** fixing a reproducible defect.

```text
Investigate [BUG].
Reproduce it, gather logs and evidence, isolate the root cause,
identify the smallest safe correction, implement the fix,
and run focused regression tests. Explain why the fix addresses
the cause rather than masking the symptom.
```

## /code-review
**Use when:** independently reviewing changes.

```text
Review [DIFF/FEATURE] as an independent senior engineer.
Prioritize correctness, security, data integrity, race conditions,
performance, compatibility, maintainability, and missing tests.
Report actionable findings with file and line references.
Do not report style preferences as defects.
```
