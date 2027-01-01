# Audio/Video Codecs, Transcoding, and Streaming Engineering

Inspect the actual platform, versions, lifecycle, trust boundaries, licensing, and operational requirements before selecting tools. These prompts are engineering guides, not a substitute for platform policy or legal review.

## /media-pipeline-architecture

**Goal:** Media pipeline architecture.

Demux, decode, transform, encode, mux, transport, and playback boundaries.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /codec-container-and-profile-selection

**Goal:** Codec, container, and profile selection.

Codec/container distinction, profiles, levels, compatibility, and licensing considerations.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /hardware-accelerated-media-pipelines

**Goal:** Hardware-accelerated media pipelines.

Codec capabilities, device APIs, zero-copy paths, fallback, and thermal constraints.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /adaptive-bitrate-streaming-design

**Goal:** Adaptive bitrate streaming design.

HLS/DASH manifests, rendition ladders, segment duration, and bandwidth adaptation.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /media-transcoding-job-orchestration

**Goal:** Media transcoding job orchestration.

Queues, idempotent jobs, retries, checkpoints, resource isolation, and cancellation.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /media-quality-and-rate-control

**Goal:** Media quality and rate control.

CRF/VBR/CBR, bitrate budgets, perceptual quality, and objective metrics.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /audio-processing-and-loudness-normalization

**Goal:** Audio processing and loudness normalization.

Sample rates, channel layouts, loudness targets, clipping, and resampling.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /subtitle-caption-and-timed-text-engineering

**Goal:** Subtitle, caption, and timed-text engineering.

SRT/WebVTT/TTML, timing, encoding, styling, accessibility, and synchronization.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /media-thumbnail-and-preview-generation

**Goal:** Media thumbnail and preview generation.

Poster frames, sprite sheets, animated previews, extraction cost, and privacy.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /media-streaming-delivery-and-caching

**Goal:** Media streaming delivery and caching.

Origin design, CDN cache keys, range requests, manifests, and invalidation.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /media-playback-buffering-and-seek-reliability

**Goal:** Media playback buffering and seek reliability.

Buffer policy, discontinuities, timestamp mapping, seeking, and recovery.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /media-metadata-and-asset-validation

**Goal:** Media metadata and asset validation.

Probe data, malformed input, duration, rotation, color space, and safe parsing.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## /media-pipeline-observability-and-cost

**Goal:** Media pipeline observability and cost.

Queue age, encode speed, failure classes, egress, storage, and per-minute cost.

**Required workflow:** define acceptance criteria; map trust, data, lifecycle, and failure boundaries; compare platform-native and portable approaches; implement incrementally; add automated and real-device integration tests; verify security, accessibility, performance, recovery, and licensing; report evidence and limitations.

## Shared quality gates

- Use least privilege and explicit user consent for OS integration and data collection.
- Keep schemas, manifests, artifacts, and update paths verifiable and versioned.
- Test interruption, rollback, compatibility, and partial failure—not only successful installation or requests.
- Separate runtime licenses, plugins, assets, patents, hosted services, and distribution terms.
- Require explicit approval for destructive, production, signing-key, or externally visible operations.
