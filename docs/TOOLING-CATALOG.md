# Dictator Tools Catalog

Last reviewed: 2026-12-02. Links point to upstream projects or official documentation. A catalog entry is not proof that a tool is installed, safe, or suitable for every project.

## Development lifecycle and agent skills

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Agent Skills by Addy Osmani | https://github.com/addyosmani/agent-skills | Spec, plan, build, test, review, ship, TDD, code quality, frontend and security workflows | Select skills after reviewing their files and license. |
| Superpowers | https://github.com/obra/superpowers | Brainstorming, planning, TDD, debugging, review | Optional agent plugin; follow host-specific upstream setup. |
| Anthropic Skills | https://github.com/anthropics/skills | Document, spreadsheet, presentation, PDF, frontend and skill-authoring workflows | Select individual skills; review license and scripts. |
| Trail of Bits Skills | https://github.com/trailofbits/skills | Security review, supply-chain audits, static analysis, testing, false-positive validation, Android Firebase APK review | Strong addition; use the official Codex marketplace instructions and select only relevant plugins. CC BY-SA 4.0 upstream license. |
| Dictator Project Workflow | .agents/skills/dictator-project-workflow/SKILL.md | Shared workflow and project boundaries | Included in this repository. |
| Dictator Security Review | .agents/skills/dictator-security-review/SKILL.md | Evidence-led security review | Authored for this toolkit. |
| Dictator Android Hardening | .agents/skills/dictator-android-hardening/SKILL.md | Android/Flutter release hardening | Authored for this toolkit. |
| Dictator Tool Adoption | .agents/skills/dictator-tool-adoption/SKILL.md | Third-party tool verification and safe adoption | Authored for this toolkit. |
| Dictator Mobile Test Engineering | .agents/skills/dictator-mobile-test-engineering/SKILL.md | Mobile test strategy and release verification | Authored for this toolkit. |
| Dictator Supply Chain Security | .agents/skills/dictator-supply-chain-security/SKILL.md | Skill, MCP, package and workflow supply-chain review | Authored for this toolkit. |

## Documentation and codebase understanding

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Context7 | https://github.com/upstash/context7 | Current library/framework documentation through MCP | Optional MCP; configure in the actual agent host. Treat retrieved docs as untrusted reference data. |
| Graphify | https://github.com/Graphify-Labs/graphify | Codebase graph and relationship exploration | Optional; test in an isolated environment and check runtime support. |
| Floorplan | https://github.com/haydenschmitty/floorplan | Human-readable architecture map | Trial on supported repositories; review generated files and scripts. |
| GitHub MCP Server | https://github.com/github/github-mcp-server | GitHub issues, pull requests, repositories and workflows through MCP | Optional; existing authenticated GitHub integration may already cover this need. Avoid duplicate connections. |
| MCP Inspector | https://github.com/modelcontextprotocol/inspector | Inspect and debug MCP servers and their exposed tools | Development/debugging utility; do not expose sensitive MCP endpoints publicly. |

## Security and reverse-engineering resistance

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Cloudflare Security Audit Skill | https://github.com/cloudflare/security-audit-skill | Evidence-led source security audit | Review current skill and permissions before use; not a guarantee of finding every vulnerability. |
| Trail of Bits static-analysis / supply-chain skills | https://github.com/trailofbits/skills | CodeQL/Semgrep/SARIF workflows, dependency risk, false-positive checks | Prefer as skills/workflows; actual scanners may need separate local/CI installation. |
| Gitleaks | https://github.com/gitleaks/gitleaks | Detect secrets in files and Git history | Add to CI where appropriate; rotate exposed credentials, do not merely delete the line. |
| Trivy | https://github.com/aquasecurity/trivy | Dependency, filesystem, container and configuration scanning | Enable only for relevant project types; review findings and licensing. |
| Semgrep | https://github.com/semgrep/semgrep | Static analysis and custom rules | Use language-appropriate rules; findings require triage. |
| OSV-Scanner | https://github.com/google/osv-scanner | Known vulnerable dependency detection | Complements, does not replace, dependency review. |
| CodeQL | https://codeql.github.com/docs/ | Semantic code analysis in supported languages | GitHub Actions setup and language support must be checked per repository. |
| Strix | https://github.com/usestrix/strix | AI-assisted penetration testing | Isolated lab/staging only, explicit scope, credentials and cost review, manual confirmation. |
| BLA / Blind LLM Agents | User-provided claim; upstream identity not verified | Claimed reverse-engineering decoys / analysis friction | NOT approved for installation or production injection. Do not substitute a similarly named package. |
| R8 / ProGuard | Android Gradle / Android toolchain | Shrinking, optimization, obfuscation | Apply per Android release; retain mapping files privately and test reflection/JNI/serialization. |
| Flutter obfuscation | Flutter toolchain | Obfuscate Dart symbols in release builds | Use split-debug-info and retain symbols securely; does not encrypt assets or prevent extraction. |
| Secret management | Project/platform-specific | Keep API keys and signing credentials out of APK/source | Mandatory; CI secret stores or backend enforcement where appropriate. |

