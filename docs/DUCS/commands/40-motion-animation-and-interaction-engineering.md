# Motion, Animation, and Interaction Engineering

These commands are implementation briefs. Inspect the target stack and constraints before selecting libraries or techniques. Do not copy source code or assets from reference projects without checking their exact licenses.

## /motion-system-architecture

**Goal:** Motion system architecture.

Motion tokens, shared timing, semantic transitions, state choreography, and reusable primitives.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /microinteraction-engineering

**Goal:** Microinteraction engineering.

Hover, press, focus, selection, toggle, feedback, and subtle state-change motion.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /ui-transition-and-layout-animation

**Goal:** UI transition and layout animation.

Enter/exit, shared elements, reflow, list reorder, navigation, and interruptible transitions.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /spring-physics-and-easing-design

**Goal:** Spring physics and easing design.

Spring mass/stiffness/damping, easing curves, velocity continuity, and motion intent.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /scroll-linked-and-gesture-motion

**Goal:** Scroll-linked and gesture motion.

Scroll timelines, drag, swipe, pan, pinch, momentum, snapping, and reduced-motion fallbacks.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /character-animation-and-rigging

**Goal:** Character animation and rigging.

Skeletons, constraints, retargeting, blend trees, IK, facial rigs, and animation state.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /procedural-animation-systems

**Goal:** Procedural animation systems.

Secondary motion, inverse kinematics, procedural locomotion, noise, and deterministic control.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /animation-timeline-and-curve-tools

**Goal:** Animation timeline and curve tools.

Keyframes, curves, markers, tracks, scrubbing, onion-skinning, and non-destructive editing.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /motion-performance-and-frame-pacing

**Goal:** Motion performance and frame pacing.

Compositor-friendly properties, frame budgets, jank diagnosis, GPU/CPU profiling, and low-end devices.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /lottie-rive-and-vector-animation

**Goal:** Lottie, Rive, and vector animation.

Runtime selection, state machines, asset constraints, interactivity, fallbacks, and file-size budgets.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /3d-animation-and-camera-choreography

**Goal:** 3D animation and camera choreography.

Camera rigs, interpolation, motion paths, constraints, composition, and temporal coherence.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /motion-accessibility-and-reduced-motion

**Goal:** Motion accessibility and reduced motion.

Reduced-motion preferences, vestibular safety, focus continuity, pause controls, and alternatives.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /animation-testing-and-visual-regression

**Goal:** Animation testing and visual regression.

Deterministic clocks, state snapshots, frame capture, timing assertions, and flaky-test control.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## Shared engineering gates

- Pin versions and record platform, hardware, runtime, and dependency assumptions.
- Treat external data, model output, plugins, automation targets, and downloaded assets as untrusted.
- Preserve user data and existing behavior; make destructive or production-facing actions require explicit approval.
- Prefer measured evidence over visual plausibility, benchmark claims, or repository popularity.
- Include failure modes, cancellation, resource limits, and recovery behavior in the design.
- Distinguish documentation, static checks, unit tests, integration tests, hardware tests, and production validation.


## Platform runtime selection and practical defaults

Read [MOTION-PLAYBOOK.md](../MOTION-PLAYBOOK.md) before choosing an animation runtime. Use Motion for suitable React/JavaScript/Vue projects; Lottie for authored vector animation with independently licensed assets; Rive runtimes for interactive state-machine animation after checking editor/export terms; native Compose/SwiftUI/WinUI APIs for native apps; Godot systems for games; and Blender systems for 3D production. Never force one runtime across unrelated stacks.

Apply the playbook's motion-token, state, accessibility, performance, fallback, and verification requirements. The listed durations are starting points, not universal rules.
