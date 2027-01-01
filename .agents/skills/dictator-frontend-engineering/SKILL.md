---
name: dictator-frontend-engineering
description: Build and review maintainable web frontends with accessible components, responsive layouts, reliable state handling and measurable performance.
---

# Dictator Frontend Engineering

Use only when the repository contains a web frontend. Identify framework, routing, styling, state, build tooling and browser support before changing code.

## Workflow
1. Inspect existing design tokens, component conventions, routes, data fetching, state boundaries and tests.
2. Define the user journey and acceptance criteria before implementation.
3. Prefer existing components and dependencies; avoid adding a UI framework for one component.
4. Keep server state, URL state and local UI state distinct. Handle loading, empty, error, retry and success states.
5. Use semantic HTML, keyboard support, visible focus, labels and accessible names.
6. Design responsive layouts for narrow screens first; avoid fixed widths and overflow.
7. Validate forms on both client and server. Never rely on hidden UI for authorization.
8. Add component and end-to-end tests for important flows.
9. Measure performance before optimizing; avoid unnecessary rerenders, oversized bundles and layout shifts.

## Visual quality
- Use a coherent type scale, spacing scale, color tokens and interaction states.
- Avoid decorative gradients, excessive shadows, oversized typography and inconsistent radii unless the product system explicitly calls for them.
- Preserve established brand identity and user-approved visual choices.
- Use real content lengths and realistic empty/error states in visual review.

## Output
Report files changed, user journeys covered, accessibility checks, tests run, performance observations and known gaps. Do not claim browser verification without running a browser test.
