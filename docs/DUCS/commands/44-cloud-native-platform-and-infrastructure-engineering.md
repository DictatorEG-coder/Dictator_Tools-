# Cloud-Native Platform and Infrastructure Engineering

These prompts guide engineering work; they do not replace platform documentation, security review, or measured validation. Inspect the actual workload, environment, versions, ownership, and constraints first.

## /platform-engineering-architecture

**Goal:** Platform engineering architecture.

Internal developer platforms, golden paths, service templates, ownership, and self-service boundaries.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /kubernetes-workload-engineering

**Goal:** Kubernetes workload engineering.

Deployments, StatefulSets, probes, resource requests/limits, disruption budgets, and workload security.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /infrastructure-as-code-engineering

**Goal:** Infrastructure as code engineering.

Declarative state, modules, drift detection, plan review, imports, and safe rollback.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /container-image-and-runtime-hardening

**Goal:** Container image and runtime hardening.

Minimal images, non-root execution, capabilities, seccomp, provenance, and runtime policies.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /service-mesh-and-traffic-management

**Goal:** Service mesh and traffic management.

mTLS, routing, retries, circuit breakers, traffic shifting, and operational overhead.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /secrets-and-configuration-platform

**Goal:** Secrets and configuration platform.

Secret stores, rotation, workload identity, config rollout, and environment separation.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /deployment-strategy-and-progressive-delivery

**Goal:** Deployment strategy and progressive delivery.

Canary, blue-green, health gates, rollback, feature flags, and blast-radius limits.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /cloud-networking-and-private-connectivity

**Goal:** Cloud networking and private connectivity.

VPC/VNet design, segmentation, private endpoints, DNS, egress, and routing policy.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /autoscaling-and-capacity-engineering

**Goal:** Autoscaling and capacity engineering.

Horizontal/vertical scaling, queue depth, saturation, cold starts, and load forecasts.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /multi-environment-and-configuration-parity

**Goal:** Multi-environment and configuration parity.

Dev/staging/prod parity, promotion, immutable artifacts, and environment drift.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /cloud-cost-and-resource-governance

**Goal:** Cloud cost and resource governance.

Budgets, tagging, rightsizing, quotas, idle cleanup, and cost attribution.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /platform-disaster-recovery

**Goal:** Platform disaster recovery.

RTO/RPO, dependency mapping, backups, failover, restore drills, and regional recovery.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## /developer-platform-observability

**Goal:** Developer platform observability.

Golden signals, traces, service ownership, platform SLOs, and actionable alerts.

**Required workflow:** define measurable requirements; map trust/data/failure boundaries; compare viable designs; implement incrementally; add tests, observability, and rollback; inspect security, accessibility, compatibility, and cost; report exact verification evidence and remaining uncertainty.

## Shared quality gates

- Pin versions and document provider, platform, runtime, and hardware assumptions.
- Preserve data and service availability; destructive or production changes require explicit authorization.
- Apply least privilege, privacy minimization, auditability, and secure defaults.
- Test failure, recovery, compatibility, and realistic workload behavior—not only the happy path.
- Distinguish static checks, automated tests, staging validation, production observation, and formal certification.
