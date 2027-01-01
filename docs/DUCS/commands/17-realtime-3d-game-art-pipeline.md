# Real-Time 3D, Game Art & Creative Pipeline Commands

Use these commands for games, 3D applications, visualization, interactive worlds, and creative tools.
Choose methods based on the actual engine, renderer, art direction, target platforms, team skills,
asset licenses, and performance budget. Blender, Godot, Unity, Unreal, Three.js, and custom engines
are not interchangeable; adapt the workflow rather than forcing a stack.

## /game-art-direction

**Use when:** a game or interactive world needs a coherent visual identity.

```text
Act as a game art director for [GAME].
Define visual pillars, mood, shape language, silhouette rules, palette, value hierarchy,
material language, lighting, camera, environment storytelling, character proportions,
VFX language, UI/HUD style, readability at gameplay distance, and accessibility.
Create a small representative visual target set before scaling production.
Compare distinct art directions against gameplay readability, production cost,
technical feasibility, and target hardware. Record a style bible and acceptance criteria.
Do not settle for a random collection of attractive assets.
```

## /blender-production-pipeline

**Use when:** creating and exporting production assets with Blender.

```text
Design a repeatable Blender pipeline for [ASSET FAMILY] targeting [ENGINE/FORMAT].
Inspect Blender version, project conventions, add-ons, render engine, and export requirements.
Specify scene and collection organization, naming, units, transforms, origins, modifiers,
geometry nodes where useful, topology, UVs, texel density, material slots, texture packing,
rigging, animation actions, LODs, collision meshes, export settings, validation, and batch automation.
Create a small end-to-end test asset and verify it imports correctly in the target runtime.
Avoid destructive modifier application or unsupported add-ons without approval.
```

## /procedural-geometry-nodes

**Use when:** creating parametric assets, environments, or variations.

```text
Design a procedural geometry workflow for [GOAL] using the capabilities of [TOOL/ENGINE].
Define exposed parameters, deterministic seeds, constraints, distribution rules, variation limits,
instances versus realized geometry, attribute flow, naming, caching, and artist controls.
Ensure generated results remain editable and debuggable. Profile generation and runtime cost.
Provide hand-authored fallbacks for hero assets and validate edge cases and invalid parameters.
```

## /3d-asset-quality

**Use when:** auditing a 3D asset before integration.

```text
Audit [ASSET] for silhouette, scale, transforms, normals, topology, UV overlap,
texel density, material correctness, texture color spaces, rig deformation, animation,
LOD transitions, collision, draw calls, memory, compression, naming, and license provenance.
Check the asset in the target engine under representative lighting and camera distances.
Return prioritized findings and a measurable acceptance checklist.
```

## /character-art-animation

**Use when:** building game-ready characters and motion.

```text
Create a character production plan for [CHARACTER].
Define silhouette and proportion, topology, deformation loops, UVs, material zones,
skeleton hierarchy, naming, skin weights, IK needs, animation states, root motion policy,
retargeting, blend transitions, hit reactions, locomotion, facial/secondary motion, and LOD.
Verify animation readability and foot/hand contact in the target camera.
Keep rig complexity and bone count within platform budgets.
```

## /environment-world-art

**Use when:** creating coherent levels and explorable worlds.

```text
Design an environment art pipeline for [WORLD].
Define modular kits, scale grid, landmarks, composition, sightlines, navigation readability,
biomes, material transitions, vegetation rules, decals, lighting zones, fog, set dressing,
streaming chunks, occlusion, LOD, collision, and memory budgets.
Use procedural generation for repeatable variation, with authored control over critical spaces.
Validate player routes, visual landmarks, and performance in a playable build.
```

## /realtime-vfx

**Use when:** designing game effects that communicate gameplay.

```text
Design real-time VFX for [GAMEPLAY EVENT].
Define purpose, timing, anticipation, impact, follow-through, silhouette, color meaning,
screen-space readability, world-space scale, particles, shaders, trails, audio pairing,
camera response, accessibility alternatives, and overdraw budget.
Ensure effects do not obscure hazards, targets, UI, or player feedback.
Test at real gameplay distance and on minimum supported hardware.
```

## /game-ui-hud

**Use when:** building readable, responsive in-game interfaces.

```text
Design the HUD and game menus for [GAME].
Map information priority to gameplay context. Define safe areas, scaling, controller/keyboard/touch
navigation, focus states, rebinding, pause behavior, localization expansion, color-blind-safe signals,
subtitles, feedback, and adaptive visibility. Keep the world view unobstructed.
Test during actual gameplay, not only in static mockups.
```

## /creative-tool-ux

**Use when:** building an editor, node graph, timeline, level editor, or creative desktop tool.

```text
Design [CREATIVE TOOL] around the user's authoring workflow.
Evaluate canvas/viewport, pan/zoom, selection, transforms, snapping, layers, node graph,
timeline, undo/redo, autosave, command search, contextual inspectors, docking, shortcuts,
multi-selection, import/export, non-destructive editing, and recovery.
Make complex operations discoverable without overwhelming beginners.
Measure interaction steps and ensure keyboard/pointer/controller behavior is coherent.
```

## /rendering-quality-tiers

**Use when:** supporting multiple GPU and device classes.

```text
Create scalable rendering tiers for [ENGINE/SCENE].
Establish a measured baseline, then evaluate resolution scale, shadow quality, lighting,
GI/reflections, ambient occlusion, volumetrics, anti-aliasing, texture streaming, particles,
post-processing, and frame pacing. Define automatic and manual presets, memory limits,
thermal behavior, and fallbacks. Preserve gameplay readability across tiers.
Report measured GPU/CPU/frame-time and memory results on target hardware.
```

## /gameplay-prototype-loop

**Use when:** validating a game mechanic before building a large feature.

```text
Turn [MECHANIC] into a small playable prototype.
State the player hypothesis, core loop, controls, success/failure conditions, instrumentation,
and playtest questions. Implement the thinnest vertical slice with temporary assets clearly labeled.
Test with representative players or structured self-tests; capture observations and revise.
Do not build a large content system before proving the mechanic is understandable and fun.
```

## /asset-provenance

**Use when:** importing or generating art, models, fonts, audio, or code from external sources.

```text
Audit provenance for [ASSET SET].
Record source URL, creator, license, version, modifications, attribution, redistribution rights,
commercial-use restrictions, model/data terms, and required notices. Separate public-domain,
permissive, copyleft, custom, and unknown assets. Quarantine unknown-license material.
Do not assume that public GitHub visibility means unrestricted reuse.
```

## Shared real-time graphics quality gate

Verify the asset in the actual runtime, at intended camera distance and target quality settings.
Check import warnings, shader compilation, color management, scale, collision, animation,
LOD popping, texture memory, draw calls, overdraw, frame pacing, accessibility, and fallbacks.
A Blender viewport render or editor screenshot is not proof of in-game performance.


## Animation, rigging, and temporal quality gates

Animation is not limited to character clips: include camera choreography, UI/HUD transitions, interaction feedback, procedural secondary motion, particles, environmental animation, and animation state transitions when they serve gameplay. Define rig/retargeting assumptions, root-motion ownership, blend conditions, deterministic behavior, animation compression, and CPU/GPU budgets. Validate motion at target frame rates and on low-end devices; avoid camera shake or effects that impair accessibility. Use command 40 for rig, timeline, procedural, and animation testing practices.
