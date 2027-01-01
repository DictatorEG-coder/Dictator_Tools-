# Software Modernization, Migration, and Compatibility Engineering

Inspect the real workload, supported platforms, data ownership, security boundaries, and user impact before choosing tools. Prefer measured, reversible engineering over assumptions.

## /legacy-system-assessment-and-modernization-plan

**Goal:** Legacy system assessment and modernization plan.

Runtime inventory, dependency health, business criticality, and incremental roadmap.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /strangler-migration-and-modularization

**Goal:** Strangler migration and modularization.

Bounded contexts, routing seams, coexistence, and reversible extraction.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /database-schema-and-data-migration

**Goal:** Database schema and data migration.

Expand-contract, backfills, dual reads/writes, validation, and rollback constraints.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /api-and-protocol-compatibility-migration

**Goal:** API and protocol compatibility migration.

Consumer inventory, adapters, version overlap, and deprecation sequencing.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /framework-and-runtime-upgrade-engineering

**Goal:** Framework and runtime upgrade engineering.

Compatibility matrices, upgrade guides, staged changes, and regression evidence.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /dependency-replacement-and-vendor-exit

**Goal:** Dependency replacement and vendor exit.

Feature parity, data export, portability, contract tests, and exit costs.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /monolith-decomposition-and-service-boundaries

**Goal:** Monolith decomposition and service boundaries.

Domain seams, transaction boundaries, ownership, and distributed complexity.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /mobile-platform-and-target-sdk-migration

**Goal:** Mobile platform and target SDK migration.

API behavior changes, permission shifts, background limits, and OEM testing.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /desktop-os-and-runtime-compatibility-migration

**Goal:** Desktop OS and runtime compatibility migration.

Supported OS matrix, ABI changes, WebView versions, installers, and user data.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /data-format-and-file-compatibility-migration

**Goal:** Data format and file compatibility migration.

Versioned formats, readers/writers, lossless transforms, and downgrade safety.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /migration-observability-and-reconciliation

**Goal:** Migration observability and reconciliation.

Progress metrics, discrepancy checks, shadow reads, and cutover criteria.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /migration-rollback-and-recovery-planning

**Goal:** Migration rollback and recovery planning.

Rollback feasibility, snapshots, restore tests, and forward-fix strategy.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /technical-debt-prioritization-and-retirement

**Goal:** Technical debt prioritization and retirement.

Risk, maintenance cost, user impact, dependency removal, and measurable closure.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## Shared quality gates

- Preserve correctness, user data, and platform compatibility.
- Measure before and after changes using representative workloads and devices.
- Apply least privilege, provenance checks, privacy minimization, and clear lifecycle ownership.
- Test interruption, rollback, version skew, and partial failure.
- Require explicit approval for production, destructive, signing-key, or externally visible actions.
