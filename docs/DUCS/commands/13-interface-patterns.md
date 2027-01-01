# Interface Patterns & Product Experience Commands

This library turns proven interface ideas into reusable, implementation-ready commands. It is intentionally pattern-based: choose the command for the component or experience being improved. Do not apply every animation or visual rule everywhere.

## Operating rules

Before implementation:
- Inspect the actual product, framework, design tokens, component library, user journeys, and supported devices.
- Preserve established brand identity and working behavior unless the user asks to change them.
- Identify the component's purpose, state model, input methods, accessibility needs, and failure cases.
- Reuse existing components and dependencies. Do not add a motion library for a tiny effect.
- Prefer CSS/platform-native transitions and state-driven animation where practical.
- Never invent business metrics, reviews, availability, customer counts, testimonials, or product imagery.
- Use real assets supplied by the project. If unavailable, use clearly identified neutral placeholders during development, never fake them as real content.
- Respect reduced-motion settings, keyboard operation, touch input, screen readers, RTL/LTR, and low-powered devices.
- Every interaction must have a clear purpose, feedback, and a usable non-animated fallback.
- Do not add motion just to make a page look expensive. Motion must clarify state, continuity, hierarchy, or cause and effect.

## /button-design
**Use when:** designing or rebuilding buttons across an app or website.

```text
Audit and improve the buttons in [PRODUCT/SCREEN].
Define a consistent button system: primary, secondary, tertiary, destructive,
icon-only, link, and split buttons where justified.
For each type specify hierarchy, size, padding, radius, typography, icon spacing,
contrast, focus, hover, pressed, disabled, loading, and success states.
Use a brief press response (optional squash/stretch) only if it feels responsive
and does not delay activation. Provide visible focus and adequate touch targets.
Prevent double submission while loading; keep labels stable where possible.
Do not make every button magnetic or animated. Magnetic behavior is desktop-pointer
only, subtle, optional, and must not affect touch or keyboard users.
Check long labels, localization, RTL, narrow screens, and reduced motion.
Implement using the project's existing tokens and components.
```

## /toggle-switch
**Use when:** switches, preferences, enable/disable controls.

```text
Design accessible toggle controls for [SETTINGS].
Use a clear on/off track and thumb, adequate hit area, visible focus,
and immediate state feedback. A restrained squash-and-stretch or spring response
may accompany the thumb movement, but must not obscure the actual state.
Expose the correct semantic role and checked state to assistive technology.
Do not use a toggle for actions that should be buttons or for choices that require
explicit Save/Cancel. Support keyboard, touch, RTL, reduced motion, and disabled state.
```

## /hold-to-confirm
**Use when:** irreversible or high-impact actions such as deleting an account or workspace.

```text
Add a deliberate confirmation pattern for [DESTRUCTIVE ACTION].
First assess whether a standard confirmation dialog is clearer and safer.
If hold-to-confirm is justified, require a continuous press for [DURATION],
show progress inside the control, cancel and reset immediately on release,
pointer exit, focus loss, or interruption, and announce the action accessibly.
Provide a keyboard-accessible equivalent and a clear cancel route.
Never make hold-to-confirm the only way to understand what will be deleted.
Show the exact target and consequences; do not execute until the confirmation
condition is genuinely met. Add tests for early release, cancellation, repeated input,
touch, keyboard, and reduced motion.
```

## /tabs-navigation
**Use when:** tabs, segmented controls, day/week/month/year selectors.

```text
Improve navigation for [TAB GROUP].
Clarify whether these are tabs, filters, routes, or mutually exclusive views;
use the correct semantic pattern. Keep selection obvious and preserve state
when switching where appropriate. An animated active pill may glide between
items with a short, interruptible transition; it must never delay navigation.
Support keyboard arrow navigation where the pattern requires it, focus indication,
small screens, overflow strategy, RTL direction, and reduced motion.
Test direct loading of each tab and browser/app back behavior.
```

