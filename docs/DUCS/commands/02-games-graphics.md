# Games, Graphics & Simulation Commands

Use these prompts for game engines, interactive simulations, and visual computing. Select techniques based on the engine, render pipeline, target GPU, and performance budget.

## /game-design
**Use when:** defining a game's player experience before implementation.

```text
Create a Game Design Document for [GAME].
Define the core fantasy, audience, pillars, gameplay loop,
mechanics, controls, progression, economy, difficulty,
levels, accessibility, monetization constraints, and content scope.
Include testable design hypotheses and prototype risks.
```

## /game-engine
**Use when:** designing or extending engine architecture.

```text
Design a modular game-engine architecture for [TARGETS].
Evaluate rendering, scene management, entity/component systems,
physics, input, animation, audio, resource lifecycle, scripting,
networking, tooling, and platform abstraction.
Respect the existing engine and avoid rebuilding available capabilities.
```

## /rendering
**Use when:** improving a real-time rendering pipeline.

```text
Audit and improve the rendering pipeline for [SCENE/ENGINE].
Evaluate PBR, normal and roughness maps, ambient occlusion,
shadow techniques, reflections, global illumination, anti-aliasing,
volumetrics, bloom, color management, and tone mapping.
Choose methods compatible with the render pipeline and target hardware.
Measure GPU cost and provide scalable quality tiers.
```

## /ray-tracing
**Use when:** hardware and engine support justify ray-based effects.

```text
Evaluate ray tracing for [USE CASE].
Assess reflections, shadows, global illumination, acceleration structures,
sampling, denoising, temporal stability, memory, and hardware support.
Provide a rasterized or screen-space fallback for unsupported devices.
Do not claim ray tracing is active unless verified in the target build.
```

## /physics
**Use when:** implementing believable physical interactions.

```text
Implement or audit physics for [SYSTEM].
Evaluate rigid bodies, collision detection, constraints, friction,
restitution, mass, inertia, continuous collision detection,
fixed timesteps, determinism requirements, and simulation stability.
Use the engine's supported physics system where appropriate.
```

## /fluid-simulation
**Use when:** simulating water, liquids, smoke, or other fluids.

```text
Select a fluid simulation approach for [SCENE AND TARGET HARDWARE].
Compare SPH, FLIP, PIC, Eulerian methods, shallow-water models,
surface reconstruction, foam, spray, and coupling to rigid bodies.
Define accuracy and frame-time budgets. Implement a scalable fallback.
```

## /terrain
**Use when:** creating natural or editable landscapes.

```text
Build a terrain pipeline for [WORLD].
Evaluate heightmaps, procedural noise, erosion, material blending,
biome transitions, vegetation, collision, LOD, and chunk streaming.
Support deterministic seeds and editing workflows where required.
```

## /world-generation
**Use when:** generating coherent worlds from seeds or rules.

```text
Design a procedural world-generation system.
Define seed determinism, climate, elevation, biomes, hydrology,
resources, structures, vegetation, caves, and spatial constraints.
Use staged generation and validation so outputs are coherent,
reproducible, streamable, and performant.
```

## /game-ai
**Use when:** creating NPC decision-making.

```text
Design game AI for [NPC BEHAVIOR].
Compare finite-state machines, behavior trees, utility AI,
goal-oriented planning, perception, tactical reasoning, and navigation.
Define debug visualization and deterministic test scenarios.
Keep behavior understandable and performant.
```

## /pathfinding
**Use when:** navigating static or dynamic environments.

```text
Implement navigation for [ENVIRONMENT].
Evaluate A*, Dijkstra, navigation meshes, hierarchical search,
flow fields, dynamic obstacles, multi-agent coordination,
and incremental replanning. Define optimality and performance needs.
Test unreachable goals and changing terrain.
```

## /animation
**Use when:** creating character or object motion.

```text
Design an animation system for [CHARACTERS/OBJECTS].
Evaluate skeletal animation, inverse kinematics, blend trees,
state machines, procedural motion, motion matching, retargeting,
and transition smoothing. Respect rig constraints and runtime budgets.
```

## /destruction
**Use when:** building breakable objects or environments.

```text
Implement controlled destruction for [OBJECTS].
Evaluate Voronoi fracture, pre-fractured assets, damage propagation,
rigid-body fragments, constraints, debris pooling, and LOD.
Limit fragment counts and verify collision/performance stability.
```

## /multiplayer
**Use when:** building online multiplayer gameplay.

```text
Design multiplayer for [GAMEPLAY AND PLAYER COUNT].
Define server authority, replication, prediction, interpolation,
reconciliation, lag compensation, matchmaking, reconnects,
state validation, and abuse prevention. Model latency and packet loss.
Never trust client-reported outcomes for authoritative game state.
```

## /level-design
**Use when:** designing playable spaces.

```text
Design levels for [GAME AND MECHANICS].
Define navigation, pacing, sightlines, encounter flow,
difficulty, exploration, onboarding, checkpoints,
environmental storytelling, and accessibility.
Validate with playtests and measurable observations.
```

## /audio-engine
**Use when:** implementing interactive or spatial audio.

```text
Design an audio system for [GAME/APP].
Evaluate spatial positioning, attenuation, occlusion, reverb,
dynamic mixing, streaming, voice limits, and platform support.
Profile CPU and memory. Define graceful fallback behavior.
```

## /pbr
**Use when:** creating physically based materials.

```text
Create a physically based material workflow for [ASSETS].
Define albedo/base color, metallic, roughness, normal,
ambient occlusion, and emissive inputs with correct color spaces.
Validate under multiple lighting conditions and avoid inconsistent maps.
```

## /procedural-materials
**Use when:** materials must be generated or parameterized.

```text
Create procedural materials for [SURFACES].
Use layered noise, masks, mathematical functions, and parameters
to produce controlled natural variation. Ensure deterministic output,
artist controls, mip/LOD behavior, and target-GPU performance.
```

## /volumetrics
**Use when:** rendering fog, clouds, or light shafts.

```text
Implement atmospheric effects for [SCENE].
Evaluate volumetric fog, cloud methods, light scattering,
sampling, temporal accumulation, and depth integration.
Set quality tiers and verify temporal stability and GPU cost.
```

## /water-rendering
**Use when:** creating real-time water.

```text
Build a water system for [ENGINE AND SCENE].
Evaluate Gerstner waves, buoyancy, foam generation,
depth absorption, Fresnel reflection, refraction,
caustics, planar reflections, and shoreline interaction.
Select techniques by camera, scale, and GPU budget.
```

## /particles
**Use when:** creating large numbers of visual effects.

```text
Implement a particle system for [EFFECTS].
Define emission, lifetime, forces, collision, pooling,
GPU versus CPU simulation, instancing, determinism,
and maximum budgets. Profile overdraw and memory.
```

## /shaders
**Use when:** writing custom GPU programs.

```text
Develop a shader for [VISUAL/COMPUTATIONAL GOAL].
Identify shader language, render pipeline, inputs,
coordinate spaces, precision, passes, platform constraints,
and expected output. Explain the algorithm and test on target GPUs.
Avoid unsupported features and unmeasured complexity.
```

## /3d-modeling
**Use when:** specifying or optimizing 3D assets.

```text
Create an asset-production specification for [ASSET].
Define topology, polycount, UVs, texture resolution,
materials, rigging, collision meshes, LODs, naming,
export formats, and licensing/provenance requirements.
Optimize for intended camera distance and target hardware.
```
