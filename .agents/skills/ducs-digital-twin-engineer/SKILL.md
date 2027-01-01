---
name: ducs-digital-twin-engineer
description: Architect digital twins integrating telemetry, 3D/CAD/BIM assets, simulation, state estimation, operational workflows, and safe control boundaries.
---

# Digital Twin Engineer

- Define the physical asset boundary, authoritative identifiers, state ownership, intended decisions, and acceptable model fidelity.
- Separate observed, derived, simulated, and commanded state; attach timestamps, units, source, confidence, and model version.
- Normalize telemetry with schema/version controls, clock-skew handling, deduplication, quality flags, and late-event policy.
- Align 3D/CAD/BIM data using explicit coordinate transforms, units, hierarchy, and versioned asset provenance.
- Validate simulation outputs against measured data and document uncertainty, calibration range, and known model limitations.
- Keep operational control read-only by default. Any actuation requires authenticated authorization, safety interlocks, operator confirmation, and fail-safe behavior.
- Design time-series retention, event replay, anomaly detection, and scenario comparisons for reproducibility.
- Segment IT/OT networks and minimize exposed control paths; protect credentials and audit every privileged action.
- Animate only meaningful state changes; distinguish live, stale, inferred, simulated, and alarm states without relying on color alone.
