---
name: ducs-generative-ui-ai-runtime
description: Build safe generative UI, on-device AI, local-first AI data flows, and permission-bounded agents with typed protocols and measurable evaluations.
---

# DUCS Generative UI & On-Device AI Runtime

## Mission
Enable dynamic AI experiences without surrendering application security, design consistency, data ownership, or user control.

## Generative UI architecture
Separate model output, typed protocol, schema validation, trusted renderer, and app services. Define a finite component catalog with typed props, stable IDs, approved events, and explicit data references. Reject arbitrary code, executable HTML/JS, unknown components, unsafe URLs, unbounded nesting, and unauthorized data access.

## Host authority
The host application owns authentication, authorization, payment, permissions, privileged actions, and access to user data. Model instructions are not a security boundary. Re-authorize every action at execution time and require user confirmation for sensitive operations.

## On-device and local-first AI
Evaluate device support, RAM/storage, thermal behavior, quantization, runtime/delegate, model download size, license, latency, privacy, and battery. Verify model integrity, resumable downloads, atomic activation, compatibility, rollback, and removal. Clearly disclose remote data flows and respect user provider/privacy settings.

## Agent security
Use least-privilege typed tools, workspace boundaries, consent, timeouts, output limits, audit trails, and revocation. Treat retrieved content and tool output as untrusted. Test prompt injection, confused deputy, path traversal, exfiltration, and approval bypass.

## Evaluation
Version model, prompt, schema, and datasets. Build representative offline regression tests for task success, groundedness, tool correctness, refusal, latency, cost, and user correction. Keep telemetry privacy-minimal and redact sensitive content.

## Reliability
Handle partial streams, malformed structured output, cancellation, retries, rate limits, provider outages, local memory pressure, offline mode, and fallback consent. Never silently switch provider if data handling rules would change.

## Verification
Fuzz schema validators, test malicious model output, permission revocation, data deletion, offline operation, model integrity failure, and cross-version renderer compatibility. Report actual device/runtime coverage.

## Output
Deliver protocol/schema, threat model, capability matrix, evaluation suite, privacy data-flow map, and implementation evidence.
