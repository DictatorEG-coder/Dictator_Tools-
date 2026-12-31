# Dictator Tools — Recommended Tooling Stack

This document is the short decision summary. For details, prerequisites and upstream links, see [TOOLING-CATALOG.md](TOOLING-CATALOG.md), [INSTALLATION-GUIDE.md](INSTALLATION-GUIDE.md) and [TOOL-STATUS.md](TOOL-STATUS.md).

## Core reusable workflow
- Dictator Project Workflow and Skill Router.
- DUCS command library for reusable task prompts.
- Dictator specialist skills for code review, security, QA, secret safety, model/context efficiency, design, architecture, supply chain and observability.
- Optional upstream skill ecosystems: Addy Osmani Agent Skills, Anthropic Skills, Trail of Bits Skills and Superpowers. Review each skill and license before use.

## Development and quality
- Context7 for current library documentation when the coding host supports MCP.
- Frontend and backend engineering skills; Playwright for browser-based web testing.
- Android/Flutter: Gradle or Flutter-native tests, Android Lint, integration_test and Maestro UI flows.
- Database: native query plans, migration checks and least-privilege/RLS policy tests.
- Godot: engine-native testing and profiling only for projects that use Godot.
- Technical documentation and release-engineering skills for handoff and delivery.

## Security and supply chain
- Gitleaks for secret scanning.
- Trivy and OSV-Scanner for applicable dependency/configuration scans.
- Semgrep and CodeQL for supported static analysis.
- MCP Inspector for developing/debugging MCP servers.
- Strix only for explicitly authorized isolated security labs.
- R8/ProGuard and Flutter obfuscation as release-hardening options; neither prevents extraction or replaces server-side security.

## Optional / conditional
- Graphify and Floorplan for codebase/architecture mapping when complexity justifies them.
- 21st.dev for compatible React/Tailwind work, not native Flutter UI.
- Remotion for React-based video workflows, subject to license eligibility.
- Supabase or other hosted services only when selected by architecture and cost/privacy review.
- Founder Skill as a simulation aid, never as real customer validation.

## Do not install by guesswork
BLA/Blind LLM Agents and candidates without a verified upstream identity remain unapproved. Do not run similarly named packages based on a video or informal mention. See the tooling catalog for safer alternatives.

## Important distinction
A skill is an instruction file; a DUCS alias is a prompt-library label; an MCP server/CLI/package is executable software; a hosted service requires an account and may incur cost. Documenting any of these here does not install or activate it.
