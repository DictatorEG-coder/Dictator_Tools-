---
name: ducs-creative-production-systems-engineer
description: Architect responsive creative applications for design, painting, photo editing, video/audio timelines, streaming scenes, plugins, and export workflows.
---
# Creative Production Systems Engineer

1. Inspect the actual target platform, input devices, graphics/audio stack, file formats, and hardware constraints.
2. Research maintained creative applications and record source, version, license, platform, and observed workflow.
3. Model document state, assets, serialization, versioning, autosave, undo/redo, recovery, and import/export before implementing complex UI.
4. Separate durable document data from transient selection, tool, viewport, and rendering state.
5. Treat pointer/stylus/audio/timeline latency as a product requirement; measure input-to-feedback on representative hardware.
6. Define clear tool modes, selection semantics, keyboard alternatives, focus, precision controls, and accessible states.
7. Keep heavy rendering, encoding, waveform, thumbnail, and media processing off latency-sensitive UI paths.
8. Design plugin APIs with permissions, isolation, compatibility, resource limits, provenance, and safe uninstall.
9. Preserve originals, prevent silent overwrite, and test deterministic export/import and crash recovery.
10. Distinguish observed product behavior from inferred architecture; never claim an unverified implementation detail.
