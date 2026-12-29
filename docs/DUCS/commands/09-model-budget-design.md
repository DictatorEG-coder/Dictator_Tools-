# Model, Context, Budget & Design Operations

## Model selection
Use the lowest-cost available model/reasoning tier that meets quality and risk requirements. Routine explanations, formatting, simple edits, and narrow fixes use the efficient default. Escalate for ambiguous architecture, complex debugging, concurrency, security-sensitive review, difficult migrations, and high-impact decisions. Use a stronger model for the difficult subproblem, not automatically the whole workflow. Never claim model switching unless the host confirms it. If selection is unavailable, decompose tasks and improve retrieval.

## Token and tool budget
Estimate context, tool calls, execution, and verification before substantial work. Read only relevant files and ranges. Search before broad reads. Avoid repeating unchanged context. Keep compact verified decisions in PROJECT_STATE.md. Batch independent read-only checks, never dependent writes. Reserve capacity for tests and review. Do not skip critical checks to appear finished; stop safely and report limits.

## Secrets, design and typography
These rules live in one place each, so they are not loaded twice:
- Secrets: `.agents/skills/ducs-secret-guardian/SKILL.md`
- Design and typography: `.agents/skills/ducs-design-director/SKILL.md` and [Design System](12-design-system.md)