## /loading-skeleton
**Use when:** loading lists, cards, dashboards, or detail pages.

```text
Design loading states for [DATA VIEW].
Use skeletons only when the eventual content structure is known and loading
takes long enough to benefit from a placeholder. Match final content dimensions
to prevent layout shift. Transition from skeleton to real content with a restrained
crossfade or equivalent; preserve scroll position and avoid flashing.
Use a spinner or concise progress message for indeterminate operations.
For empty, failed, offline, and slow responses, show distinct states and recovery.
Respect reduced motion and avoid skeleton shimmer on low-power or constrained devices.
```

## /upload-progress
**Use when:** file uploads, imports, exports, or long-running submissions.

```text
Improve the upload flow for [FEATURE].
Validate file type, size, and permissions before starting where possible.
Show filename, actual progress when measurable, cancellation, retry, and clear errors.
The upload button may transform into an inline progress state, then success,
but never imply completion before the server confirms it.
Handle unknown progress honestly, interrupted networks, duplicate submissions,
partial uploads, retry safety, and large files. Preserve the user's selection.
Announce progress and completion accessibly; test mobile and slow connections.
```

## /dropdown-menu
**Use when:** dropdowns, context menus, popovers, action menus.

```text
Design the menu behavior for [TRIGGER/MENU].
Anchor it to the trigger and position it within the viewport; an origin-aware
scale/fade may clarify where it came from, but placement and readability come first.
Handle outside click, Escape, focus entry/return, keyboard navigation, scrolling,
nested menus only when necessary, and touch. Avoid clipping and avoid covering
the action that opened it. Support RTL and reduced motion. Use menu semantics
only for command menus; ordinary content popovers need appropriate semantics.
```

## /expandable-search
**Use when:** compact search icons expanding into full search fields.

```text
Build an expandable search interaction for [SCREEN].
On activation, reveal a properly labeled input, move focus into it, and provide
clear close/clear behavior. Keep the animation short and avoid shifting critical
content unexpectedly. Support Enter, Escape, keyboard-only use, screen readers,
suggestions if relevant, empty results, loading, errors, RTL, and mobile layouts.
Preserve the query when collapsing only if that matches the product's expected behavior.
Do not hide search behind animation when it is a primary task.
```

## /slider-control
**Use when:** range sliders, timeline scrubbing, volume, or numeric controls.

```text
Improve [SLIDER] for precision and accessibility.
Provide a visible value, sensible min/max/step, keyboard adjustment, touch-friendly
thumb, and an alternate numeric input when precision matters. If a tilt or velocity
effect is used, keep it subtle and decorative; never let it change the value or
reduce control. Avoid expensive per-frame work. Handle bounds, disabled state,
RTL direction, screen readers, and reduced motion. Test slow and fast drags.
```

## /favorite-feedback
**Use when:** likes, favorites, bookmarks, reactions.

```text
Design the favorite interaction for [FEATURE].
Make the current state clear and persistent. A fill-from-bottom or small bounce
may reinforce the change, but color, shape, and accessible label must also convey
the state. Prevent duplicate requests, handle optimistic updates and rollback on
failure, and announce the result. Respect reduced motion and touch targets.
Do not use a heart metaphor when it does not fit the product.
```

## /form-experience
**Use when:** registration, checkout, settings, multi-step forms.

```text
Audit and improve [FORM].
Group related fields, label every input, explain requirements before errors,
validate at the right time, preserve entered data, and show field-level plus
submission-level feedback. Set correct input types, autocomplete, input modes,
required states, and accessible error associations. Support password managers,
mobile keyboards, RTL, keyboard navigation, and server-side validation.
For multi-step forms show progress and allow safe review/back navigation.
Do not clear the form after a failed submission.
```

## /microcopy
**Use when:** labels, helper text, errors, empty states, confirmations.

