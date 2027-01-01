---
name: dictator-web-testing
description: Create reliable browser-based end-to-end and accessibility tests for web applications using the existing test stack or Playwright when appropriate.
---

# Dictator Web Testing

Use only when a runnable browser-based web interface exists.

## Setup inspection
Identify framework, package manager, test runner, browser support, authentication flow, CI and test environment. Reuse existing test tools before adding Playwright.

## Test strategy
- Cover high-value user journeys rather than every visual detail.
- Prefer stable roles, labels and user-facing text over brittle CSS selectors.
- Isolate test data and accounts; avoid production data.
- Test loading, empty, success, validation, permission denial, server errors and retry.
- Check keyboard navigation, focus order, labels and responsive layouts.
- Mock unstable third-party services at the boundary; retain a small number of true integration tests.
- Keep tests independent, deterministic and parallel-safe.

## Playwright practices
- Use role-based locators and web-first assertions.
- Avoid fixed sleeps; wait for observable state.
- Capture traces/screenshots on failure, with personal data redacted.
- Keep credentials in CI secrets and use least-privilege test accounts.
- Pin browser/test versions in CI and document supported browsers.

## Reporting
List test names, browser/version, command, result, flaky tests, skipped tests and coverage gaps. A passing browser suite does not prove backend authorization or native mobile behavior.
