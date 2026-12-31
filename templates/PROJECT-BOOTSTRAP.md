# New application — bootstrap checklist

Use this when creating a new Dictator application or adopting the shared toolkit in another project.

## 1. Establish the project
- [ ] Create a separate repository for application source.
- [ ] Copy PROJECT-AGENTS.md to the app root as AGENTS.md.
- [ ] Record product goal, target users, constraints and acceptance criteria.
- [ ] Identify actual language, framework, runtime, package manager, platforms and deployment target.
- [ ] Create PROJECT_STATE.md and docs/TEST_STATUS.md.

## 2. Select skills and tools
- [ ] Browse the central Dictator Tools Skills Catalog.
- [ ] Select only relevant skills; do not load the entire library for every task.
- [ ] Read DUCS command index when reusable prompts are useful.
- [ ] Verify external tool identity, license, version, permissions and install scripts.
- [ ] Check whether tools are already installed in the actual environment.
- [ ] Keep credentials in environment secrets or a managed secret store.

## 3. Work through the lifecycle
- [ ] Inspect the real codebase and reproduce existing defects.
- [ ] Write SPEC and acceptance criteria.
- [ ] Write PLAN with scope, non-goals, risks, files and verification.
- [ ] Obtain required approval before implementation.
- [ ] Implement the smallest reversible change.
- [ ] Add regression tests and run relevant quality/security checks.
- [ ] Review the diff and report evidence, limitations and unrun checks.

## 4. Platform checks
- [ ] Web: responsive layout, keyboard/accessibility, browser tests and performance.
- [ ] Android/Flutter: fresh install, signed upgrade, permissions, offline recovery, persistence and migrations.
- [ ] Backend: authentication, object-level authorization, validation, rate limits and safe retries.
- [ ] Database: indexes, query plans, migration/rollback and access-policy tests.
- [ ] Arabic/multilingual: RTL/LTR, mixed-script content, font coverage and locale formatting.
- [ ] Games: target-device profiling, save compatibility and multiplayer authority where relevant.

## 5. Verify and document
- [ ] Run lint, type checks, unit/integration tests and build where available.
- [ ] Review secret/dependency scan findings manually.
- [ ] Record exact commands and environment in docs/TEST_STATUS.md.
- [ ] Update PROJECT_STATE.md and relevant user/developer docs.
- [ ] Keep planned checks separate from completed checks.

## 6. Boundaries
- [ ] App source, app dependencies, app data and app secrets stay in the app repository/environment.
- [ ] Shared skills, templates, standards and tool evaluations stay in the central toolkit.
- [ ] No paid service, external permission, production mutation, destructive test or public release without required approval.
