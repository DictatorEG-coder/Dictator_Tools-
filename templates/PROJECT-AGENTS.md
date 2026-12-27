# Project agent instructions

Copy this file to an individual Dictator application's root as `AGENTS.md`, then add only project-specific requirements.

## Shared toolkit
Follow the reusable Dictator engineering workflow and consult the central `Dictator_Tools-` repository for shared standards, skills, templates, and tool decisions. Reuse tools already installed in the active environment; verify availability rather than assuming it.

For reusable AI development prompts, consult the [DUCS command library](https://github.com/DictatorEG-coder/Dictator_Tools-/tree/main/docs/DUCS) or copy the relevant DUCS documents into the project context. DUCS slash aliases are library conventions, not native commands in every AI platform.

## Before implementation
- Inspect the real stack, architecture, entry points, data flows, dependencies, scripts, and tests.
- Read existing project instructions and preserve established conventions.
- For meaningful work, provide a concise plan with scope, risks, and verification steps.

## Implementation and quality
- Prefer the smallest maintainable, reversible change.
- Add or update tests for behavior changes and defects.
- Run relevant lint, type checks, tests, and production build when available.
- Report exactly which checks ran and their outcomes.

## Specialist workflows
- Load only the relevant DUCS skills for independent code review, QA, model/token budgeting, design/typography, architecture/performance, and supply-chain review.
- Require explicit target authorization and bounded scope before active penetration testing; use isolated environments and synthetic data.
- Use risk-based tests and report passed, failed, skipped, and not-run checks separately.

## Security and privacy
- Validate inputs at trust boundaries and enforce authorization server-side.
- Never commit credentials, tokens, private keys, or production data.
- Never print secret values in logs, prompts, screenshots, CI output, or reports; rotate suspected exposed credentials through the provider.
- Use maintained libraries for authentication and password hashing; never store plaintext passwords.
- Scope security scans and penetration tests to owned or explicitly authorized targets.
- Manually confirm security findings before applying fixes.

## Project independence
- Keep this application's source, dependencies, configuration, data, and secrets in this repository/environment.
- Do not couple application runtime to the central toolkit repository unless a deliberate, reviewed dependency is required.
- Do not add frameworks, databases, or large dependencies speculatively.
