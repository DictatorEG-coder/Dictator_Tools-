# Feature Management, Configuration, and Experimentation Engineering

Inspect the actual platform, versions, lifecycle, trust boundaries, licensing, and operational requirements before selecting tools. These prompts are engineering guides, not a substitute for platform policy or legal review.

## /feature-flag-architecture

**Goal:** Feature flag architecture.

Flag types, evaluation points, lifecycle, ownership, and safe defaults.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /remote-configuration-and-schema-validation

**Goal:** Remote configuration and schema validation.

Typed schemas, validation, defaults, rollout, and backwards compatibility.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /progressive-rollout-and-cohort-targeting

**Goal:** Progressive rollout and cohort targeting.

Percentage rollout, cohorts, targeting rules, exposure consistency, and rollback.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /feature-flag-kill-switch-and-failsafe

**Goal:** Feature flag kill switches and fail-safe behavior.

Emergency disablement, local defaults, dependency failure, and audit trail.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /experimentation-assignment-and-randomization

**Goal:** Experiment assignment and randomization.

Stable bucketing, unit of randomization, exposure logging, and contamination.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /experiment-metrics-and-guardrails

**Goal:** Experiment metrics and guardrails.

Primary metrics, guardrails, novelty effects, sample ratio mismatch, and stopping rules.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /configuration-secrets-and-policy-separation

**Goal:** Configuration, secrets, and policy separation.

Public config versus secrets, secret references, policy evaluation, and rotation.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /feature-flag-debt-and-retirement

**Goal:** Feature flag debt and retirement.

Flag inventory, expiry metadata, cleanup, ownership, and dead-branch detection.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /offline-and-edge-configuration-evaluation

**Goal:** Offline and edge configuration evaluation.

Signed snapshots, TTL, stale policy, deterministic local evaluation, and sync.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /configuration-audit-and-change-approval

**Goal:** Configuration audit and change approval.

Change history, approvals, diff previews, rollback, and privileged access.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /targeting-rules-and-privacy-controls

**Goal:** Targeting rules and privacy controls.

Data minimization, consent, attribute allowlists, and sensitive inference prevention.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /configuration-observability-and-diagnostics

**Goal:** Configuration observability and diagnostics.

Evaluation reason, config version, propagation delay, and safe diagnostic exposure.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /experiment-rollout-and-release-coordination

**Goal:** Experiment rollout and release coordination.

Feature flags, deployment stages, experiment windows, and release risk coordination.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## Shared quality gates

- Use least privilege and explicit user consent for OS integration and data collection.
- Keep schemas, manifests, artifacts, and update paths verifiable and versioned.
- Test interruption, rollback, compatibility, and partial failure—not only successful installation or requests.
- Separate runtime licenses, plugins, assets, patents, hosted services, and distribution terms.
- Require explicit approval for destructive, production, signing-key, or externally visible operations.
