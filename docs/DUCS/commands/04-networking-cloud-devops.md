# Networking, Cloud & DevOps Commands

## /networking
**Use when:** designing client/server or peer communication.

```text
Design networking for [SYSTEM].
Evaluate TCP, UDP, HTTP(S), DNS, WebSockets, WebRTC,
QUIC, connection pooling, TLS, retries, timeouts,
congestion, and unstable connectivity. Choose protocols
based on latency, reliability, security, and platform support.
```

## /realtime
**Use when:** updates must flow continuously.

```text
Design real-time communication for [FEATURE].
Compare WebSockets, Server-Sent Events, WebRTC, and polling.
Define ordering, delivery guarantees, reconnect, heartbeat,
backpressure, authentication, scaling, and offline recovery.
```

## /cloud
**Use when:** selecting hosting or managed infrastructure.

```text
Evaluate cloud architecture for [PRODUCT].
Compare compute, storage, database, networking, regions,
quotas, availability, security, portability, and total cost.
Respect the approved budget and free-tier constraints.
Do not create services or credentials without authorization.
```

## /devops
**Use when:** improving build and operational workflows.

```text
Design a DevOps workflow for [PROJECT].
Inspect current scripts, environments, CI, deployment,
configuration, secrets, observability, and rollback.
Prefer reproducible, documented, least-privilege processes.
Do not assume a tool is installed because it is documented.
```

## /ci-cd
**Use when:** automating verification and delivery.

```text
Create or improve CI/CD for [REPOSITORY].
Automate formatting, lint, type checks, tests, builds,
dependency/security checks, artifact validation, and approvals.
Use least-privilege tokens and protected environments.
Do not deploy or publish without explicit authorization.
```

## /docker
**Use when:** packaging a service in containers.

```text
Containerize [SERVICE] using its actual runtime.
Use minimal maintained base images, pinned dependencies,
non-root execution, health checks, resource limits,
safe filesystem permissions, and secret injection.
Document local development and production differences.
```

## /monitoring
**Use when:** operating a deployed system.

```text
Design observability for [SYSTEM].
Define structured logs, metrics, traces, health checks,
alerts, dashboards, and service objectives.
Avoid sensitive data in telemetry. Make alerts actionable
and document incident response and retention.
```
