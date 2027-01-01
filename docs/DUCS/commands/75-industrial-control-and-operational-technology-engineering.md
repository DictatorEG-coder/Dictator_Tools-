# Industrial Control and Operational Technology Engineering

These prompts address specialized engineering domains where correctness, auditability, safety, and lifecycle controls matter. Identify the applicable jurisdiction, operating environment, and qualified domain owners before implementation.

## /ot-architecture-and-zone-conduit-modeling

**Goal:** OT architecture and zone/conduit modeling.

Industrial assets, trust zones, conduits, segmentation, and Purdue-style boundaries.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /plc-and-industrial-controller-lifecycle

**Goal:** PLC and industrial controller lifecycle.

Controller configuration, versioning, backups, change windows, and recovery.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /scada-hmi-operator-interface-engineering

**Goal:** SCADA/HMI operator interface engineering.

Alarm prioritization, trends, interlocks, operator workload, and safe interaction.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /industrial-protocol-and-gateway-design

**Goal:** Industrial protocol and gateway design.

OPC UA, Modbus, MQTT gateways, protocol translation, and read-only boundaries.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /industrial-telemetry-and-historian-systems

**Goal:** Industrial telemetry and historian systems.

Sampling, event buffering, time synchronization, retention, and historian integrity.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /ot-identity-and-remote-access-security

**Goal:** OT identity and remote access security.

Jump hosts, MFA, just-in-time access, session recording, and vendor access governance.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /industrial-safety-interlocks-and-fail-safe-design

**Goal:** Industrial safety interlocks and fail-safe design.

Hazard analysis, safe states, interlock independence, and safety validation.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /ot-change-management-and-configuration-control

**Goal:** OT change management and configuration control.

Approved changes, offline testing, configuration drift, rollback, and maintenance windows.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /industrial-network-resilience-and-segmentation

**Goal:** Industrial network resilience and segmentation.

Redundancy, deterministic traffic, isolation, firewall policy, and recovery.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /ot-incident-response-and-forensics

**Goal:** OT incident response and forensics.

Safe containment, evidence preservation, operational continuity, and escalation.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /industrial-simulation-and-digital-commissioning

**Goal:** Industrial simulation and digital commissioning.

Hardware-in-loop, virtual commissioning, PLC emulation, and acceptance evidence.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /ot-monitoring-and-anomaly-detection

**Goal:** OT monitoring and anomaly detection.

Passive monitoring, baselines, protocol anomalies, and false-positive control.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /ot-human-factors-and-accessible-alarms

**Goal:** OT human factors and accessible alarms.

Alarm floods, cognitive load, redundancy, localization, and operator-centered workflows.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## Shared quality gates

- Preserve authoritative records and traceable history; never silently rewrite consequential state.
- Use deterministic identifiers, idempotency, explicit state machines, and recovery procedures.
- Require domain-expert review for financial, educational fairness, or physical-process safety decisions.
- Separate simulation/test environments from live systems and require explicit authorization for production changes.
