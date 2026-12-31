# Security and Reverse-Engineering Resistance

## Threat model
Assume an attacker can download and inspect a distributed APK, desktop bundle, web assets, network traffic visible to their device, and public repository history. Client-side obfuscation raises analysis cost; it cannot make client code secret.

## Mandatory controls
- Keep private keys, signing passwords, API secrets, service-role tokens and privileged credentials out of application binaries and Git.
- Enforce authorization and sensitive business rules on a trusted backend where the product has a backend.
- Validate all external input and server responses.
- Use TLS and platform security APIs correctly; do not invent custom cryptography.
- Minimize debug symbols and source maps in public production artifacts; retain private symbols for crash analysis.
- Review third-party SDK permissions, telemetry and supply-chain provenance.
- Add dependency and secret scanning to CI where supported.

## Android / Kotlin
- Enable R8 minification and resource shrinking for release builds after reviewing the app's Gradle configuration.
- Keep mapping files private and associate them with exact release versions.
- Add narrowly scoped keep rules for reflection, JNI, serializers, dependency injection and plugin entry points.
- Test install, upgrade, deep links, notifications, background services, database migrations and crash reporting on release builds.
- Use Play Integrity or equivalent only when the threat model and distribution model justify it; never treat it as absolute proof of trust.

## Flutter / Dart
- Use release mode and Flutter obfuscation with split-debug-info where appropriate.
- Store symbol files securely for each build.
- Understand that assets, strings, endpoint URLs and embedded data can still be extracted.
- Test plugins, reflection-like runtime behavior, platform channels and stack traces after obfuscation.

## Python / Chaquopy / embedded engines
- Treat packaged bytecode and native libraries as extractable by a determined analyst.
- Move high-value secrets and privileged decisions out of the client.
- Do not claim compilation or packing is encryption.
- Verify licensing and compatibility before adding commercial protectors or custom packers.

## BLA / decoy injection
BLA is a claimed reverse-engineering-friction technique, not a security boundary. Before any use:
1. Verify exact upstream repository, maintainer, package ownership, license, release history and source.
2. Inspect all install and post-build scripts.
3. Build a clean baseline and a disposable instrumented copy.
4. Confirm injected code does not run on normal user paths, access user data, phone home, or alter permissions.
5. Measure binary size, startup time, memory, crashes, false-positive scanner results and real analysis cost.
6. Ensure deterministic removal and a clean rollback.
7. Keep release signing and integrity verification unchanged.
8. Do not claim it makes reverse engineering impossible.

## Security audit workflow
1. Static source review and dependency inventory.
2. Threat model and trust-boundary map.
3. Automated scanning with evidence collection.
4. Independent skeptic review of each finding.
5. Manual reproduction in a safe test environment.
6. Prioritized remediation with regression tests.
7. Retest and publish a report that distinguishes confirmed findings from hypotheses.

## Penetration testing
Strix or any active scanner may only target a disposable local lab or explicitly authorized staging environment. Define host, IPs, routes, accounts, time window, request limits and prohibited actions. Exclude production and third-party systems unless explicit authorization covers them. Never perform destructive tests by default.
