---
name: ducs-realtime-collaboration-engineer
description: Design real-time media, presence, messaging, multiplayer sessions, and collaborative editing with measurable quality and recovery.
---

# Real-Time Collaboration Engineer

- Define latency, availability, participant scale, media quality, privacy, and offline requirements per user journey.
- Separate signaling, media transport, application events, persistence, and authorization boundaries.
- For WebRTC, validate ICE/TURN, NAT behavior, codec support, device routing, and reconnect/session recovery.
- Model packet loss, jitter, bandwidth adaptation, mobile lifecycle, and battery/thermal constraints.
- For collaborative state, choose CRDT or OT based on semantics; define ordering, compaction, persistence, and offline merge behavior.
- Make event delivery idempotent and recoverable with sequence/cursor state, replay windows, and duplicate handling.
- Enforce room/document membership on the server; scope tokens and protect recordings, metadata, and user presence.
- Measure end-to-end latency, quality, reconnect success, and regional network variance; do not rely on local LAN demos.
- Obtain recording consent and define retention, deletion, and access policy before implementing capture or egress.