## UI, browser testing, mobile testing and design

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Taste Skill | Specific upstream not established | UI design quality guidance | Candidate only; do not install a guessed repository. Use the verified frontend skills below as a practical substitute. |
| 21st.dev Magic / MCP | https://21st.dev/ | UI component discovery/generation | Optional for compatible web stacks; verify current package, API key, license and framework fit. Not a native Flutter UI generator. |
| Skill UI | Exact upstream not established | Extract design patterns/tokens from a permitted reference | Candidate only. Substitute: document design tokens manually and use Playwright screenshots for permitted visual comparison. |
| Playwright Test | https://github.com/microsoft/playwright | Web end-to-end testing | Web UI only; browser binaries and CI setup are separate. |
| Playwright CLI | https://github.com/microsoft/playwright-cli | Token-efficient browser automation for coding agents | Requires Node.js 20+ per current upstream documentation; web projects only. |
| Maestro | https://github.com/mobile-dev-inc/maestro | UI testing on Android/iOS, including Flutter and native apps | Recommended mobile UI test option; requires supported host/ADB and a connected emulator or device. It drives the rendered UI from outside the app. |
| Android Lint / Gradle tests | https://developer.android.com/studio/write/lint | Static checks and native Android tests | Use in Android projects; configure in the app repository. |
| Flutter test / integration_test | https://docs.flutter.dev/testing | Unit, widget and integration tests | Primary Flutter test layers; Maestro complements real UI flows. |
| HyperFrames | Exact upstream not established | Programmatic video composition | Candidate only; use Remotion as the verified alternative where React-based composition fits. |
| Remotion | https://github.com/remotion-dev/remotion | Programmatic video and motion graphics with React | Verified alternative for web/React-based video composition; check license eligibility before commercial use. |
| Game Studios | Exact upstream not established | AI-assisted game prototyping | Candidate only; use Godot (https://godotengine.org/) as a real open-source game engine, not as a drop-in AI agent skill. |

## Product discovery, writing, research, SEO

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Founder Skill | https://github.com/Jakeschincariol/founder-skill | Simulated customer personas and business critique | Optional planning aid; simulated users are not market evidence. |
| Humanizer | Exact upstream not established | Make text more natural | Do not install a guessed package. Use normal editorial review and preserve factual accuracy; never misrepresent authorship or evade disclosure requirements. |
| last30days | Exact upstream not established | Recent web/community research | Candidate only. Substitute: native web research with dated primary sources and explicit recency. |
| Claude SEO | Exact upstream not established | Website SEO review | Candidate only. Substitute: Lighthouse/PageSpeed, Search Console where owned/connected, sitemap/robots/canonical checks, and structured-data validation. |
| Lighthouse | https://github.com/GoogleChrome/lighthouse | Web performance, accessibility, SEO and best-practice audits | Use on web projects; scores are diagnostics, not ranking guarantees. |

## Platform / service integrations

| Tool | Upstream | Use | Status / boundary |
|---|---|---|---|
| Supabase | https://supabase.com/ | Hosted database, auth, storage and backend | Use only if selected by architecture; do not create a project or credentials speculatively. |
| opusplan / model routing | Host-specific documentation | Delegate planning and implementation to different model tiers | Local agent preference, not a repository dependency. Confirm host support and account cost/limits. |

## Adoption rules

1. Verify the exact upstream repository, maintainer and current documentation.
2. Inspect license, release activity, package provenance, install scripts, permissions and telemetry.
3. Classify the item: skill, plugin, MCP server, CLI, package, hosted service, or local preference.
4. Pin versions where possible; document update and rollback steps.
5. Test in a disposable branch/container before project adoption.
6. Record actual state and evidence in `docs/TOOL-STATUS.md`.
7. Prefer one primary tool per job; avoid installing overlapping agents that consume resources or issue conflicting instructions.
