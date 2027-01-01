# Contributing to Dictator Tools

Thanks for helping improve Dictator Tools and DUCS.

## Development flow

1. Fork this repository on GitHub.
2. Clone your fork and create a focused branch from `main`.
3. Read the relevant project instructions, DUCS command pack, and specialist skill.
4. Make the smallest complete change that addresses the issue.
5. Run the relevant checks and inspect the final diff.
6. Update documentation, the skill catalog, and project state when needed.
7. Open a pull request against the upstream `main` branch with the purpose, implementation, verification, and limitations.

## Agent Skill contributions

Every skill must:
- Live in its own directory under `.agents/skills/` and contain `SKILL.md`.
- Have valid YAML frontmatter with a unique lowercase kebab-case `name` matching the directory.
- Explain when to use it, its scope, workflow, verification, and safety boundaries.
- Be focused, evidence-based, and free of secrets or unsupported claims.
- Be linked from `docs/SKILLS-CATALOG.md`.

Read [docs/SKILL-AUTHORING.md](docs/SKILL-AUTHORING.md) before adding or changing a skill.

## Checks

Run the repository's documented Markdown-link and Agent Skill metadata checks where available. If a check cannot be run locally, state that clearly in the pull request. Never report a check as passing unless it actually ran successfully.

## Licensing

This repository is distributed under the MIT License. Contributions are submitted under the same license unless explicitly stated otherwise. Preserve existing copyright and license notices. Do not copy third-party skills, code, images, or documentation unless their licenses permit redistribution and all attribution/notice requirements are met.

The MIT license does not change the license of separately maintained upstream projects linked from this repository.
