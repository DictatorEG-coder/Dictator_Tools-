# Dictator_App — Engineering Tooling

This repository is the engineering foundation for Dictator_App. The application source has not yet been added; do not assume a framework, runtime, database, or deployment target until the actual application code is available.

## Working principles

1. Inspect before changing. Identify the stack, entry points, data flows, build and test commands before installing dependencies.
2. Plan before implementation. Keep changes small, reviewable, and reversible.
3. Test behavior, not just syntax. Add focused tests and verify the production build when a runnable app exists.
4. Security is evidence-led. Report reproducible findings with affected paths, impact, and remediation; do not claim an issue is verified without evidence.
5. Minimize dependencies and secrets. Prefer maintained, least-privilege tools; never commit credentials.
6. Preserve existing behavior and user data. Use a feature branch and review changes before merging.

## Tooling roadmap

See [docs/TOOLING-STACK.md](docs/TOOLING-STACK.md) for the approved tool shortlist, setup commands, prerequisites, and installation status.

## Current state

- Repository foundation: initialized.
- Application source and framework: not yet present.
- Tool installation: documented where safe; environment-dependent tools are pending a project checkout and local runtime.
- Security testing: do not run active penetration tests against production or third-party systems. Use only owned, explicitly authorized targets.
