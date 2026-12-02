---
name: dictator-android-hardening
description: Review and harden Android and Flutter release builds against casual extraction, tampering and accidental secret exposure.
---

# Dictator Android and Flutter Hardening

This skill raises reverse-engineering cost; it must never promise that client code is impossible to extract.

## Before changing build configuration
- Inspect Gradle, Flutter version, build variants, plugins, JNI/native code, reflection, serializers, dependency injection and release signing.
- Identify the actual distribution channel and update/signature constraints.
- Preserve existing features and release identity.
- Write a plan and verification matrix before implementation.

## Android / Kotlin
- Evaluate R8 minification and resource shrinking for release builds.
- Add narrow keep rules only where runtime reflection/JNI/serialization requires them.
- Keep mapping files private and tied to exact version/build identifiers.
- Never embed GitHub tokens, signing credentials, service-role keys or private API secrets in APKs.
- Validate package name, version, update compatibility, installer behavior and signing continuity.

## Flutter / Dart
- Evaluate release-mode obfuscation with split-debug-info.
- Store symbol files securely per release.
- Remember that assets, strings, endpoints and embedded data remain extractable.
- Test plugins, platform channels, notifications, deep links and crash traces after obfuscation.

## Validation
- Compare baseline and hardened builds.
- Run unit, integration and release build tests.
- Install cleanly and upgrade over the previous signed build where possible.
- Test core workflows on supported devices.
- Confirm crash symbolication works with retained private symbols.
- Record size/startup/performance changes and any keep-rule exceptions.

## BLA or decoy code
Do not inject decoys until exact source, license, install scripts, runtime behavior and build compatibility are reviewed. Trial only on a disposable copy. Confirm clean rollback and measure actual benefit. Decoys are not a substitute for real security controls.
