# Project & Software Engineering Commands

Use these prompts for software repositories. Replace bracketed placeholders with verified project details.

## /analyze
**Use when:** auditing an existing repository before changes.

```text
Perform a complete technical audit of [PROJECT/REPOSITORY].
Inspect source code, directory structure, runtime, dependencies,
build configuration, database, integrations, tests, and documentation.
Identify existing, incomplete, and broken functionality; technical debt;
security risks; performance bottlenecks; and architectural concerns.
Do not modify files. Separate verified facts from assumptions.
Return prioritized findings with file paths and evidence.
```

## /reverse-engineer
**Use when:** the architecture or behavior of an unfamiliar codebase is unclear.

```text
Reverse-engineer the observable architecture of [PROJECT].
Map modules, entry points, components, data flows, APIs, storage,
dependencies, user journeys, and deployment boundaries.
Use source evidence. Mark unknowns and assumptions explicitly.
Produce a concise architecture map. Do not modify the project.
```

## /spec
**Use when:** converting an idea into testable requirements.

```text
Create a Software Requirements Specification for [PRODUCT].
Define goals, non-goals, target users, roles, user journeys,
functional and non-functional requirements, constraints,
privacy and security requirements, dependencies, and acceptance criteria.
Separate must-have, should-have, and optional requirements.
Do not implement code.
```

## /plan
**Use when:** preparing a safe implementation sequence.

```text
Create an implementation plan for [APPROVED SCOPE].
List milestones, tasks, files likely to change, dependencies,
risks, rollback considerations, and verification steps.
Identify the critical path and tasks requiring user approval.
Do not begin implementation.
```

## /architecture
**Use when:** designing module boundaries and data flow.

```text
Design an architecture for [SYSTEM] based on its verified requirements.
Define components, responsibilities, interfaces, data flow,
state management, persistence, trust boundaries, failure handling,
and deployment topology. Compare viable alternatives and trade-offs.
Avoid speculative infrastructure and unnecessary complexity.
```

## /build
**Use when:** implementing an approved plan.

```text
Implement [APPROVED TASK] in the existing project.
Inspect local instructions and relevant code first.
Make the smallest maintainable change, preserve existing behavior,
validate inputs, handle errors, and add or update focused tests.
Run relevant checks available in this environment.
Report changed files, exact checks run, results, and blockers.
Do not claim unrun checks passed.
```

## /continue
**Use when:** resuming work across sessions.

```text
Read PROJECT_STATE.md and the repository's local agent instructions.
Inspect the current branch and relevant files.
Identify the last verified checkpoint, unfinished approved tasks,
and blockers. Resume from the next safe task without repeating
completed work. Update PROJECT_STATE.md with verified progress.
```

## /status
**Use when:** requesting an honest progress snapshot.

```text
Report the current project state.
Classify each major feature as VERIFIED, IMPLEMENTED-UNVERIFIED,
IN PROGRESS, BLOCKED, or NOT STARTED.
Include the current milestone, recent changes, test evidence,
known risks, and the next approved action.
Do not estimate completion from code volume.
```

## /refactor
**Use when:** improving structure without changing intended behavior.

```text
Refactor [MODULE] while preserving its public behavior and contracts.
Improve cohesion, separation of concerns, naming, reuse, and testability.
Avoid unrelated changes and new dependencies.
Add or update regression tests and compare behavior before and after.
Explain any unavoidable compatibility changes.
```

## /migration
**Use when:** moving frameworks, runtimes, databases, or platforms.

```text
Plan a controlled migration from [SOURCE] to [TARGET].
Inspect compatibility, APIs, data formats, dependencies,
operational requirements, security implications, and rollback options.
Use incremental migration where possible. Validate data integrity,
backward compatibility, and recovery before cutover.
Do not perform destructive steps without explicit approval.
```

## /frontend
**Use when:** implementing a web or app interface.

```text
Implement [FRONTEND FEATURE] using the project's existing stack.
Use reusable components, clear state ownership, semantic structure,
responsive behavior, accessible controls, validation, and complete
loading/empty/error/success states. Optimize rendering based on evidence.
Do not introduce a competing framework without approval.
```

## /backend
**Use when:** implementing server-side logic.

```text
Implement [BACKEND FEATURE] with clear separation between transport,
business logic, and persistence. Enforce authentication and authorization
server-side, validate untrusted input, handle errors and timeouts,
apply appropriate rate limits, and add tests for success and failure paths.
Do not expose secrets or trust client-side role claims.
```

## /api-design
**Use when:** defining or revising API contracts.

```text
Design an API for [CAPABILITY].
Specify endpoints, methods, request and response schemas,
validation, authentication, authorization, error model,
pagination, idempotency, rate limits, versioning, and examples.
Keep contracts consistent and document compatibility implications.
```

## /android
**Use when:** building or auditing Android software.

```text
Develop [ANDROID FEATURE] using the confirmed project framework.
Account for lifecycle, permissions, navigation, background work,
local persistence, networking, accessibility, process death,
device/API compatibility, battery, and memory constraints.
Test on representative devices or emulators and report coverage limits.
```

## /ios
**Use when:** building iPhone/iPad software.

```text
Develop [IOS FEATURE] using the project's confirmed Apple stack.
Respect app lifecycle, platform conventions, permissions,
secure storage, accessibility, networking, offline behavior,
and supported OS versions. Add tests and document device coverage.
```

## /desktop
**Use when:** creating desktop software.

```text
Design and implement [DESKTOP FEATURE].
Evaluate native versus cross-platform options against the actual stack.
Handle installation, updates, filesystem permissions, secure storage,
crash recovery, platform differences, and packaging. Test target OSes.
```

## /webapp
**Use when:** building a full-stack web product.

```text
Build [WEB PRODUCT/FEATURE] using the verified stack.
Implement routing, frontend state, backend contracts, persistence,
authentication, authorization, validation, responsive UX, and
deployment configuration. Test complete user journeys and failure paths.
```

## /pwa
**Use when:** the web product should be installable and resilient offline.

```text
Evaluate and implement PWA capabilities for [WEB APP].
Configure the manifest, service worker, caching strategy,
offline fallbacks, update lifecycle, and install behavior where supported.
Avoid caching private responses unsafely. Test offline and update scenarios.
```

## /cli
**Use when:** creating a command-line utility.

```text
Build [CLI TOOL] with predictable commands, arguments, validation,
help output, configuration, exit codes, structured errors, and tests.
Support safe defaults and clear destructive-action confirmation.
Document installation and usage examples.
```

## /plugin-system
**Use when:** the product needs third-party or modular extensions.

```text
Design a plugin architecture for [PRODUCT].
Define manifests, registration, lifecycle, version compatibility,
permissions, API contracts, isolation, failure containment, and audit logs.
Treat plugins as untrusted unless explicitly verified.
Prevent unauthorized access to host resources and user data.
```
