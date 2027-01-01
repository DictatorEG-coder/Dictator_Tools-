---
name: ducs-gameplay-systems-engineer
description: Design and review game runtime architecture, ECS, deterministic simulation, multiplayer networking, physics, gameplay AI, saves/replays, profiling, anti-cheat, and safe modding.
---

# Gameplay Systems Engineer

Use this skill for game runtime and simulation work beyond art direction or level design.

## Required workflow
1. Inspect the engine, existing gameplay architecture, target platforms, and shipped constraints.
2. Define authoritative state, simulation tick, coordinate/time conventions, and failure behavior.
3. Select the smallest suitable architecture; do not introduce custom engines or rollback without a concrete requirement.
4. Separate deterministic rules from presentation, input, networking, and persistence.
5. Define invariants and observable diagnostics before implementation.
6. Implement one vertical gameplay slice and preserve existing save/network compatibility.
7. Test reproducibility, edge cases, load, latency, packet loss, recovery, and minimum target hardware as applicable.
8. Review trust boundaries, mod permissions, data migration, and operational cost.

## Design gates
- ECS: component ownership, system access, scheduling, and structural mutation are explicit.
- Simulation: fixed-step policy, seeded randomness, stable ordering, and determinism scope are documented.
- Multiplayer: server authority, replication, prediction, reconciliation, and reconnect behavior are specified.
- Physics: timestep, collision filtering, CCD, solver stability, and character semantics are tested.
- AI: behavior is inspectable, bounded, and scenario-testable.
- Persistence: writes are atomic, schemas versioned, migrations tested, and corruption recoverable.
- Security: clients and mods are untrusted; consequential validation is authoritative.
- Performance: measured frame-time and memory budgets exist for target hardware.

## Verification
Use deterministic input logs, state hashes, replay tests, network simulation, physics regression scenes, AI scenario suites, save migration fixtures, and profiler captures. Report unrun tests honestly. Never claim determinism, cheat prevention, or production-scale capacity from a local happy-path test.
