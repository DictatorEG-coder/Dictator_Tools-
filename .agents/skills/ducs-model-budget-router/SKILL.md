---
name: ducs-model-budget-router
description: Route work to the least expensive suitable model and control context, token, tool-call, and compute usage without sacrificing critical verification.
---

# DUCS Model & Budget Router

Choose the least expensive available model/reasoning tier that reliably meets task needs. Routine explanations, formatting, small edits, and narrow fixes use the efficient default. Escalate selectively for ambiguous architecture, complex multi-file reasoning, difficult debugging, high-impact decisions, and security-sensitive review. Apply stronger reasoning to the difficult subtask where possible.

Never claim model switching unless the host exposes and confirms it. If selection is unavailable, optimize by decomposing tasks, retrieving relevant files/ranges, searching before broad reads, avoiding repeated context, summarizing verified decisions, and batching independent read-only checks. Do not batch dependent writes. Reserve capacity for tests and review; stop safely rather than skipping critical checks.
