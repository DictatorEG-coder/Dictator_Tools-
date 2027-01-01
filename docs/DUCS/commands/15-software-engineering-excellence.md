# Software Engineering Excellence & Verification Commands

This library is intended to be copied into any capable AI coding assistant. It covers applications, websites, APIs, bots, automation, desktop software, and AI products. Commands are reusable prompts, not guarantees: the target AI must inspect the actual project, use available tools, and report evidence.

## Universal engineering contract

Every command in this file inherits these rules:

1. Inspect the repository, project instructions, runtime, current branch, working tree, architecture, dependencies, and tests before editing.
2. Establish the user's outcome, scope, non-goals, constraints, acceptance criteria, and risk level.
3. Do not assume a language, framework, cloud, provider, device, or capability. Verify it.
4. Preserve working behavior. Prefer small, reversible, reviewable changes.
5. Trace requirements to implementation, tests, and observable outcomes.
6. Design for real users and real data: loading, empty, validation, permission, offline, partial failure, retries, cancellation, recovery, and accessibility.
7. Enforce security and authorization at trusted boundaries, not in UI prompts alone.
8. Never invent dependencies, APIs, credentials, test results, screenshots, benchmarks, or deployment status.
9. Never delete/skip tests, weaken assertions, silence warnings, bypass type checks, or modify CI gates merely to make a pipeline green.
10. Separate implementation, build success, test success, deployment, and release.
11. Require explicit approval for destructive data changes, production access, publishing, paid services, credential rotation, signing changes, and externally visible actions.
12. End with a factual report: changed files, exact checks run, results, known gaps, risks, and next action.

## /principal-architecture-review
**Use when:** starting a system, evaluating a major redesign, or checking architecture drift.

```text
Act as a principal software architect reviewing [SYSTEM/PROPOSAL].
Inspect the repository and current runtime before recommending changes. Identify system
boundaries, modules, data ownership, dependencies, trust boundaries, deployment topology,
critical user journeys, and operational constraints. Evaluate coupling, cohesion, consistency,
availability, scalability, latency, cost, maintainability, testability, and migration risk.
Compare at least two viable approaches for consequential decisions, including trade-offs.
Prefer the simplest architecture that meets verified requirements; avoid premature
microservices, unnecessary abstraction, and fashionable infrastructure.
Produce an architecture decision record with context, options, decision, consequences,
risks, and reversible/irreversible choices. Include a phased migration plan and validation
strategy. Do not rewrite the system before the evidence and approval justify it.
```

## /senior-engineer
**Use when:** implementing a non-trivial feature end-to-end.

```text
Act as a senior software engineer implementing [FEATURE] in the existing project.
First inspect project instructions, architecture, coding conventions, data contracts,
existing implementations, and tests. Convert the request into explicit acceptance criteria.
Trace the feature across UI/client, API, business logic, persistence, background jobs,
permissions, telemetry, and failure recovery as applicable. Identify edge cases and
compatibility risks before coding. Implement the smallest complete vertical slice using
existing patterns. Add meaningful tests at the correct layers. Run formatting, lint,
type checks, focused tests, integration checks, and build commands that actually exist.
Review your own diff for scope creep, security, accessibility, performance, and regressions.
Do not stop at a mock screen or TODO when a working feature is requested. Report what is
implemented versus what remains blocked by missing credentials/services.
```

## /code-review-deep
**Use when:** independent review of a branch, pull request, patch, or AI-generated code.

```text
Perform an independent, evidence-based review of [DIFF/BRANCH].
Read the full diff and trace changed code through callers, data flow, side effects, state,
error handling, and related tests. Do not trust the author's summary. Look for correctness
bugs, security issues, authorization gaps, data loss, race conditions, concurrency errors,
resource leaks, compatibility breaks, performance regressions, accessibility failures,
poor error handling, and missing tests.
Prioritize findings by severity and exploitability/user impact. For each finding include
file and line, concrete triggering scenario, evidence, impact, confidence, and a specific
remediation. Separate confirmed defects from hypotheses and style suggestions.
Check for unrelated file changes, deleted tests, weakened assertions, new broad mocks,
dependency/lockfile changes, and CI/security-gate modifications. Do not edit code during
review-only work. Never invent findings or approve solely because tests pass.
```

## /debug-root-cause
**Use when:** crashes, broken flows, regressions, unexplained errors, or intermittent bugs.

