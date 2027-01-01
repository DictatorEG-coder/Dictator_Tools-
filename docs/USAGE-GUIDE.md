# Using Dictator Tools

Dictator Tools is a public toolkit of reusable agent instructions, domain skills, engineering templates, tool evaluations and DUCS prompt workflows. It is not a standalone IDE, app, MCP server or automatic installer.

## Fast start
1. Open the repository: https://github.com/DictatorEG-coder/Dictator_Tools-
2. Read README.md, the Skills Catalog and DUCS Quick Start.
3. Choose your coding environment: GitHub Copilot, Codex, Claude Code, Cursor or another agent that supports repository instructions/Agent Skills. Feature support differs by host and version.
4. Clone or download the repository, or copy only the relevant files into your project.
5. Start with the core workflow and load only relevant specialist skills.

## Use with an existing project
- Copy templates/PROJECT-AGENTS.md into your application repository as AGENTS.md.
- Read templates/PROJECT-BOOTSTRAP.md and create/update PROJECT_STATE.md and docs/TEST_STATUS.md.
- Copy relevant .agents/skills/<skill-name>/SKILL.md files into the matching supported skills directory for your coding agent, or reference them in your project instructions.
- Check the agent host's current documentation for the exact skills discovery path. Do not assume every editor automatically reads .agents/skills/.
- Keep app source, dependencies, production data and secrets in the app repository/environment.

## Use DUCS commands
DUCS aliases such as /analyze, /spec, /plan, /build, /test-all, /code-review and /release are names in a prompt library. They are not built-in slash commands in every AI product.

To use one:
1. Open docs/DUCS/COMMAND-INDEX.md.
2. Choose the relevant alias.
3. Open the linked command document and copy the full prompt section.
4. Paste it into your coding agent with the project context.
5. Follow the approval gates and verify the result.

For major changes use SPEC → PLAN → BUILD → TEST → REVIEW → SHIP. Pause for owner approval at the project's required gates.

## Use the skills
- Open docs/SKILLS-CATALOG.md.
- Pick only skills relevant to the current task.
- Give the agent the full skill file or install it using the supported mechanism for that host.
- Keep third-party skills separate until their source, license, scripts and permissions are reviewed.

## Sharing with other people
The repository is public, so anyone can view, fork, clone or download it under the repository's license. Before public distribution, add an explicit LICENSE file and verify that every included or referenced third-party asset/skill has compatible redistribution terms. Until then, users can inspect and try the original files, but do not claim the entire repository is open-source under a license that is not present.

Suggested sharing message:

"Dictator Tools is a reusable engineering toolkit with DUCS prompts, focused Agent Skills, project templates, testing/security guidance and tool setup notes. Browse the Skills Catalog and Usage Guide to select only what fits your project."

## Important limitations
- A skill file is an instruction document, not a running program.
- A DUCS alias is a prompt-library label, not a native command in every host.
- Tool setup commands must be run by the user in the correct environment.
- This repository does not install software on phones or grant plugin/MCP permissions.
- Never paste secrets into prompts or public issues.
- Do not run active security tests outside owned or explicitly authorized targets.
