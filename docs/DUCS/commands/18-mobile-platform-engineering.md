# Advanced Mobile Platform Engineering

These commands deepen Android/iOS engineering beyond generic app scaffolding. Always inspect the actual framework and platform versions first; do not migrate a working project to a new toolkit just because it is fashionable.

## /android-platform-architecture

**Use when:** designing a maintainable Android application.

```text
Act as a senior Android platform architect for [APP]. Inspect Gradle, modules, SDK levels,
manifest, dependency graph, navigation, state management, persistence, networking, background
work, and current tests. Design boundaries for UI, domain, data, platform integrations, and
feature modules appropriate to the project's size. Define lifecycle ownership, coroutine scopes,
structured concurrency, cancellation, state restoration, dependency injection, error mapping,
offline behavior, and migration strategy. Prefer Android platform APIs and stable libraries where
they fit. Avoid architecture layers with no practical value. Deliver an architecture decision
record, incremental plan, and testable vertical slice.
```

## /jetpack-compose-quality

**Use when:** implementing or auditing Compose interfaces.

```text
Audit [SCREEN/FEATURE] in Jetpack Compose. Check state hoisting, stable parameters, recomposition,
remember/derivedStateOf use, effect lifetimes, lifecycle-aware collection, lazy list keys,
navigation state, accessibility semantics, focus, keyboard/IME, window insets, adaptive layouts,
dark/high-contrast themes, previews, and UI tests. Identify unnecessary recomposition and expensive
work on the main thread. Verify scroll restoration, process recreation, and configuration changes.
Do not add remember or derivedStateOf mechanically; explain each optimization with evidence.
```

## /android-lifecycle-resilience

**Use when:** making an Android feature survive real device conditions.

```text
Test [FEATURE] against Android lifecycle and system behavior: process death, activity recreation,
rotation/resizing, app background/foreground, permission revocation, notification denial,
Doze/App Standby, battery restrictions, low memory, storage pressure, network changes, and OS
version differences. Define which state is transient, saved, persisted, or safely recomputable.
Use WorkManager only for deferrable persistent work and foreground services only for qualifying
user-visible work under current platform policy. Add cancellation, idempotency, retry/backoff,
and recovery tests. Report tested API levels and devices.
```

## /android-permissions-privacy

**Use when:** implementing sensitive Android capabilities.

```text
Review [CAPABILITY] using least privilege. Request permissions in context, explain the user value,
support denial and revocation, and avoid broad storage, contacts, location, microphone, camera,
accessibility, or notification access when a narrower API works. Prefer scoped storage, Photo
Picker, document picker, and system intents where appropriate. Verify exported components,
intent filters, deep links, pending intents, backup rules, secure storage, cleartext traffic,
and sensitive-data logging. Test permission state transitions and OS-version behavior.
```

## /ios-platform-quality

**Use when:** designing or auditing an iOS application.

```text
Inspect the actual Swift/SwiftUI/UIKit architecture and supported iOS versions. Review app and
scene lifecycle, navigation, state ownership, structured concurrency and task cancellation,
background execution limits, local persistence, keychain use, privacy manifests, entitlements,
universal links, permissions, notifications, accessibility, Dynamic Type, VoiceOver, localization,
and App Store requirements. Use current Apple platform guidance and avoid assuming background
work can run indefinitely. Verify on real devices where possible and report simulator-only checks.
```

## /cross-platform-parity

**Use when:** maintaining a shared Flutter/React Native/KMP codebase across platforms.

```text
Create a platform parity matrix for [FEATURE]. Separate shared domain behavior from platform-specific
UI, lifecycle, permissions, storage, notifications, media, navigation, and accessibility. Define
where native APIs are required and how bridges are versioned, typed, tested, and failure-contained.
Do not force identical UI where platform conventions differ. Verify feature behavior, data
consistency, localization, and release packaging on each supported platform.
```

## /mobile-offline-first

**Use when:** a mobile feature must work through weak or absent connectivity.

```text
Design an offline-first data flow for [FEATURE]. Define local source of truth, remote synchronization,
outbox/inbox, idempotency keys, conflict policy, ordering, tombstones, schema migration, retry and
backoff, bandwidth constraints, attachment upload resumption, and visible sync status. Handle
clock skew, duplicate delivery, partial success, account switching, and logout data cleanup.
Test airplane mode, reconnect, process death, concurrent edits, and server rejection. Never imply
a write is synced until the server confirms it.
```

## /mobile-media-pipeline

**Use when:** handling camera, images, documents, audio, or video on mobile.

```text
Audit [MEDIA FLOW] from acquisition to playback/export. Check content URI handling, scoped access,
metadata, MIME sniffing, file size limits, orientation, color space, EXIF privacy, thumbnails,
hardware decoding, codec compatibility, memory pressure, streaming, background work, and cleanup.
Use bounded buffers and lifecycle-aware cancellation. Test malformed files, large media, rotation,
low storage, interrupted transfers, and devices with different codecs. Never trust filename or
extension as proof of media type.
```

## /mobile-release-engineering

**Use when:** preparing reliable Android/iOS releases.

```text
Audit release readiness for [APP]. Verify package/bundle identifiers, versioning, signing ownership,
build variants, secrets, permissions, privacy disclosures, dependency licenses, symbols/mapping
files, crash reporting, migration compatibility, staged rollout, update behavior, rollback limits,
and store policy. Reproduce release builds in CI without exposing signing credentials. Distinguish
debug success from release success. Never replace signing keys or publish without explicit approval.
```

## /mobile-performance-lab

**Use when:** improving mobile responsiveness, startup, battery, and memory.

```text
Measure cold/warm startup, frame timing, dropped frames, main-thread stalls, memory, allocations,
network bytes, image decode, database latency, battery/thermal behavior, and background wakeups
on representative low/mid/high devices. Use platform profilers and repeatable scenarios. Optimize
the measured bottleneck, compare before/after, and preserve accessibility and correctness.
```

## /mobile-accessibility

**Use when:** validating mobile accessibility beyond visual appearance.

```text
Test [APP] with TalkBack/VoiceOver, keyboard/switch access where supported, large text,
display scaling, contrast, reduced motion, focus order, semantics, touch target size, captions,
and localization. Ensure custom controls expose correct roles, labels, values, and actions.
Test complete tasks, not only isolated widgets. Record platform, OS version, and assistive
technology used.
```

## Mobile acceptance gate

Verify supported OS versions, real devices, lifecycle/process death, offline recovery, permission
revocation, accessibility, localization, release signing, and resource usage. Mark simulator-only
and untested device behavior honestly.


## Motion for mobile platforms

Use native motion primitives appropriate to Android/iOS and respect system animation scale/reduced-motion settings. Keep transitions short, interruptible, lifecycle-safe, and responsive to touch; avoid blocking navigation or delaying primary actions. Profile dropped frames, GPU overdraw, memory churn, and battery on representative physical devices. Verify behavior during rotation, background/resume, low-power mode, and accessibility settings. Do not add a web animation framework to a native app unless the project already uses a compatible web runtime.
