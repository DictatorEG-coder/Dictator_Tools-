# Dictator Tools — Tooling Stack

This file is the concise decision summary. The detailed inventory is in [TOOLING-CATALOG.md](TOOLING-CATALOG.md); setup steps are in [INSTALLATION-GUIDE.md](INSTALLATION-GUIDE.md); actual installation evidence is in [TOOL-STATUS.md](TOOL-STATUS.md).

## Adopt as shared workflow
- Dictator Project Workflow (included).
- Addy Osmani Agent Skills (selected skills, not blindly every skill).
- Superpowers (optional agent plugin).
- Anthropic Skills (select individual skills).
- Cloudflare Security Audit Skill (controlled source audits).

## Adopt conditionally by project
- Context7 MCP: when current library documentation is needed.
- Graphify and Floorplan: when repository size/architecture makes mapping useful.
- Playwright: only for web interfaces.
- Strix: isolated, authorized penetration-testing lab only.
- R8/ProGuard and Flutter obfuscation: per Android/Flutter release project.
- 21st.dev: when framework and design workflow fit.
- Supabase: only when chosen by the architecture.
- Founder Skill: planning simulation, not real customer validation.

## Candidates awaiting identity / safety verification
- BLA / Blind LLM Agents.
- Taste Skill, Skill UI, Humanizer, last30days, Claude SEO, HyperFrames, Game Studios.
- Any similarly named package without an exact upstream repository.

Do not guess package names or install commands for these candidates. Verify repository ownership, source, license, install scripts, permissions, release integrity, compatibility and rollback first.

## Key distinction
A GitHub repository can distribute documentation and skill files. It cannot install a CLI/MCP server into the user's device or activate a plugin in Codex/Claude Code by itself. Refer to TOOL-STATUS.md and report only verified installation/test states.
