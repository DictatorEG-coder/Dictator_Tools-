---
name: dictator-mobile-test-engineering
description: Plan and verify Android, Flutter, and cross-platform mobile tests from unit level through real-device UI and release-upgrade checks.
---

# Dictator Mobile Test Engineering

Use this skill when creating or changing Android/Flutter behavior, fixing mobile regressions, preparing releases, or validating APK updates.

## Required workflow
1. Identify the real framework, package ID, min/target SDK, supported devices, build variants and distribution/update path.
2. Write a test matrix before implementation: happy paths, validation/errors, offline/online, permissions, background/resume, persistence, upgrade and accessibility.
3. Preserve the user's existing features and data. Use disposable test accounts and test data.
4. Add the lowest-cost reliable tests first: unit, widget/UI, integration, then black-box device flows.
5. Run static analysis and release build checks; record exact commands, versions and outcomes.
6. Test on emulator or authorized physical device. Never assume a GitHub Actions build proves runtime behavior.
7. Verify upgrade installs preserve signing identity, package ID, database migrations and user data.
8. Review logs/screenshots for personal data and redact before attaching to issues or PRs.

## Framework strategy

### Android native
- Gradle unit tests for business logic.
- Instrumentation/UI tests for Android-specific integration.
- Android Lint and dependency checks.
- Maestro for black-box flows across screens and system dialogs.

### Flutter
- `flutter analyze` and `flutter test`.
- Widget tests for UI behavior.
- `integration_test` for in-app integration.
- Maestro for rendered UI journeys and system-level behavior.

### Maestro boundaries
- Run Maestro from a supported desktop/CI host with ADB and an emulator or test device.
- Use a disposable emulator/device; avoid clearing state or changing system settings on the user's personal phone without a test plan.
- Keep app IDs and test credentials in test configuration, never production secrets.
- A passing UI flow does not prove backend authorization or all device compatibility.

## Minimum release matrix
- Fresh install.
- Upgrade over previous signed version.
- Offline start and recovery after network returns.
- Permission denied and permission granted.
- App background/resume and process restart.
- Empty, loading, success, failure and retry states.
- Data persistence and database migration.
- Small-screen layout, RTL/Arabic text and accessibility labels where relevant.
- Crash-free core workflows on at least one representative Android version/device profile.

## Reporting
Separate tests that were run from tests that are only planned. Record environment, app build/version, test data assumptions, command, result, evidence and known gaps. Never claim a real-device test when only a build succeeded.
