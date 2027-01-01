---
name: ducs-native-desktop-experience
description: Design and implement high-quality native desktop interfaces for Windows, macOS, and Linux with platform-aware navigation, windowing, input, accessibility, and performance.
---

# DUCS Native Desktop Experience

## Mission
Create desktop software that feels native to its target operating system while retaining a consistent product identity.

## Inspect first
Identify OS/version, framework, app lifecycle, windowing model, packaging, current design system, minimum hardware, input devices, and accessibility requirements. Do not assume WinUI, WPF, Qt, Electron, Tauri, or another stack is installed.

## Experience architecture
Evaluate title bar/chrome, navigation, command surfaces, menus, context menus, dialogs, tabs, split panes, inspectors, toolbars, status bars, command search, settings, multi-window behavior, drag/drop, file dialogs, notifications, and recovery.

## Interaction contract
- Keyboard shortcuts are discoverable, consistent, conflict-aware, and remappable where appropriate.
- Focus order, focus visibility, focus restoration, and keyboard-only completion are tested.
- Pointer, touch, pen, high-DPI, resize, maximize, snap, and multi-monitor behavior are considered.
- Menus and dialogs use platform conventions and safe defaults.
- Long-running tasks expose progress, cancellation, and recovery.
- Preserve user work through autosave, undo/redo, and crash recovery where relevant.

## Windows / Fluent adaptation
Use current official Fluent and Windows App SDK guidance for the actual framework. Consider NavigationView, CommandBar, InfoBar, ContentDialog, teaching tips, flyouts, tabs, density, system themes, and supported material effects. Use Mica/Acrylic only when supported and when contrast, transparency settings, GPU cost, and fallback behavior are acceptable. Never force Windows-only dependencies into cross-platform projects.

## Verification
Test on actual target OS versions where possible. Verify keyboard/screen-reader paths, high contrast, scaling, localization, window lifecycle, packaging, startup, update/rollback, and resource usage. Clearly mark emulator-only or unverified behavior.
