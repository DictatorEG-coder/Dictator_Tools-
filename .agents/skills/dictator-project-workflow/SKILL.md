---
name: dictator-project-workflow
description: Reusable inspect-plan-implement-test-security workflow for any Dictator application or shared tooling repository.
---

# Dictator project workflow

Use this skill whenever planning, implementing, reviewing or testing software in a Dictator project.

## Apply the shared toolkit
1. Identify the application repository and read its local AGENTS.md, if present.
2. Consult the central toolkit README, Skills Catalog, TOOL-STATUS ledger and relevant templates.
3. For reusable prompts, consult docs/DUCS/README.md, resolve the alias in docs/DUCS/COMMAND-INDEX.md and load only the matching command prompt.
4. Reuse tools already available in the current environment; never assume a tool is installed because it appears in this repository.
5. Use dictator-skill-router to select only the focused skills needed for this task.
6. Keep application code, dependencies, configuration, data and secrets in that application's own repository/environment.

## Workflow
1. **Inspect:** establish language, framework, entry points, data flows, dependencies, scripts, tests and deployment context. Never infer a stack from the project name.
2. **Plan:** for meaningful work, state goal, non-goals, likely files, risks, acceptance criteria and verification plan.
3. **Approval:** pause for owner approval at the project's required SPEC/PLAN gates; never assume approval for paid, destructive, production or external actions.
4. **Implement:** make the smallest maintainable and reversible change; follow local conventions and reuse existing dependencies.
5. **Test:** reproduce defects where practical; add/update focused tests; run relevant tests, lint, type checks and build.
6. **Review security:** trace trust boundaries and authorization; validate scanner findings manually; test only owned or explicitly authorized targets.
7. **Report:** summarize changed files, checks actually run, results, limitations and manual actions still required.

## Efficiency and secret handling
- Use the least expensive available model/reasoning tier that reliably meets task complexity and risk; escalate selectively and never claim a model switch the host did not confirm.
- Retrieve only relevant files/ranges and avoid loading every skill into every request.
- Never print or commit tokens, passwords, private keys, cookies or secret values. Use supported secret injection, redaction and least privilege.

## Safety constraints
- Never expose secrets or place credentials in source control.
- Never test systems outside the owner's explicit authorization.
- Never run destructive or production-facing security tests by default.
- Do not install a new framework, database or large dependency set without evidence it is needed.
- Do not claim a tool is installed merely because setup instructions or configuration examples are stored in a repository.
- DUCS aliases are library conventions, not native commands in every AI platform; load the prompt text when needed.
