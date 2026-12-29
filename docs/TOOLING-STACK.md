# Dictator projects tooling stack

Status is intentionally conservative because this toolkit repository contains no application source, package manifest, or framework configuration. A GitHub documentation commit is not the same as installing a tool on a developer machine.

## Adopt first (low-risk workflow tools)

| Tool | Purpose | Decision | Install / use |
|---|---|---|---|
| Agent Skills | Reusable task workflows | Adopt the skill format; add project-specific skills as needed | https://github.com/anthropics/skills and https://github.com/addyosmani/agent-skills |
| Superpowers | Brainstorming, planning, TDD, debugging, review | Recommended for Claude Code users | https://github.com/obra/superpowers |
| Context7 | Current library documentation | Recommended; use only when the stack is identified | https://github.com/upstash/context7 |
| Playwright | Browser automation and end-to-end tests | Recommended when a web UI exists | https://github.com/microsoft/playwright |
| Floorplan | Architecture mapping | Evaluate after source code is added | https://github.com/haydenschmitty/floorplan |
| Graphify | Codebase knowledge graph | Optional; evaluate on a non-trivial codebase | https://github.com/Graphify-Labs/graphify |

## Security (run only on owned/authorized code)

| Tool | Purpose | Decision | Prerequisites / caution |
|---|---|---|---|
| Cloudflare Security Audit Skill | Evidence-led code security review | Recommended for source review after code exists | https://github.com/cloudflare/security-audit-skill; review its current instructions before execution |
| Strix | AI-assisted penetration testing | Conditional; manual approval and isolated test target required | https://github.com/usestrix/strix; requires its supported runtime and model credentials; never point at production by default |
| BLA / BLA Agents | Add reverse-engineering friction | Not approved for installation yet | Verify upstream source, license, build compatibility, and measurable benefit first. Obfuscation is not a security boundary and can impair debugging/scanning. |

## Design and product discovery

| Tool | Purpose | Decision |
|---|---|---|
| Taste Skill | Frontend design guidance | Optional; choose one design system rather than stacking conflicting design agents |
| 21st.dev Magic | UI component discovery/generation | Optional; may require an API key and must be reviewed before use |
| Skill UI | Extract design tokens/patterns from a reference URL | Evaluate only with permission to inspect the reference; do not copy proprietary assets |
| Founder Skill | Simulated customer discovery and business critique | Optional planning aid only; simulated customers are not market validation |

## Related platform tools

- Supabase: use only if the product architecture selects Supabase; do not create a database or credentials speculatively.
- Claude Code model routing (for example, opusplan): a local editor/CLI preference, not a repository dependency. Configure per developer environment and verify current provider support.
- Anthropic skills: https://github.com/anthropics/skills

## Safe setup commands (run from a local project checkout)

These are reference commands, not commands executed by this GitHub integration:

```bash
# Discover/install skills from the skills.sh ecosystem (review each result first)
npx skills --help

# Context7 MCP (configure in the coding agent's MCP settings)
npx -y @upstash/context7-mcp --help

# Playwright package (only after confirming a Node.js web project)
npm install -D @playwright/test
npx playwright install

# Graphify (optional; install in an isolated Python environment)
uv tool install graphifyy
```

For Superpowers, follow the upstream repository's current installation instructions rather than pinning an unverified command here. For Strix and Cloudflare's audit skill, review upstream documentation and permissions before execution.

## Installation status

- Added to this repository: project operating rules and this reviewed tooling plan.
- Not installed: external CLIs, MCP servers, npm/Python dependencies, browser binaries, or editor plugins. This GitHub-only session cannot execute commands in a developer workstation or inspect a local runtime.
- Pending: inspect the real application source and select compatible versions, then add only the required dependencies and CI checks.
