# Digital Twins and Engineering Simulation Platforms

Engineering prompts for real systems. Establish the product context, target platform, data sensitivity, safety constraints, and acceptance criteria before implementation. Verify current upstream documentation and licenses before adopting code or assets.

## /digital-twin-domain-and-boundary-modeling

**Goal:** Digital twin domain and boundary modeling.

Define asset identity, physical scope, state ownership, fidelity, and lifecycle.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-telemetry-ingestion-and-normalization

**Goal:** Digital twin telemetry ingestion and normalization.

Timestamping, units, schema registry, quality flags, deduplication, and late data.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-state-estimation-and-synchronization

**Goal:** Digital twin state estimation and synchronization.

Observed versus inferred state, sensor fusion, drift, confidence, and reconciliation.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-3d-scene-and-asset-alignment

**Goal:** Digital twin 3D scene and asset alignment.

Coordinate frames, BIM/CAD/point-cloud alignment, hierarchy, and level of detail.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-simulation-model-integration

**Goal:** Digital twin simulation model integration.

Co-simulation boundaries, model versions, solver interfaces, and reproducibility.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-event-and-time-series-architecture

**Goal:** Digital twin event and time-series architecture.

Event history, temporal queries, retention tiers, replay, and high-cardinality control.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-control-loop-and-actuation-safety

**Goal:** Digital twin control loop and actuation safety.

Read-only defaults, command authorization, interlocks, human approval, and fail-safe states.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-scenario-and-what-if-analysis

**Goal:** Digital twin scenario and what-if analysis.

Scenario inputs, parameter sweeps, uncertainty, baselines, and explainable comparisons.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-asset-hierarchy-and-relationships

**Goal:** Digital twin asset hierarchy and relationships.

Asset graph, dependencies, spatial containment, versioning, and identity resolution.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-validation-and-model-fidelity

**Goal:** Digital twin validation and model fidelity.

Calibration data, error bounds, sensitivity, validation sets, and model fitness.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-operations-and-anomaly-detection

**Goal:** Digital twin operations and anomaly detection.

Operational baselines, alert confidence, drift detection, and operator feedback.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-security-and-ot-segmentation

**Goal:** Digital twin security and OT segmentation.

Network zoning, one-way data paths, identity, secrets, patching, and auditability.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-twin-visualization-and-operator-workflows

**Goal:** Digital twin visualization and operator workflows.

Layered dashboards, timeline scrubbing, spatial selection, status animation, and accessible alerts.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## Shared quality gates

- Make failure, stale state, and uncertainty visible rather than silently presenting guesses as facts.
- Bound resource use and provide graceful fallback on unsupported hardware or degraded services.
- Keep user control, privacy, and accessibility in the design from the first iteration.
- Separate demo/simulator success from validation on the target runtime or physical device.
- Require explicit approval for production control, destructive operations, or external publication.
