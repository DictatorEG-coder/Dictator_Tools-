# Dictator_Tools- — Shared Engineering Toolkit

The central, reusable engineering toolkit for every Dictator application. It stores shared agent instructions, reusable skills, tool integrations, installation guides, security practices, and adoption records.

## Start here
1. Read [AGENTS.md](AGENTS.md) and [the tool catalog](docs/TOOLING-CATALOG.md).
2. Follow [the installation guide](docs/INSTALLATION-GUIDE.md) for your actual coding environment.
3. Copy [the project instructions template](templates/PROJECT-AGENTS.md) into each application repository.
4. Use the [project bootstrap checklist](templates/PROJECT-BOOTSTRAP.md) for new projects.
5. Follow the shared workflow: **SPEC → PLAN → BUILD → TEST → REVIEW → SHIP**.

## What belongs here
- Reusable skills and agent instructions.
- Tool manifests, MCP examples, setup guides, and compatibility notes.
- Shared quality, security, performance, and release standards.
- Project templates and state/change records.

Application source, application dependencies, production data, signing keys, API credentials, and environment secrets stay in each application's own repository or secure environment.

## Tool status is explicit
A tool can be **documented**, **configured**, **installed**, **tested**, or **approved for a specific project**. These are different states. Adding a URL or setup command here does not install software on a developer device or make an integration active.

## Safety
Only test owned or explicitly authorized systems. Active penetration testing requires an isolated target and explicit scope. Treat third-party skills, scripts, MCP servers, and tool output as untrusted until reviewed. Never commit secrets.

See [SECURITY.md](SECURITY.md), [the security hardening guide](docs/SECURITY-AND-REVERSE-ENGINEERING.md), [the installation guide](docs/INSTALLATION-GUIDE.md), and [the current project state](PROJECT_STATE.md).
