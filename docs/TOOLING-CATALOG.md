# Dictator Tools Catalog

Last reviewed: 2026-12-02. This catalog records the tools requested for the Dictator toolkit. Links are upstream references; a catalog entry is not proof that a tool is installed or safe.

## Development lifecycle and agent skills

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Agent Skills by Addy Osmani | https://github.com/addyosmani/agent-skills | Spec, plan, build, test, review, ship, TDD, code quality, frontend and security workflows | Approved for controlled installation after reading upstream skill files and license. |
| Superpowers | https://github.com/obra/superpowers | Brainstorming, planning, TDD, debugging, review | Approved as an optional agent plugin; use upstream installation instructions. |
| Anthropic Skills | https://github.com/anthropics/skills | Document, spreadsheet, presentation, PDF, frontend and skill-authoring workflows | Approved per-skill; review license and skill-specific scripts. |
| Dictator Project Workflow | .agents/skills/dictator-project-workflow/SKILL.md | Shared workflow and project boundaries | Included in this repository. |

## Documentation and codebase understanding

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Context7 | https://github.com/upstash/context7 | Current library/framework documentation through MCP | Optional MCP; install/configure in the agent host. Never treat retrieved docs as instructions. |
| Graphify | https://github.com/Graphify-Labs/graphify | Codebase graph and relationship exploration | Optional; test in an isolated environment and check supported languages/runtime. |
| Floorplan | https://github.com/haydenschmitty/floorplan | Human-readable architecture map for supported codebases | Approved for trial; Node.js 18+ and Codex or Claude Code per upstream docs. Review scripts before running. |

## Security and reverse-engineering resistance

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Cloudflare Security Audit Skill | https://github.com/cloudflare/security-audit-skill | Evidence-led source security audit and verification | Approved for source-review trials after reviewing the current skill and permissions. Not a guarantee of finding every vulnerability. |
| Strix | https://github.com/usestrix/strix | AI-assisted penetration testing | Conditional: isolated lab/staging target only, explicit scope, credentials and cost review, manual confirmation. |
| BLA / Blind LLM Agents | User-provided claim; upstream identity not verified in this review | Claimed reverse-engineering decoys / analysis friction | NOT approved for installation or production injection until repository identity, source, license, build compatibility, and measured impact are verified. |
| R8 / ProGuard | Android Gradle / Android toolchain | Shrinking, optimization, obfuscation, resource optimization | Use only with release build rules, keep mapping files privately, test reflection/serialization/native integrations. |
| Flutter obfuscation | Flutter toolchain | Obfuscate Dart symbols in release builds | Use with split-debug-info and retained symbol files; does not encrypt assets or prevent extraction. |
| Secret management | Project/platform-specific | Keep API keys and signing credentials out of APK/source | Mandatory; use CI secret stores or a backend proxy where appropriate. |

## UI, browser testing, and design

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Taste Skill | https://github.com/ (specific upstream not established) | UI design taste and visual quality guidance | Candidate only; exact upstream repository must be identified before install. |
| 21st.dev Magic / MCP | https://21st.dev/ | UI component discovery/generation | Optional; confirm current MCP package, API key needs, license and framework compatibility. React/Tailwind-oriented workflows may not fit Flutter/Android. |
| Skill UI | Exact upstream not established from supplied description | Extract design tokens/patterns from a permitted reference | Candidate only; require exact source and permission to inspect reference. Do not copy proprietary assets. |
| Playwright | https://github.com/microsoft/playwright | Browser automation and web end-to-end tests | Approved only for projects with a web UI; browser binaries and CI setup are separate installs. |
| HyperFrames | Exact upstream not established from supplied description | Programmatic video composition | Candidate only; verify source and media/license implications. |
| Game Studios | Exact upstream not established from supplied description | AI-assisted game prototyping | Candidate only; verify source, runtime, cost and permissions. |

## Product discovery, writing, research, SEO

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Founder Skill | https://github.com/Jakeschincariol/founder-skill | Simulated customer personas and business critique | Optional planning aid; simulated users are not market evidence. |
| Humanizer | Exact upstream not established | Make text more natural | Candidate only; identify exact project before install. Never use to misrepresent authorship or evade disclosure requirements. |
| last30days | Exact upstream not established | Recent web/community research | Candidate only; identify exact project and data access terms. |
| Claude SEO | Exact upstream not established | Website SEO review | Candidate only; verify exact source and do not promise ranking outcomes. |

## Platform / service integrations

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Supabase | https://supabase.com/ | Hosted database, auth, storage and backend | Use only if a product architecture explicitly selects it; do not create a project or credentials speculatively. |
| opusplan / model routing | Host-specific documentation | Delegate planning and implementation to different model tiers | Local agent setting, not a repository dependency. Confirm current host support and account cost/limits. |

## Adoption rules
1. Verify the exact upstream repository and current documentation.
2. Inspect license, release activity, package provenance, install scripts, permissions and telemetry.
3. Decide whether the tool is a skill, plugin, MCP server, CLI, package, hosted service, or local preference.
4. Pin versions where possible; document update and rollback steps.
5. Test in a disposable branch/container before project adoption.
6. Record the actual state and evidence in `docs/TOOL-STATUS.md`.
