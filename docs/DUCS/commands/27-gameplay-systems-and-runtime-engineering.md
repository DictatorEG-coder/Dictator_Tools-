# Gameplay Systems and Runtime Engineering

Engineer games as deterministic, observable runtime systems rather than collections of scripts. Start from the target engine, platforms, networking model, team size, and performance envelope. Do not introduce ECS, rollback, custom physics, or anti-cheat complexity unless the game needs it.

## /ecs-gameplay-architecture
Design entity/component/system boundaries around data ownership, update frequency, locality, and lifecycle. Define entity identity, component invariants, system scheduling, read/write conflicts, event lifetimes, deferred structural changes, serialization, and debugging tools. Compare ECS with scene/object-oriented approaches using the project's scale and engine conventions; avoid splitting every value into a component without evidence.

## /deterministic-simulation
Specify fixed-step simulation, stable iteration order, seeded random streams, quantized inputs, deterministic math assumptions, and explicit state transitions. Identify nondeterministic sources such as floating-point differences, unordered containers, wall-clock reads, async completion order, and platform-dependent physics. Define reproducibility scope and test identical input logs across supported targets.

## /multiplayer-netcode
Choose an authoritative-server, client-server, peer-hosted, or peer-to-peer model based on trust, latency, scale, and operating cost. Define ownership, replication frequency, snapshot/delta formats, interest management, interpolation, prediction, reconciliation, packet loss handling, reconnect, versioning, and bandwidth budgets. Treat clients as untrusted; server-side validation owns consequential state.

## /rollback-networking
Design rollback only when latency-sensitive gameplay and deterministic simulation justify it. Define input delay, prediction window, state snapshots, rollback boundaries, resimulation cost, correction smoothing, late-input policy, and memory budgets. Test packet jitter/loss, frame stalls, divergent states, and long sessions. Do not promise cross-platform determinism without evidence.

## /physics-collision-systems
Specify broadphase, narrowphase, collision layers/masks, continuous collision detection, contact generation, solver iterations, constraints, sleeping, fixed timesteps, and character-controller semantics. Separate visual transforms from authoritative physics state. Define tunneling, stacking, joints, ragdolls, vehicle, and high-speed test cases. Prefer a maintained engine physics integration unless custom simulation is a demonstrated requirement.

## /gameplay-ability-systems
Model abilities, effects, cooldowns, costs, tags, targeting, cancellation, prediction, authority, and replication as explicit state machines. Define stacking and refresh rules, interruption priorities, timing semantics, and save/load behavior. Keep gameplay rules testable without rendering or input devices.

## /game-ai-behavior
Choose finite-state machines, behavior trees, utility AI, GOAP, planners, or learned policies according to complexity and debuggability. Specify perception inputs, memory, decision cadence, action ownership, navigation requests, deterministic seeds where required, and failure fallback. Provide visual debugging and scenario-based tests; avoid opaque behavior that cannot be inspected.

## /navigation-world-partitioning
Design navigation meshes/grids, dynamic obstacle updates, path request scheduling, agent avoidance, streaming boundaries, and world partitioning. Define coordinate precision, chunk identity, seam behavior, async cancellation, stale-result rejection, and recovery when destinations become unreachable. Test dense crowds, narrow passages, unloaded regions, and moving targets.

## /save-replay-architecture
Define versioned save schemas, stable IDs, migrations, atomic writes, checksums, corruption recovery, cloud conflict policy, and user-visible backup/export. For replay, record inputs or authoritative events with versioned simulation metadata; distinguish deterministic re-simulation from video capture. Test interrupted writes, old saves, partial downloads, and replay divergence.

## /gameplay-profiling-budgets
Set frame-time budgets by target device and workload. Profile CPU systems, render thread, GPU, memory, allocations, streaming, physics, animation, network, and thermal behavior separately. Use representative worst-case scenes and percentile measurements, not average FPS alone. Define quality scaling and graceful degradation before adding optimizations.

## /gameplay-anti-cheat
Threat-model client tampering, speed/time manipulation, impossible movement, economy abuse, replay attacks, packet spoofing, and automation. Keep authoritative rules and rewards server-side; validate rate, sequence, ownership, and state transitions. Use proportionate detection, privacy-aware telemetry, appeal/review paths, and false-positive controls. Never rely on client-side obfuscation as the security boundary.

## /game-modding-sandbox
Design a mod API with explicit capabilities, versioned contracts, dependency metadata, load order, compatibility checks, resource quotas, and safe failure isolation. Treat scripts, assets, packages, and community mods as untrusted. Use a real sandbox or process boundary where required; define filesystem/network permissions, signing/trust policy, provenance, rollback, and user consent.

Deliver an architecture decision record, runtime data flow, authority matrix, simulation/network assumptions, performance budgets, compatibility plan, and automated regression scenarios.


## Gameplay and runtime motion integration

Treat animation state as part of gameplay state, with clear ownership between simulation and presentation. Define deterministic versus cosmetic motion, root-motion authority, blend transitions, network reconciliation, rollback behavior, and animation event idempotency. Keep camera motion and screen effects configurable, accessibility-aware, and bounded. Profile animation update cost, skinning, particles, and frame pacing; never let visual animation become the source of truth for authoritative gameplay outcomes.
