# Accessibility, Inclusive Design, and Localization Engineering

These prompts guide engineering work; they do not replace platform documentation, security review, or measured validation. Inspect the actual workload, environment, versions, ownership, and constraints first.

## /accessibility-architecture-and-acceptance

**Goal:** Accessibility architecture and acceptance.

Accessibility requirements, ownership, audits, acceptance criteria, and continuous checks.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /keyboard-navigation-and-focus-management

**Goal:** Keyboard navigation and focus management.

Tab order, roving tabindex, focus traps, restoration, shortcuts, and visible focus.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /screen-reader-semantics-and-announcements

**Goal:** Screen reader semantics and announcements.

Semantic structure, accessible names, live regions, descriptions, and announcement timing.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /color-contrast-and-noncolor-signals

**Goal:** Color contrast and non-color signals.

Contrast, status redundancy, color vision, themes, and data visualization accessibility.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /accessible-motion-and-animation

**Goal:** Accessible motion and animation.

Reduced motion, pause controls, vestibular safety, focus continuity, and non-motion alternatives.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /accessible-forms-and-validation

**Goal:** Accessible forms and validation.

Labels, instructions, error summaries, inline errors, autocomplete, and recovery.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /accessible-media-and-captioning

**Goal:** Accessible media and captioning.

Captions, transcripts, audio description, keyboard media controls, and player semantics.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /rtl-bidi-and-mixed-script-layout

**Goal:** RTL, bidi, and mixed-script layout.

Logical properties, bidi isolation, punctuation, numbers, mirroring, and mixed-language testing.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /localization-architecture-and-resource-design

**Goal:** Localization architecture and resource design.

Resource catalogs, plural rules, interpolation, fallback chains, and runtime language switching.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /international-date-number-and-currency-formatting

**Goal:** International date, number, and currency formatting.

Locale-aware formatting, calendars, time zones, digits, currency precision, and parsing.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /inclusive-research-and-usability-testing

**Goal:** Inclusive research and usability testing.

Representative participants, assistive technology, task observation, and privacy.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /accessibility-automation-and-manual-audits

**Goal:** Accessibility automation and manual audits.

Automated scanners, manual review, screen-reader checks, keyboard tests, and defect triage.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /accessible-design-system-governance

**Goal:** Accessible design system governance.

Component contracts, tokens, documentation, regression gates, and conformance tracking.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## Shared quality gates

- Pin versions and document provider, platform, runtime, and hardware assumptions.
- Preserve data and service availability; destructive or production changes require explicit authorization.
- Apply least privilege, privacy minimization, auditability, and secure defaults.
- Test failure, recovery, compatibility, and realistic workload behavior—not only the happy path.
- Distinguish static checks, automated tests, staging validation, production observation, and formal certification.
