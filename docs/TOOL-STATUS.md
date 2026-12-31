# Tool Installation and Verification Status

Last reviewed: 2026-12-31.

This is an evidence ledger. Repository documentation does not install software on a developer device or agent host.

## Included Dictator-authored skills
All entries below are present as source files in this repository. They have been reviewed for structure, but have not all been installed into or smoke-tested with every supported agent host.

| Skill | Repository status | Runtime installation |
|---|---|---|
| dictator-project-workflow | Included; content reviewed | Host-specific |
| dictator-skill-router | Included; content reviewed | Host-specific |
| ducs-command-system | Included; content reviewed | Host-specific |
| ducs-code-reviewer | Included; content reviewed | Host-specific |
| ducs-authorized-security-testing | Included; content reviewed | Host-specific |
| ducs-test-engineer | Included; content reviewed | Host-specific |
| ducs-secret-guardian | Included; content reviewed | Host-specific |
| ducs-model-budget-router | Included; content reviewed | Host-specific |
| ducs-design-director | Included; content reviewed | Host-specific |
| ducs-architecture-performance | Included; content reviewed | Host-specific |
| ducs-supply-chain-observability | Included; content reviewed | Host-specific |
| dictator-security-review | Included; content reviewed | Host-specific |
| dictator-supply-chain-security | Included; content reviewed | Host-specific |
| dictator-tool-adoption | Included; content reviewed | Host-specific |
| dictator-android-hardening | Included; content reviewed | Host-specific |
| dictator-mobile-test-engineering | Included; content reviewed | Host-specific |
| dictator-frontend-engineering | Included; content reviewed | Host-specific |
| dictator-backend-api-engineering | Included; content reviewed | Host-specific |
| dictator-database-engineering | Included; content reviewed | Host-specific |
| dictator-web-testing | Included; content reviewed | Host-specific |
| dictator-accessibility-rtl | Included; content reviewed | Host-specific |
| dictator-godot-game-development | Included; content reviewed | Host-specific |
| dictator-data-privacy | Included; content reviewed | Host-specific |
| dictator-technical-documentation | Included; content reviewed | Host-specific |
| dictator-release-engineering | Included; content reviewed | Host-specific |
| dictator-incident-response | Included; content reviewed | Host-specific |

## External tools and skill ecosystems

| Tool | Status | Boundary / next action |
|---|---|---|
| Addy Osmani Agent Skills | Catalogued | Select individual skills; inspect source/license before installation. |
| Superpowers | Catalogued | Optional host plugin; follow current official setup. |
| Anthropic Skills | Catalogued | Select individual skills; preserve upstream license/notices. |
| Trail of Bits Skills | Catalogued | Upstream license noted as CC BY-SA 4.0; install selected plugins through official instructions. |
| Cloudflare Security Audit Skill | Catalogued | Review source and permissions before use. |
| Context7 | Catalogued | MCP configuration is host-specific; not installed here. |
| Graphify / Floorplan | Optional | Trial in an isolated repo only if codebase complexity justifies them. |
| Gitleaks, Trivy, Semgrep, OSV-Scanner, CodeQL | Catalogued | Add only to relevant app CI; not installed or configured here. |
| MCP Inspector | Catalogued | Optional MCP development/debugging utility. |
| Playwright Test / CLI | Catalogued | Web UI only; browser setup belongs to target host/CI. |
| Maestro | Catalogued | Mobile UI testing from supported desktop/CI host with ADB and emulator/device. |
| Android Lint / Gradle tests | App-specific | Enable in Android app repositories. |
| Flutter test / integration_test | App-specific | Enable in Flutter app repositories. |
| Remotion | Optional | Check license eligibility and current upstream terms before commercial use. |
| Lighthouse | Optional | Web projects only. |
| 21st.dev | Optional | Compatible React/Tailwind work only; check current API/license. |
| Strix | Restricted | Isolated, explicitly authorized lab only. |
| BLA / Blind LLM Agents | Not approved | Exact upstream identity/provenance not verified; do not install by guesswork. |
| Taste Skill, Skill UI, Humanizer, last30days, Claude SEO, HyperFrames, Game Studios | Unverified candidates | Use documented alternatives; do not install guessed packages. |
| Supabase / hosted services | Conditional | Architecture, privacy and cost approval required. |
| Model routing preferences | Host-specific | Only if the chosen agent host/account supports them. |

## Status vocabulary
- **Documented:** source and intended purpose are recorded.
- **Reviewed:** upstream information or source has been inspected.
- **Configured:** integration files/settings exist in a named environment.
- **Installed:** package/plugin is present in a named environment.
- **Tested:** a reproducible smoke test passed in that environment.
- **Approved:** safe and compatible for a named project and scope.

Never upgrade one status based on an assumption. The repository currently contains skills and setup guidance; it does not install external tools on the user's device.
