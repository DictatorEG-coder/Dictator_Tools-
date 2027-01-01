# Developer Documentation and Technical Communication Engineering

Inspect data ownership, user expectations, platform lifecycle, threat model, and failure behavior before choosing an implementation. Make state transitions explicit and observable.

## /documentation-architecture-and-information-design

**Goal:** Documentation architecture and information design.

Information hierarchy, navigation, task flows, audience, and content ownership.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /developer-quickstart-and-onboarding-design

**Goal:** Developer quickstart and onboarding design.

Prerequisites, minimal path, expected output, troubleshooting, and time-to-first-success.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /api-reference-and-schema-documentation

**Goal:** API reference and schema documentation.

Generated references, examples, authentication, errors, and version alignment.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /architecture-decision-records-and-rationale

**Goal:** Architecture decision records and rationale.

Context, options, trade-offs, consequences, status, and superseding decisions.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /runbook-and-operational-procedure-writing

**Goal:** Runbook and operational procedure writing.

Symptoms, diagnosis, safe actions, escalation, rollback, and verification.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /tutorial-and-learning-path-engineering

**Goal:** Tutorial and learning path engineering.

Progressive tasks, working examples, checkpoints, and learner feedback.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /documentation-versioning-and-release-sync

**Goal:** Documentation versioning and release synchronization.

Versioned docs, compatibility, release branches, deprecation, and stale-page detection.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /code-example-validation-and-docs-ci

**Goal:** Code example validation and docs CI.

Executable snippets, fixtures, link checks, linting, and build reproducibility.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /technical-diagram-and-architecture-visualization

**Goal:** Technical diagrams and architecture visualization.

Notation, ownership boundaries, trust flows, legends, and accessible alternatives.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /documentation-search-and-discovery

**Goal:** Documentation search and discovery.

Metadata, indexing, synonyms, version filters, and zero-result improvement.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /localization-and-translation-workflow

**Goal:** Localization and translation workflow.

Source strings, translation memory, locale fallback, RTL, and review.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /technical-writing-style-and-terminology

**Goal:** Technical writing style and terminology.

Plain language, consistent terms, warnings, task-oriented headings, and inclusive tone.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /documentation-quality-and-feedback-analytics

**Goal:** Documentation quality and feedback analytics.

Task success, broken links, search exits, feedback loops, and content retirement.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## Shared quality gates

- Preserve user trust, data integrity, and clear status under partial failure.
- Use idempotency, explicit state machines, and auditable transitions where work can be retried.
- Apply least privilege, consent, retention limits, and privacy minimization.
- Test duplicate events, outages, cancellation, retries, recovery, and platform lifecycle changes.
- Require explicit approval for production changes, financial side effects, destructive actions, and public releases.
