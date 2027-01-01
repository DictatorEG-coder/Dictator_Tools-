# Generative UI & On-Device AI Engineering

Use these commands when AI dynamically composes interfaces, runs on mobile/desktop devices, or processes private local data. Treat model output as untrusted input. The host application owns authorization, component capabilities, and data access.

## /generative-ui-architecture

**Use when:** an AI agent needs to create dynamic UI inside a real application.

```text
Design a generative UI architecture for [PRODUCT]. Separate agent reasoning from a typed UI
protocol, schema validator, trusted renderer, and application services. Define a finite component
catalog with explicit props, events, data bindings, accessibility semantics, and versioning.
The model may compose only approved components and data shapes; it must never send executable
JavaScript, arbitrary HTML, native code, or unrestricted URLs for execution. Define streaming,
partial-state handling, validation errors, fallbacks, telemetry, and compatibility across app
versions. Keep authentication, payment, permissions, and privileged actions in trusted app code.
```

## /agent-ui-schema

**Use when:** defining safe data contracts between AI and the UI.

```text
Create a versioned schema for agent-generated UI. Define allowed component types, bounded nesting,
typed properties, stable IDs, event names, data references, localization keys, and validation
rules. Reject unknown components, oversized payloads, unsafe URLs, executable content, and
unauthorized data references. Include schema evolution, backward compatibility, renderer
conformance tests, fuzz tests, and safe fallback behavior. The model can request an action but
the host app must independently authorize and execute it.
```

## /ondevice-ai-architecture

**Use when:** integrating local models on Android, iOS, or desktop.

```text
Evaluate on-device inference for [FEATURE]. Inspect target hardware, OS support, memory, storage,
thermal limits, model formats, runtime compatibility, quantization, delegate acceleration,
download size, model licensing, and offline requirements. Compare local, remote, and hybrid
execution with measured latency, quality, privacy, battery, and cost. Design model download,
integrity verification, cancellation, resumability, versioning, rollback, and low-memory fallback.
Never assume a model runs because it downloads successfully.
```

## /local-first-ai-data

**Use when:** building private AI features over local user data.

```text
Design a local-first data architecture for [AI FEATURE]. Define local source of truth, encryption,
indexing, embeddings, retention, backup, deletion, and optional synchronization. Minimize data
sent to remote providers; disclose exactly what leaves the device and why. Support provider
selection, key isolation, consent, account switching, and deletion of derived indexes. Test
airplane mode, provider outage, corrupted local data, and recovery. Never log prompts, personal
records, or secrets by default.
```

## /model-runtime-lifecycle

**Use when:** shipping model files and runtimes inside an app.

```text
Design model lifecycle management: catalog, compatibility metadata, download source, HTTPS,
checksums/signatures, storage budget, partial download recovery, atomic activation, runtime
initialization, warmup, memory pressure, cancellation, update, rollback, and removal. Verify
model provenance and license. Prevent untrusted model files from silently replacing trusted
versions. Test interrupted downloads, hash mismatch, insufficient storage, unsupported hardware,
and app upgrades.
```

## /ai-streaming-experience

**Use when:** creating streaming AI chat or multimodal output.

```text
Design the streaming interaction from request to completion. Handle token/event streaming,
partial structured output, cancellation, retries, timeouts, tool calls, citations, attachments,
multimodal states, and reconnect. Avoid rendering malformed partial markup as trusted UI.
Preserve scroll intent, accessibility announcements, and input responsiveness. Distinguish
generation progress from tool execution and final verified results.
```

## /ai-agent-permission-boundaries

**Use when:** agents can access tools, files, device APIs, or external services.

```text
Threat-model the agent's tool surface. Define per-tool schemas, least-privilege scopes, workspace
boundaries, explicit consent, risk-tiered confirmations, timeouts, output limits, audit trails,
and revocation. Treat prompts, retrieved documents, tool output, and generated plans as untrusted.
Enforce permissions in the host application, not in model instructions alone. Block arbitrary
shell execution and unrestricted file/network access unless separately authorized and sandboxed.
Test prompt injection, confused deputy, path traversal, exfiltration, and approval bypass.
```

## /ai-evaluation-observability

**Use when:** measuring model and agent quality in production.

```text
Create an evaluation plan for [AI FEATURE]. Define representative datasets, task success,
groundedness, retrieval quality, tool correctness, refusal behavior, latency, cost, privacy,
and user correction rate. Version prompts, models, schemas, and datasets. Run offline regression
evaluations before release and privacy-aware online monitoring after release. Separate model
quality from application bugs. Redact sensitive content and retain only the minimum telemetry.
```

## /ai-provider-fallback

**Use when:** supporting multiple model providers or local/remote fallback.

```text
Design a provider abstraction with explicit capability discovery, request/response normalization,
streaming semantics, cancellation, timeouts, retry policy, rate-limit handling, error taxonomy,
and per-provider configuration. Do not silently switch providers when privacy, residency, or
user settings prohibit it. Keep provider-specific features accessible without pretending all
models are equivalent. Test malformed responses, partial streams, quota exhaustion, and fallback
consent.
```

## Generative UI and AI safety gate

The app owns the component catalog, data authorization, and privileged actions. Validate every
model-produced structure before rendering. Test malicious or malformed output, prompt injection,
schema mismatch, offline behavior, model failure, data deletion, and permission revocation.
A generated interface must remain accessible and consistent with the host design system.
