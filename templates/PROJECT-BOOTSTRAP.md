# New Dictator application — bootstrap checklist

Use this checklist when creating a new application repository.

## 1. Establish the project
- [ ] Create a separate repository for the application.
- [ ] Copy `PROJECT-AGENTS.md` to the app root as `AGENTS.md`.
- [ ] Record the product goal, target users, constraints, and acceptance criteria.
- [ ] Identify language, framework, runtime, package manager, deployment target, and supported platforms from actual project files.
- [ ] Select relevant prompts from the central [DUCS command library](https://github.com/DictatorEG-coder/Dictator_Tools-/tree/main/docs/DUCS); do not apply unrelated commands.

## 2. Inspect before installing
- [ ] Inventory existing dependencies, scripts, tests, CI, and environment configuration.
- [ ] Check whether recommended tools are already available.
- [ ] Select only tools that fit the confirmed stack and workflow.
- [ ] Keep credentials in environment secrets or a managed secret store; never in Git.

## 3. Implement with the shared workflow
- [ ] Inspect → plan → implement → test → security review → report.
- [ ] Keep changes small and reviewable.
- [ ] Add tests alongside behavior changes.
- [ ] Use browser automation only when a runnable web UI exists.
- [ ] Use database/backend services only when the architecture requires them.

## 4. Apply specialist skills when relevant
- [ ] Independent code review of important changes.
- [ ] Risk-based automated test matrix and regression tests.
- [ ] Secret/token leakage prevention and dependency supply-chain review.
- [ ] Authorized security testing only after scope approval.
- [ ] Professional design tokens, font licensing, Arabic/Latin coverage, RTL/LTR, and accessibility checks where applicable.
- [ ] Use efficient model/reasoning settings for routine work; escalate only for complex/high-risk tasks.

## 5. Verify and document
- [ ] Run lint, type checks, unit/integration tests, and build where available.
- [ ] Document commands and any checks that could not be run.
- [ ] Review permissions, data handling, authentication, and deployment configuration.
- [ ] Record new reusable tools or lessons in the central `Dictator_Tools-` repository so other projects can benefit.

## 6. Keep boundaries clear
- [ ] App source, app dependencies, app data, and app secrets remain in the app repository/environment.
- [ ] Shared skills, templates, standards, DUCS prompts, and tool evaluations remain in the central toolkit.
- [ ] Never run active security tests against production or third-party systems without explicit authorization.
