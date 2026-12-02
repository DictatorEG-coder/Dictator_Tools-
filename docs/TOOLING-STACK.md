# Dictator Tools — Tooling Stack

This is the concise adoption decision. The detailed inventory is in [TOOLING-CATALOG.md](TOOLING-CATALOG.md); setup steps are in [INSTALLATION-GUIDE.md](INSTALLATION-GUIDE.md); evidence is in [TOOL-STATUS.md](TOOL-STATUS.md).

## Shared workflow
- Dictator Project Workflow and the five additional Dictator skills in `.agents/skills/`.
- Addy Osmani Agent Skills and Superpowers, selected per task.
- Trail of Bits Skills for code auditing, supply-chain review and test engineering.
- Cloudflare Security Audit Skill for controlled source reviews.
- Context7 MCP when current library documentation is needed.

## Quality and security stack
- Gitleaks for accidental secret exposure.
- Trivy and OSV-Scanner for relevant dependency/configuration vulnerability checks.
- Semgrep and CodeQL for supported static analysis.
- MCP Inspector when developing or troubleshooting MCP servers.
- Review all findings manually; scanners do not establish exploitability by themselves.

## Testing by project type
- Android native: Gradle tests + Android Lint + Maestro UI flows.
- Flutter: `flutter analyze` + `flutter test` + `integration_test` + Maestro UI flows.
- Web: Playwright Test / Playwright CLI + Lighthouse.
- Games: engine-native tests; Godot is an option when the project actually uses Godot.
- Video composition: Remotion for React-based workflows, subject to license eligibility.

## Conditional tools
- Graphify and Floorplan: useful when codebase size/architecture justifies mapping.
- Strix: isolated, authorized penetration-testing lab only.
- 21st.dev: optional for compatible React/Tailwind web work, not native Flutter UI.
- Supabase: only when selected by architecture and explicit cost/security review.
- Founder Skill: simulation aid, not real customer validation.
- R8/ProGuard and Flutter obfuscation: per Android/Flutter release project.

## Candidates not to install by guesswork
- BLA / Blind LLM Agents.
- Taste Skill, Skill UI, Humanizer, last30days, Claude SEO, HyperFrames, Game Studios.
- Any package whose exact upstream identity, license or install scripts are unclear.

Use the verified alternatives in the catalog and installation guide. Do not stack overlapping tools without a concrete reason.

## Key distinction
A GitHub repository can distribute documentation and skills. It cannot install a CLI/MCP server into a developer device or activate a plugin in Codex/Claude Code by itself. Report only verified installation and test states.
