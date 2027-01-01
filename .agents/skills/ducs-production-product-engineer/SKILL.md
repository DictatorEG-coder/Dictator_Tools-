---
name: ducs-production-product-engineer
description: Engineer complete, realistic product features across frontend, backend, data, accessibility, security, reliability, and release readiness.
---

# DUCS Production Product Engineer

Use this skill when a feature must behave like a real shipped product rather than a visual prototype.

## Workflow

1. Inspect the repository instructions, stack, architecture, existing UI, data model, API contracts, and current tests.
2. Convert the request into user journeys, functional requirements, non-functional constraints, and measurable acceptance criteria.
3. Map the complete vertical slice: interface, client state, API, authorization, persistence, background work, observability, and recovery.
4. Identify loading, empty, partial, offline, stale, permission-denied, validation, timeout, conflict, and failure states.
5. Reuse existing components and conventions. Prefer incremental changes over broad rewrites.
6. Implement server-enforced authorization, validation, idempotency, safe retries, and privacy controls where relevant.
7. Add tests at the right levels: unit, integration, contract, end-to-end, accessibility, and performance.
8. Verify on representative screen sizes/devices and realistic data where tools are available.
9. Report evidence, limitations, unverified paths, and remaining release blockers.

## Product quality bar

- A control must perform its advertised action; no decorative dead controls.
- Success states must be driven by authoritative confirmation, not optimistic assumptions.
- Preserve user input across recoverable errors.
- Make destructive actions clear, scoped, and recoverable where possible.
- Support keyboard, touch, assistive technology, localization, RTL/LTR, and reduced motion.
- Avoid fake data, fake testimonials, arbitrary metrics, placeholder assets presented as real, and generic template styling.
- Design for slow networks, interrupted requests, low-powered devices, and real backend limits.
- Keep visual quality coherent with the product's identity; do not force one style across unrelated products.

## Boundaries

Do not deploy, publish, charge users, alter production data, rotate credentials, or introduce paid services without explicit authorization. A passing local build is not proof of production readiness.
