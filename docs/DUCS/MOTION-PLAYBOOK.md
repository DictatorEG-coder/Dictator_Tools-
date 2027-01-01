# DUCS Motion and Animation Playbook

This playbook is the practical motion reference for product interfaces, native applications, games, 2D/3D content, and creative tools. Use it with command 40 and the motion-animation specialist skill.

## 1. Choose the runtime that belongs to the project

| Target | Preferred starting point | Use when | Guardrails |
|---|---|---|---|
| React / JavaScript / Vue web UI | Motion (formerly Framer Motion) | Component transitions, layout animation, gestures, springs, and scroll-linked motion | MIT project; load features selectively, profile bundle/runtime cost, and respect reduced motion. |
| Authored vector animation across platforms | Lottie runtimes | Designer-authored After Effects/Bodymovin animations such as illustrations, onboarding, and status graphics | Lottie code is MIT; individual animation JSON/assets have their own creator licenses. Validate renderer compatibility and file size. |
| Interactive state-machine animation | Rive runtimes | Interactive buttons, onboarding, character/mascot behavior, HUDs, and data-bound vector animation | Official runtimes are MIT; Rive editor/export workflow and account-tier restrictions are separate. Do not assume every editor feature or export entitlement is free. |
| Android native | Compose Animation / Android platform APIs | Native transitions, animated visibility/content, gestures, shared element motion, and physics-based feedback | Prefer native semantics, lifecycle-aware animation, system animation scale, and reduced-motion behavior. |
| iOS native | SwiftUI / UIKit animation APIs | Native navigation, matched geometry, gestures, and system-consistent transitions | Respect Reduce Motion, interruptibility, accessibility, and platform conventions. |
| Windows desktop | WinUI / Windows App SDK animation facilities | Fluent transitions, connected animation, reveal/interaction feedback, and desktop window surfaces | Prefer platform-native motion and verify supported Windows versions and hardware. |
| Godot games/tools | AnimationPlayer, AnimationTree, Tween, Skeleton/IK systems | Character, camera, UI, procedural, and timeline-driven motion | Separate simulation authority from cosmetic animation; profile skeletons, particles, and frame pacing. |
| Blender / 3D production | Actions, NLA, constraints, drivers, Geometry Nodes | Rigging, keyframes, procedural motion, camera choreography, and non-destructive animation | Preserve source files, frame rates, interpolation, rig metadata, and asset licenses. |

Never add a web animation dependency to a native or game project merely because it is popular. Inspect the current stack and choose the native or engine runtime first.

## 2. Motion design tokens

Define a small semantic token system rather than scattering arbitrary durations and curves:

- **Duration:** instant feedback, short control feedback, standard transition, and deliberate spatial transition. Start with measured ranges such as 100–160 ms for tiny feedback, 160–240 ms for common state changes, and 220–360 ms for larger navigation transitions; adjust for platform conventions and task urgency.
- **Easing:** use ease-out for entering/settling, ease-in for exits, and a coherent ease-in-out for state-to-state movement. Prefer spring motion only when physical continuity or gesture response improves comprehension.
- **Distance:** keep small UI feedback movement subtle; large travel is reserved for spatial navigation or explicit drag interactions.
- **Stagger:** use only to communicate grouping or hierarchy; avoid making users wait for every list item.
- **Interruptibility:** new input must cancel, reverse, or retarget motion cleanly. Never block primary actions until a transition finishes.
- **Consistency:** the same semantic action should feel consistent across screens and components.

These are starting defaults, not mandatory timings. Measure the actual interface and use platform-native motion where appropriate.

## 3. Required motion states

For each animated component, define relevant states:
- Idle and enabled
- Hover, focus, pressed, dragged
- Selected, expanded, collapsed
- Loading, progress, success, warning, and error
- Disabled and unavailable
- Enter, exit, interruption, reversal, and background/resume
- Reduced-motion alternative

Loading animation must not imply progress that the system cannot measure. Always provide a truthful indeterminate state when progress is unknown.

## 4. Quality, accessibility, and performance

- Honor OS/browser reduced-motion preferences and application accessibility settings. Replace spatial movement with opacity or instant state change where appropriate.
- Avoid flashing, excessive parallax, large continuous zoom, rapid repeated movement, and motion that causes vestibular discomfort.
- Preserve keyboard focus, screen-reader semantics, hit targets, and the ability to pause/stop persistent animation.
- Prefer transform/opacity on composited layers for web UI; profile layout, paint, compositing, memory, and GPU use rather than assuming hardware acceleration.
- Budget frame time for the target refresh rate. Test 60 Hz and high-refresh displays where relevant, plus low-end devices, thermal throttling, and battery impact.
- Pause decorative/background animation when off-screen, inactive, or in a backgrounded application.
- Keep animation assets optimized, versioned, licensed, and fallback-capable. Provide static fallbacks when rendering is unsupported or resource constrained.

## 5. Verification

- Use deterministic clocks, fixed seeds, and controlled viewports for frame/screenshot tests.
- Test rapid repeated taps, interrupted transitions, reverse direction, resize/orientation, background/resume, reduced motion, slow frame rates, and missing assets.
- Review temporal behavior frame-by-frame; a static screenshot cannot prove a transition is correct.
- Track frame pacing, dropped frames, CPU/GPU time, memory, bundle/asset size, and battery on representative hardware.
- Separate automated visual regression from human motion/design review.
- Report exactly which platforms and devices were tested. Never claim universal smoothness from one emulator or desktop.

## 6. Reference projects and license boundaries

- [Motion](https://github.com/motiondivision/motion) — MIT; React, JavaScript, and Vue motion primitives.
- [Lottie Web](https://github.com/airbnb/lottie-web) — MIT runtime; individual animation assets remain separately licensed.
- [Rive C++ runtime](https://github.com/rive-app/rive-runtime) — MIT runtime with vector rendering and state-machine playback; the editor/export product has separate terms and tiers.
- [Rive Android runtime](https://github.com/rive-app/rive-android) — Android runtime; validate the current Android API and distribution requirements.
- Existing DUCS references to Godot, Blender, WinUI/Fluent, and platform SDKs remain the first choice for their native environments.

Open-source runtime code does not make every animation asset, font, editor feature, export service, or hosted tool open source. Verify each asset and service independently.


## Spatial motion, immersive interaction, and audio-reactive visuals

For XR, use spatial motion sparingly and preserve a stable user-controlled viewpoint. Prefer object-relative transitions, subtle focus/selection cues, direct manipulation feedback, and clear depth/occlusion cues. Avoid forced camera movement, rapid acceleration, large unexpected parallax, or animation that competes with vestibular cues. Provide seated/standing options, comfort settings, and a reduced-motion mode; validate comfort on representative hardware.

For digital twins, animate only meaningful state transitions. Distinguish live, delayed, inferred, simulated, and alarm states with redundant visual cues (shape, label, icon, and color), not color alone. Keep critical status readable when animation is paused or reduced.

For audio-reactive interfaces, separate the audio clock from the UI frame clock. Smooth and downsample analysis data for visualization without adding latency to the audio path. Provide non-audio alternatives such as captions, visual meters, and user-controlled motion intensity.

Verification additions: test tracking loss/relocalization, camera recentering, frame-rate drops, thermal throttling, comfort settings, audio-device changes, muted playback, and reduced-motion behavior. Do not infer physical state or user attention from animation alone.
