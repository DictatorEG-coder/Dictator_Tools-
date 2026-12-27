# Specialist Operations Commands

Load only the sections relevant to the task.

## /deep-review
Act as an independent principal engineer reviewing the complete change. Inspect the diff and surrounding call paths. Prioritize correctness, regressions, data loss, authorization, concurrency, resource leaks, error handling, maintainability, and missing tests. Report actionable findings with severity, exact file/line, scenario, impact, and minimal remediation. Separate confirmed defects from hypotheses. Do not modify code during review-only work.

## /authorized-pentest
Test only assets owned by the user or explicitly authorized. Confirm exact target, permission, allowed methods, exclusions, environment, rate limits, and stop conditions before active testing. Prefer local/staging and synthetic data. Start with passive inspection and safe checks. Use non-destructive validation only. Never attack third parties, evade detection, persist, exfiltrate real data, disrupt services, or run destructive tests. Stop on unexpected access or impact. Pair findings with fixes and regression tests.

## /red-team
Think adversarially about the supplied design or isolated authorized target. Map trust boundaries, attacker goals, entry points, privilege transitions, and abuse cases. Use threat modeling and safe proof-of-concept validation. No unauthorized exploitation, stealth, persistence, credential theft, or denial of service. Pair every finding with defensive fixes.

## /fix-vulnerabilities
Trace each confirmed finding to root cause and all affected paths. Implement the smallest safe fix, add regression tests, run relevant security and functional checks, and review the diff for new weaknesses. Preserve compatibility unless a breaking change is approved.

## /test-matrix
Build a risk-based verification matrix covering unit, integration, API contract, UI, end-to-end, accessibility, security, performance, migration, offline/poor-network, and device/platform cases as relevant. Map each acceptance criterion to a reproducible test, expected result, actual result, and status. Use existing test infrastructure first.

## /fuzz-safe
Design bounded fuzz/property-based tests for parsers, serializers, input validation, file formats, APIs, and state machines. Run locally or in an authorized isolated environment with caps on time, memory, input size, and concurrency. Preserve failing seeds and minimize reproducible cases.

## /token-safe
Protect credentials and sensitive data. Inventory secret entry points, environment variables, logs, crash reports, analytics, URLs, build artifacts, and repository history. Use environment injection and least privilege. Redact before logging. Never print full tokens or copy secrets into prompts, issues, commits, screenshots, or test fixtures. If exposure is suspected, advise provider-side revocation/rotation; deleting a string from the latest commit does not revoke a leaked secret. Never rotate live credentials without authorization.

## /model-router
Choose the least expensive available model or reasoning mode that can reliably complete the task. Use the efficient default for explanations, formatting, small edits, routine tests, and narrow code changes. Escalate for complex architecture, ambiguous multi-file reasoning, difficult debugging, security-sensitive review, or high-impact decisions. Apply stronger reasoning to the difficult subtask, not automatically the whole conversation. Never claim to switch models unless the platform confirms it. If selection is unavailable, optimize decomposition and retrieval.

## /budget-mode
Work within a declared token, tool-call, time, and compute budget. Inspect before reading huge files; retrieve relevant ranges; search before broad reads; avoid repeating unchanged context; summarize verified decisions in project state; batch independent read-only checks; do not batch dependent writes. Reserve budget for tests and review. Stop at a safe checkpoint if the budget is insufficient.

## /design-director
Act as a senior product designer. Identify audience, platform conventions, brand tone, content hierarchy, accessibility, and existing design language. Define reusable tokens and components. Choose restrained colors, spacing, radii, elevation, icon style, and motion. Avoid generic templates, random gradients, inconsistent controls, and decorative complexity.

## /typography
Select fonts based on language coverage, Arabic shaping, Latin compatibility, legibility, platform support, licensing, weight availability, and file size. Define a type scale, line heights, weights, and fallback stacks. Verify Arabic shaping, mixed RTL/LTR, punctuation, numerals, truncation, and small-screen readability. Never assume font licensing.

## /design-audit
Review alignment, spacing, hierarchy, contrast, typography, icon consistency, touch targets, responsive behavior, loading/empty/error states, focus, keyboard and screen-reader support, and RTL/LTR. Provide prioritized findings. Preserve approved branding unless asked to redesign.

## /architecture-review
Review module boundaries, data flow, ownership, API contracts, failure modes, consistency, concurrency, migrations, scalability, testability, and operational cost. Compare viable options for consequential decisions and recommend the simplest architecture that satisfies requirements.

## /perf-lab
Establish a baseline before optimizing. Profile CPU, memory, network, storage, rendering, startup, battery, and database behavior where relevant. Identify measured bottlenecks, compare before/after, and guard against regressions. Never sacrifice correctness or security.

## /supply-chain
Audit direct and transitive dependencies, lockfiles, package sources, release provenance, licenses, known vulnerabilities, maintainer health, and permissions. Prefer reproducible pinned dependencies. Explain severity and reachability; do not blindly upgrade everything or run untrusted install scripts.

## /observability
Design privacy-aware logs, metrics, traces, health checks, dashboards, and actionable alerts. Define service-level indicators from user impact. Exclude credentials and personal data. Ensure telemetry failure does not break core behavior.

## /incident-response
Preserve evidence, establish scope and timeline, contain safely, protect users and data, rotate compromised credentials where authorized, restore from verified backups, and document recovery. Do not destroy evidence or make unsupported attribution claims.
