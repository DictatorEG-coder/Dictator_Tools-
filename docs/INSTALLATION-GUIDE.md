# Installation and Integration Guide

This repository is a catalog and distribution point for shared instructions. It does not remotely install tools on your phone, computer, Codex, Claude Code, CI runner, or Android app.

## 1. Agent Skills CLI

Check the current CLI help first:

```bash
npx skills --help
```

List the upstream Addy Osmani skills before choosing:

```bash
npx skills add addyosmani/agent-skills --list
```

Install selected skills into the current supported agent/project using the current CLI syntax:

```bash
npx skills add addyosmani/agent-skills --skill spec-driven-development
npx skills add addyosmani/agent-skills --skill test-driven-development
npx skills add addyosmani/agent-skills --skill code-review-and-quality
npx skills add addyosmani/agent-skills --skill security-and-hardening
```

For Codex native plugin support, follow the upstream guide and check the installed Codex version:
https://github.com/addyosmani/agent-skills

## 2. Superpowers

Upstream:
https://github.com/obra/superpowers

Follow the current upstream installation path for the exact agent host. Do not run a copied install command from an old video without checking the repository README and requested permissions.

## 3. Cloudflare Security Audit Skill

Review the upstream README and skill before installation:
https://github.com/cloudflare/security-audit-skill

Current documented Skills CLI example:

```bash
npx skills add https://github.com/cloudflare/security-audit-skill --skill security-audit
```

Run audits against source code you own or are authorized to assess. Review generated evidence and manually validate findings.

## 4. Context7 MCP

Upstream:
https://github.com/upstash/context7

Use the official current MCP setup instructions for the agent host. The npm package commonly referenced by the project is `@upstash/context7-mcp`; verify package name, version and host configuration from upstream before adding it. Do not store tokens in this repository.

## 5. Floorplan

Upstream:
https://github.com/haydenschmitty/floorplan

The current upstream guide documents Codex and Claude Code support and requires Node.js 18+. For Codex, use the Plugins marketplace flow or the current CLI commands shown in upstream docs. Inspect scripts and generated files before running against a sensitive repository.

## 6. Graphify

Upstream:
https://github.com/Graphify-Labs/graphify

Check current supported Python versions, package name, install method and graph backends in the upstream README. Prefer an isolated `uv` environment. Do not assume the package name or command shown in a video remains current.

## 7. Playwright

Only for projects that actually have a web UI and Node.js setup:

```bash
npm install -D @playwright/test
npx playwright install
```

Add project-specific tests and CI browser dependencies. Playwright does not test native Flutter screens by itself.

## 8. Strix

Upstream:
https://github.com/usestrix/strix

Use only in an isolated lab or staging environment with explicit target scope. Review model-provider credentials, container permissions, network access, cost, and destructive test options before installation. Never point it at production or third-party targets by default.

## 9. BLA

No install command is provided here. The exact upstream repository and provenance have not yet been verified. Do not run `npx bla-agents setup` against a production project until the package identity, source, license, install scripts, supported build outputs and behavior are independently checked.

If approved after review, first test on a disposable copy of a non-production build, compare runtime behavior, APK/ASAR size, startup time, crash rate, false positives, and reverse-engineering resistance. Keep a clean build path to remove the injected decoys.

## 10. Flutter and Android release hardening

For Flutter, review the official Flutter obfuscation documentation and preserve split-debug-info symbol files securely. For Android, review R8/ProGuard release configuration and keep mapping files private. Test release builds on supported devices; do not enable aggressive shrinking/obfuscation without testing reflection, JNI, serialization, plugins, and deep links.

Official docs:
- https://docs.flutter.dev/deployment/obfuscate
- https://developer.android.com/build/shrink-code

## 11. 21st.dev, Skill UI, Taste Skill, Founder Skill, Humanizer, last30days, SEO, HyperFrames, Game Studios

These are listed in the catalog. Some exact upstream repositories or package identifiers were not present in the supplied descriptions and are not verified yet. Do not install similarly named packages by guesswork. Add the exact verified upstream URL, license, install method and compatibility record to `docs/TOOL-STATUS.md` before use.

## Installation record

After installing anything, record:
- tool and exact upstream URL
- version / commit / package integrity
- machine and agent host
- installation date
- permissions and credentials required (never credential values)
- smoke-test result
- rollback / uninstall instructions

Never mark a tool as installed because its instructions were committed here.
