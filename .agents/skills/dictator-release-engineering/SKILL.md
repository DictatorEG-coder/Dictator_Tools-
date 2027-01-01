---
name: dictator-release-engineering
description: Prepare safe, reproducible software releases with versioning, CI artifacts, signing continuity, changelogs, rollback and update compatibility.
---

# Dictator Release Engineering

Use for Android APK/AAB, desktop, web and backend releases.

## Before release
- Confirm release owner, target channel, version scheme, supported platforms and rollback plan.
- Inspect CI workflow, dependency lockfiles, signing configuration, environment secrets and previous release metadata.
- Confirm the release commit and working tree are understood.
- Generate a changelog from verified changes; do not invent features or claim untested fixes.

## Build integrity
- Use reproducible or traceable build inputs and pinned dependencies where practical.
- Keep signing keys, certificates, mapping files and debug symbols private.
- Verify artifact checksum, package ID, version code/name, architecture and permissions.
- Ensure CI does not print secrets and uses least-privilege tokens.
- Preserve signing identity and update compatibility for Android applications.

## Validation
- Run unit, integration, static analysis and production build checks.
- Test fresh install and upgrade over the last supported release.
- Verify database migration, offline recovery, deep links, notifications and core flows as applicable.
- Inspect release notes, artifact links and provenance before publishing.

## Rollback and report
Define rollback trigger, previous artifact, data migration compatibility and owner. Report commit, artifact hash, tests, approvals, release destination and any manual step. Never publish or deploy without explicit owner approval.
