---
name: dictator-tool-adoption
description: Verify, select, install, test and document third-party skills, MCP servers, CLIs and developer tools for Dictator projects.
---

# Dictator Tool Adoption

## Classify first
Determine whether the candidate is a skill, plugin, MCP server, CLI, package/library, hosted service, browser extension or local preference. Do not treat these as interchangeable.

## Verify provenance
- Exact canonical upstream repository and maintainer.
- License and redistribution terms.
- Recent releases and maintenance signals.
- Package registry owner and provenance where applicable.
- Install scripts, post-install hooks, shell commands and network destinations.
- Permissions, filesystem access, environment variables, telemetry and data handling.
- Supported OS, runtime, coding agent and project frameworks.
- Cost, API credentials, rate limits and rollback/uninstall path.

## Install safely
1. Prefer official docs and pinned versions/commits.
2. Inspect scripts before executing them.
3. Use disposable branches, containers or virtual environments.
4. Request only minimum permissions.
5. Never put credentials in Git, prompts, screenshots or logs.
6. Run a smoke test and record exact evidence.
7. Uninstall cleanly if the tool fails verification.

## Record status
Use docs/TOOL-STATUS.md. Distinguish documented, reviewed, configured, installed, tested and approved. Do not claim installation based on a README or config snippet.

## Reject or defer
Defer tools with unknown identity, unclear license, suspicious install scripts, unnecessary broad permissions, unbounded cost, unsupported runtime or no rollback path. Never substitute a similarly named package by guesswork.
