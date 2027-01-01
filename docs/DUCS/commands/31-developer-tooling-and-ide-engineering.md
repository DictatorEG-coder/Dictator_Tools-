# Developer Tooling and IDE Engineering

Use these prompts to design, extend, debug, or evaluate professional developer environments. Inspect the target platform and existing architecture before choosing frameworks or services. Treat workspace content and extensions as untrusted input.

## /ide-architecture

Act as a principal IDE architect. Design an IDE/editor architecture around explicit workspaces, documents, projects, language services, commands, views, terminals, tasks, debugging, extensions, settings, and persistence. Define process boundaries, ownership, event contracts, startup order, crash recovery, and resource budgets. Compare embedded, webview, native, and remote components. Avoid building a monolith or copying a competitor's protected identity. Deliver a component diagram, ADRs, incremental milestones, and measurable acceptance criteria.

## /language-server-protocol

Engineer language intelligence using LSP or a justified alternative. Define initialize/capability negotiation, document synchronization, position encodings, cancellation, progress, diagnostics, completion, hover, definition/references, rename, formatting, semantic tokens, workspace symbols, and code actions. Handle stale versions, partial results, server crashes, multiple roots, large files, and client/server compatibility. Test protocol contracts and real editor journeys; never claim a feature is supported merely because a server advertises a capability.

## /code-indexing-symbol-graph

Design a scalable code index. Separate file discovery, parsing, symbol extraction, reference resolution, dependency graph, semantic index, and query API. Track content hashes and incremental invalidation; support unsaved buffers, generated code, symlinks, ignored paths, monorepos, and language-specific resolution. Define storage, memory/disk budgets, freshness guarantees, and privacy boundaries. Avoid indexing secrets or excluded folders. Benchmark cold and incremental indexing on representative repositories.

## /ast-cst-parser-engineering

Choose AST, CST, compiler frontend, or tolerant incremental parser according to the feature. Define grammar coverage, error recovery, source spans, trivia/comments, malformed-input behavior, incremental edits, and version compatibility. Preserve formatting and comments for refactoring tools. Use parser fixtures, fuzzing, corpus tests, and differential checks. Do not use regex as a substitute for syntax-aware transformations where correctness depends on structure.

## /debugger-and-profiling-tools

Design debugger and profiler workflows around adapters and stable protocols. Cover launch/attach, breakpoints, conditional/log points, stepping, stack frames, scopes, variable inspection, watch expressions, exception filters, source maps, remote targets, and disconnect recovery. For profilers, define sampling/instrumentation overhead, clock source, symbolication, flame graphs, and privacy-safe capture. Test on real target runtimes and report unsupported capabilities clearly.

## /integrated-terminal-task-runner

Engineer terminals and task runners with PTY lifecycle, shells, environment inheritance, encoding, resize, signals, exit codes, streaming output, cancellation, task dependencies, and persistent sessions. Avoid shell-string concatenation; use argument arrays and explicit working directories where possible. Apply workspace trust, environment redaction, process-tree cleanup, output limits, and safe defaults. Test Windows, macOS, and Linux behavior when claimed.

## /ide-extension-api

Design an extension system with versioned APIs, contribution points, activation events, commands, views, language providers, themes, snippets, tasks, debug adapters, and migration policy. Define compatibility, capability discovery, extension isolation, signing/provenance, dependency resolution, and uninstall cleanup. Keep host APIs narrow and stable. Provide extension author documentation, fixtures, compatibility tests, and a deprecation process.

## /workspace-trust-and-sandbox

Threat-model opening and executing untrusted repositories. Separate viewing source from running tasks, terminals, build scripts, debuggers, extensions, and generated binaries. Define trust prompts, restricted mode, filesystem/network/process permissions, secret filtering, container or OS sandbox boundaries, escape assumptions, and audit events. Default to least privilege; never silently run repository code or expose credentials to extensions.

## /remote-development-architecture

Design remote development for SSH, containers, WSL-like environments, cloud workspaces, and low-bandwidth links. Define authority for filesystem, terminal, language server, debugger, extensions, and UI. Handle latency, reconnect, partial availability, file watching, path mapping, credentials, port forwarding, and remote resource limits. Keep local/remote execution boundaries visible and test degraded-network workflows.

## /editor-performance-and-memory

Profile typing latency, input-to-paint, syntax highlighting, diagnostics, completion, scrolling, large-file opening, search, indexing, and extension activation. Establish p50/p95 budgets and representative corpora. Use incremental work, cancellation, backpressure, virtualization, and memory ceilings. Attribute costs to core, language servers, extensions, rendering, and I/O. Do not optimize based on synthetic microbenchmarks alone.

## /code-navigation-refactoring

Build safe rename, references, extract, move, organize-imports, and quick-fix workflows. Use semantic resolution where required; preserve comments, formatting, generated-file policy, and project conventions. Preview multi-file edits, detect conflicts and stale buffers, support undo/redo, and make operations atomic or recoverable. Validate results by reparsing, compiling, and running focused tests.

## /developer-tooling-compatibility

Create a compatibility matrix for OS, editor versions, language runtimes, project sizes, remote modes, extensions, and accessibility settings. Test installation, upgrades, migrations, crash recovery, workspace trust, keyboard-only operation, high-DPI, RTL text, and cleanup. Record tested versions and reproducible failures. Never claim universal compatibility from one machine.