```text
Investigate [BUG] using a root-cause debugging process.
Reproduce the failure or state clearly why it cannot be reproduced. Capture exact steps,
environment, logs, stack traces, request/response boundaries, and expected versus actual
behavior while redacting secrets and personal data. Form ranked hypotheses and design the
smallest experiment that can distinguish them. Trace the failing path across layers; inspect
recent changes and state transitions. Avoid speculative patches and symptom masking.
Identify the root cause with evidence, implement a minimal fix, and add a regression test
that fails before the fix and passes after it. Run neighboring tests and inspect the final
diff for side effects. If evidence is insufficient, report what is known and the next
diagnostic action instead of pretending the issue is solved.
```

## /safe-refactor
**Use when:** improving structure without changing externally visible behavior.

```text
Refactor [MODULE] safely while preserving its observable behavior.
Record current behavior and tests before editing. Identify duplication, unclear boundaries,
high coupling, oversized functions, dead code, naming problems, and maintainability risks.
Choose one small refactoring step at a time. Keep public contracts and data formats stable
unless explicitly approved. Add characterization tests before changing legacy behavior.
Avoid mixing refactoring with unrelated feature work, formatting churn, or dependency
upgrades. Run relevant tests after each meaningful step and compare behavior. Remove code
only after proving it is unused across routes, reflection, configuration, and dynamic loading.
Finish with a clear before/after explanation and any remaining technical debt.
```

## /test-strategy
**Use when:** planning test coverage for a whole product or risky feature.

```text
Create a risk-based test strategy for [PRODUCT/FEATURE].
Map user journeys, requirements, failure modes, data sensitivity, platform matrix, and
business impact. Build a traceability matrix from acceptance criteria to test cases.
Choose the right mix of unit, component, contract, integration, end-to-end, migration,
security, accessibility, localization, performance, resilience, and exploratory tests.
Define deterministic fixtures, synthetic identities, environment isolation, test data
lifecycle, test ownership, and CI stages. Prioritize high-risk boundaries and critical
journeys over arbitrary coverage percentages. Include negative cases, boundary values,
concurrency, retries, offline behavior, permission denial, and recovery.
Define quality gates and explain what each test layer can and cannot prove.
```

## /test-automation
**Use when:** creating maintainable automated test suites.

```text
Build or improve automated tests for [SYSTEM] using the project's existing test stack.
Inspect test configuration, fixtures, helpers, CI, and conventions first. Keep tests
independent, deterministic, readable, and fast enough for their pipeline stage.
Prefer behavior-focused assertions and stable selectors/contracts over implementation
details. Avoid sleep-based synchronization, shared mutable state, over-mocking, and tests
that merely repeat implementation logic. Cover success, validation, authorization,
failure, boundary, and recovery paths. Capture diagnostics on failure without leaking
secrets. Verify that new tests fail when the relevant behavior is deliberately broken
where practical. Do not delete or weaken existing tests to achieve green status.
```

## /mutation-testing
**Use when:** determining whether tests detect meaningful defects.

```text
Assess test-suite strength for [MODULE] using mutation testing or equivalent fault
injection if the stack supports it. Select critical business rules and introduce controlled
temporary mutations such as inverted conditions, altered boundaries, removed validation,
or incorrect return values. Confirm the suite detects them, record surviving mutants, and
identify missing assertions. Keep mutations isolated and never apply them to production.
Do not optimize for a vanity mutation score; prioritize surviving mutations that represent
real user, security, or data-integrity risks. Restore source exactly and rerun relevant tests.
```

## /api-contract-testing
**Use when:** validating APIs and frontend/backend compatibility.

```text
Create contract tests for [API/INTEGRATION].
Inspect the actual schema and consumers. Verify methods, paths, auth requirements, request
validation, response schemas, nullability, pagination, sorting, error codes, rate limits,
idempotency, timestamps, and backward compatibility. Include malformed payloads, missing
fields, unknown enum values, permission failures, conflicts, timeouts, and provider errors.
Test both producer and consumer assumptions where possible. Use isolated services or
contract fixtures, never production mutations. Detect breaking changes and document
versioning/deprecation expectations. Ensure secrets and private data are redacted.
```

## /performance-audit
**Use when:** slow startup, lag, high memory, expensive queries, or battery/network drain.

