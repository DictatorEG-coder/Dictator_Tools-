# Creative Production Interface Lab

Study real creative applications as complete workflows, not screenshots. Inspect selection models, document state, tool modes, panels, timelines, shortcuts, precision controls, file formats, undo/redo, performance, and recovery. Adapt patterns to the target platform and never copy protected assets or code without license compliance.

## /design-tool-workbench
Analyze professional design tools such as Penpot. Map canvas/workspace layout, layers, inspectors, asset libraries, pages, components, constraints, rulers, zoom, selection, multi-select, alignment, snapping, comments, collaboration, and developer handoff. Specify keyboard-first workflows, selection state, empty/loading/error states, and large-document performance.

## /vector-editor-workflow
Study vector editors such as Inkscape and diagram tools such as draw.io. Inspect node/path editing, shape tools, boolean operations, layers, pages, grids, snapping, connectors, grouping, alignment, SVG import/export, precision input, and keyboard shortcuts. Define a consistent tool-mode model and prevent accidental destructive edits.

## /digital-painting-workflow
Study Krita and similar painting applications. Analyze brush presets, brush engines, stabilizers, pressure curves, color selectors, palettes, layers, masks, blending modes, reference images, canvas rotation, tablet input, animation timeline, and workspace customization. Separate latency-sensitive canvas rendering from slower document operations.

## /raster-photo-workflow
Study GIMP and darktable-style workflows. Distinguish destructive pixel editing from non-destructive adjustment pipelines. Inspect histogram/scopes, color management, selections, masks, layers, RAW development, metadata, batch processing, previews, and export profiles. Preserve source originals and make processing reproducible.

## /timeline-editor-ux
Study Kdenlive and Shotcut-style nonlinear editors. Model tracks, clips, transitions, effects, keyframes, markers, snapping, ripple/overwrite insert, proxy media, thumbnails, waveform generation, render queues, autosave, and recovery. Specify timecode precision, zoom behavior, track locking, selection semantics, and keyboard editing.

## /audio-workstation-ux
Study Audacity and other audio editors. Inspect waveform/spectral views, track routing, clip gain, selection precision, destructive vs non-destructive processing, effects chains, meters, monitoring, noise reduction, export, and undo history. Keep audio thread work bounded and separate UI responsiveness from rendering.

## /streaming-scene-composer
Study OBS Studio scene/source composition. Analyze scenes, nested sources, transforms, filters, audio mixer, transitions, docks, hotkeys, recording/streaming states, device failures, preview/program separation, and plugin boundaries. Define safe defaults, visible recording state, and recovery from device disconnects.

## /knowledge-workspace-ux
Study Joplin, Logseq, and AppFlowy-style knowledge workspaces. Compare notebooks/pages, block editing, backlinks, graph views, databases, properties, templates, daily notes, search, attachments, sync, offline edits, conflict resolution, and export. Do not equate a graph visualization with useful knowledge retrieval.

## /whiteboard-diagram-ux
Study Excalidraw and draw.io interaction patterns: infinite canvas, selection, connectors, grouping, alignment, sticky notes, text editing, keyboard shortcuts, zoom/pan, autosave, export, collaboration cursors, and permissions. Define deterministic object selection and robust pointer/touch behavior.

## /creative-document-architecture
Design document models for complex creative tools. Define canonical document state, serialization/versioning, asset references, autosave, snapshots, undo/redo commands, migrations, recovery, import/export, and collaborative operations. Keep rendering state separate from durable document data. Make file formats inspectable and resilient.

## /creative-input-latency
Profile pointer, stylus, keyboard, audio, and timeline interactions. Set input-to-feedback budgets, frame pacing, render-thread boundaries, GPU upload strategy, caching, incremental recomputation, and graceful degradation on low-end hardware. Measure on representative devices rather than relying on desktop-only benchmarks.

## /plugin-extension-architecture
Design safe extension points for tools, brushes, effects, file formats, panels, and automation. Define capability permissions, versioned APIs, isolation, resource limits, signature/provenance policy, compatibility, discovery, and uninstall behavior. Treat third-party plugins as untrusted supply-chain inputs.

## /creative-export-pipeline
Build predictable export workflows with presets, format validation, color/audio/video profiles, metadata, transparency, resolution, batch queues, progress, cancellation, retries, and output verification. Preserve editable originals; never silently overwrite user work. Include deterministic export tests and explain lossy settings.

Deliver a workflow map, interaction/state matrix, document model, performance budgets, accessibility plan, file-format policy, and representative end-to-end tests.


## Motion in creative production tools

Timeline scrubbing, keyframe editing, selection, transform handles, node graphs, canvas zoom/pan, playback, previews, and export status need immediate and predictable feedback. Preserve user control, deterministic playback, frame-accurate scrubbing, undo/redo, and interruption semantics. Separate animation authored by the creator from transient UI transitions. Test high-DPI, large projects, reduced motion, and GPU-constrained devices.
