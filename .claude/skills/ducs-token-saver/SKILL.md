---
name: ducs-token-saver
description: Cut token and context use in long coding sessions without skipping verification. Use when the user asks to save tokens, when a session grows long, or before large multi-file work.
---

# DUCS Token Saver

- Search for the symbol or text first, then read only the matching range.
- Do not re-read unchanged files or paste file contents back into the reply.
- Edit in place; do not rewrite a whole file for a small change.
- Limit command output (quiet flags, `head`, `tail`, `grep`). Keep the full error that matters.
- Keep instruction files short; load detail from a skill or reference only when needed.
- Record decisions and next step in `PROJECT_STATE.md`, then start a fresh session for unrelated work. In Claude Code, `/compact` shortens and `/clear` resets the context.
- Use subagents only for independent work whose raw output you do not need; each one costs extra tokens.
- Report results briefly: what changed, what was checked, what is left.

Never save tokens by skipping tests, guessing file contents or hiding failures.