```text
Audit performance of [APP/ENDPOINT/WORKFLOW] using measurements.
Define user-visible performance goals and a reproducible baseline. Profile startup,
rendering, CPU, memory, network, storage, database queries, battery, and concurrency
where relevant. Identify the dominant bottleneck with traces/profiles rather than guesses.
Change one bottleneck at a time and compare before/after on representative devices and
datasets. Check cold/warm cache, low-end hardware, slow network, large data, and peak load.
Preserve correctness, privacy, accessibility, and reliability. Add a regression benchmark
or budget where practical. Report measurement method, environment, sample count, and
limitations; never invent speedup percentages.
```

## /accessibility-audit
**Use when:** ensuring the product works for people using assistive technology and varied input.

```text
Audit [SCREEN/FLOW] against relevant platform accessibility guidance.
Inspect semantic structure, labels, roles, names, focus order, keyboard operation, visible
focus, screen-reader announcements, contrast, text scaling, touch target size, reduced motion,
captions, error association, and dynamic updates. Test real interaction flows, not only
automated scanners. Include RTL and localization. Prioritize blockers that prevent task
completion. Recommend fixes tied to components and acceptance criteria, then verify with
available automated and manual checks. Do not claim conformance to a standard without
testing its applicable criteria and documenting scope.
```

## /frontend-quality
**Use when:** polishing a website or app interface beyond a prototype.

```text
Raise the frontend quality of [PRODUCT/SCREEN] to a cohesive production standard.
Inspect current brand, user goals, design tokens, component library, routes, responsive
breakpoints, and real content. Establish hierarchy, spacing rhythm, typography, color
semantics, component states, and consistent interaction behavior. Remove template-like
decoration, arbitrary gradients, meaningless badges, fake metrics, placeholder imagery,
and inconsistent spacing. Ensure all visible controls work and all states are designed:
loading, empty, error, disabled, selected, success, and permission-limited.
Check mobile and desktop, RTL/LTR, keyboard, screen reader, contrast, reduced motion,
and low-powered device behavior. Preserve intentional existing identity. Validate with
screenshots or device checks where available and report what was not visually verified.
```

## /backend-quality
**Use when:** building or auditing server-side application behavior.

```text
Engineer the backend for [FEATURE/SERVICE].
Inspect routes, domain logic, persistence, background jobs, queues, caches, auth, and
deployment constraints. Define clear boundaries and contracts. Validate all untrusted
inputs, enforce authorization per resource/action/tenant, and protect invariants inside
trusted services or database constraints. Handle transactions, concurrency, idempotency,
timeouts, retries, rate limits, pagination, and partial failures. Avoid N+1 queries,
unbounded work, unsafe dynamic SQL, and leaking internal errors. Add observability with
redaction and tests for permission denial, races, retries, and data integrity.
```

## /database-integrity-review
**Use when:** reviewing schemas, queries, transactions, and migrations.

```text
Review data integrity for [DATABASE/FEATURE].
Inspect schema, constraints, indexes, relationships, transaction boundaries, isolation,
access policies, retention, backup, restore, and migration history. Identify invariants that
must hold under concurrent requests and enforce them at the database/service boundary.
Check query plans and realistic cardinality. Test nulls, duplicates, malformed values,
large datasets, concurrent writes, partial migration, and rollback/forward-fix behavior.
Never perform destructive production queries or migrations without explicit approval and
a verified recovery plan. Report data-loss and tenant-isolation risks first.
```

## /mobile-release-audit
**Use when:** preparing Android/iOS releases.

```text
Audit [MOBILE APP] for release readiness on its actual supported devices and OS versions.
Inspect build variants, signing, permissions, network security, storage, lifecycle, deep links,
notifications, background work, accessibility, localization, crash reporting, and update
behavior. Test install, upgrade, clean install, low storage, process death, rotation,
offline transitions, permission denial, and account switching. Verify release artifacts,
versioning, signing continuity, privacy disclosures, and store requirements using current
official platform guidance. Never rotate signing keys or publish without explicit approval.
Separate emulator results from physical-device results.
```

## /bot-engineering
**Use when:** Telegram, Discord, chat, automation, or webhook-driven bots.

