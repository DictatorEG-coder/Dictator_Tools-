# DUCS Command Chains & Generator

Chains are recommended sequences, not one-click automation. Inspect dependencies and obtain approvals before execution.

## /full-project
`/analyze → /spec → /plan → /architecture → /build → /test-all → /code-review → /final-review → /ship`

Use for a new or substantially redesigned product. Pause for approval after specification and planning.

## /game-production
`/game-design → /architecture → /game-engine → /terrain → /rendering → /physics → /game-ai → /audio-engine → /optimize → /test-all`

Use for game projects. Select only relevant subsystems.

## /make-game-chain
`/game-brief → /art-direction → /vertical-slice → /content-pass → /game-feel → /playtest → /quality-gate → /publish-game`

Use for a new game. Approve the brief first. `/make-game` runs this flow as one request.

## /android-production
`/analyze → /android → /premium-ui → /backend → /security-audit → /profile → /test-all → /release`

Use for Android applications. Do not assume backend or network access is required.

## /ai-product
`/analyze → /ai-architecture → /llm → /rag → /ai-agents → /security-audit → /integration-test → /release`

Use for AI products. RAG and agents are optional, not mandatory.

## /storage-platform
`/analyze → /architecture → /database → /distributed-storage → /file-sharing → /auth → /security-audit → /stress-test → /release`

Use for storage and sharing products. Choose storage architecture based on actual scale and constraints.

## /multiplayer-production
`/game-design → /multiplayer → /networking → /game-ai → /physics → /stress-test → /security-audit`

Use for networked games. Stress tests must use authorized isolated environments.

## /quality-recovery
`/status → /analyze → /debug → /fix-only → /test-all → /code-review → /final-review`

Use when an existing project has recurring defects.

## /performance-recovery
`/profile → /optimize → /memory → /gpu → /battery → /stress-test`

Use only relevant profiling dimensions for the target platform.

## /security-hardening
`/threat-model → /security-audit → /auth → /encryption → /privacy → /dependency-audit → /test-all`

Use before production readiness reviews. Active testing requires authorization.

## /release-pipeline
`/final-review → /test-all → /security-audit → /release → /ship`

Use to prepare a controlled release. Publishing remains a separately authorized action.

## /full-security-review
`/threat-model → /deep-review → /security-audit → /dependency-audit → /test-matrix → /fix-vulnerabilities → /test-all → /final-review`

Use for a defensive review of an owned codebase. Active penetration testing is a separate gated activity and requires explicit authorization.

## /safe-pentest-fix
`/authorized-pentest → /red-team → /fix-vulnerabilities → /test-matrix → /deep-review`

Use only after the target scope and written authorization are confirmed. Prefer isolated staging and synthetic data.

## /premium-product-ui
`/analyze → /design-director → /design-system → /typography → /rtl → /accessibility → /design-audit`

Use when creating or upgrading a coherent professional interface. Validate fonts, licenses, and target-device rendering.

## /efficient-engineering
`/model-router → /budget-mode → /architecture-review → /build → /test-matrix → /deep-review`

Use the efficient model for routine work and escalate selectively for complex or high-risk reasoning. Never claim an unavailable model switch.

## /create-command
**Use when:** a reusable capability is missing from the library.

```text
Create a new specialized DUCS command.

COMMAND NAME: [COMMAND_NAME]
DOMAIN: [TECHNICAL_DOMAIN]
OBJECTIVE: [DESIRED_OUTCOME]
TARGET: [PROJECT_OR_COMPONENT]
REQUIREMENTS: [REQUIREMENTS]
CONSTRAINTS: [CONSTRAINTS]

The command definition must include:
1. Alias and unique purpose.
2. When to use and when not to use it.
3. Required inputs and assumptions.
4. Step-by-step technical method.
5. Safety and approval constraints.
6. Verification and acceptance criteria.
7. Expected deliverables.

Write the complete reusable instruction prompt in clear English.
Check the existing command index for duplicates.
Keep it stack-aware and compatible with the DUCS Master System.
```

## Conversational control aliases

These aliases are interpreted by the agent when the user uses them; they are not shell commands:

- `/stop`: stop modifications and report the current state.
- `/explain`: explain the proposed changes before implementation.
- `/fix-only`: fix confirmed defects without adding features.
- `/no-refactor`: avoid unrelated refactoring.
- `/preserve`: preserve current working behavior and approved visual identity.
- `/compare`: compare the implementation with the approved requirements.

## Technique selection guide

| Project type | Relevant command families |
|---|---|
| 3D game | Game, rendering, physics, animation, profiling |
| 2D game | Game design, game AI, physics, animation, optimization |
| Android app | Android, UI/UX, backend if needed, security, testing |
| Website | Frontend, webapp, API, accessibility, CI/CD |
| Telegram bot | Backend, API, networking, auth, security |
| File storage | Database, storage, file sharing, auth, backup |
| Multiplayer | Networking, multiplayer, synchronization, testing |
| AI assistant | AI architecture, LLM, agents, privacy, evaluation |

Use only techniques that satisfy an actual requirement. More technologies do not automatically produce a better product.
