# Networking and Protocol Engineering

Use these prompts to design, implement, debug, and secure networked systems. Define protocol semantics and failure behavior before optimizing throughput.

## /network-architecture

Act as a principal network architect. Map clients, services, gateways, proxies, DNS, load balancers, trust zones, and data flows. Define latency, throughput, availability, scale, and threat assumptions. Compare topology options and failure domains. Deliver sequence diagrams, protocol choices, capacity estimates, and staged migration plans.

## /tcp-udp-and-transport-engineering

Choose and engineer transport behavior for TCP, UDP, QUIC, or a justified alternative. Specify connection lifecycle, congestion control assumptions, retransmission, ordering, flow control, keepalive, MTU, packet loss, and backpressure. Test under latency, jitter, loss, reordering, and bandwidth limits. Do not confuse transport reliability with application-level delivery guarantees.

## /http-api-and-protocol-design

Design HTTP APIs with explicit resource semantics, methods, status codes, idempotency, pagination, conditional requests, content negotiation, caching, and versioning. Define timeouts, retries, rate limits, request-size limits, and error schemas. Prevent retry storms and unsafe retries of non-idempotent operations. Publish an OpenAPI contract and contract tests.

## /websocket-and-realtime-protocols

Design real-time protocols for WebSocket, Server-Sent Events, or streaming transports. Define authentication, reconnect, heartbeats, sequence numbers, replay windows, ordering, duplicate handling, presence expiry, and fan-out limits. Handle slow consumers and backpressure. Test reconnect storms, network changes, and long-lived session expiry.

## /dns-service-discovery-and-routing

Engineer DNS and service discovery with TTLs, caching, health-aware endpoints, split-horizon behavior, failover, and stale-record handling. Define routing policies, retries, circuit breakers, and service identity. Test resolver failure, stale caches, partial regions, and endpoint churn. Avoid making correctness depend on instantaneous DNS propagation.

## /tls-pki-and-identity-transport

Design transport security with TLS versions, certificate validation, hostname checks, trust stores, mutual TLS where appropriate, rotation, revocation strategy, and secure defaults. Protect private keys and avoid disabling validation as a workaround. Test expiry, clock skew, chain failures, renewal, and certificate rollover.

## /network-proxy-gateway-and-load-balancing

Design reverse proxies, API gateways, and load balancers with routing, health checks, connection draining, request limits, identity propagation, timeouts, and observability. Define trusted proxy headers and prevent spoofing. Test uneven load, slow upstreams, partial outages, and graceful deploys.

## /network-security-segmentation

Threat-model network boundaries, ingress/egress, service-to-service access, DNS, metadata endpoints, and administrative planes. Apply least privilege, segmentation, authenticated service identity, egress policy, and audit logging. Validate exposure with configuration tests. Do not treat a private subnet as authentication.

## /packet-capture-and-network-diagnostics

Build a diagnostic workflow using packet captures, flow logs, socket state, DNS traces, TLS inspection metadata, and application timings. Minimize captured payloads and redact secrets. Correlate timestamps across layers. Distinguish DNS, routing, transport, TLS, proxy, and application failures before changing configuration.

## /network-performance-and-capacity

Measure p50/p95/p99 latency, throughput, connection churn, packet loss, retransmissions, queue depth, and saturation. Establish realistic traffic mixes and geographic/network conditions. Use load tests with ramp, steady, and burst phases. Identify bottlenecks and headroom; avoid reporting peak throughput without latency and error-rate context.

## /protocol-serialization-and-schema-evolution

Design wire formats and schema evolution for JSON, Protobuf, Avro, CBOR, or custom formats. Define field presence, defaults, unknown-field behavior, numeric compatibility, versioning, and canonicalization. Test old/new producer-consumer combinations and malformed payloads. Never reuse field identifiers or silently reinterpret existing data.

## /network-fault-injection-and-resilience

Test partitions, latency, packet loss, DNS failure, certificate expiry, connection resets, proxy failure, and regional isolation. Define expected degradation, retry budgets, queue limits, and recovery behavior. Run experiments in isolated environments with abort conditions. Record blast radius and verify recovery, not just failure detection.

## /network-compatibility-and-platform-matrix

Validate networking across supported operating systems, IPv4/IPv6, Wi-Fi/mobile transitions, proxies, VPNs, captive portals, NAT, MTU variation, and TLS stacks. Document unsupported environments. Test roaming and sleep/resume. Separate emulator/simulator coverage from real network and device validation.
