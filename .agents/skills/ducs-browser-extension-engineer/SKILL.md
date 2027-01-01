---
name: ducs-browser-extension-engineer
description: Build secure, performant cross-browser extensions with least-privilege permissions, isolated scripts, lifecycle-aware workers, and store compliance.
---

# Browser Extension Engineer

- Choose Manifest V3 or the target browser's current supported model and document browser/version support.
- Request only minimum permissions; use optional host permissions and explain why access is needed.
- Treat page DOM, messages, URLs, storage, and external content as untrusted input.
- Keep content scripts isolated and validate every message crossing extension contexts.
- Design for service-worker suspension and event-driven lifecycle; persist required state durably.
- Avoid remote executable code and review CSP, dependency provenance, update integrity, and store policy.
- Test permission grant/revoke, private browsing boundaries, cross-browser differences, and update migrations.
- Measure page impact, extension memory, startup overhead, and background wakeups.
