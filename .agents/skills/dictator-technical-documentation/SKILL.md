---
name: dictator-technical-documentation
description: Create accurate developer documentation, API references, architecture decisions, onboarding guides and release notes from verified project evidence.
---

# Dictator Technical Documentation

Use for README files, setup instructions, architecture docs, API references, ADRs, runbooks and release notes.

## Evidence rules
- Inspect actual source, manifests, CI and runtime configuration before documenting behavior.
- Distinguish implemented, configured, planned and deprecated features.
- Never invent commands, environment variables, API fields, supported platforms or test results.
- Never include secrets, private user data or internal-only endpoints in public docs.
- Prefer official upstream references and record version-sensitive assumptions.

## Structure
- State audience, purpose, prerequisites and expected outcome.
- Provide copyable commands with working directory and platform context.
- Explain configuration names but use placeholders for secret values.
- Include common failure modes, troubleshooting and rollback where relevant.
- Use diagrams only when they clarify actual architecture; keep them synchronized with source.
- Write concise examples that can be run safely and do not mutate production data.

## Maintenance
Link docs from the relevant entry point. Check relative links and code examples. Update docs in the same change as behavior changes. Mark stale or unverified material explicitly.

## Release notes
Summarize user-visible changes, fixes, breaking changes, migration steps and known issues. Do not expose security-sensitive exploit details.
