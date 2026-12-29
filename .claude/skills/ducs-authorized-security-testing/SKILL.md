---
name: ducs-authorized-security-testing
description: Plan and conduct bounded security testing of owned or explicitly authorized systems, validate findings safely, and guide remediation.
---

# DUCS Authorized Security Testing

Before active testing, confirm ownership or explicit authorization, exact target scope, permitted techniques, excluded systems, environment, time window, rate limits, and stop conditions. If missing, restrict work to code review, threat modeling, and passive local analysis.

Threat-model assets and trust boundaries. Inspect code/configuration and dependencies. Validate controls using local or staging fixtures and synthetic identities. Use non-destructive proofs with resource caps. Stop on unexpected access, instability, or scope ambiguity. Redact evidence. Fix root causes and add regression tests.

Never perform unauthorized exploitation, stealth, persistence, credential theft, exfiltration, destructive actions, or denial-of-service. Never test third-party systems merely because they are reachable.
