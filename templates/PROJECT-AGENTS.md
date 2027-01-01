# Project agent instructions

Copy this file to an individual application repository as AGENTS.md, then add only project-specific requirements.

## Shared Dictator toolkit
- Read the central [Dictator Tools repository](https://github.com/DictatorEG-coder/Dictator_Tools-) and [Skills Catalog](https://github.com/DictatorEG-coder/Dictator_Tools-/blob/main/docs/SKILLS-CATALOG.md).
- Follow the core workflow: SPEC → PLAN → BUILD → TEST → REVIEW → SHIP.
- Use dictator-project-workflow for meaningful engineering work and dictator-skill-router to select only relevant specialist skills.
- Use DUCS prompts from docs/DUCS/COMMAND-INDEX.md when a reusable prompt is needed. DUCS aliases are prompt-library names, not native commands in every AI host.
- Check TOOL-STATUS.md and the target environment before claiming a tool is installed.

## Before implementation
- Inspect actual language, framework, runtime, package manager, entry points, data flows, APIs, database, dependencies, tests and deployment.
- Read existing project instructions and preserve approved behavior and visual identity.
- For meaningful changes, define scope, non-goals, affected files, risks and verification plan. Pause for required owner approval after SPEC/PLAN.

## Implementation and quality
- Prefer the smallest maintainable, reversible change.
- Reuse current dependencies and components; do not add frameworks/services speculatively.
- Add or update tests for behavior changes and defects.
- Run relevant lint, type checks, unit/integration tests and production build where available.
- Report exact commands, environment, outcomes and checks not run. A successful build is not proof of runtime correctness.

## Specialist skills
Load only what the task needs:
- Code review: ducs-code-reviewer.
- Security and secrets: dictator-security-review, ducs-secret-guardian.
- Active security testing: ducs-authorized-security-testing, only after explicit scope approval and in an isolated target.
- Supply chain/tool adoption: dictator-supply-chain-security, dictator-tool-adoption.
- Android/Flutter: dictator-mobile-test-engineering, dictator-android-hardening.
- Web: dictator-frontend-engineering, dictator-web-testing.
- Backend/API: dictator-backend-api-engineering.
- Database: dictator-database-engineering.
- Arabic/RTL/accessibility: dictator-accessibility-rtl.
- Godot: dictator-godot-game-development.
- Privacy/data: dictator-data-privacy.
- Documentation: dictator-technical-documentation.
- Release: dictator-release-engineering.
- Incident: dictator-incident-response.

## Security and privacy
- Validate inputs at trust boundaries and enforce authorization server-side.
- Never commit or print credentials, tokens, private keys, signing material or production data.
- Use maintained authentication/password-hashing libraries; never store plaintext passwords.
- Redact sensitive values from logs, screenshots, crash reports and prompts.
- Confirm scanner findings manually. Never run destructive or production-facing tests by default.

## Project independence
Keep application source, dependencies, configuration, production data and secrets in this repository/environment. The central toolkit stores reusable standards and skills; do not couple app runtime to it without a deliberate, reviewed dependency.
