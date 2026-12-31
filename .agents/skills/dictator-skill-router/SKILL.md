---
name: dictator-skill-router
description: Select the smallest relevant set of Dictator Tools skills and DUCS prompts based on the user's task, project stack, risk and required deliverable.
---

# Dictator Skill Router

Use when a coding agent needs to decide which toolkit instructions to load.

## Routing rules
1. Read the target project's AGENTS.md and identify its actual stack, platform, task and constraints.
2. Always use dictator-project-workflow for meaningful engineering changes.
3. Load ducs-command-system only when a DUCS alias/prompt is requested or a reusable command is needed.
4. Select the smallest relevant specialist set from docs/SKILLS-CATALOG.md.
5. Do not load all skills by default; avoid duplicate instructions that compete.
6. Prefer the project's existing test framework and installed tools.
7. Add security/privacy/release skills when data, trust boundaries, distribution or production risk is involved.
8. If a skill or tool is unavailable, say so and continue with supported alternatives; do not claim installation.
9. Ask for explicit approval before destructive, production-facing, paid, publishing or external actions where project rules require it.

## Routing map
- Requirements, architecture, implementation, progress: dictator-project-workflow + relevant DUCS prompt.
- Code quality: ducs-code-reviewer.
- Security audit: dictator-security-review + ducs-secret-guardian; active testing also requires ducs-authorized-security-testing.
- Dependency, MCP, skill or CI trust: dictator-supply-chain-security + dictator-tool-adoption.
- Android/Flutter: dictator-mobile-test-engineering; release hardening: dictator-android-hardening.
- Web UI: dictator-frontend-engineering + dictator-web-testing.
- Backend/API/webhooks: dictator-backend-api-engineering.
- Database/schema/query/RLS: dictator-database-engineering.
- Arabic/RTL/accessibility: dictator-accessibility-rtl.
- Godot game: dictator-godot-game-development.
- Privacy/data sharing/retention: dictator-data-privacy.
- Docs/runbooks: dictator-technical-documentation.
- Release: dictator-release-engineering.
- Outage/compromise: dictator-incident-response.

## Context efficiency
Load only the full skill files needed for the current task. Prefer one task prompt plus one or two specialist skills. Do not repeat long policy sections in every prompt; link to the source of truth.
