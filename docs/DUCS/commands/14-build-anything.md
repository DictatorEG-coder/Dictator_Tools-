# Build Anything Commands

For apps, websites, bots and tools. Full checklists: `.agents/skills/ducs-product-builder/`.

## /make-app
**Use when:** you want a finished mobile or desktop app.

```text
Build an app from this idea: [IDEA], for [ANDROID/IOS/DESKTOP].
Follow the ducs-product-builder skill. Show the main screens before the logic,
then one working journey, then the rest one feature at a time.
```

## /make-website
**Use when:** you want a finished website or web app.

```text
Build a website for [PURPOSE] aimed at [AUDIENCE], in [LANGUAGE].
Follow the ducs-product-builder skill. Agree on content and look first.
Real text, responsive, accessible, fast; no invented testimonials or numbers.
```

## /make-bot
**Use when:** you want a Telegram or Discord bot.

```text
Build a [PLATFORM] bot that [PURPOSE]. Follow the ducs-product-builder skill.
List every command and reply first. Keep the token in the environment, handle
rate limits, bad input and restarts, and explain how to host it.
```

## /make-tool
**Use when:** you want a script or command-line tool.

```text
Build a tool that takes [INPUT] and produces [OUTPUT]. Handle bad input, never
overwrite data without asking, include a usage example and a test.
```

## /match-my-idea
**Use when:** the result does not look like what you imagined.

```text
Before building [THING], describe back what you think I mean: screens, flow,
look and one example of use. Show a rough prototype. Ask what differs from the
picture in my head, and repeat until I approve. Then build.
```

## /quality-gate
**Use when:** something claims to be finished.

```text
Check [PROJECT] against the quality gate of the matching DUCS skill. Mark each
item pass, fail or not checked with evidence, fix failures, then re-check.
```

## /handoff
**Use when:** ending a session or passing work to someone else.

```text
Update PROJECT_STATE.md: goal, decisions, what works, what is unverified,
exact run and test commands, and the next step. Keep it short.
```
