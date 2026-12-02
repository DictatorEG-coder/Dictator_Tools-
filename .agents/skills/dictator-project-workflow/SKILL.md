---
name: dictator-project-workflow
description: Apply Dictator_App's inspect-plan-implement-test-security workflow to software changes in this repository.
---

# Dictator_App project workflow

Use this skill whenever planning, implementing, reviewing, or testing changes in this repository.

1. Read the root `AGENTS.md` and relevant project documentation.
2. Inspect the repository to establish the actual language, framework, entry points, data model, and available scripts. Never infer a stack from the project name.
3. For a meaningful change, state the goal, non-goals, files likely to change, risks, and verification plan before editing.
4. Prefer a minimal, reversible implementation. Reuse existing dependencies and conventions.
5. Add or update tests that demonstrate the behavior. For defects, reproduce the failure before fixing it where practical.
6. For security-sensitive changes, trace trust boundaries and authorization. Confirm scanner findings manually; do not treat AI output as proof.
7. Run the relevant tests, lint, type checks, and build. If commands cannot be run in the current environment, say so explicitly and provide the exact next verification steps.
8. Summarize changed files, tests actually run, known limitations, and any manual action still required.

## Safety constraints

- Never expose secrets or place credentials in source control.
- Never test systems outside the owner's explicit authorization.
- Never run destructive or production-facing security tests by default.
- Do not install a new framework, database, or large dependency set without evidence it is needed.
- Do not claim a tool is installed merely because its setup instructions were documented.
