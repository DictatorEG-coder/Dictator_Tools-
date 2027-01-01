# Spatial Computing, XR, and Immersive Experience Engineering

Engineering prompts for real systems. Establish the product context, target platform, data sensitivity, safety constraints, and acceptance criteria before implementation. Verify current upstream documentation and licenses before adopting code or assets.

## /xr-platform-and-runtime-selection

**Goal:** XR platform and runtime selection.

Compare OpenXR, native platform APIs, WebXR, engine integrations, device classes, and runtime support.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-session-and-device-lifecycle

**Goal:** XR session and device lifecycle.

Session states, focus, tracking loss, permission flow, recentering, and graceful fallback.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-spatial-tracking-and-coordinate-systems

**Goal:** XR spatial tracking and coordinate systems.

Reference spaces, transforms, anchors, drift, calibration, and coordinate handedness.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-input-hand-and-controller-interaction

**Goal:** XR input, hand, and controller interaction.

Action maps, hand tracking, controller profiles, haptics, affordances, and input fallback.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-comfort-and-motion-sickness-prevention

**Goal:** XR comfort and motion sickness prevention.

Stable horizons, locomotion choices, acceleration limits, vignette, user control, and comfort settings.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-world-anchors-and-persistence

**Goal:** XR world anchors and persistence.

Anchor lifecycle, relocalization, shared anchors, persistence scope, and privacy.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-spatial-ui-and-3d-interface-design

**Goal:** XR spatial UI and 3D interface design.

Legibility, depth placement, reach zones, occlusion, focus, and accessible interaction.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-rendering-performance-and-frame-budget

**Goal:** XR rendering performance and frame budget.

Refresh targets, late latching, foveation, GPU timing, thermal limits, and reprojection.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-occlusion-and-scene-understanding

**Goal:** XR occlusion and scene understanding.

Depth sensing, planes, meshes, lighting estimation, confidence, and safe fallback.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-multiplayer-and-shared-spatial-experiences

**Goal:** XR multiplayer and shared spatial experiences.

Coordinate alignment, authority, presence, voice, latency, and privacy-safe room sharing.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-3d-asset-and-interaction-pipeline

**Goal:** XR 3D asset and interaction pipeline.

glTF, scale conventions, material budgets, collision proxies, animation, and asset validation.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-accessibility-and-inclusive-comfort

**Goal:** XR accessibility and inclusive comfort.

Seated/standing modes, one-handed input, captions, audio cues, contrast, and alternative controls.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /xr-testing-and-device-compatibility

**Goal:** XR testing and device compatibility.

Simulator versus hardware coverage, runtime matrix, tracking edge cases, thermal tests, and telemetry.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## Shared quality gates

- Make failure, stale state, and uncertainty visible rather than silently presenting guesses as facts.
- Bound resource use and provide graceful fallback on unsupported hardware or degraded services.
- Keep user control, privacy, and accessibility in the design from the first iteration.
- Separate demo/simulator success from validation on the target runtime or physical device.
- Require explicit approval for production control, destructive operations, or external publication.
