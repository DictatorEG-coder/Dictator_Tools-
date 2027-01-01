---
name: dictator-accessibility-rtl
description: Review and improve accessibility, localization, Arabic typography, right-to-left layout and mixed Arabic/Latin content across web and mobile interfaces.
---

# Dictator Accessibility and RTL

Use when a product supports Arabic, other RTL languages, multilingual content or accessibility requirements.

## Localization
- Keep user-facing strings in localization resources; do not scatter hard-coded text.
- Use locale-aware dates, numbers, currencies, pluralization and sorting.
- Preserve Unicode and test Arabic shaping, punctuation, diacritics and mixed-direction strings.
- Do not concatenate translated fragments where word order may change.
- Keep language choice persistent and allow switching without losing user work.

## RTL layout
- Prefer logical start/end properties over left/right.
- Mirror directional navigation icons where meaning requires it; do not mirror logos or universal symbols.
- Test mixed text such as Arabic usernames, URLs, file names, code and phone numbers using bidi isolation where supported.
- Check alignment, dialogs, menus, breadcrumbs, progress indicators, tables and horizontal scrolling.
- Verify fonts render Arabic and Latin consistently at small sizes.

## Accessibility
- Use semantic controls, accessible names, labels, hints and error announcements.
- Support keyboard/switch navigation, visible focus and adequate touch targets.
- Preserve text scaling and contrast; do not communicate status by color alone.
- Respect reduced motion and platform accessibility settings.
- Add screen-reader checks to key flows.

## Verification
Test narrow screens, large text, RTL/LTR switching, mixed-script input, screen readers, keyboard navigation and error states. Report platform/device and checks actually performed.
