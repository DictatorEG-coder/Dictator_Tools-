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
The owner explicitly authorized adding all previously discussed tools and skills, suitable alternatives, and additional recommendations, with broad repository-editing permission. This does not authorize installing software into an inaccessible personal device, granting external OAuth permissions, spending money, or testing third-party systems.

## Changes in this branch
- Expanded the tool catalog and installation guide with verified alternatives and clearer host/framework boundaries.
- Added Trail of Bits security/testing skills as an upstream marketplace option.
- Added Playwright CLI for web automation and Maestro for Android/Flutter UI testing.
- Added security tool candidates: Gitleaks, Trivy, Semgrep, OSV-Scanner, CodeQL, and MCP Inspector.
- Added Remotion as a verified alternative for React-based programmatic video work, with license review required.
- Added replacements for unknown tools: frontend design skills, manual design-token extraction, dated web research, Lighthouse/Search Console, and Godot where relevant.
- Added two reusable skills: mobile test engineering and supply-chain security.
- Added a local Markdown link checker and GitHub Actions workflow for documentation quality.
- Updated project agent and bootstrap templates with the required workflow, security, performance, and mobile test standards.
- Added `docs/TEST_STATUS.md` to track checks and evidence.
- No third-party CLI/MCP/plugin was installed on the user's phone or agent host by these GitHub repository edits.
- No app runtime or APK was modified; no penetration test or production scan was run.

## Safety decisions
- BLA remains blocked pending exact upstream provenance, license, script review and measurable isolated testing.
- Strix remains limited to explicitly scoped authorized isolated targets.
- Maestro must run from a supported host with ADB/emulator or device; do not assume Termux on the user's phone is a supported host.
- Playwright is for web UI; Maestro and native/Flutter test layers cover mobile apps.
- Supabase and paid/hosted services remain conditional on architecture and explicit cost approval.
- No credentials, signing keys, or secrets are stored here.

## Verification still required
- Review all changed Markdown files and local links.
- Confirm the docs-check workflow passes after GitHub Actions runs.
- Install and smoke-test selected tools in their actual agent/CI environments.
- Create project-specific adoption records when tools are integrated into an application.
