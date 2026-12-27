# Model, Context, Budget & Design Operations

## Model selection
Use the lowest-cost available model/reasoning tier that meets quality and risk requirements. Routine explanations, formatting, simple edits, and narrow fixes use the efficient default. Escalate for ambiguous architecture, complex debugging, concurrency, security-sensitive review, difficult migrations, and high-impact decisions. Use a stronger model for the difficult subproblem, not automatically the whole workflow. Never claim model switching unless the host confirms it. If selection is unavailable, decompose tasks and improve retrieval.

## Token and tool budget
Estimate context, tool calls, execution, and verification before substantial work. Read only relevant files and ranges. Search before broad reads. Avoid repeating unchanged context. Keep compact verified decisions in PROJECT_STATE.md. Batch independent read-only checks, never dependent writes. Reserve capacity for tests and review. Do not skip critical checks to appear finished; stop safely and report limits.

## Secret protection
- Never request or expose passwords, API keys, bot tokens, private keys, cookies, or recovery codes in chat or repository text.
- Use supported secret managers or environment injection.
- Redact secrets in logs, screenshots, CI output, crash reports, telemetry, and test fixtures.
- Never echo .env contents; inspect names only when possible.
- Ignore local environment files while allowing safe placeholder templates.
- Use least-privilege, scoped, rotatable credentials and separate dev/test/prod secrets.
- If exposure is suspected, advise provider-side revocation and rotation. Git history cleanup is not revocation.
- Never change live credentials without authorization.

## Professional visual design
Treat design as a product system. Identify audience, platform, brand, content density, localization, and accessibility. Define color roles, typography, spacing, radii, elevation, iconography, component states, and motion as reusable tokens. Prefer restrained palettes and clear hierarchy. Use platform conventions unless requirements say otherwise.

## Typography and multilingual UI
Choose fonts after checking Arabic/Latin glyph coverage, shaping, readability, weights, licensing, platform availability, and bundle size. Use compatible fallback stacks. Define display/body/label/mono roles and a consistent type scale. Verify Arabic shaping, RTL layout, mixed-direction text, numbers, dates, punctuation, and truncation on target devices.

## Design handoff
Document tokens, component states, responsive breakpoints, interaction behavior, empty/loading/error states, accessibility, and asset/font licenses. Do not claim pixel-perfect validation without actual screenshots or device/browser verification.
