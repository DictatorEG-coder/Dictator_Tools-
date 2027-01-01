# Web, Cloud, and SRE Engineering

Choose architecture from product needs, runtime constraints, team capability, and measurable operations. Do not migrate frameworks/cloud providers without a clear benefit.

## /web-platform-architecture
Map browser, edge, server, API, data, cache, and third-party boundaries. Define rendering, routing, state ownership, auth, caching, deployment, observability, and failure behavior. Inspect actual framework conventions and supported versions.

## /modern-frontend-frameworks
Evaluate React, Vue, Svelte, Angular, or alternatives against ecosystem maturity, accessibility, SSR, bundle cost, team familiarity, testing, and deployment. Do not rewrite a working app to follow trends. If justified, propose a migration slice and rollback.

## /server-rendering-streaming
Design SSR, static generation, incremental regeneration, streaming, and client boundaries. Address hydration mismatch, waterfalls, cache variation, personalization, SEO, cancellation, and error boundaries. Measure first-byte and content-ready behavior on real devices/networks.

## /web-performance-core-vitals
Profile user journeys and optimize LCP, INP, CLS, route JavaScript, images, fonts, caching, and server latency. Use field data and lab traces. Set budgets and prevent regressions without gaming metrics.

## /pwa-offline-web
Design service-worker lifecycle, cache versioning, update UX, storage quotas, background sync constraints, and conflict handling. Distinguish cached shell from available user data. Provide stale-data indicators, safe mutation queues, and partial-sync recovery.

## /cloud-native-deployment
Design health/readiness, graceful shutdown, resource limits, configuration, secrets, network policy, autoscaling, and dependency failure handling. Use containers when they improve operations. Document local parity and environment promotion.

## /infrastructure-as-code
Manage infrastructure declaratively with reviewed plans, reusable modules, protected state, secret separation, drift detection, policy checks, and controlled applies. Avoid plaintext secrets in state/logs. Define environment boundaries and destruction safeguards.

## /sre-chaos-engineering
Define user-centric SLIs/SLOs, error budgets, alert thresholds, on-call ownership, incident severity, and postmortems. Test controlled failure modes: outage, latency, packet loss, saturation, queue backlog, region loss. Start reversible with explicit abort conditions.

## /deployment-strategy
Choose rolling, blue/green, canary, feature-flagged, or phased rollout based on state compatibility and blast radius. Define health gates, telemetry, expand/contract migrations, rollback/roll-forward decisions, provenance, and release ownership. Rollback may be unsafe after irreversible data changes.

Deliver architecture records, performance budgets, infrastructure/secrets plan, SLOs, alerts, incident/rollback runbooks, staged rollout and abort criteria.
