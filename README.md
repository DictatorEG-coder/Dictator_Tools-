# Dictator_Tools- — Shared Engineering Toolkit

This repository is the **central, reusable engineering toolkit** for all current and future Dictator projects. It is not tied to one application. Application source code stays in its own repository; shared workflows, standards, templates, and tool evaluations live here.

## How every project uses this toolkit

1. Start each new application in its own repository.
2. Bring the shared rules into that application using `templates/PROJECT-AGENTS.md` and `templates/PROJECT-BOOTSTRAP.md`.
3. Read and apply the reusable `dictator-project-workflow` skill for planning, implementation, testing, and security review.
4. Use the **Dictator Ultimate Command System (DUCS)** for reusable, domain-specific AI engineering prompts. Start at [docs/DUCS/README.md](docs/DUCS/README.md).
5. Reuse approved tools and workflows from `docs/TOOLING-STACK.md`; do not reinstall or duplicate a tool without checking whether it is already available in the working environment.
6. Add project-specific tools only when the actual stack and requirements justify them. Keep app dependencies and secrets separate from this toolkit.

## Core working principles

- Inspect before changing; establish the real stack and runtime.
- Plan meaningful changes before implementation.
- Make small, reviewable, reversible changes.
- Test behavior and report exactly what was and was not verified.
- Apply security controls at trust boundaries; never commit credentials.
- Preserve application independence: shared standards do not mean shared app code or shared production data.

## Toolkit contents

- `AGENTS.md`: rules for maintaining this central toolkit.
- `.agents/skills/dictator-project-workflow/SKILL.md`: reusable inspect-plan-implement-test-security workflow.
- `.agents/skills/ducs-command-system/SKILL.md`: routes tasks through the DUCS command library.
- `.agents/skills/ducs-*/SKILL.md`: focused code review, authorized security testing, QA, secret protection, model/budget routing, design, architecture/performance, and supply-chain/observability skills.
- `.claude/skills/`: generated copy of `.agents/skills/` so Claude Code finds the skills. Edit the originals, then run `python3 scripts/sync_skills.py`.
- `scripts/`: `install.py` adds the toolkit to a project; `check.py` validates it.
- [docs/START-AR.md](docs/START-AR.md): دليل البداية بالعربي.
- `docs/DUCS/`: master prompt, command index, specialist playbooks, security/testing/design systems, command chains, and command generator.
- `templates/`: starter instructions to copy into each application repository.
- `docs/TOOLING-STACK.md`: evaluated tools, prerequisites, and honest installation status.
- `SECURITY.md`: security testing and disclosure boundaries.

## Current installation status

The shared workflow, DUCS documentation, and starter templates are stored in this Git repository. External CLIs, MCP servers, packages, browser binaries, and editor extensions are **not automatically installed** on every machine or project by storing their instructions here. Install them in the relevant environment only after checking compatibility and need.

## Security boundary

Only assess or test systems owned by the project or explicitly authorized for testing. Never run destructive or production-facing tests by default.
