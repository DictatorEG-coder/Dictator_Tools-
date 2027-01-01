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


## Real Windows customization, media players, and desktop applications

| Project | What to study | DUCS application | Caution |
|---|---|---|---|
| [ramensoftware/windhawk](https://github.com/ramensoftware/windhawk) | Community mod framework and source-visible taskbar, Start, Explorer, notification, and animation customizations | /windows-shell-customization, /community-mod-analysis | Mods may hook/inject into processes; verify source, permissions, OS support, and rollback. |
| [valinet/ExplorerPatcher](https://github.com/valinet/ExplorerPatcher) | Windows shell compatibility and selectable classic/modern behaviors | /windows-shell-customization | Shell modifications are version-sensitive; verify current release compatibility. |
| [microsoft/PowerToys](https://github.com/microsoft/PowerToys) | Focused system utilities, launcher, keyboard workflows, settings and extension patterns | /desktop-utility-ux, /fluent-app-reconstruction | Inspect relevant modules and APIs individually. |
| [File-New-Project/EarTrumpet](https://github.com/File-New-Project/EarTrumpet) | Per-app audio controls, tray-first UX, device routing | /desktop-utility-ux | Verify current Windows audio APIs and supported builds. |
| [files-community/Files](https://github.com/files-community/Files) | Modern file-manager navigation, tabs, previews, operations, settings and Fluent patterns | /file-manager-ux, /fluent-app-reconstruction | Inspect current architecture and license before reuse. |
| [henzfdev/HC-Player](https://github.com/henzfdev/HC-Player) | WinUI media-player UX around mpv: queue, chapters, PiP, settings, metadata | /media-player-ux | GPL-3.0-or-later; check third-party notices. |
| [showmethecold/mani](https://github.com/showmethecold/mani) | WinUI 3 player interactions, playlists, history, subtitles and audio controls | /media-player-ux | Verify current status, runtime requirements and license. |
| [mpvnet-player/mpv.net](https://github.com/mpvnet-player/mpv.net) | Mature Windows mpv GUI, keyboard workflows, command palette, config and scripting | /media-player-ux | GPL-2.0; comply with license. |
| [stanotermans/vlcmediaplayerv2](https://github.com/stanotermans/vlcmediaplayerv2) | Vela Player's VLC-inspired redesign and libVLC-powered cross-platform experience | /media-player-ux, /reference-to-original-design | Verify current status, license and platform support. |
| [ModernFlyouts-Community/ModernFlyouts](https://github.com/ModernFlyouts-Community/ModernFlyouts) | Replacement system flyout UX and media/volume controls | /desktop-utility-ux | Archived; historical reference only unless a maintained fork is verified. |
| [ramensoftware/r11-resource-redirect](https://github.com/ramensoftware/r11-resource-redirect) | Resource redirection concepts in Windows visual customization | /windows-shell-customization | Low-level system customization carries update/recovery risks. |

### Proprietary and concept references

- StartAllBack and other closed-source customization products may be studied through public demos/docs/screenshots only. Do not claim source is open or reuse proprietary code/assets.
- Redesign videos and community concepts may be non-functional prototypes. Label concept-only references and validate interaction behavior independently.
- Windhawk catalog entries are individual third-party mods, not all first-party code. Review each mod separately.

## Data, security, and cloud engineering references

| Repository | What to study | DUCS application |
|---|---|---|
| [postgres/postgres](https://github.com/postgres/postgres) | Database internals, query execution, concurrency and storage | /postgresql-engineering |
| [juice-shop/juice-shop](https://github.com/juice-shop/juice-shop) | Intentionally vulnerable training app for defensive security education | /application-security, /security-regression |
| [open-telemetry/opentelemetry-demo](https://github.com/open-telemetry/opentelemetry-demo) | Traces, metrics, logs, service dependencies and observability | /data-pipeline-observability, /sre-chaos-engineering |
| [temporalio/temporal](https://github.com/temporalio/temporal) | Durable workflows, retries, timers and long-running orchestration | /event-driven-systems |
| [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) | Container orchestration and operational primitives | /cloud-native-deployment |


## Creative production and productivity application references

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [penpot/penpot](https://github.com/penpot/penpot) | Browser-based UI design, vector document model, components, prototyping and developer handoff | /design-tool-workbench | MPL-2.0; review source and hosted-service differences. |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | Canvas interaction, hand-drawn diagrams, collaboration and export | /whiteboard-diagram-ux | MIT; inspect current collaboration/security boundaries. |
| [KDE/krita](https://github.com/KDE/krita) | Painting canvas, brush engines, layers, tablet input and animation | /digital-painting-workflow | GPL-3.0; comply with license for derivative distribution. |
| [inkscape/inkscape](https://github.com/inkscape/inkscape) | Vector paths, nodes, SVG, snapping and precision tools | /vector-editor-workflow | GPL-2.0-or-later. |
| [GNOME/gimp](https://github.com/GNOME/gimp) | Raster editing, layers, masks, selections and plugin workflows | /raster-photo-workflow | GPL-3.0; libraries may have separate licenses. |
| [darktable-org/darktable](https://github.com/darktable-org/darktable) | Non-destructive RAW photo pipeline and color workflow | /raster-photo-workflow | GPL-3.0-or-later. |
| [KdenLive/KdenLive](https://github.com/KdenLive/KdenLive) | Multitrack timeline, effects, proxies, rendering and project recovery | /timeline-editor-ux | GPL-3.0; verify exact component and dependency terms. |
| [mltframework/shotcut](https://github.com/mltframework/shotcut) | Video timeline, filters, media handling and export presets | /timeline-editor-ux, /creative-export-pipeline | GPL-3.0; review bundled libraries. |
| [audacity/audacity](https://github.com/audacity/audacity) | Multitrack audio editing, waveform/spectral views and effects | /audio-workstation-ux | GPL-3.0; plugins may have independent terms. |
| [obsproject/obs-studio](https://github.com/obsproject/obs-studio) | Scene/source graph, mixer, transitions, docks and plugin architecture | /streaming-scene-composer | GPL-2.0-or-later; plugin API compatibility matters. |
| [AppFlowy-IO/AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Documents, databases, boards, workspace and collaboration UX | /knowledge-workspace-ux | AGPL-3.0; cloud/service features may differ from community builds. |
| [laurent22/joplin](https://github.com/laurent22/joplin) | Notebooks, Markdown editing, attachments, sync and encryption UX | /knowledge-workspace-ux, /offline-sync-conflict-design | AGPL-3.0; review plugin and sync boundaries. |
| [logseq/logseq](https://github.com/logseq/logseq) | Outliner, block references, backlinks, graph and local knowledge workflows | /knowledge-workspace-ux, /block-editor-engineering | AGPL-3.0; verify current project direction and release status. |
| [jgraph/drawio](https://github.com/jgraph/drawio) | Diagram editor, connectors, shapes, import/export and desktop packaging | /whiteboard-diagram-ux | Apache-2.0; verify repository split and embedded dependencies. |

### Research discipline

- A repository being open source does not mean every hosted feature, plugin, asset, font, or dependency has the same license. Check the exact code and distribution path.
- Treat stars and showcase screenshots as discovery signals only. Verify maintenance, release cadence, open issues, security advisories, supported platforms, and actual usability.
- For large creative applications, inspect subsystem boundaries and focused workflows rather than attempting to ingest the entire repository into an agent context.
- Capture observed behavior separately from inferred internals. Never claim that a screenshot proves a particular architecture.


## Gameplay runtime, physics, and simulation

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [bevyengine/bevy](https://github.com/bevyengine/bevy) | Data-oriented ECS, scheduling, modular engine architecture, scenes, and cross-platform runtime | /ecs-gameplay-architecture, /gameplay-profiling-budgets | MIT OR Apache-2.0 for code; example assets may have separate terms. Bevy documents its early-stage status and breaking-change cadence; pin versions and review migration guides. |
| [jrouwe/JoltPhysics](https://github.com/jrouwe/JoltPhysics) | Multicore rigid-body physics, collision detection, constraints, and performance-oriented simulation | /physics-collision-systems, /gameplay-profiling-budgets | MIT; inspect bundled assets and integrations separately. |
| [bulletphysics/bullet3](https://github.com/bulletphysics/bullet3) | Collision detection, rigid/soft body dynamics, constraints, vehicles, and robotics-oriented simulation | /physics-collision-systems | zlib for most source; Extras and third-party example directories may have distinct licenses. |

## CAD, geometry kernels, and BIM interoperability

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [FreeCAD/FreeCAD](https://github.com/FreeCAD/FreeCAD) | Parametric feature history, sketch constraints, workbenches, technical drawings, and geometry-kernel integration | /parametric-cad-architecture, /sketch-constraint-solver, /technical-drawing-dimensioning | LGPL-2.1 for the application source; third-party libraries, workbenches, macros, and assets may have separate terms. |
| [openscad/openscad](https://github.com/openscad/openscad) | Script-driven parametric modeling, constructive solid geometry, reproducible design, and export workflows | /parametric-cad-architecture, /product-configurator-3d | GPL-2.0; review its stated linking exception and bundled library terms before redistribution. |
| [IfcOpenShell/IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) | IFC parsing, geometry conversion, semantic building data, validation, and Blender/Bonsai workflows | /bim-ifc-engineering, /cad-interoperability | Mixed LGPL-3.0-or-later and GPL-3.0-or-later components; inspect the exact subproject and distribution path. |

### Game and CAD reference cautions

- Bevy is a useful ECS/runtime reference, not a blanket recommendation to replace a mature engine. Its own documentation warns that features and APIs are still evolving.
- Physics engines have different solver behavior, licensing boundaries, target hardware assumptions, and integration costs. Benchmark the exact engine version and game workload.
- FreeCAD's application license does not automatically cover every third-party dependency or workbench. OpenSCAD's source license and linking exception must be read together with bundled library notices.
- IFC is semantic building data, not merely a mesh format. Preserve relationships, property sets, units, and schema version when transforming models.
- Do not copy source code, artwork, sample models, fonts, or bundled assets solely because a repository is public. Review exact notices and attribution requirements.


## Scientific simulation and numerical computing references

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [google-deepmind/mujoco](https://github.com/google-deepmind/mujoco) | Contact dynamics, articulated systems, model-based control, and reproducible physics simulation | /ode-pde-solver-engineering, /robot-simulation-and-sim-to-real | Apache-2.0; physics assumptions and contact approximations must be validated for each use. |
| [RobotLocomotion/drake](https://github.com/RobotLocomotion/drake) | Multibody dynamics, optimization, control, planning, and mathematical modeling | /scientific-model-formulation, /robot-kinematics-dynamics, /robot-control-systems | BSD-3-Clause; inspect binary and dependency distribution requirements. |
| [projectchrono/chrono](https://github.com/projectchrono/chrono) | Multibody dynamics, vehicle simulation, granular materials, and coupled physical systems | /multiphysics-coupling, /scientific-computing-performance | BSD-3-Clause; optional modules and third-party dependencies may carry separate terms. |

## Robotics middleware, simulation, and autonomy references

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [ros2/ros2](https://github.com/ros2/ros2) | ROS 2 distribution structure, build/release conventions, middleware and package ecosystem | /ros2-system-architecture | Apache-2.0 for ROS 2 core packages; verify each package and dependency separately. |
| [gazebosim/gz-sim](https://github.com/gazebosim/gz-sim) | Robot/world simulation, sensor systems, plugins, SDF, and ROS integration | /robot-simulation-and-sim-to-real, /robot-description-urdf-sdf | Apache-2.0; use modern Gazebo releases, not archived Gazebo Classic tutorials. |
| [cyberbotics/webots](https://github.com/cyberbotics/webots) | Integrated robot simulation, sensors, controllers, world assets, and educational workflows | /robot-simulation-and-sim-to-real | Apache-2.0; check bundled robot models and assets individually. |
| [ros-navigation/navigation2](https://github.com/ros-navigation/navigation2) | ROS 2 navigation, behavior trees, costmaps, planners, controllers, and recovery | /autonomous-navigation | Apache-2.0; pin to a ROS distribution-compatible branch. |
| [moveit/moveit2](https://github.com/moveit/moveit2) | Manipulator planning, planning scenes, kinematics plugins, trajectory execution, and ROS 2 integration | /robot-motion-planning, /robot-kinematics-dynamics | BSD-3-Clause; plugins and robot description packages can have independent licenses. |
| [PX4/PX4-Autopilot](https://github.com/PX4/PX4-Autopilot) | Flight-control architecture, estimator/control integration, simulation, and hardware abstraction | /robot-control-systems, /robot-safety-engineering | BSD-3-Clause; flight software changes require hardware-specific safety validation. |

### Scientific and robotics reference cautions

- Simulator comparisons are workload-dependent. MuJoCo, Gazebo, and Webots serve different goals; choose by contact dynamics, ROS integration, sensor fidelity, hardware, and reproducibility, not a universal ranking.
- Gazebo Classic is end-of-life; use current Gazebo (gz-sim) documentation and the release pairing appropriate to the chosen ROS 2 distribution.
- ROS 2 is an ecosystem of separately versioned packages. A repository-level license does not guarantee every package, model, mesh, or dependency has the same terms.
- Scientific solver results require verification and validation. Numerical convergence, a low residual, or a visually smooth field does not establish physical truth.
- Robot simulation must model relevant actuator delays, sensor noise, friction, calibration, and communication faults before sim-to-real claims. Real hardware tests require risk controls and qualified supervision.


## Developer environments, compiler infrastructure, and operating systems

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [llvm/llvm-project](https://github.com/llvm/llvm-project) | Modular compiler infrastructure, LLVM IR, optimization, code generation, Clang tooling, and compiler diagnostics | /ast-hir-mir-ir-design, /compiler-optimization-passes, /code-generation-and-abi | Apache-2.0 WITH LLVM-exception; verify each subproject and bundled dependency. The LLVM project documents its license framework and IR/toolchain scope. |
| [tree-sitter/tree-sitter](https://github.com/tree-sitter/tree-sitter) | Incremental concrete syntax trees, grammar generation, error tolerance, and editor-time parsing | /ast-cst-parser-engineering, /code-indexing-symbol-graph | MIT; grammar repositories and generated parser packages may have their own notices. |
| [microsoft/vscode](https://github.com/microsoft/vscode) | Editor workbench, language services, command model, debugging, extension contributions, and workspace UX | /ide-architecture, /ide-extension-api, /language-server-protocol | Code-OSS source is MIT. The branded Visual Studio Code distribution includes Microsoft-specific customizations, assets, services, and product terms; do not equate the full distribution or every extension with MIT. |
| [eclipse-theia/theia](https://github.com/eclipse-theia/theia) | Modular IDE platform, extensibility, product-level customization, and web/desktop composition | /ide-architecture, /ide-extension-api | EPL-2.0; review EPL obligations and every dependency/extension before redistribution. |
| [redox-os/redox](https://github.com/redox-os/redox) | Rust-based OS architecture, system interfaces, drivers, and userspace ecosystem | /os-architecture, /syscalls-abi-and-ipc | MIT for the repository's stated license; inspect individual components and third-party crates/assets. |

### Toolchain and platform reference cautions

- LLVM is a family of modular projects, not a one-size-fits-all compiler backend. Choose frontends, IR, targets, and runtime components by measured needs.
- Tree-sitter is excellent for incremental syntax tooling, but a CST is not a substitute for compiler-grade type resolution or semantic analysis.
- VS Code's MIT-licensed Code-OSS source and Microsoft's branded distribution are distinct licensing subjects. Marketplace extensions also have independent licenses and permissions.
- IDE extensions and repository tasks are executable supply-chain inputs. Study permission boundaries and trust prompts, not only visual features.
- OS repositories may include separately licensed packages, firmware blobs, drivers, and assets. Verify exact components before reuse.
- Build tools such as Bazel, Ninja, Meson, and CMake solve different scale and workflow problems. Compare hermeticity, language support, developer iteration, and operational cost instead of declaring a universal winner.


## Networking, databases, and storage reference projects

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [postgres/postgres](https://github.com/postgres/postgres) | Query planning, MVCC, WAL, indexes, extensions, and operational tooling | /query-planner-and-execution-engine, /transaction-and-isolation-engineering, /write-ahead-log-and-crash-recovery | PostgreSQL License; extensions and bundled components may have separate terms. |
| [etcd-io/etcd](https://github.com/etcd-io/etcd) | Strongly consistent key-value storage, leases, watches, and cluster coordination | /consensus-and-leader-election, /service-discovery-and-control-plane | Apache-2.0; study quorum and operational requirements rather than treating it as a general-purpose database. |
| [nats-io/nats-server](https://github.com/nats-io/nats-server) | Messaging, pub/sub, request/reply, streaming patterns, and operational simplicity | /event-driven-and-message-delivery, /queue-stream-and-backpressure | Apache-2.0 for the server repository; verify clients, modules, and dependencies separately. |
| [grpc/grpc](https://github.com/grpc/grpc) | RPC contracts, generated clients, streaming, deadlines, and interoperability | /http-api-and-protocol-design, /protocol-serialization-and-schema-evolution | Apache-2.0; language implementations and dependencies have separate release and license details. |
| [envoyproxy/envoy](https://github.com/envoyproxy/envoy) | L7 proxy architecture, service mesh data plane, filters, routing, and observability | /network-proxy-gateway-and-load-balancing, /network-performance-and-capacity | Apache-2.0; extensions and third-party filters require independent review. |
| [restic/restic](https://github.com/restic/restic) | Encrypted deduplicated backups, repository design, snapshots, and restore workflows | /backup-archival-and-retention, /database-backup-restore-and-dr-validation | BSD-2-Clause; validate backend compatibility and restore semantics for the chosen deployment. |
| [rclone/rclone](https://github.com/rclone/rclone) | Storage backend abstraction, transfer retries, checksums, sync, and cloud interoperability | /object-storage-and-content-addressing, /file-transfer-resume-and-integrity | MIT; individual backend services and their terms are independent of rclone's source license. |

### Networking and data infrastructure cautions

- PostgreSQL is a relational database with specific MVCC, WAL, planner, and extension behavior; do not assume every SQL database has identical semantics.
- etcd is designed for coordination and strongly consistent metadata workloads, not arbitrary high-volume blob storage.
- Messaging systems differ in persistence, ordering scope, replay, consumer semantics, and operational model. Validate the exact server/client versions and failure guarantees.
- Proxies and service meshes add latency and operational complexity. Introduce them to solve measured requirements, not as default decoration.
- Backup software does not prove the application can restore. Test decryption, metadata, permissions, object completeness, and application-level consistency.
- Repository licenses do not grant rights to hosted services, trademarks, logos, bundled assets, or unrelated dependencies. Verify the exact revision and all notices before reuse.


## AI/ML, animation, automation, security, and rendering references

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [huggingface/transformers](https://github.com/huggingface/transformers) | Shared model definitions for text, vision, audio, video, training, and inference; architecture and tokenizer integration | /model-serving-architecture, /multimodal-ai-pipelines, /llm-finetuning-and-adapters | Apache-2.0 for the repository; individual model weights, datasets, and hosted assets have separate licenses and use restrictions. |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | High-throughput LLM serving, continuous batching, memory management, and production inference | /inference-performance-engineering, /kv-cache-and-continuous-batching | Apache-2.0; accelerator support and performance depend on exact versions, hardware, and model architecture. |
| [ollama/ollama](https://github.com/ollama/ollama) | Local model lifecycle, model packaging, local APIs, and developer workflows | /on-device-model-runtime, /model-registry-and-versioning | MIT for the repository; downloaded model licenses and runtime platform requirements remain separate. |
| [motiondivision/motion](https://github.com/motiondivision/motion) | Declarative UI motion, gestures, springs, layout transitions, scroll-linked effects, and JavaScript animation | /motion-system-architecture, /microinteraction-engineering, /ui-transition-and-layout-animation | MIT. Current project name is Motion (formerly Framer Motion); verify framework/runtime compatibility and versioned documentation. |
| [google/filament](https://github.com/google/filament) | Real-time physically based rendering, material system, lighting, and cross-platform renderer architecture | /rendering-engine-architecture, /shader-pipeline-and-material-systems, /lighting-shadow-and-global-illumination | Apache-2.0 for the repository; bundled assets and third-party components require separate review. |
| [microsoft/DirectX-Graphics-Samples](https://github.com/microsoft/DirectX-Graphics-Samples) | Direct3D graphics techniques, resource management, ray tracing, and GPU samples | /gpu-api-and-command-submission, /real-time-rendering-profiling | MIT for the repository; samples target specific Windows/DirectX environments and are not portable abstractions by themselves. |
| [assimp/assimp](https://github.com/assimp/assimp) | 3D asset import, scene conversion, format interoperability, and asset validation | /scene-graph-and-culling-engineering, /3d-animation-and-camera-choreography | Modified BSD-3-Clause for core library; test models and sample assets may have distinct licenses, including non-open assets. |
| [temporalio/temporal](https://github.com/temporalio/temporal) | Durable workflow execution, retries, history, timers, and recovery semantics | /workflow-engine-architecture, /workflow-retries-and-idempotency | MIT for the server repository; SDKs and integrations should be checked independently. |
| [OWASP/CheatSheetSeries](https://github.com/OWASP/CheatSheetSeries) | Practical defensive application-security guidance mapped to common security standards | /application-threat-modeling, /authentication-session-and-recovery-security, /api-security-and-abuse-resistance | CC BY-SA 4.0; attribute and share adaptations under the same license where required. |

### AI, motion, automation, and security research cautions

- A framework license does not grant rights to model weights, training datasets, fonts, icons, animations, textures, sample scenes, or third-party assets. Audit each artifact and its intended use.
- Benchmark inference on the target workload and hardware; published throughput figures are not portable guarantees.
- Motion libraries are runtime-specific. A React/JavaScript library is not a drop-in replacement for native Android, iOS, desktop, or game-engine animation systems.
- Browser and desktop automation must verify identity, permissions, and resulting state; a successful click is not proof that the intended action completed.
- OWASP guidance is a starting point, not a substitute for a threat model, code review, or environment-specific validation.


## Platform, search, accessibility, testing, and data references

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) | Declarative orchestration, workload controllers, scheduling, APIs, and cluster operations | /kubernetes-workload-engineering, /autoscaling-and-capacity-engineering | Apache-2.0 for Kubernetes repository; add-ons, charts, images, and provider integrations have separate licenses and security lifecycles. |
| [open-telemetry/opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) | Vendor-neutral telemetry pipelines, receivers, processors, exporters, and collector operations | /developer-platform-observability, /automation-observability-and-recovery | Apache-2.0; contrib components and exporters may have additional dependencies and operational requirements. |
| [prometheus/prometheus](https://github.com/prometheus/prometheus) | Metrics collection, time-series querying, alerting integration, and monitoring architecture | /developer-platform-observability, /search-quality-monitoring | Apache-2.0; evaluate cardinality, retention, and operational capacity before deployment. |
| [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) | Typo-tolerant full-text, hybrid search, indexing, and relevance-oriented API design | /search-system-architecture, /full-text-indexing-and-analysis, /search-ranking-and-relevance-tuning | Mixed MIT AND BUSL-1.1 in current repository; inspect exact edition/files and do not assume every enterprise feature is open source. |
| [typesense/typesense](https://github.com/typesense/typesense) | Typo-tolerant search, facets, filtering, vector search, and serving architecture | /faceted-search-and-filter-design, /search-autocomplete-and-query-suggestions | GPL-3.0; assess copyleft obligations and distribution architecture before adoption. |
| [dequelabs/axe-core](https://github.com/dequelabs/axe-core) | Automated accessibility rules for HTML interfaces and integration into test suites | /accessibility-automation-and-manual-audits, /accessible-design-system-governance | MPL-2.0; automated rules cover only part of accessibility and require manual testing. |

### Platform, search, accessibility, and data research cautions

- Kubernetes adds control-plane, networking, storage, security, and upgrade complexity. Use it only when workload and team operations justify it.
- OpenTelemetry instrumentation and collector configuration can expose sensitive attributes; apply redaction, sampling, retention, and access controls.
- Search product editions may mix permissive and source-available licenses. Verify the exact files, feature tier, and deployment use before choosing.
- Automated accessibility tools cannot evaluate every cognitive, interaction, screen-reader, or usability issue. Pair them with manual testing by people using assistive technologies.
- Analytics events are product data contracts. Version them, validate them, document consent and identity behavior, and make deletion propagate to downstream systems.


## Embedded, real-time, geospatial, identity, and document references

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [zephyrproject-rtos/zephyr](https://github.com/zephyrproject-rtos/zephyr) | Scalable RTOS, device drivers, board support, power management, and embedded security | /embedded-system-architecture, /rtos-task-and-scheduling-design, /firmware-update-and-rollback | Apache-2.0 for Zephyr itself; imported components and modules can carry separate licenses listed through REUSE metadata. |
| [eclipse-mosquitto/mosquitto](https://github.com/eclipse-mosquitto/mosquitto) | MQTT broker behavior, persistence, authentication, and IoT messaging operations | /mqtt-and-device-messaging, /edge-network-resilience | EPL-2.0 OR BSD-3-Clause (EDL-1.0); inspect bundled libraries and exact distribution obligations. |
| [livekit/livekit](https://github.com/livekit/livekit) | WebRTC SFU, real-time media sessions, server architecture, and client ecosystem | /realtime-media-system-architecture, /audio-video-quality-and-congestion-control | Apache-2.0 for the server repository; SDKs and integrations should be reviewed independently. |
| [yjs/yjs](https://github.com/yjs/yjs) | CRDT shared data types, incremental synchronization, offline collaboration, and awareness | /collaborative-document-sync, /collaboration-conflict-resolution | MIT for Yjs; persistence providers and editor bindings have their own versions and dependency licenses. |
| [maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js) | GPU-accelerated vector maps, camera interaction, style layers, and tile rendering | /map-rendering-and-camera-interaction, /vector-and-raster-tile-pipelines | BSD-3-Clause; map data, styles, fonts, glyphs, and tile services have separate attribution and terms. |
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | Identity provider, federation, realm/client model, SSO, and account management | /identity-system-architecture, /oauth2-oidc-and-federation, /multi-tenant-identity-isolation | Apache-2.0 for Keycloak; extensions, themes, and integrations require separate review. |
| [ProseMirror/prosemirror-state](https://github.com/ProseMirror/prosemirror-state) | Structured editor state, selections, transactions, and plugin architecture | /document-model-and-schema-architecture, /rich-text-editor-engineering | MIT for this module; ProseMirror is modular, so verify each package and extension. |

### Embedded, real-time, geospatial, identity, and document cautions

- Firmware repositories often contain board files, modules, and imported components with different licensing and hardware support. Verify the exact target and bill of materials.
- WebRTC quality depends on TURN reachability, NAT, codecs, network path, and device lifecycle; local demos do not establish global reliability.
- Map rendering libraries do not grant rights to map data, tiles, styles, fonts, or geocoding services. Preserve attribution and provider terms.
- Identity providers are infrastructure, not a substitute for application authorization checks or secure account recovery design.
- Editor frameworks and document formats differ in schema and conversion fidelity. Test round trips with real documents and report unsupported features.


### Dedicated animation runtime references

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | After Effects/Bodymovin animation playback across web and mobile-oriented runtimes | /lottie-rive-and-vector-animation, /animation-timeline-and-curve-tools | MIT for the runtime; each exported animation asset, font, and source project has its own rights and license. |
| [rive-app/rive-runtime](https://github.com/rive-app/rive-runtime) | Interactive vector renderer, artboards, animation state machines, and cross-platform rendering backends | /lottie-rive-and-vector-animation, /procedural-animation-systems | MIT for the C++ runtime. Rive editor/export workflows and account tiers are separate; verify splash-screen/export restrictions before shipping assets. |
| [rive-app/rive-android](https://github.com/rive-app/rive-android) | Native Android runtime integration for interactive Rive assets | /lottie-rive-and-vector-animation, /motion-performance-and-frame-pacing | Official runtime is open source under MIT; validate current Android API support and asset export terms independently. |

Animation runtime selection must consider platform, asset licensing, authoring workflow, file size, GPU behavior, accessibility, and maintenance—not just visual output.


## Native desktop and media pipeline references

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [tauri-apps/tauri](https://github.com/tauri-apps/tauri) | Cross-platform desktop/mobile shell, Rust backend, OS WebView, capability permissions, bundling, updater, tray, and native plugins | /native-desktop-architecture, /webview-native-bridge-security, /desktop-auto-update-and-code-signing | Apache-2.0 OR MIT for code; logos/assets and system WebView dependencies have separate terms. Verify the exact Tauri version and plugin compatibility. |
| [GStreamer/gstreamer](https://github.com/GStreamer/gstreamer) | Modular media pipelines, demux/decode/filter/encode, streaming, plugins, and hardware acceleration integration | /media-pipeline-architecture, /hardware-accelerated-media-pipelines, /adaptive-bitrate-streaming-design | Core and plugin modules have differing license obligations; the repository contains multiple modules/subprojects. Audit the exact enabled plugins and dependencies rather than assuming one license covers every codec. |

### Native desktop and media licensing cautions

- Tauri's code license does not relicense platform WebViews, system runtimes, icons, application assets, or plugin dependencies. Its capability model still requires careful permission configuration.
- GStreamer plugin availability and license vary by module. Codec patent pools, encoder implementations, and distribution jurisdictions may add obligations beyond source-code licenses.
- Media containers and codecs are different layers. Confirm target hardware support, profile/level limits, and fallback paths before committing to a delivery format.
- Signed update infrastructure requires protected signing keys, verified metadata, rollback strategy, and tested recovery; an auto-updater feature alone does not guarantee secure updates.


## Offline-first, notifications, and operational references

| Repository / resource | What to study | DUCS application | License / caution |
|---|---|---|---|
| [sqlite/sqlite](https://github.com/sqlite/sqlite) | Embedded relational storage, transactions, durability, and local data modeling | /local-database-and-replica-design, /offline-first-application-architecture | SQLite is public domain; verify amalgamation/build options and any separately bundled extensions. |
| [binwiederhier/ntfy](https://github.com/binwiederhier/ntfy) | Push notification service architecture, topic delivery, access controls, and self-hosting | /notification-system-architecture, /notification-provider-fallback-and-portability | Apache-2.0; hosted service terms and any external integrations remain separate. |
| [mkdocs/mkdocs](https://github.com/mkdocs/mkdocs) | Documentation-as-code, static site generation, navigation, and extensible publishing | /documentation-architecture-and-information-design, /code-example-validation-and-docs-ci | BSD-2-Clause for MkDocs; themes and plugins may carry different licenses. |

### Offline, notification, and operations cautions

- Embedded database durability does not solve multi-device conflict semantics; sync protocols and authorization need separate design.
- Push and email providers do not guarantee display or user attention. Model delivery stages precisely and respect platform/user settings.
- Commerce integrations have provider-specific state machines, dispute windows, and legal requirements. Never equate a client success screen with confirmed settlement.
- Observability data can contain credentials and personal information. Redact at collection, limit retention, and restrict access.
- Documentation generators do not guarantee correctness. Run code examples and review generated references against released contracts.


## Performance, browser extension, and content platform references

| Repository | What to study | DUCS application | License / caution |
|---|---|---|---|
| [web-platform-tests/wpt](https://github.com/web-platform-tests/wpt) | Cross-browser web platform conformance tests, interoperability, and reproducible browser behavior | /cross-browser-and-platform-compatibility, /extension-cross-browser-compatibility | Mixed repository test-suite licensing and third-party test assets; inspect the specific test/data license before reuse. |
| [webextension-polyfill](https://github.com/mozilla/webextension-polyfill) | Browser extension API normalization and compatibility patterns | /extension-cross-browser-compatibility, /browser-extension-architecture-and-manifest | Mozilla-maintained compatibility layer; verify current supported browser versions and repository license before adopting. |
| [web.dev](https://github.com/GoogleChrome/web.dev) | Web performance guidance, Core Web Vitals, accessibility, and developer education | /frontend-rendering-and-interaction-performance, /real-user-monitoring-and-field-performance | Documentation/content and code may have different licenses; do not assume all embedded media or examples share one license. |

### Performance and extensibility cautions

- Synthetic benchmarks are useful only when workloads, device class, runtime version, and measurement noise are documented. Validate improvements with field data.
- Browser extension APIs and store policies evolve. Pin manifest/browser support and verify permission rules at release time.
- Plugin sandboxes reduce risk but are not a substitute for capability restriction, patching, resource limits, and security review.
- CMS platforms do not grant rights to uploaded content, images, fonts, video, or third-party embeds. Preserve provenance and publication permissions.


## Spatial computing, digital twins, audio, and privacy references

| Repository / resource | What to study | DUCS application | License / caution |
|---|---|---|---|
| [KhronosGroup/OpenXR-SDK-Source](https://github.com/KhronosGroup/OpenXR-SDK-Source) | OpenXR loader source, validation layers, samples, and runtime-facing integration | /xr-platform-and-runtime-selection, /xr-testing-and-device-compatibility | Repository reports Apache-2.0; inspect COPYING and per-file SPDX notices, because generated headers, registry, docs, and third-party dependencies may have different terms. |
| [KhronosGroup/OpenXR-SDK](https://github.com/KhronosGroup/OpenXR-SDK) | Generated headers and loader distribution with fewer build-time dependencies | /xr-platform-and-runtime-selection | Apache-2.0 repository-level license; file-level notices and specification licensing are distinct. The SDK repository is generated/read-mostly; contribute source changes upstream to SDK-Source. |
| [google/model-viewer](https://github.com/google/model-viewer) | Web 3D model presentation, interaction, and AR handoff | /xr-3d-asset-and-interaction-pipeline, /xr-spatial-ui-and-3d-interface-design | Apache-2.0 package license; review bundled model assets and third-party dependencies separately. |
| [google/differential-privacy](https://github.com/google/differential-privacy) | Differential privacy primitives, aggregation frameworks, and stochastic testing | /differential-privacy-system-design, /privacy-safe-analytics-and-telemetry | Apache-2.0; privacy guarantees still depend on correct contribution bounds, accounting, composition, and deployment configuration. |

### Spatial, simulation, audio, and privacy cautions

- OpenXR SDK code licenses do not automatically cover the Khronos specification, logos, conformance marks, third-party runtime, or sample assets. Check per-file notices and trademark/adopter requirements. See [Khronos OpenXR licensing guidance](https://github.com/KhronosGroup/OpenXR-SDK/blob/main/COPYING.adoc).
- XR simulation is not a substitute for testing tracking, thermal behavior, comfort, and frame pacing on representative physical devices.
- A digital twin is not automatically safe for control. Separate monitoring from actuation and require independent safety engineering for physical systems.
- Differential privacy is a formal guarantee with explicit assumptions and privacy-budget accounting; merely adding random noise is not sufficient.
- Audio libraries, codecs, plugin formats, and patents can have independent obligations. Review the exact build configuration and distribution jurisdiction.


## Ledger, learning, and industrial control references

| Repository / resource | What to study | DUCS application | License / caution |
|---|---|---|---|
| [beancount/beancount](https://github.com/beancount/beancount) | Double-entry accounting model, transaction validation, reporting, and reproducible ledger data | /double-entry-ledger-domain-modeling, /ledger-balancing-and-invariant-enforcement, /financial-period-close-and-audit-trails | GPL-2.0-only. Study architecture and formats; do not copy or link code into differently licensed products without compatibility review. |
| [Open edX](https://github.com/openedx) | LMS and course-authoring platform architecture, content delivery, learner workflows, and integrations | /learning-platform-domain-and-course-modeling, /learning-content-authoring-and-packaging, /lms-integration-and-lti-security | Mixed licensing across repositories: core platform generally AGPLv3; APIs and developer tools may be Apache-2.0. Inspect each repository's license independently. |
| [eclipse-milo/milo](https://github.com/eclipse-milo/milo) | OPC UA client/server stack, industrial data modeling, secure communication, and integration testing | /industrial-protocol-and-gateway-design, /industrial-telemetry-and-historian-systems, /ot-identity-and-remote-access-security | EPL-2.0 at repository/project level; verify file headers and third-party dependencies. |

### Ledger, learning, and OT cautions

- Ledger examples are architectural references, not accounting, tax, banking, or investment advice. Preserve immutable history and independent reconciliation.
- Open edX is a multi-repository project with differing licenses; never assume the whole organization shares one license. Hosting and maintenance costs remain separate from software licensing.
- Industrial control work is safety-critical. Prefer passive monitoring, offline simulation, approved change windows, and qualified site operators. Do not experiment on live equipment.


## Commerce, notifications, and API/SDK references

| Repository / resource | What to study | DUCS application | License / caution |
|---|---|---|---|
| [medusajs/medusa](https://github.com/medusajs/medusa) | Modular commerce domains, workflows, providers, admin, storefront, and integration tests | /commerce-domain-and-catalog-modeling, /commerce-cart-and-checkout-state-machines, /commerce-headless-api-and-channel-integration | Open-core: core MIT, but specific Enterprise Edition packages are proprietary under ENTERPRISE-LICENSE.md. Check exact paths and dependencies before reuse. |
| [novuhq/novu](https://github.com/novuhq/novu) | Multi-channel notification orchestration, templates, preferences, providers, and delivery workflow | /notification-routing-and-channel-fallback, /notification-queue-and-delivery-orchestration, /notification-provider-adapter-and-failover | Inspect current repository and package-level license notices before adoption; do not assume hosted services, enterprise modules, or all integrations share one license. |
| [OAI/OpenAPI-Specification](https://github.com/OAI/OpenAPI-Specification) | API description format, schema evolution, reusable components, and contract documentation | /api-contract-first-and-openapi-governance, /api-versioning-and-backward-compatibility | Specification repository is Apache-2.0; generated clients and referenced schemas may carry separate licenses. |

### Commerce, notification, and API cautions

- Medusa's repository states that the core is MIT while designated Enterprise packages require a separate commercial agreement. Never copy or enable those materials based solely on repository visibility. See [LICENSE](https://github.com/medusajs/medusa/blob/develop/LICENSE) and [Enterprise license schedule](https://github.com/medusajs/medusa/blob/develop/ENTERPRISE-LICENSE.md).
- Payment, tax, shipping, email, SMS, and push providers are external services with separate terms, fees, compliance obligations, and regional availability. A locally passing sandbox test does not prove production delivery or settlement.
- OpenAPI describes contracts; it does not implement authentication, authorization, rate limits, validation, or privacy controls. Enforce these in the service runtime and test consumer compatibility.
- Notification delivery statuses are provider-specific. Do not claim a message was read or delivered unless the provider supplies that evidence.
