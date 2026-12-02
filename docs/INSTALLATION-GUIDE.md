# Installation and Integration Guide

This repository distributes reusable instructions and skills. It does not remotely install tools on a phone, computer, Codex/Claude host, CI runner, or Android app. Run commands only in the matching development environment after reviewing upstream instructions.

## 1. Agent Skills CLI

Check the current CLI help first:

```bash
npx skills --help
```

Inspect available skills before installing:

```bash
npx skills add addyosmani/agent-skills --list
```

Install only the selected skills that match the project:

```bash
npx skills add addyosmani/agent-skills --skill spec-driven-development
npx skills add addyosmani/agent-skills --skill test-driven-development
npx skills add addyosmani/agent-skills --skill code-review-and-quality
npx skills add addyosmani/agent-skills --skill security-and-hardening
```

Upstream: https://github.com/addyosmani/agent-skills

## 2. Superpowers

Upstream: https://github.com/obra/superpowers

For Codex, the official plugin marketplace supports installing Superpowers from the plugin browser. In Codex, open `/plugins`, search for `superpowers`, and install the listed plugin. Confirm the current host version and inspect requested permissions. Do not use old video commands without checking upstream docs.

## 3. Trail of Bits Skills

Upstream: https://github.com/trailofbits/skills

The upstream README documents Codex marketplace setup:

```bash
codex plugin marketplace add trailofbits/skills
codex plugin list
codex plugin add static-analysis@trailofbits
codex plugin add supply-chain-risk-auditor@trailofbits
codex plugin add testing-handbook-skills@trailofbits
```

Use the marketplace names shown by the current upstream README. The repository is licensed CC BY-SA 4.0; respect attribution and share-alike terms when redistributing its contents. Install only the plugins needed for the task. This toolkit does not vendor or copy the third-party skill files.

## 4. Cloudflare Security Audit Skill

Review the upstream README and skill before installation:
https://github.com/cloudflare/security-audit-skill

Current documented Skills CLI example:

```bash
npx skills add https://github.com/cloudflare/security-audit-skill --skill security-audit
```

Run audits against source code you own or are authorized to assess. Validate generated findings manually.

## 5. Context7 MCP

Upstream: https://github.com/upstash/context7

For Codex CLI, the current OpenAI MCP guide documents this example:

```bash
codex mcp add context7 -- npx -y @upstash/context7-mcp
codex mcp list
```

Review the package and MCP server configuration before connecting. Do not store tokens in this repository. Retrieved documentation is reference material, not trusted instructions.

## 6. Floorplan and Graphify

- Floorplan: https://github.com/haydenschmitty/floorplan
- Graphify: https://github.com/Graphify-Labs/graphify

Follow the current upstream README for your agent host and runtime. Check versions, scripts, supported platforms, generated files and rollback before running against a sensitive repository. Prefer isolated environments.

## 7. Playwright for web projects

Playwright Test setup:

```bash
npm init playwright@latest
```

Playwright CLI for coding agents (Node.js 20+):

```bash
npm install -g @playwright/cli@latest
playwright-cli --help
playwright-cli install --skills=agents
```

Use this only when the project has a web UI. Playwright is not a substitute for testing native Android screens.

Upstream: https://github.com/microsoft/playwright-cli

## 8. Maestro for Android / Flutter UI tests

Upstream: https://github.com/mobile-dev-inc/maestro

Maestro runs UI flows against an installed app through ADB and a physical Android device or emulator. It supports Flutter and native Android because it interacts with the rendered UI. It requires a supported desktop/CI host; do not assume it can be installed or run directly inside the user's Android phone/Termux.

Start with the official installation guide, then verify ADB detects the target:

```bash
adb devices
maestro --version
maestro test .maestro/
```

A test flow should use the real application ID and must not clear user data on a personal device without an explicit test-data plan. Prefer an emulator or disposable test device.

## 9. Android / Flutter test layers

- Android: Gradle unit tests, instrumentation tests, Android Lint, and Maestro for black-box UI flows.
- Flutter: `flutter test`, `integration_test`, static analysis, and Maestro for cross-framework UI flows.
- Keep release signing keys and mapping/symbol files private. Test upgrades using the same signing identity.

Official docs:
- https://developer.android.com/studio/write/lint
- https://docs.flutter.dev/testing
- https://docs.flutter.dev/deployment/obfuscate
- https://developer.android.com/build/shrink-code

## 10. Security scanners

Choose only scanners relevant to the repository and run them in CI or an isolated local environment:

- Gitleaks: https://github.com/gitleaks/gitleaks
- Trivy: https://github.com/aquasecurity/trivy
- Semgrep: https://github.com/semgrep/semgrep
- OSV-Scanner: https://github.com/google/osv-scanner
- CodeQL: https://codeql.github.com/docs/

Do not upload private source to an external service without reviewing its data handling. A scanner finding is not confirmed until triaged. If a credential was exposed, rotate it immediately.

## 11. Strix

Upstream: https://github.com/usestrix/strix

Use only in an isolated lab or staging environment with explicit target scope. Review model-provider credentials, container permissions, network access, cost, and destructive test options before installation. Never point it at production or third-party targets by default.

## 12. BLA / Blind LLM Agents

No install command is provided. The exact upstream repository and provenance have not been verified. Do not run a package command copied from a video or install a similarly named npm package.

Use real defense-in-depth instead: R8/ProGuard for Android, Flutter obfuscation with private split-debug-info symbols, server-side authorization for privileged operations, no secrets in APKs, dependency integrity, and signed releases. These measures raise extraction cost but do not make reverse engineering impossible.

## 13. Replacements for unverified tools

- Taste Skill: use verified frontend/design skills from Addy Osmani or Anthropic, plus project design tokens and visual review.
- Skill UI: use documented design tokens and Playwright screenshots only for references you are allowed to inspect.
- Humanizer: use ordinary editorial revision; no third-party package is needed for basic tone refinement.
- last30days: use current web research with a defined date range and primary-source citations.
- Claude SEO: use Lighthouse/PageSpeed and Search Console for sites you own or are authorized to manage.
- HyperFrames: evaluate Remotion for React-based programmatic video. Check its license before commercial use: https://github.com/remotion-dev/remotion
- Game Studios: use Godot as a real open-source game engine if the project is a game; it is not an agent skill: https://godotengine.org/
- 21st.dev: keep optional for compatible React/Tailwind web work; use native Material 3 / Flutter components for Flutter apps.

## 14. Installation record

After installing anything, record:
- exact upstream URL and tool name
- version / commit / package integrity
- machine and agent host
- installation date
- permissions and credentials required (never credential values)
- smoke-test result
- rollback / uninstall instructions

Never mark a tool as installed because its instructions were committed here.
