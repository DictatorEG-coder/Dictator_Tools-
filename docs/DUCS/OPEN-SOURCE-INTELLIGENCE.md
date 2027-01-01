# DUCS Open-Source Engineering Intelligence

A curated research map for learning from proven open-source projects. This is not a claim that every repository is fully audited or that its code can be copied. Use repositories to study architecture, interaction patterns, testing strategy, asset pipelines, and developer workflows; adapt principles to the target product and verify current documentation.

**Research snapshot:** 2027-01-01. Popularity and active development change; re-check repository activity, releases, issues, licenses, security advisories, and compatibility before relying on a project.

## Design systems and interface craft

| Repository | What to study | DUCS application |
|---|---|---|
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | Portable DESIGN.md files, real-product design grammar, tokens and visual rules | /design-md, /design-reference-extraction |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Design critique, audit, focused iteration, anti-pattern detection, automated checks | /visual-critique, /design-performance |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | Composable accessible primitives, editable source, variants and theming | /design-system-implementation |
| [microsoft/fluentui](https://github.com/microsoft/fluentui) | Fluent components, accessibility, platform-aware interaction patterns | /fluent-windows-experience |
| [microsoft/microsoft-ui-xaml](https://github.com/microsoft/microsoft-ui-xaml) | Windows-native XAML controls and interaction conventions | /native-desktop-ui |
| [storybookjs/storybook](https://github.com/storybookjs/storybook) | Isolated component development, examples, visual review and documentation | /design-system-governance, /visual-regression |
| [radix-ui/primitives](https://github.com/radix-ui/primitives) | Accessible behavior primitives, focus management and keyboard interaction | /design-system-implementation |
| [tailwindlabs/headlessui](https://github.com/tailwindlabs/headlessui) | Unstyled accessible interaction patterns | /design-system-implementation |
| [motiondivision/motion](https://github.com/motiondivision/motion) | Gestures, springs, layout transitions, scroll-linked animation and motion tooling | /microinteraction-system |

## Desktop, operating systems, and creative tools

| Repository | What to study | DUCS application |
|---|---|---|
| [microsoft/WindowsAppSDK](https://github.com/microsoft/WindowsAppSDK) | Windows app platform capabilities and deployment considerations | /native-desktop-ui |
| [microsoft/terminal](https://github.com/microsoft/terminal) | Keyboard-first terminal UX, panes, tabs, settings and performance | /creative-tool-ux |
| [microsoft/PowerToys](https://github.com/microsoft/PowerToys) | Small focused Windows utilities, discoverability and settings UX | /native-desktop-ui |
| [KDE/kdeconnect-kde](https://github.com/KDE/kdeconnect-kde) | Cross-device workflows and system integration | /native-desktop-ui |
| [blender/blender](https://github.com/blender/blender) | Creative application architecture, editor workflows, nodes, viewport and asset pipeline | /blender-production-pipeline, /creative-tool-ux |
| [godotengine/godot](https://github.com/godotengine/godot) | Scene/node architecture, editor UX, rendering and cross-platform game runtime | /gameplay-prototype-loop, /rendering-quality-tiers |
| [KhronosGroup/glTF](https://github.com/KhronosGroup/glTF) | Interchange format, asset portability and runtime-ready 3D data | /3d-asset-quality |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | Declarative 3D scenes and integration with web application state | /rendering-quality-tiers |
| [BabylonJS/Babylon.js](https://github.com/BabylonJS/Babylon.js) | Real-time 3D engine, tooling, rendering and asset workflows | /rendering-quality-tiers |

## Game art, procedural worlds, and creative AI

| Repository | What to study | DUCS application |
|---|---|---|
| [0x0funky/agent-sprite-forge](https://github.com/0x0funky/agent-sprite-forge) | Style exploration, layered scenes, character consistency, animation frames and playable prototypes | /game-art-direction, /character-art-animation |
| [kenney.nl/assets](https://kenney.nl/assets) | Game asset prototyping and licensing clarity | /asset-provenance |
| [libgdx/libgdx](https://github.com/libgdx/libgdx) | Cross-platform game architecture and practical runtime constraints | /gameplay-prototype-loop |
| [Luanti/luanti](https://github.com/luanti-org/luanti) | Voxel worlds, modding, multiplayer and extensible game systems | /environment-world-art |
| [veloren/veloren](https://github.com/veloren/veloren) | Large-scale open-world game systems and asset workflows | /environment-world-art |
| [Sandspiel](https://github.com/MaxBittker/sandspiel) | Cellular simulation and expressive interactive systems | /gameplay-prototype-loop |

## Verification, browser automation, and delivery

| Repository | What to study | DUCS application |
|---|---|---|
| [microsoft/playwright](https://github.com/microsoft/playwright) | Browser automation, isolated tests, traces, cross-browser checks and agent CLI | /test-automation, /visual-regression |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | Structured browser interaction for coding agents | /test-automation |
| [getsentry/sentry](https://github.com/getsentry/sentry) | Error reporting, performance monitoring and release health | /observability-design |
| [grafana/grafana](https://github.com/grafana/grafana) | Operational dashboards and alerting UX | /data-visualization |
| [actions/runner-images](https://github.com/actions/runner-images) | CI runner environments and reproducibility | /release-engineering |

## AI agent workflows and evaluation

| Repository | What to study | DUCS application |
|---|---|---|
| [openai/codex](https://github.com/openai/codex) | Coding-agent execution model and repository workflows | /agent-harness |
| [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | Terminal agent workflows and tool integration | /agent-harness |
| [cline/cline](https://github.com/cline/cline) | Human-in-the-loop coding agent workflow | /agent-harness |
| [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | Issue-to-patch task formulation and agent evaluation | /ai-evaluation |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | Repeatable prompt and model evaluation | /ai-evaluation |
| [vibrantlabsai/ragas](https://github.com/vibrantlabsai/ragas) | Retrieval and RAG quality evaluation | /ai-evaluation |
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | Browser agents, tool boundaries and browser task evaluation | /agent-harness |

## Research and adoption protocol

For every candidate repository:

1. Confirm identity, canonical URL, maintenance status, releases, supported platforms, and license.
2. Read its README, contribution guide, architecture docs, examples, tests, and security policy as relevant.
3. Inspect representative implementation paths; do not infer architecture from marketing copy or stars.
4. Extract a small number of transferable principles and explain where they apply.
5. Check dependencies, telemetry, network behavior, data handling, license obligations, and supply-chain risks.
6. Record source URL, review date, version/commit where possible, confidence, and limitations.
7. Add a DUCS command or skill only when it fills a real gap and can be verified without copying protected material.
8. Revisit fast-moving references periodically; mark stale or unverified guidance.

## Non-negotiable rules

- GitHub stars are a discovery signal, not proof of quality, security, accessibility, or suitability.
- Do not clone a product's distinctive visual identity or copy its assets/code without a compatible license and required attribution.
- Prefer standards, official platform guidance, documented APIs, and maintained projects over trend-chasing.
- Never force a repository's framework into a project that already has a suitable stack.
- Distinguish reference research from implementation, and implementation from tested behavior.

## Mobile applications, local-first products, and media

| Repository | What to study | DUCS application |
|---|---|---|
| [fluttergems/awesome-open-source-flutter-apps](https://github.com/fluttergems/awesome-open-source-flutter-apps) | Cross-category real Flutter applications; discover product patterns by domain | Research index for mobile feature references |
| [atj393/automatist-android](https://github.com/atj393/automatist-android) | Compose app structure, local automation, CI, unit tests, Android permissions, local/on-device AI | /android-platform-architecture, /android-lifecycle-resilience |
| [memex-lab/memex](https://github.com/memex-lab/memex) | Local-first mobile AI, SQLite/Drift, multi-agent organization, privacy boundaries | /local-first-ai-data, /ondevice-ai-architecture |
| [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) | Typed generative UI protocol, native renderers, streaming, schema-enforced component boundaries | /generative-ui-architecture, /agent-ui-schema |
| [immich-app/immich](https://github.com/immich-app/immich) | Large media library, mobile upload, metadata, asset identity, server/mobile boundaries | /media-library-management, /media-architecture |
| [ente-io/ente](https://github.com/ente-io/ente) | Privacy-oriented media storage, encryption, sync and cross-platform clients | /local-first-ai-data, /media-security-and-rights |
| [google/ExoPlayer](https://github.com/google/ExoPlayer) | Historical Android media playback implementation and API concepts; check current AndroidX Media3 migration guidance before new work | /video-player-engineering, /media-transport-diagnostics |
| [google-ai-edge/LiteRT](https://github.com/google-ai-edge/LiteRT) | On-device inference runtime and hardware acceleration | /ondevice-ai-architecture, /model-runtime-lifecycle |
| [pytorch/executorch](https://github.com/pytorch/executorch) | Edge/mobile model execution and backend integration | /ondevice-ai-architecture |
| [coil-kt/coil](https://github.com/coil-kt/coil) | Kotlin image loading, caching, lifecycle and Compose integration | /mobile-media-pipeline |
| [Kotlin/kotlinx.coroutines](https://github.com/Kotlin/kotlinx.coroutines) | Structured concurrency, cancellation, dispatchers, flow and testing | /android-platform-architecture |

### Mobile and AI reference cautions

- The Flutter app list is a discovery directory, not a quality certification. Inspect each selected project's current maintenance, architecture, tests, and license.
- ExoPlayer's repository is retained as a historical reference; for current Android implementations, verify the maintained AndroidX Media3 documentation and migration path.
- Local inference is hardware-dependent. Benchmark actual target devices, model sizes, quantization, memory, thermal limits, and runtime delegates.
- A2UI-style generative interfaces should be treated as typed data rendered by trusted native components, not as model-supplied executable code.
- Local-first claims must be verified by inspecting network traffic and data flows; a README statement alone is not proof of privacy.
