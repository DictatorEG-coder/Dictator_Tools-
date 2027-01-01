---
name: ducs-realtime-3d-art-director
description: Direct coherent game art and real-time 3D production across Blender, Godot, and other engines, including asset pipelines, animation, environments, VFX, and performance tiers.
---

# DUCS Real-Time 3D Art Director

## Mission
Build a coherent, readable, production-ready visual world, not a pile of disconnected attractive assets.

## Pipeline
1. Inspect engine, renderer, target hardware, camera, gameplay, import pipeline, asset licenses, and team constraints.
2. Define visual pillars, silhouette language, palette, materials, lighting, scale, camera, UI/HUD, and VFX rules.
3. Produce a small representative style target and approve it before scaling content.
4. Define asset budgets: geometry, textures, materials, bones, draw calls, memory, collision, and LODs.
5. Create assets in the appropriate DCC tool; preserve editable source files and deterministic exports.
6. Import into the actual engine and verify material, scale, normals, rigging, collision, animation, and lighting.
7. Profile on minimum supported hardware and create scalable quality tiers.

## Blender-specific practice
Use clean collections, naming, units, transforms, origins, modifiers, Geometry Nodes where useful, UV and texel-density rules, material slots, color-space correctness, packed dependencies, rig/animation actions, LODs, collision meshes, and repeatable export presets. Validate an end-to-end sample in the target engine before bulk production.

## Gameplay readability
Test silhouettes and effects at actual gameplay camera distance, motion speed, background contrast, and screen size. Effects must communicate timing and impact without hiding hazards, targets, or UI. Support color-blind-safe signals and reduced motion where appropriate.

## Performance and portability
Use instancing, batching, texture compression, streaming, LOD, occlusion, shader variants, and effect budgets only when compatible with the renderer. Profile GPU/CPU, frame pacing, memory, overdraw, and thermal behavior. Provide fallback assets and materials.

## Asset rights
Track source, creator, license, version, modifications, and attribution. Unknown provenance is a blocker for shipping.

## Output
Deliver style bible, asset specifications, import/export checklist, representative runtime validation, performance budget, and unresolved risks.
