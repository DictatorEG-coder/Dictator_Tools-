# Project agent instructions

Copy this file to an individual Dictator application's root as `AGENTS.md`, then add only project-specific requirements.

## Shared toolkit
Follow the reusable Dictator engineering workflow and consult the central `Dictator_Tools-` repository for shared standards, skills, templates, and tool decisions. Reuse tools already installed in the active environment; verify availability rather than assuming it.

Use the relevant reusable skills when they are available:
- `dictator-project-workflow` for SPEC → PLAN → BUILD → TEST → REVIEW → SHIP.
- `dictator-security-review` for authorized source and API security reviews.
- `dictator-android-hardening` for Android/Flutter release protection and signing continuity.
- `dictator-tool-adoption` before adding third-party tools.
- `dictator-mobile-test-engineering` for Android/Flutter test matrices and release checks.
- `dictator-supply-chain-security` before trusting skills, MCP servers, packages, plugins or CI actions.

## Before implementation
- Inspect the real stack, architecture, entry points, data flows, dependencies, scripts, and tests.
- Read existing project instructions and preserve established conventions.
- For meaningful work, provide a concise plan with scope, risks, and verification steps.
- Do not write implementation code before the requested SPEC and PLAN are agreed.

## Implementation and quality
- Prefer the smallest maintainable, reversible change.
- Add or update tests for behavior changes and defects.
- Run relevant lint, type checks, tests, security checks, and production build when available.
- Apply the shared performance rules where relevant: indexed frequent database searches, no N+1 queries, no SELECT *, 20-item pagination with Load More, and caching for static lists.
- Report exactly which checks ran and their outcomes; a successful build is not proof of runtime correctness.

## Security and privacy
- Validate inputs at trust boundaries and enforce authorization server-side.
- Never commit credentials, tokens, private keys, signing material, or production data.
- Use maintained libraries for authentication and password hashing; never store plaintext passwords.
- Scope security scans and penetration tests to owned or explicitly authorized targets.
- Manually confirm security findings before applying fixes.
- Keep Android signing keys, R8 mapping files, and Flutter symbol files private.
- Never embed GitHub tokens or privileged API secrets in an APK.

## Mobile release checks
- Verify package ID, version, signing identity, install/upgrade behavior, migrations, offline recovery and permissions.
- For Flutter use `flutter analyze`, `flutter test` and applicable `integration_test` flows.
- For Android use Gradle tests and Android Lint.
- Use Maestro only from a supported host with ADB and a test emulator/device; use Playwright only for web UI.

## Project independence
- Keep this application's source, dependencies, configuration, data, and secrets in this repository/environment.
- Do not couple application runtime to the central toolkit repository unless a deliberate, reviewed dependency is required.
- Do not add frameworks, databases, or large dependencies speculatively.
- Never merge or publish a release without the owner's explicit approval.
