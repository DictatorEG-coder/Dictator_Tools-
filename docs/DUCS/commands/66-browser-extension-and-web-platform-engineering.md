# Browser Extension and Web Platform Engineering

Inspect the real workload, supported platforms, data ownership, security boundaries, and user impact before choosing tools. Prefer measured, reversible engineering over assumptions.

## /browser-extension-architecture-and-manifest

**Goal:** Browser extension architecture and manifest.

Manifest versioning, background contexts, content scripts, and permission model.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /extension-permission-minimization

**Goal:** Extension permission minimization.

Host permissions, optional permissions, user grants, and least privilege.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /content-script-isolation-and-messaging

**Goal:** Content script isolation and messaging.

Isolated worlds, message validation, origin boundaries, and DOM trust.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /extension-storage-and-sync

**Goal:** Extension storage and synchronization.

Local/sync storage quotas, migrations, encryption, and cross-device state.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /browser-action-and-side-panel-ux

**Goal:** Browser action and side-panel UX.

Toolbar actions, popups, side panels, keyboard shortcuts, and responsive UI.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /extension-background-lifecycle-and-events

**Goal:** Extension background lifecycle and events.

Service worker suspension, event-driven work, alarms, and durable state.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /extension-security-and-content-policy

**Goal:** Extension security and content policy.

CSP, remote code restrictions, dependency review, and update integrity.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /extension-cross-browser-compatibility

**Goal:** Extension cross-browser compatibility.

API differences, polyfills, manifest capabilities, and browser support matrix.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /extension-store-submission-and-policy

**Goal:** Extension store submission and policy.

Disclosure, permission justification, privacy practices, and review readiness.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /web-platform-performance-and-resource-budget

**Goal:** Web platform performance and resource budget.

Main-thread budgets, script loading, memory, network, and page lifecycle.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /progressive-enhancement-and-web-capabilities

**Goal:** Progressive enhancement and web capabilities.

Feature detection, graceful fallback, offline support, and platform APIs.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /web-security-headers-and-isolation

**Goal:** Web security headers and isolation.

CSP, Trusted Types, COOP/COEP, CORP, and cross-origin boundaries.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## /extension-testing-and-automation

**Goal:** Extension testing and automation.

Browser profiles, permission flows, update paths, fixtures, and regression suites.

**Required workflow:** define measurable acceptance criteria; capture current behavior and constraints; compare viable approaches; implement incrementally; add regression and failure-path tests; verify security, accessibility, compatibility, and operational cost; report evidence and remaining risks.

## Shared quality gates

- Preserve correctness, user data, and platform compatibility.
- Measure before and after changes using representative workloads and devices.
- Apply least privilege, provenance checks, privacy minimization, and clear lifecycle ownership.
- Test interruption, rollback, version skew, and partial failure.
- Require explicit approval for production, destructive, signing-key, or externally visible actions.
