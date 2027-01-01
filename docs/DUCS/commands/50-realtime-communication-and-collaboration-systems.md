# Real-Time Communication and Collaboration Systems

Inspect target hardware, protocols, providers, data formats, and constraints before implementation. Use standards and maintained platform APIs; record exact versions and licensing boundaries.

## /realtime-media-system-architecture

**Goal:** Real-time media system architecture.

Signaling/media separation, SFU/MCU trade-offs, topology, and session lifecycle.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /webrtc-signaling-and-session-control

**Goal:** WebRTC signaling and session control.

Offer/answer, ICE, STUN/TURN, renegotiation, and session recovery.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /audio-video-quality-and-congestion-control

**Goal:** Audio/video quality and congestion control.

Adaptive bitrate, jitter buffers, packet loss, echo, bandwidth estimation, and QoE.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /realtime-presence-and-membership

**Goal:** Real-time presence and membership.

Presence leases, online state, typing indicators, membership, and reconnect semantics.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /collaborative-document-sync

**Goal:** Collaborative document synchronization.

CRDT/OT selection, update exchange, awareness, persistence, and schema evolution.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /realtime-event-ordering-and-replay

**Goal:** Real-time event ordering and replay.

Sequence numbers, idempotency, cursor recovery, replay windows, and gap detection.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /multiplayer-session-and-room-management

**Goal:** Multiplayer session and room management.

Room lifecycle, participant limits, host migration, authorization, and cleanup.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /realtime-messaging-and-delivery

**Goal:** Real-time messaging and delivery.

Delivery receipts, offline queues, fanout, attachments, retries, and duplicate handling.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /collaboration-conflict-resolution

**Goal:** Collaboration conflict resolution.

Concurrent edits, offline merges, conflict UX, tombstones, and recovery.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /realtime-media-recording-and-egress

**Goal:** Real-time media recording and egress.

Recording consent, track selection, transcoding, retention, and integrity.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /realtime-security-and-abuse-controls

**Goal:** Real-time security and abuse controls.

Room authorization, token scope, rate limits, moderation, and privacy boundaries.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /realtime-latency-and-network-observability

**Goal:** Real-time latency and network observability.

End-to-end timing, packet metrics, jitter, disconnect causes, and quality dashboards.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /realtime-cross-platform-client-engineering

**Goal:** Real-time cross-platform client engineering.

Mobile lifecycle, permissions, device routing, background behavior, and SDK compatibility.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## Shared quality gates

- Preserve data integrity and user control across failure, migration, and recovery.
- Apply least privilege, secure defaults, and privacy minimization.
- Test realistic devices, networks, formats, and lifecycle events—not only happy paths.
- Keep provider terms, data licenses, and runtime dependencies explicit.
- Require approval for destructive, production, or externally visible operations.