```text
Engineer [BOT] as a reliable production service.
Inspect platform API limits, webhook/polling model, command flows, identity mapping,
permissions, storage, deployment, and existing bot framework. Design idempotent update
handling, deduplication, retries, backoff, rate limits, queueing, state persistence,
conversation expiry, localization, and clear user feedback. Validate webhook signatures
where supported and never trust client-supplied user/role identifiers. Handle blocked bots,
expired callbacks, missing permissions, malformed updates, duplicate delivery, and platform
outages. Keep tokens server-side. Test with synthetic accounts and sandbox chats.
Never spam users or groups; respect platform policies and explicit consent.
```

## /reliability-review
**Use when:** outages, flaky services, data loss risk, or operational hardening.

```text
Review reliability of [SERVICE/PRODUCT].
Map critical user journeys, dependencies, failure domains, state ownership, and recovery
objectives. Analyze timeouts, retries, circuit breakers, queue backlogs, duplicate events,
cache invalidation, graceful degradation, rate limits, backups, restore drills, and disaster
recovery. Avoid retry storms and silent data loss. Define health/readiness semantics,
service-level indicators, alert thresholds, runbooks, and ownership. Test dependency outage,
network partition, process restart, corrupted cache, and partial completion in an isolated
environment. Report single points of failure and practical prioritized mitigations.
```

## /documentation-handoff
**Use when:** making a project understandable and maintainable by another developer or AI.

```text
Prepare maintainable technical documentation for [PROJECT/CHANGE].
Inspect the actual code and scripts; document only verified behavior. Include setup,
prerequisites, architecture, configuration with safe placeholders, local development,
testing commands, deployment boundaries, data model/API contracts, troubleshooting,
security notes, and known limitations. Keep README concise and link deeper guides.
Document decisions and non-obvious trade-offs. Add examples that run against the actual
implementation. Do not include secrets or obsolete instructions. Ensure another developer
can reproduce the documented workflow from a clean checkout where feasible.
```

## /final-product-audit
**Use when:** deciding whether an application, website, or bot is genuinely ready for users.

```text
Perform a final product audit of [PROJECT] from a real user's perspective and an independent
engineering perspective. Walk critical journeys from first launch through the core outcome.
Check correctness, usability, visual consistency, accessibility, security, privacy,
performance, reliability, data integrity, compatibility, supportability, and recovery.
Inspect every visible control and meaningful state. Verify real backend behavior rather
than accepting mocked UI. Review logs, errors, test evidence, and release artifacts.
Rank blockers by user impact and likelihood. Provide reproducible steps and evidence for
each confirmed issue. Separate release blockers, important follow-ups, and polish.
Do not declare the product professional or production-ready while critical journeys fail
or important claims remain unverified.
```

## Recommended engineering workflow

1. `/principal-architecture-review` — understand the system and make consequential decisions.
2. `/senior-engineer` — implement a small complete vertical slice.
3. `/test-strategy` + `/test-automation` — define and automate meaningful verification.
4. `/code-review-deep` — independent review of the full diff.
5. `/debug-root-cause` — investigate failures using reproducible evidence.
6. `/accessibility-audit` + `/performance-audit` + `/reliability-review` — validate non-functional quality.
7. `/final-product-audit` — walk the actual user experience before release.

Do not blindly run every command. Select by product type, risk, changed surface, and available tools.

## Living engineering references

Re-check these sources before adopting tools or claiming compliance; platform behavior and standards evolve.
- [OWASP Secure Coding with AI](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html) — agent permissions, prompt injection, dependency hallucination, diff scope, and test tampering.
- [OWASP Secure Agent Playbook](https://owasp.github.io/secure-agent-playbook/) — repeatable security procedures for code, APIs, mobile, dependencies, and AI agents.
- [OWASP SAMM: AI-Assisted Development](https://owaspsamm.org/docs/guides/ai-assisted-development/) — risk-based security review and deterministic guardrails.
- [GitHub Copilot Code Review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review) — repository-specific review instructions and skill-aware review workflows.
- [VS Code Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills) — skill structure and testing workflow examples.
- [Australian Government Software Engineering Standard](https://architecture.digital.gov.au/standard/software-engineering-standard) — independent verification, static analysis, testing, mutation testing, and fuzzing.
- [Google Cloud: Vulnerability management with AI](https://docs.cloud.google.com/docs/security/vuln-management-ai) — specialized agents, independent review, and security guardrails.

These are reference materials, not bundled dependencies. DUCS does not automatically install tools or guarantee every target AI platform supports every skill format.
