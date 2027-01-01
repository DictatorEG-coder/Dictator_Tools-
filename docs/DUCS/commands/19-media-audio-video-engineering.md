# Media, Audio & Video Engineering

These commands cover media systems in apps, creative tools, games, and streaming products. Inspect codecs, licenses, target devices, transport, and playback requirements before selecting libraries. Never promise universal codec support without testing.

## /media-architecture

**Use when:** designing a media feature or service.

```text
Design [MEDIA PRODUCT/FEATURE] from ingest to playback/export. Map sources, formats, codecs,
containers, metadata, storage, processing, delivery, caching, permissions, and retention.
Separate media domain models from provider-specific implementations. Define size/duration limits,
validation, cancellation, retries, resumability, cleanup, observability, and failure states.
Select libraries based on supported platforms, license, maintenance, codec support, and measured
performance. Produce an architecture diagram, threat model, and verification matrix.
```

## /video-player-engineering

**Use when:** building a production video player.

```text
Engineer a robust video player for [PLATFORM]. Inspect the chosen playback engine and supported
formats. Implement source validation, adaptive bitrate where available, buffering states, seek,
resume, playback speed, audio/subtitle tracks, orientation, picture-in-picture, background policy,
audio focus, lifecycle, network recovery, and clear errors. Handle expired URLs, redirects,
authorization, range requests, MIME/content-type mismatch, codec failure, and unavailable tracks.
Measure startup time, rebuffer ratio, dropped frames, and memory. Test real sample files and
network conditions; do not hide decoder errors behind a blank screen.
```

## /adaptive-streaming

**Use when:** delivering video over variable networks.

```text
Design adaptive streaming for [SERVICE]. Evaluate HLS/DASH packaging, manifest correctness,
segment duration, keyframes, rendition ladder, codecs, audio groups, subtitles, CDN/cache headers,
signed URLs, token refresh, range support, and fallback behavior. Define bitrate selection,
startup and rebuffer targets, bandwidth estimation, and telemetry. Validate manifests and segments
with independent tools and test throttled, interrupted, high-latency, and changing networks.
```

## /video-transcoding-pipeline

**Use when:** processing uploads into playback-ready variants.

```text
Build a reliable transcoding pipeline for [MEDIA]. Validate input with actual probing, enforce
duration/size/resource limits, isolate workers, use bounded concurrency, preserve source assets,
generate thumbnails/posters, create supported renditions, and publish outputs atomically only
after validation. Make jobs idempotent and retryable. Protect against malformed media and resource
exhaustion. Track codec, resolution, bitrate, duration, and processing failures. Verify outputs
on target devices before marking a job complete.
```

## /audio-engineering

**Use when:** building audio playback, recording, or mixing.

```text
Design [AUDIO FEATURE] for the target platform. Specify sample rate, channel layout, bit depth,
codec/container, latency budget, buffering, audio session/focus, routing, interruptions, Bluetooth,
background policy, and synchronization. Handle device changes, route loss, underruns, permission
denial, and lifecycle cancellation. Test actual headphones, speakers, Bluetooth devices, and
representative sample rates. Avoid unnecessary resampling and unbounded audio-thread work.
```

## /realtime-audio-video

**Use when:** implementing calls, live streams, or interactive media.

```text
Design real-time media using appropriate protocols and platform APIs. Define signaling, transport,
NAT traversal, encryption, congestion control, jitter buffers, packet loss recovery, echo
cancellation, device selection, reconnect, session lifecycle, and quality telemetry. Model
permission and device failures. Test latency, jitter, packet loss, network handover, backgrounding,
and multiple device types. Do not confuse successful signaling with a working media path.
```

## /media-library-management

**Use when:** building a gallery, media library, or personal archive.

```text
Design a scalable media library with stable asset identity, deduplication, metadata extraction,
albums/collections, search, sorting, pagination, thumbnails, full-resolution access, upload state,
and backup/restore. Preserve user intent when files move or disappear. Handle duplicate uploads,
partial imports, EXIF privacy, time zones, and large collections. Use background indexing with
progress and cancellation; do not load all original media into memory.
```

## /media-transport-diagnostics

**Use when:** debugging a video/audio stream that fails to play.

```text
Trace the media path end to end: client request, auth, URL lifetime, redirects, headers, range
requests, manifest, segment retrieval, MIME type, container, codecs, decoder, audio/video renderer,
and surface lifecycle. Capture sanitized logs and a reproducible sample. Distinguish network,
authorization, packaging, decoder, and UI-surface failures. Test the same asset in a known-good
player and compare evidence. Never expose signed URLs or tokens in logs.
```

## /media-security-and-rights

**Use when:** accepting, processing, or distributing media.

```text
Threat-model [MEDIA SYSTEM]. Validate actual file signatures, sandbox parsers/transcoders, limit
resource use, strip sensitive metadata when appropriate, scan or quarantine untrusted uploads,
control access to originals and derivatives, protect signed URLs, and define retention/deletion.
Review codec/library vulnerabilities and licenses. Confirm distribution rights and user consent.
Do not assume possession of a file grants redistribution rights.
```

## Media verification gate

Test representative codecs/containers, malformed and oversized files, low-memory devices,
slow/interrupted networks, URL expiry, background/foreground transitions, audio focus, subtitles,
and actual playback output. Measure quality; do not mark playback successful because a button
responded or a player view opened.


## Motion in media experiences

Use animation to clarify playback state, buffering, seeking, captions, audio routing, fullscreen, picture-in-picture, and media-library transitions. Keep controls responsive during transitions, avoid masking playback failures with indefinite spinners, and ensure motion never delays pause/stop or accessibility controls. Respect reduced motion and profile overlays/transitions on low-end hardware; synchronize visual effects to media time only when drift and lifecycle behavior are tested.