```text
Rewrite interface copy for [PRODUCT/SCREEN].
Use clear, concrete, concise language that tells users what the control does,
what happened, and what they can do next. Replace vague marketing phrases with
specific product value. Keep terminology consistent, avoid fake urgency,
unverifiable claims, jargon, blame, and ambiguous destructive labels.
Provide Arabic and English variants if required, preserving meaning and layout fit.
```

## /empty-error-states
**Use when:** empty lists, failed requests, permission errors, offline screens.

```text
Design complete empty, error, offline, permission-denied, and not-found states
for [FEATURE]. Distinguish "no content yet" from "content failed to load".
Explain the situation briefly, preserve user work, offer a relevant next action,
and provide retry only when retry can help. Never fabricate content to fill a blank.
Include loading, partial-data, and recovery paths. Test accessibility and localization.
```

## /notification-feedback
**Use when:** toast messages, banners, alerts, badges, status indicators.

```text
Create a feedback and notification policy for [PRODUCT].
Choose inline feedback, toast, banner, dialog, or persistent status based on
urgency and required user action. Do not use green dots, badges, or "new" labels
as decoration. Every status must reflect real data and have clear meaning.
Avoid interrupting users for low-priority events; make important errors persistent
until understood. Ensure screen-reader announcements, dismissal, timing,
contrast, and reduced motion.
```

## /card-and-list
**Use when:** content cards, tool tiles, settings rows, dashboards.

```text
Improve the information architecture and components for [CARD/LIST].
Establish consistent hierarchy, spacing, alignment, metadata, actions, and
responsive behavior. Make the whole card clickable only when that interaction
is unambiguous; keep nested actions independent. Use real thumbnails and content
when available. Define loading, empty, unavailable, selected, and error states.
Avoid decorative borders, badges, shadows, and hover effects without purpose.
```

## /website-review
**Use when:** auditing a complete website before launch.

```text
Perform a launch-readiness review of [WEBSITE].
Inspect the homepage and key journeys: navigation, product/service explanation,
conversion path, forms, contact, footer, legal/privacy pages, and mobile layouts.
Check visual consistency, typography, spacing, real imagery, contrast, accessibility,
SEO metadata, page titles, broken links, loading, errors, and performance.
Remove placeholder copy and unsupported metrics. Make the offer and audience clear.
Preserve the site's own brand; do not apply a generic template or arbitrary palette.
Return prioritized findings with file references and verifiable fixes.
```

## /landing-page
**Use when:** creating a focused product or service landing page.

```text
Design a landing page for [PRODUCT/SERVICE] aimed at [AUDIENCE].
Explain what it is, who it helps, the problem solved, key benefits, how it works,
proof that can actually be substantiated, pricing/terms if known, and one clear
primary action. Use specific headlines rather than generic slogans.
Use real product screenshots or approved imagery; never invent customers,
testimonials, statistics, awards, or guarantees. Build responsive sections with
clear hierarchy and consistent tokens. Include accessible navigation and forms.
```

## /dashboard-design
**Use when:** analytics, admin panels, control centers.

```text
Design [DASHBOARD] around the user's most frequent decisions and tasks.
Prioritize meaningful metrics, filters, date ranges, tables, and actionable alerts.
Show data provenance, units, time ranges, loading, empty, stale, and error states.
Never invent sample metrics or imply stale data is live. Make dense information
scannable without oversized cards or decorative charts. Support keyboard, responsive
tables, export permissions, RTL, and clear destructive-action safeguards.
```

## /mobile-app-experience
**Use when:** improving a native or cross-platform mobile application.

```text
Review [MOBILE APP] using platform conventions and real device constraints.
Prioritize thumb reach, safe areas, back navigation, touch targets, keyboard behavior,
permissions, offline/poor-network states, battery, startup, and memory.
Use native-feeling controls where appropriate. Avoid desktop-only hover/magnetic
patterns. Check screen readers, dynamic text, RTL, orientation, and reduced motion.
Test on the actual supported OS versions and low-end devices where possible.
```

## /web-app-experience
**Use when:** improving a browser-based application.

