# Native Desktop and Operating-System Integration

Inspect the actual platform, versions, lifecycle, trust boundaries, licensing, and operational requirements before selecting tools. These prompts are engineering guides, not a substitute for platform policy or legal review.

## /native-desktop-architecture

**Goal:** Native desktop architecture.

Window lifecycle, process model, platform APIs, packaging, and OS integration boundaries.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /desktop-windowing-and-multiwindow-ux

**Goal:** Desktop windowing and multi-window UX.

Window state, restoration, snapping, dialogs, multi-monitor, and accessibility.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /system-tray-and-background-services

**Goal:** System tray and background services.

Tray menus, startup behavior, background tasks, graceful shutdown, and user consent.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /native-file-associations-and-deep-links

**Goal:** Native file associations and deep links.

URL schemes, file handlers, protocol registration, validation, and safe routing.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /desktop-notifications-and-action-center

**Goal:** Desktop notifications and action center.

Permission, grouping, actions, throttling, privacy, and platform conventions.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /native-clipboard-and-drag-drop

**Goal:** Native clipboard and drag-and-drop.

Clipboard formats, file transfer, drag payloads, sanitization, and cross-process safety.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /desktop-filesystem-and-shell-integration

**Goal:** Desktop filesystem and shell integration.

File pickers, shell verbs, bookmarks, sandbox permissions, and path portability.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /desktop-auto-update-and-code-signing

**Goal:** Desktop auto-update and code signing.

Signed manifests, artifact verification, staged rollout, rollback, and trust chains.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /webview-native-bridge-security

**Goal:** WebView and native bridge security.

Capability allowlists, origin validation, IPC schemas, CSP, and privilege separation.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /desktop-accessibility-and-native-input

**Goal:** Desktop accessibility and native input.

UI Automation, accessibility APIs, keyboard navigation, IME, high contrast, and input methods.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /desktop-power-and-resource-lifecycle

**Goal:** Desktop power and resource lifecycle.

Suspend/resume, idle policy, process priority, memory pressure, and battery behavior.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /desktop-installer-and-uninstaller-engineering

**Goal:** Desktop installer and uninstaller engineering.

Per-user/system installs, upgrades, rollback, data preservation, and clean uninstall.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /desktop-cross-platform-compatibility

**Goal:** Desktop cross-platform compatibility.

OS-specific APIs, filesystem semantics, display scaling, locale, and capability detection.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## Shared quality gates

- Use least privilege and explicit user consent for OS integration and data collection.
- Keep schemas, manifests, artifacts, and update paths verifiable and versioned.
- Test interruption, rollback, compatibility, and partial failure—not only successful installation or requests.
- Separate runtime licenses, plugins, assets, patents, hosted services, and distribution terms.
- Require explicit approval for destructive, production, signing-key, or externally visible operations.
