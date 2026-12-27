# UI/UX, Accessibility & Product Commands

## /design-system
**Use when:** creating a reusable visual language.

```text
Create a design system for [PRODUCT].
Define design tokens for color, typography, spacing,
radii, elevation, motion, icons, and component states.
Specify responsive behavior, theming, naming, and usage rules.
Keep tokens consistent and implementation-ready.
```

## /premium-ui
**Use when:** raising visual quality without sacrificing usability.

```text
Improve the interface of [SCREEN/PRODUCT].
Establish clear hierarchy, readable typography,
consistent spacing, purposeful iconography, restrained motion,
responsive layout, and complete loading/empty/error/success states.
Avoid generic template aesthetics, decorative clutter,
oversized type, and unnecessary gradients.
Preserve approved brand identity.
```

## /responsive
**Use when:** supporting multiple viewports and input methods.

```text
Audit and implement responsive behavior for [INTERFACE].
Test narrow mobile, tablet, desktop, orientation changes,
text scaling, touch targets, keyboard, overflow, and navigation.
Use content-driven breakpoints and avoid fixed-size assumptions.
```

## /rtl
**Use when:** supporting Arabic and bidirectional content.

```text
Implement robust Arabic RTL and English LTR support.
Use logical layout properties and locale-aware formatting.
Handle mixed-direction text, numbers, dates, icons,
navigation, alignment, truncation, and accessibility.
Verify actual screens rather than assuming direction inheritance works.
```

## /accessibility
**Use when:** improving inclusive access.

```text
Audit [PRODUCT] against applicable WCAG guidance and platform standards.
Check semantic structure, keyboard access, focus order,
screen-reader labels, contrast, text resizing, motion preferences,
captions/alternatives, and touch target sizes.
Report barriers and practical fixes.
```

## /motion-design
**Use when:** adding animation and interaction feedback.

```text
Design motion for [INTERACTION].
Define purpose, trigger, duration, easing, interruption behavior,
reduced-motion alternative, and performance budget.
Motion must communicate state and hierarchy rather than distract.
```

## /usability-audit
**Use when:** identifying user-experience friction.

```text
Evaluate [PRODUCT] through its critical user journeys.
Identify confusing language, navigation friction, unnecessary steps,
inconsistent feedback, accessibility barriers, and error recovery gaps.
Separate observed problems from hypotheses and propose measurable tests.
```
