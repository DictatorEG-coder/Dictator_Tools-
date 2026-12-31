# Dictator Tools — Skills Catalog

This is the human-readable index of reusable skills in this repository. Load only the skill(s) relevant to the task; do not load the entire catalog into every prompt.

## Core workflow
| Skill | Purpose |
|---|---|
| [dictator-project-workflow](../.agents/skills/dictator-project-workflow/SKILL.md) | Inspect → plan → implement → test → security review → report. |
| [dictator-skill-router](../.agents/skills/dictator-skill-router/SKILL.md) | Select the smallest relevant set of skills. |
| [ducs-command-system](../.agents/skills/ducs-command-system/SKILL.md) | Resolve DUCS aliases and load the exact prompt. |

## DUCS specialist skills
| Skill | Purpose |
|---|---|
| [ducs-code-reviewer](../.agents/skills/ducs-code-reviewer/SKILL.md) | Independent code review. |
| [ducs-authorized-security-testing](../.agents/skills/ducs-authorized-security-testing/SKILL.md) | Authorized, bounded security testing. |
| [ducs-test-engineer](../.agents/skills/ducs-test-engineer/SKILL.md) | Test strategy, matrix and regression coverage. |
| [ducs-secret-guardian](../.agents/skills/ducs-secret-guardian/SKILL.md) | Secret handling and leakage prevention. |
| [ducs-model-budget-router](../.agents/skills/ducs-model-budget-router/SKILL.md) | Model/context/token efficiency. |
| [ducs-design-director](../.agents/skills/ducs-design-director/SKILL.md) | Product design direction. |
| [ducs-architecture-performance](../.agents/skills/ducs-architecture-performance/SKILL.md) | Architecture and performance. |
| [ducs-supply-chain-observability](../.agents/skills/ducs-supply-chain-observability/SKILL.md) | Supply-chain and operational visibility. |

## Security, mobile and tool governance
| Skill | Purpose |
|---|---|
| [dictator-security-review](../.agents/skills/dictator-security-review/SKILL.md) | Evidence-led application security review. |
| [dictator-supply-chain-security](../.agents/skills/dictator-supply-chain-security/SKILL.md) | Third-party skill, MCP, package and CI review. |
| [dictator-tool-adoption](../.agents/skills/dictator-tool-adoption/SKILL.md) | Safe tool selection, installation and verification. |
| [dictator-android-hardening](../.agents/skills/dictator-android-hardening/SKILL.md) | Android/Flutter release hardening. |
| [dictator-mobile-test-engineering](../.agents/skills/dictator-mobile-test-engineering/SKILL.md) | Mobile test strategy and release matrix. |

## Application engineering
| Skill | Use when |
|---|---|
| [dictator-frontend-engineering](../.agents/skills/dictator-frontend-engineering/SKILL.md) | A web frontend exists. |
| [dictator-backend-api-engineering](../.agents/skills/dictator-backend-api-engineering/SKILL.md) | APIs, backend services, webhooks or jobs are involved. |
| [dictator-database-engineering](../.agents/skills/dictator-database-engineering/SKILL.md) | Schema, query, migration, RLS or backup work is needed. |
| [dictator-web-testing](../.agents/skills/dictator-web-testing/SKILL.md) | A browser-based web UI needs automated tests. |
| [dictator-accessibility-rtl](../.agents/skills/dictator-accessibility-rtl/SKILL.md) | Accessibility, Arabic, RTL/LTR or multilingual UI matters. |
| [dictator-godot-game-development](../.agents/skills/dictator-godot-game-development/SKILL.md) | The actual project uses Godot. |
| [dictator-data-privacy](../.agents/skills/dictator-data-privacy/SKILL.md) | Personal data, analytics, sharing or retention is involved. |
| [dictator-technical-documentation](../.agents/skills/dictator-technical-documentation/SKILL.md) | Developer docs, runbooks, API docs or release notes are needed. |
| [dictator-release-engineering](../.agents/skills/dictator-release-engineering/SKILL.md) | A build or release is being prepared. |
| [dictator-incident-response](../.agents/skills/dictator-incident-response/SKILL.md) | An outage, compromise or production incident occurs. |

## How to choose
1. Start with dictator-project-workflow for meaningful engineering changes.
2. Use ducs-command-system when a reusable DUCS prompt is needed.
3. Select one or two focused skills based on the actual task and stack.
4. Add security, privacy, QA or release skills when the risk warrants them.
5. Do not load or install unrelated skills just because they exist.

## Skill quality rules
Skills must be narrow, evidence-based, stack-aware, safe by default, and testable. See [Skill Authoring Guide](SKILL-AUTHORING.md). Third-party skills are not copied into this repository unless their license explicitly permits redistribution and attribution requirements are met.
