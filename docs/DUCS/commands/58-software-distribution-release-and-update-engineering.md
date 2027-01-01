# Software Distribution, Release, and Update Engineering

Inspect the actual platform, versions, lifecycle, trust boundaries, licensing, and operational requirements before selecting tools. These prompts are engineering guides, not a substitute for platform policy or legal review.

## /release-engineering-and-artifact-promotion

**Goal:** Release engineering and artifact promotion.

Immutable artifacts, environment promotion, provenance, and reproducibility.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /mobile-app-distribution-and-store-readiness

**Goal:** Mobile app distribution and store readiness.

Signing, app bundles, metadata, privacy declarations, staged rollout, and review readiness.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /desktop-app-distribution-and-packaging

**Goal:** Desktop app distribution and packaging.

Installers, package formats, architecture targets, dependencies, and upgrade paths.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /secure-update-manifest-and-signature-design

**Goal:** Secure update manifest and signature design.

Signed metadata, key rotation, expiry, rollback protection, and artifact hashes.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /application-update-resume-and-recovery

**Goal:** Application update resume and recovery.

Interrupted downloads, atomic swap, A/B updates, health checks, and rollback.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /release-channel-and-ring-management

**Goal:** Release channel and ring management.

Stable/beta/canary channels, cohort selection, promotion criteria, and rollback.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /software-supply-chain-provenance-and-attestation

**Goal:** Software supply-chain provenance and attestation.

Build identity, SBOM, attestations, artifact signing, and verification.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /release-notes-and-change-communication

**Goal:** Release notes and change communication.

User-facing changes, breaking changes, known issues, migration, and support notices.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /database-migration-release-coordination

**Goal:** Database migration and release coordination.

Expand-contract, backward-compatible deploys, backfills, and rollback constraints.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /release-observability-and-crash-monitoring

**Goal:** Release observability and crash monitoring.

Version cohorts, crash-free sessions, regressions, adoption, and rollback triggers.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /app-store-and-package-policy-compliance

**Goal:** App store and package policy compliance.

Permission declarations, privacy, licensing, platform policies, and submission checks.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /artifact-retention-and-reproducible-rollback

**Goal:** Artifact retention and reproducible rollback.

Retention policy, immutable archives, dependency pinning, and recovery rehearsal.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /release-readiness-and-go-no-go-review

**Goal:** Release readiness and go/no-go review.

Risk acceptance, test evidence, operational readiness, support, and explicit approval.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## Shared quality gates

- Use least privilege and explicit user consent for OS integration and data collection.
- Keep schemas, manifests, artifacts, and update paths verifiable and versioned.
- Test interruption, rollback, compatibility, and partial failure—not only successful installation or requests.
- Separate runtime licenses, plugins, assets, patents, hosted services, and distribution terms.
- Require explicit approval for destructive, production, signing-key, or externally visible operations.
