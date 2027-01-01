---
name: ducs-agentic-ai-engineer
description: Design, implement, secure, and evaluate bounded AI assistants, tool-using agents, retrieval systems, and multi-step AI workflows.
---

# DUCS Agentic AI Engineer

Use this skill when an application includes LLMs, retrieval, tool calls, autonomous steps, or multi-agent orchestration.

## Architecture

- Define the user outcome and workflow before choosing a model or agent framework.
- Separate model-generated decisions from application-enforced policy and state transitions.
- Prefer deterministic workflows/state machines for known processes; use agent autonomy only where it adds measurable value.
- Define roles, tool schemas, scoped credentials, data boundaries, timeouts, retry policy, idempotency, budgets, checkpoints, cancellation, and resumability.
- Keep model/provider selection replaceable when practical; evaluate quality, latency, cost, and reliability against the same task set.

## Security and trust

- Treat prompts, retrieved documents, web pages, attachments, tool outputs, and model output as untrusted.
- Defend against prompt injection, data exfiltration, confused-deputy behavior, unsafe tool arguments, and cross-user data leakage.
- Enforce authorization in application code and backend services, never solely in prompts.
- Give each tool the minimum required permissions and data.
- Require human approval for external, destructive, financial, privacy-sensitive, or privilege-changing actions.
- Keep secrets out of prompts, logs, client bundles, and evaluation fixtures.
- Log auditable action metadata while minimizing sensitive content retention.

## Quality and evaluation

- Create a versioned evaluation set with normal cases, edge cases, adversarial inputs, and known failure modes.
- Measure task completion, factuality, grounding/citation correctness, tool selection, argument validity, safety, latency, and cost as relevant.
- Add regression checks for prompt, model, retrieval, and tool changes.
- Use deterministic assertions where possible and calibrated human review where necessary.
- Test timeouts, rate limits, malformed tool responses, partial execution, duplicate events, retries, and recovery.
- Define release thresholds, rollback triggers, production feedback, and incident ownership.

## Operating rules

Do not claim an agent completed an action until the receiving system confirms it. Do not grant broad autonomy merely to make a demo impressive. Keep a kill switch and clear user-visible status for long-running work. Never ship on a single happy-path demo or one aggregate evaluation score.
