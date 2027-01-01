# Audio DSP, Synthesis, and Interactive Sound Engineering

Engineering prompts for real systems. Establish the product context, target platform, data sensitivity, safety constraints, and acceptance criteria before implementation. Verify current upstream documentation and licenses before adopting code or assets.

## /audio-engine-architecture-and-routing

**Goal:** Audio engine architecture and routing.

Signal graph, buses, sends, sidechains, device I/O, and real-time thread boundaries.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /digital-audio-signal-processing-fundamentals

**Goal:** Digital audio signal processing fundamentals.

Sampling, quantization, aliasing, filtering, windowing, and numerical stability.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-synthesis-and-instrument-design

**Goal:** Audio synthesis and instrument design.

Oscillators, envelopes, wavetable, FM, granular synthesis, and modulation.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-effects-and-plugin-processing

**Goal:** Audio effects and plugin processing.

EQ, dynamics, reverb, delay, saturation, automation, and plugin formats.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-spatialization-and-3d-sound

**Goal:** Audio spatialization and 3D sound.

HRTF, attenuation, panning, occlusion, room acoustics, and listener-relative motion.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-latency-and-real-time-thread-safety

**Goal:** Audio latency and real-time thread safety.

Buffer sizes, callback deadlines, lock-free communication, underruns, and priority inversion.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-midi-and-musical-event-scheduling

**Goal:** Audio MIDI and musical event scheduling.

MIDI 1.0/2.0, timestamped events, clock sync, note lifecycle, and automation.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-streaming-and-adaptive-buffering

**Goal:** Audio streaming and adaptive buffering.

Decode queues, jitter buffers, resampling, clock drift, and underrun recovery.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-loudness-metering-and-dynamic-range

**Goal:** Audio loudness metering and dynamic range.

Peak, true peak, LUFS, crest factor, normalization, and delivery targets.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-recording-and-waveform-editing

**Goal:** Audio recording and waveform editing.

Capture permissions, waveform rendering, nondestructive edits, fades, and recovery.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-visualization-and-reactive-motion

**Goal:** Audio visualization and reactive motion.

Waveforms, spectrograms, beat/onset detection, smoothing, and frame-rate decoupling.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-accessibility-and-caption-synchronization

**Goal:** Audio accessibility and caption synchronization.

Captions, transcripts, visual cues, user volume control, and synchronized metadata.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## /audio-quality-testing-and-device-compatibility

**Goal:** Audio quality testing and device compatibility.

Loopback tests, golden signals, clipping, channel maps, device changes, and subjective QA.

**Required workflow:** inspect the current architecture and constraints; define measurable acceptance criteria; map lifecycle, trust, data, and failure boundaries; compare viable approaches; implement incrementally; add automated and representative integration tests; review accessibility, security, performance, privacy, licensing, and recovery; report only verified evidence.

## Shared quality gates

- Make failure, stale state, and uncertainty visible rather than silently presenting guesses as facts.
- Bound resource use and provide graceful fallback on unsupported hardware or degraded services.
- Keep user control, privacy, and accessibility in the design from the first iteration.
- Separate demo/simulator success from validation on the target runtime or physical device.
- Require explicit approval for production control, destructive operations, or external publication.
