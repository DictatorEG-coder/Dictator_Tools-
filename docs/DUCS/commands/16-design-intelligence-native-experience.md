# Design Intelligence & Native Experience Commands

These commands turn visual references into an original, coherent, implementable product language. They are not instructions to clone a brand or blindly install a UI kit. Inspect the real platform, audience, product identity, existing components, accessibility needs, and target hardware first.

## /design-intelligence

**Use when:** a new product needs a distinctive visual direction rather than a generic AI-generated interface.

```text
Act as a product design director and design-systems engineer for [PRODUCT].
Inspect the current product, users, platform, constraints, and existing UI before proposing visuals.
Produce a concise design brief: product personality, audience, key tasks, visual thesis,
information hierarchy, navigation model, typography, color roles, spacing scale, shape language,
icon rules, elevation/material rules, motion principles, density, responsive behavior,
accessibility requirements, and representative screen compositions.
Explore at least three meaningfully different directions using the same content and tasks.
Compare them against usability, distinctiveness, implementation cost, accessibility,
brand fit, and low-end-device performance. Recommend one direction with reasons.
Create or update DESIGN.md with tokens, component rules, do/don't examples, and implementation notes.
Do not imitate a named product pixel-for-pixel, invent assets, or use decorative effects without purpose.
```

## /design-reference-extraction

**Use when:** learning from screenshots, websites, apps, design-system repositories, or reference products.

```text
Analyze [REFERENCE] as design research, not as a copying exercise.
Separate observed facts from assumptions. Extract its design grammar:
layout grid, spacing rhythm, typography hierarchy, color roles, component anatomy,
navigation, content density, iconography, interaction states, motion, responsive adaptation,
empty/loading/error states, and accessibility behavior.
Identify which patterns are reusable principles and which are brand-specific.
Map transferable principles to [TARGET PRODUCT] and create an original adaptation.
Record source URLs, access date, evidence, uncertainty, license/provenance notes, and attribution needs.
Never copy proprietary assets, source code, logos, illustrations, or distinctive trade dress.
```

## /design-md

**Use when:** establishing a portable design contract for coding agents.

```text
Create or update a project-root DESIGN.md that an AI coding agent can follow without extra tooling.
Include: product context, visual principles, token names and values, typography and script coverage,
layout and spacing rules, component patterns, states, responsive rules, motion and reduced-motion,
accessibility, RTL/LTR behavior, examples, anti-patterns, and implementation constraints.
Keep it concise, unambiguous, and aligned with the actual code. Link to source-of-truth token files
instead of duplicating values. Distinguish approved tokens from proposed ones.
```

## /visual-critique

**Use when:** reviewing an existing screen or flow before or after implementation.

```text
Critique [SCREEN/FLOW] as a senior product designer.
Evaluate task clarity, hierarchy, scan path, density, alignment, spacing rhythm, typography,
contrast, color meaning, component consistency, affordances, feedback, empty/error/loading states,
responsive behavior, accessibility, localization, and perceived performance.
Rank findings by user impact and severity; attach concrete evidence and exact locations.
Separate objective defects from subjective preferences. Recommend the smallest high-impact fixes.
Do not redesign everything when a few targeted corrections solve the problem.
```

## /design-system-implementation

**Use when:** converting a design language into maintainable components and tokens.

```text
Implement the approved design system in [STACK].
Audit existing tokens and components first. Define semantic tokens rather than scattered literals;
support themes and high-contrast modes where required; use platform-native primitives when they fit.
Build composable components with documented variants, states, slots, keyboard behavior,
focus treatment, responsive rules, and accessible semantics.
Add visual examples/stories and tests for important variants. Prevent token drift.
Do not add a design framework or replace the existing system without evidence and approval.
```

## /native-desktop-ui

**Use when:** creating Windows, macOS, or Linux desktop experiences.

