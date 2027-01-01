# Learning Platforms, LMS, and Assessment Engineering

These prompts address specialized engineering domains where correctness, auditability, safety, and lifecycle controls matter. Identify the applicable jurisdiction, operating environment, and qualified domain owners before implementation.

## /learning-platform-domain-and-course-modeling

**Goal:** Learning platform domain and course modeling.

Courses, modules, lessons, cohorts, enrollments, prerequisites, and versioning.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /learning-content-authoring-and-packaging

**Goal:** Learning content authoring and packaging.

SCORM, xAPI, LTI, content manifests, portability, and package validation.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /learning-progress-and-resume-state

**Goal:** Learning progress and resume state.

Progress events, completion rules, checkpoints, resume, and cross-device synchronization.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /assessment-item-and-question-bank-design

**Goal:** Assessment item and question bank design.

Item types, metadata, randomization, difficulty, and versioned question banks.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /assessment-scoring-and-rubric-engineering

**Goal:** Assessment scoring and rubric engineering.

Deterministic scoring, partial credit, rubrics, moderation, and appeal workflows.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /exam-integrity-and-accessibility

**Goal:** Exam integrity and accessibility.

Fairness, accommodations, privacy, accessible alternatives, and proportional safeguards.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /learning-analytics-and-learner-privacy

**Goal:** Learning analytics and learner privacy.

Purpose limitation, cohort aggregation, retention, consent, and bias checks.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /adaptive-learning-and-recommendation-design

**Goal:** Adaptive learning and recommendation design.

Mastery estimates, transparent recommendations, uncertainty, and learner agency.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /live-classroom-and-collaboration-systems

**Goal:** Live classroom and collaboration systems.

Realtime rooms, attendance, captions, moderation, shared boards, and recovery.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /learning-content-localization-and-rtl

**Goal:** Learning content localization and RTL.

Bidirectional text, localized assessment layouts, numerals, captions, and culturally neutral examples.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /credential-and-certificate-lifecycle

**Goal:** Credential and certificate lifecycle.

Issuance, verification, expiry, revocation, and portable credentials.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /lms-integration-and-lti-security

**Goal:** LMS integration and LTI security.

Launch validation, signed requests, scopes, tenant isolation, and grade passback.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /learning-platform-reliability-and-accessibility

**Goal:** Learning platform reliability and accessibility.

Low-bandwidth access, offline content, keyboard/screen reader, and assistive technology.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## Shared quality gates

- Preserve authoritative records and traceable history; never silently rewrite consequential state.
- Use deterministic identifiers, idempotency, explicit state machines, and recovery procedures.
- Require domain-expert review for financial, educational fairness, or physical-process safety decisions.
- Separate simulation/test environments from live systems and require explicit authorization for production changes.
