# Privacy Engineering and Data Protection Platforms

Engineering prompts for real systems. Establish the product context, target platform, data sensitivity, safety constraints, and acceptance criteria before implementation. Verify current upstream documentation and licenses before adopting code or assets.

## /privacy-threat-modeling-and-data-mapping

**Goal:** Privacy threat modeling and data mapping.

Data inventory, purposes, actors, flows, trust boundaries, and harm scenarios.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /privacy-by-design-and-data-minimization

**Goal:** Privacy by design and data minimization.

Collect only necessary data, purpose limitation, defaults, and retention boundaries.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /consent-and-preference-management

**Goal:** Consent and preference management.

Granular choices, lawful basis records, withdrawal, synchronization, and proof.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /data-retention-and-deletion-lifecycle

**Goal:** Data retention and deletion lifecycle.

Retention schedules, legal holds, backups, derived data, and deletion verification.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /user-data-export-and-portability

**Goal:** User data export and portability.

Authenticated export, format completeness, pagination, expiry, and secure delivery.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /privacy-safe-analytics-and-telemetry

**Goal:** Privacy-safe analytics and telemetry.

Event minimization, pseudonymous identifiers, sampling, redaction, and access control.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /differential-privacy-system-design

**Goal:** Differential privacy system design.

Privacy budgets, contribution bounds, composition, noise mechanisms, and utility tradeoffs.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /de-identification-and-reidentification-risk

**Goal:** De-identification and re-identification risk.

Linkage attacks, quasi-identifiers, aggregation thresholds, and residual risk.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /privacy-preserving-data-sharing

**Goal:** Privacy-preserving data sharing.

Scoped datasets, clean rooms, secure aggregation, access review, and audit.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /privacy-impact-assessment-and-review

**Goal:** Privacy impact assessment and review.

Necessity, proportionality, risks, mitigations, residual risk, and approval records.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /cross-border-data-and-residency-architecture

**Goal:** Cross-border data and residency architecture.

Regional processing, replication boundaries, key locality, and transfer assessment.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /privacy-incident-and-breach-response

**Goal:** Privacy incident and breach response.

Containment, evidence preservation, impact assessment, notification workflow, and remediation.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /privacy-ui-and-transparent-data-controls

**Goal:** Privacy UI and transparent data controls.

Understandable notices, granular controls, privacy dashboards, and non-manipulative consent UX.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## Shared quality gates

- Make failure, stale state, and uncertainty visible rather than silently presenting guesses as facts.
- Bound resource use and provide graceful fallback on unsupported hardware or degraded services.
- Keep user control, privacy, and accessibility in the design from the first iteration.
- Separate demo/simulator success from validation on the target runtime or physical device.
- Require explicit approval for production control, destructive operations, or external publication.
