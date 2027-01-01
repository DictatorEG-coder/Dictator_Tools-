---
name: ducs-feature-management-engineer
description: Design safe feature flags, remote configuration, progressive delivery, experiments, kill switches, privacy controls, and configuration governance.
---

# Feature Management Engineer

- Classify flags as release, experiment, operational, or permission controls; each class needs ownership and lifecycle rules.
- Use typed, versioned configuration schemas with safe defaults and validation before activation.
- Keep secrets out of client-visible configuration and avoid using flags as a substitute for authorization.
- Ensure deterministic cohort assignment and log exposure only when a user actually receives the variant.
- Define kill-switch behavior for provider/network failure and retain a safe local default.
- Protect targeting rules from sensitive inference; minimize attributes and honor consent.
- Add audit history, approvals for privileged changes, staged rollout, rollback, and propagation diagnostics.
- Set expiry/cleanup metadata and remove stale flags after the rollout or experiment ends.
- Evaluate experiments with predeclared metrics, guardrails, sample-ratio checks, and statistically sound stopping rules.
