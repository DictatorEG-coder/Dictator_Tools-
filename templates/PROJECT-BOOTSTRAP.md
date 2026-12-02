# New Dictator application — bootstrap checklist

Use this checklist when creating a new application repository.

## 1. Establish the project
- [ ] Create a separate repository for the application.
- [ ] Copy `PROJECT-AGENTS.md` to the app root as `AGENTS.md`.
- [ ] Record the product goal, target users, constraints, and acceptance criteria.
- [ ] Identify language, framework, runtime, package manager, deployment target, and supported platforms from actual project files.
- [ ] Create `PROJECT_STATE.md` and `docs/TEST_STATUS.md` to preserve decisions, progress, known issues and test evidence.

## 2. Inspect before installing
- [ ] Inventory existing dependencies, scripts, tests, CI, and environment configuration.
- [ ] Check whether recommended tools are already available.
- [ ] Verify upstream identity, license, version, permissions and install scripts before adding tools.
- [ ] Select only tools that fit the confirmed stack and workflow.
- [ ] Keep credentials in environment secrets or a managed secret store; never in Git.

## 3. Implement with the shared workflow
- [ ] Use SPEC → PLAN → BUILD → TEST → REVIEW → SHIP.
- [ ] Keep changes small and reviewable.
- [ ] Add tests alongside behavior changes.
- [ ] Apply shared performance rules: DB indexes, avoid N+1 and SELECT *, paginate in batches of 20 with Load More, and cache static lists.
- [ ] Use browser automation only when a runnable web UI exists.
- [ ] Use Android/Flutter UI automation only on an emulator or authorized test device.
- [ ] Use database/backend services only when the architecture requires them.

## 4. Verify and document
- [ ] Run lint, type checks, unit/integration tests, and build where available.
- [ ] For Android/Flutter, test fresh install, upgrade, offline recovery, permissions, persistence and migrations.
- [ ] Review dependency and secret scan results; confirm findings manually.
- [ ] Document commands and any checks that could not be run.
- [ ] Review permissions, data handling, authentication, and deployment configuration.
- [ ] Record new reusable tools or lessons in the central `Dictator_Tools-` repository so other projects can benefit.

## 5. Keep boundaries clear
- [ ] App source, app dependencies, app data, and app secrets remain in the app repository/environment.
- [ ] Shared skills, templates, standards, and tool evaluations remain in the central toolkit.
- [ ] Never run active security tests against production or third-party systems without explicit authorization.
- [ ] Never merge or publish an official release without the owner's explicit approval.