```text
Review [WEB APP] for navigation, responsive layout, browser history, keyboard use,
focus management, forms, loading, errors, offline behavior, and accessible semantics.
Use pointer hover only as supplemental feedback, never as the sole way to discover
or operate a feature. Respect browser conventions, reduced motion, zoom, and
small viewports. Check route refresh, deep links, and session expiry behavior.
```

## /design-consistency
**Use when:** a product has inconsistent screens or components.

```text
Audit [PRODUCT] for design drift. Inventory repeated components and compare
color roles, typography, spacing, radii, elevation, icons, labels, and interaction
states. Identify genuine inconsistencies versus intentional differences.
Create or update shared tokens/components, migrate incrementally, and capture
before/after evidence. Do not flatten distinct workflows into identical layouts.
```

## /interaction-audit
**Use when:** checking every interactive element before release.

```text
Inventory all interactive elements in [PRODUCT/SCREEN].
For each, verify purpose, label, action, focus, hover where relevant, pressed,
disabled, loading, success, failure, keyboard, touch, screen-reader, and reduced-motion
behavior. Test cancellation, repeated activation, latency, and network failure.
Flag controls that look interactive but do nothing, ambiguous click targets,
and motion that hides state. Return a prioritized checklist and fix confirmed defects.
```

## /product-polish
**Use when:** final refinement across a product without redesigning it from scratch.

```text
Polish [PRODUCT] while preserving its approved identity and information architecture.
First inspect real screens and list the highest-impact issues. Improve clarity,
consistency, spacing, typography, real content/assets, responsive behavior,
accessibility, loading/error/empty states, and only the interactions that benefit
from feedback. Remove fake metrics, placeholder content, gratuitous gradients,
unnecessary badges, generic slogans, and decorative animation.
Do not enforce one font, one color, or one animation across unrelated products.
Implement in risk-ranked batches, verify each change, and report what remains.
```

## /motion-budget
**Use when:** defining a coherent motion system for a product.

```text
Define a motion system for [PRODUCT].
Classify motion by purpose: feedback, state transition, navigation, spatial continuity,
and emphasis. Set duration/easing ranges appropriate to interaction urgency;
do not force one timing value on all motion. Define interruption, reversal,
reduced-motion alternatives, and performance limits. Avoid simultaneous competing
animations, looping decoration, motion that delays input, and layout shifts.
Prefer transform/opacity where suitable and profile expensive effects.
```

## Acceptance checklist

A pattern is ready only when:
- Its purpose and expected behavior are documented.
- Default, focus, pressed, disabled, loading, success, and failure states are covered where relevant.
- Keyboard, touch, screen-reader, RTL/LTR, and reduced-motion behavior are addressed.
- It does not invent data or imply an action succeeded before confirmation.
- It works at supported viewport sizes and on target hardware.
- Automated tests cover state transitions and cancellation where applicable.
- Visual claims are based on actual screenshots/device checks; otherwise visual validation is marked unverified.

## How to combine commands

- New button component: `/button-design` + `/accessibility` + `/interaction-audit`.
- Upload flow: `/upload-progress` + `/empty-error-states` + `/test-matrix`.
- Website launch: `/website-review` + `/landing-page` (if relevant) + `/accessibility` + `/perf-lab`.
- Mobile app polish: `/mobile-app-experience` + `/design-consistency` + `/interaction-audit`.
- Whole product refinement: `/product-polish` + only the focused component commands needed.

Do not load every command for every task. Select the smallest set that covers the actual work.


## Motion and animated interaction requirements

For every interactive pattern, specify its idle, hover/focus, pressed, selected, disabled, loading, success, error, and exit states where applicable. Animate state changes only when they clarify causality or provide feedback. Define duration/easing tokens, avoid layout shifts, support keyboard/focus continuity, honor reduced motion, and test rapid repeated input and interruption. Loading indicators must communicate progress honestly; never use fake progress animation to imply completed work.