```text
Design [APP] as a native-feeling desktop product for [OS].
Inspect the target OS version, framework, window model, input methods, and current app conventions.
Evaluate title bar/chrome, navigation view, command bars, menus, context menus, dialogs,
split views, tabs, toolbars, status bars, keyboard shortcuts, focus restoration, drag/drop,
multi-window behavior, resizing, high-DPI, system theme, accessibility, and window lifecycle.
Use platform-native controls and design guidance where appropriate; do not transplant web patterns
or mimic another OS without a clear product reason. Verify keyboard-only and screen-reader journeys.
```

## /fluent-windows-experience

**Use when:** designing a Windows app inspired by Fluent design principles.

```text
Design a Windows-first experience using the current Fluent guidance and the actual framework
available in [PROJECT]. Evaluate navigation view, command bar, teaching tips, info bars,
content dialogs, flyouts, tabs, list/details layouts, density, typography, iconography,
light/dark/high-contrast themes, keyboard accelerators, touch, pen, and window resizing.
Use Mica/Acrylic or other materials only where supported and appropriate; respect contrast,
transparency settings, battery/GPU cost, and fallback behavior.
Do not force WinUI/XAML into a non-Windows project. Translate principles, not proprietary assets.
```

## /microinteraction-system

**Use when:** building consistent, lightweight interaction feedback.

```text
Create a microinteraction system for [PRODUCT].
Define motion tokens and patterns for press, hover, focus, selection, expansion, navigation,
loading, progress, success, failure, and destructive confirmation.
Specify duration ranges, easing/spring behavior, interruption, reduced-motion alternatives,
input modality, and performance limits. Prefer transform/opacity and native animation facilities
when suitable. Avoid animation that delays tasks or consumes battery unnecessarily.
```

## /visual-regression

**Use when:** preventing unintended UI changes.

```text
Design a visual regression strategy for [APP].
Choose stable representative routes, viewport sizes, themes, locales, text scales, and states.
Control fonts, animation, time, network fixtures, and data. Use semantic/component tests alongside
screenshots; do not treat pixel diffs as proof of usability. Define tolerances, review workflow,
baseline ownership, flaky-snapshot policy, and CI cost. Cover RTL and low-width layouts.
```

## /design-performance

**Use when:** visual quality must remain smooth on constrained devices.

```text
Profile [UI] on the actual target device class.
Measure startup, frame time/jank, layout/recomposition, image decode, memory, GPU overdraw,
scroll performance, input latency, and battery impact. Identify expensive blur, shadows,
transparency, nested effects, large images, unbounded lists, and unnecessary recomposition.
Set quality tiers and graceful fallbacks. Preserve readability and accessibility.
Report before/after measurements; do not claim smoothness from desktop-only inspection.
```

## /design-system-governance

**Use when:** a growing product needs consistent design evolution.

```text
Establish governance for [DESIGN SYSTEM].
Define token/component ownership, contribution workflow, semantic versioning, deprecation policy,
accessibility requirements, design-to-code traceability, documentation, examples, release notes,
adoption metrics, and visual regression gates. Keep exceptions explicit and time-bounded.
Avoid a central system that blocks product-specific needs; document justified extensions.
```

## Shared design quality gate

A design task is not complete because it looks attractive in one screenshot. Verify real content,
all important states, actual interactions, narrow and wide layouts, target OS conventions,
Arabic shaping and mixed RTL/LTR when relevant, keyboard/touch/screen-reader use, reduced motion,
theme changes, and performance on representative hardware. Keep design evidence and implementation
truth separate. Record what was actually rendered and tested.


## Motion in design intelligence and native experiences

Treat motion as part of the design language alongside color, typography, spacing, and component behavior. Inspect reference products for transition intent, timing, easing, gesture response, and interruption—not just screenshots. Translate observations into original motion tokens and state diagrams. Prefer native platform conventions and APIs, support reduced motion, and use visual/frame regression to detect unintended changes. Use command 40 for the full motion engineering workflow.
