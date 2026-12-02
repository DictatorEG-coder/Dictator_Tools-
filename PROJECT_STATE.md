# Dictator_Tools- Project State

Last updated: 2026-12-02

## Purpose
Central reusable engineering toolkit for all Dictator applications. Application source and secrets remain in their own repositories/environments.

## Existing baseline
- `AGENTS.md`
- `.agents/skills/dictator-project-workflow/SKILL.md`
- `docs/TOOLING-STACK.md`
- `templates/PROJECT-AGENTS.md`
- `templates/PROJECT-BOOTSTRAP.md`
- `SECURITY.md`

## Approved expansion scope
The owner explicitly authorized adding all tools and skills mentioned in the supplied messages, with broad repository-editing permission. Scope includes catalog entries, installation instructions, integration guidance, security controls, and status tracking.

## Changes in this branch
- Expanded README navigation and repository boundaries.
- Added a detailed tool catalog separating agent skills, MCP servers, CLIs, services, UI tools, security tools and local model preferences.
- Added installation guidance that distinguishes documentation from actual installation.
- Added Android, Flutter, embedded-code and BLA evaluation guidance.
- Added tool status ledger; unknown upstream identities remain explicitly unverified.
- No third-party tool was installed on the user's phone or agent host by these repository edits.
- No external security scan or penetration test was run.
- No application runtime or APK was modified.

## Safety decisions
- BLA remains blocked pending upstream provenance, license, script review and measurable isolated testing.
- Strix remains limited to authorized isolated targets.
- Playwright is web-project-only.
- Supabase is conditional on product architecture.
- Candidate tools with no exact upstream URL are documented but not installed by guesswork.
- No credentials or secrets are stored here.

## Verification still required
- Review all changed Markdown files and links.
- Run markdown/link validation in a local checkout or CI.
- Install and smoke-test each selected tool in the intended agent host.
- Create project-specific adoption records when tools are integrated into an application.
