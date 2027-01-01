# Rendering, GPU, and Visual Runtime Engineering

These commands are implementation briefs. Inspect the target stack and constraints before selecting libraries or techniques. Do not copy source code or assets from reference projects without checking their exact licenses.

## /rendering-engine-architecture

**Goal:** Rendering engine architecture.

Frame graph, render passes, resource lifetime, synchronization, and renderer modularity.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /gpu-api-and-command-submission

**Goal:** GPU APIs and command submission.

Vulkan/DirectX/Metal/WebGPU concepts, command buffers, queues, barriers, and portability.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /shader-pipeline-and-material-systems

**Goal:** Shader pipeline and material systems.

Shader stages, compilation, reflection, variants, PBR materials, and pipeline caching.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /gpu-memory-and-resource-lifetime

**Goal:** GPU memory and resource lifetime.

Heaps, staging, descriptors, residency, aliasing, upload paths, and synchronization.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /lighting-shadow-and-global-illumination

**Goal:** Lighting, shadows, and global illumination.

Direct/indirect lighting, shadow maps, probes, ray tracing, denoising, and quality tiers.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /post-processing-and-color-management

**Goal:** Post-processing and color management.

HDR, tone mapping, exposure, color spaces, grading, bloom, and display calibration.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /texture-streaming-and-asset-residency

**Goal:** Texture streaming and asset residency.

Mip streaming, virtual textures, budgets, compression, eviction, and pop-in mitigation.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /real-time-rendering-profiling

**Goal:** Real-time rendering profiling.

GPU captures, pass timings, overdraw, bandwidth, frame pacing, and bottleneck isolation.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /webgpu-and-cross-platform-graphics

**Goal:** WebGPU and cross-platform graphics.

Capability detection, limits, fallback paths, shader portability, and browser/device validation.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /scene-graph-and-culling-engineering

**Goal:** Scene graph and culling engineering.

Spatial hierarchies, frustum/occlusion culling, batching, instancing, and visibility.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /visual-effects-and-particle-runtime

**Goal:** Visual effects and particle runtime.

GPU particles, simulation budgets, deterministic effects, pooling, and scalability.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /rendering-quality-scalability

**Goal:** Rendering quality scalability.

Dynamic resolution, adaptive quality, device tiers, thermal constraints, and graceful fallback.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## /graphics-correctness-and-image-validation

**Goal:** Graphics correctness and image validation.

Reference images, tolerance metrics, temporal artifacts, deterministic scenes, and regression review.

**Required workflow:** inspect the existing implementation and requirements; define measurable acceptance criteria; compare viable approaches when the choice is consequential; implement the smallest coherent change; add automated tests and observability; review security, accessibility, performance, compatibility, and rollback; report what was actually verified.

## Shared engineering gates

- Pin versions and record platform, hardware, runtime, and dependency assumptions.
- Treat external data, model output, plugins, automation targets, and downloaded assets as untrusted.
- Preserve user data and existing behavior; make destructive or production-facing actions require explicit approval.
- Prefer measured evidence over visual plausibility, benchmark claims, or repository popularity.
- Include failure modes, cancellation, resource limits, and recovery behavior in the design.
- Distinguish documentation, static checks, unit tests, integration tests, hardware tests, and production validation.
