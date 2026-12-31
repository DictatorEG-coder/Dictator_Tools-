---
name: dictator-godot-game-development
description: Plan, implement and profile Godot game systems with maintainable scenes, resources, signals, input, physics and cross-platform builds.
---

# Dictator Godot Game Development

Use only when the project actually uses Godot. Confirm engine version, renderer, target platforms, project structure and current conventions first.

## Architecture
- Prefer small scenes with clear ownership and reusable components.
- Use Resources for data-driven configuration and avoid giant singleton managers.
- Use signals for decoupled events; avoid hidden global dependencies.
- Keep gameplay simulation separate from UI and presentation.
- Define save-data schema and version migrations before shipping persistence.
- Keep deterministic simulation requirements explicit for multiplayer/replay features.

## Performance
- Profile before optimizing.
- Avoid per-frame allocations and expensive scene-tree searches in hot paths.
- Use object pooling only when profiling shows churn is material.
- Stream or chunk large worlds; bound active simulation and rendering work.
- Test low-end target hardware, memory and thermal behavior.

## Multiplayer and security
- Treat clients as untrusted; validate authoritative state on the server/host.
- Bound RPC frequency and payload sizes; validate ownership and permissions.
- Never expose private server credentials in exported game builds.
- Test latency, disconnect, reconnect and desync behavior.

## Verification
Run the project's headless/editor checks where available, gameplay tests, export templates and target-platform smoke tests. Report exact engine version, platform, performance measurements and untested devices.
