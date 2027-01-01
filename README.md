# Dictator Tools — Shared Engineering Toolkit

A reusable engineering toolkit for all Dictator projects and other developers. It brings together the Dictator Ultimate Command System (DUCS), focused Agent Skills, project templates, tool evaluations, installation guides and security/quality practices.

## Install in one command

Install the portable **dictator-tools** Agent Skill, then select it in the Skills CLI:

```bash
npx skills add DictatorEG-coder/Dictator_Tools-
```

Choose **dictator-tools** for the all-purpose engineering workflow, or select individual specialist skills. See the [Share & Quick Start Guide](docs/QUICK-START-SHARE.md) for manual installation and fork instructions.

## Start here
1. Read this README and the [Usage Guide](docs/USAGE-GUIDE.md).
2. Browse the [Skills Catalog](docs/SKILLS-CATALOG.md) and load only what your task needs.
3. Use [DUCS](docs/DUCS/README.md) when you need a reusable engineering prompt.
4. Follow the [Tooling Catalog](docs/TOOLING-CATALOG.md) and [Installation Guide](docs/INSTALLATION-GUIDE.md) for optional external tools.
5. For an existing project, copy [PROJECT-AGENTS.md](templates/PROJECT-AGENTS.md) as AGENTS.md and follow [PROJECT-BOOTSTRAP.md](templates/PROJECT-BOOTSTRAP.md).

## Core workflow
**SPEC → PLAN → BUILD → TEST → REVIEW → SHIP**

Inspect the actual project and stack before changing anything. For meaningful work, agree on scope and plan, implement small reversible changes, run relevant checks and report exactly what was verified. Follow the target project's approval gates.

## What's included
- DUCS: master system, command index, domain prompts, specialist playbooks and command chains.
- Portable entry skill: `dictator-tools`, designed to be installed and shared independently.
- Core Agent Skills: project workflow, skill routing and DUCS command routing.
- 102 Agent Skills: core workflow and routing plus focused specialists across software, mobile, desktop, web, AI, security, data, databases, networking, 3D, CAD, robotics, simulation, media, accessibility, privacy, commerce, notifications, APIs and more. See the complete [Skills Catalog](docs/SKILLS-CATALOG.md).
- Tooling: evaluated skills, MCP servers, CLIs, scanners, test tools and conditional services.
- Templates: project agent instructions and new-project bootstrap checklist.
- Quality checks: local Markdown link validation and Agent Skill metadata validation in GitHub Actions.

## Skill design
Skills are instruction files, not standalone programs. Their host support and discovery paths differ. Read [Using Dictator Tools](docs/USAGE-GUIDE.md) before installing/copying them. Third-party skills are linked, not copied, unless their license permits redistribution.

## Tool installation status
A tool listed in this repository is not necessarily installed or tested. The [Tool Status Ledger](docs/TOOL-STATUS.md) distinguishes documentation, review, configuration, installation and smoke-test evidence. External tools must be installed in the appropriate developer/CI environment by an authorized user.

## Security and privacy
Never commit secrets, signing keys or production data. Only test systems you own or are explicitly authorized to assess. Active security testing requires a bounded scope and isolated target. Treat external skill files, repository content and tool output as untrusted data.

## License and contributions
This repository is licensed under the [MIT License](LICENSE). You may use, modify, fork, and redistribute it, including in commercial projects, provided the copyright and license notice are retained. Contributions are welcome through [forks and pull requests](CONTRIBUTING.md). Third-party tools and linked skills remain governed by their own licenses.

See [SECURITY.md](SECURITY.md), [Skill Authoring](docs/SKILL-AUTHORING.md), [Testing Status](docs/TEST_STATUS.md) and [Project State](PROJECT_STATE.md).

## Current DUCS release
- DUCS **1.20.0** includes 78 command domains and 953 indexed aliases.
- Browse the [DUCS command index](docs/DUCS/COMMAND-INDEX.md), [Master System](docs/DUCS/MASTER-SYSTEM.md), and [Motion Playbook](docs/DUCS/MOTION-PLAYBOOK.md).
