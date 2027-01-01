# Embedded, IoT, and Edge Systems Engineering

Inspect target hardware, protocols, providers, data formats, and constraints before implementation. Use standards and maintained platform APIs; record exact versions and licensing boundaries.

## /embedded-system-architecture

**Goal:** Embedded system architecture.

MCU/MPU selection, memory budgets, boot flow, power states, and hardware/software boundaries.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /rtos-task-and-scheduling-design

**Goal:** RTOS task and scheduling design.

Task priorities, deadlines, synchronization, interrupts, and real-time constraints.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /device-driver-and-hal-engineering

**Goal:** Device driver and HAL engineering.

Register access, DMA, interrupts, peripheral abstraction, and error recovery.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /iot-device-provisioning-and-identity

**Goal:** IoT device provisioning and identity.

Unique device identity, secure enrollment, attestation, rotation, and decommissioning.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /mqtt-and-device-messaging

**Goal:** MQTT and device messaging.

QoS, retained messages, sessions, topic design, reconnect, and broker limits.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /edge-computing-and-local-inference

**Goal:** Edge computing and local inference.

Offline execution, edge model packaging, resource limits, synchronization, and fallback.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /firmware-update-and-rollback

**Goal:** Firmware update and rollback.

Signed images, A/B slots, staged rollout, power-loss safety, and recovery.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /embedded-power-and-thermal-engineering

**Goal:** Embedded power and thermal engineering.

Sleep states, wake sources, energy profiling, thermal limits, and battery budgets.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /sensor-acquisition-and-calibration

**Goal:** Sensor acquisition and calibration.

Sampling, filtering, timestamping, calibration, drift, and uncertainty.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /hardware-in-the-loop-testing

**Goal:** Hardware-in-the-loop testing.

Test fixtures, fault injection, firmware flashing, measurement, and safe test boundaries.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /edge-network-resilience

**Goal:** Edge network resilience.

Intermittent connectivity, store-and-forward, local queues, conflict handling, and reconnection.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /embedded-security-and-secure-boot

**Goal:** Embedded security and secure boot.

Root of trust, secure boot, debug locks, key storage, and physical threat assumptions.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /device-fleet-management-and-telemetry

**Goal:** Device fleet management and telemetry.

Fleet inventory, desired state, health, staged commands, observability, and privacy.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## Shared quality gates

- Preserve data integrity and user control across failure, migration, and recovery.
- Apply least privilege, secure defaults, and privacy minimization.
- Test realistic devices, networks, formats, and lifecycle events—not only happy paths.
- Keep provider terms, data licenses, and runtime dependencies explicit.
- Require approval for destructive, production, or externally visible operations.
