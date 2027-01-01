# Document Editing and Content Format Engineering

Inspect target hardware, protocols, providers, data formats, and constraints before implementation. Use standards and maintained platform APIs; record exact versions and licensing boundaries.

## /document-model-and-schema-architecture

**Goal:** Document model and schema architecture.

Structured document trees, schemas, node semantics, versioning, and migrations.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /rich-text-editor-engineering

**Goal:** Rich-text editor engineering.

Selection, composition, input rules, decorations, plugins, and accessible editing.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /collaborative-editor-and-crdt-integration

**Goal:** Collaborative editor and CRDT integration.

Shared state, awareness, offline edits, conflict handling, and persistence.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /document-import-and-format-interoperability

**Goal:** Document import and format interoperability.

DOCX/ODT/HTML/Markdown conversion, fidelity, metadata, and lossy transformation reporting.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /pdf-generation-and-rendering-engineering

**Goal:** PDF generation and rendering engineering.

Pagination, fonts, embedded assets, selectable text, accessibility, and deterministic output.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /document-export-and-print-layout

**Goal:** Document export and print layout.

Page boxes, headers/footers, pagination, print CSS, and output validation.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /document-version-history-and-diff

**Goal:** Document version history and diff.

Snapshots, operation logs, semantic diffs, restore, and retention.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /document-annotations-and-comments

**Goal:** Document annotations and comments.

Anchored comments, threads, mentions, resolution, and stale-anchor recovery.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /document-search-and-semantic-indexing

**Goal:** Document search and semantic indexing.

Text extraction, metadata, indexing, citations, and access-aware retrieval.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /document-permissions-and-sharing

**Goal:** Document permissions and sharing.

Ownership, link scopes, expiry, revocation, download controls, and audit.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /document-accessibility-and-structure

**Goal:** Document accessibility and structure.

Heading hierarchy, reading order, tagged PDF, alt text, tables, and keyboard support.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /document-asset-and-font-management

**Goal:** Document asset and font management.

Font embedding, image transforms, color profiles, licensing, and missing-asset handling.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## /document-performance-and-large-file-reliability

**Goal:** Document performance and large-file reliability.

Virtualization, incremental parsing, autosave, crash recovery, and large document budgets.

**Required workflow:** define acceptance criteria; map data, trust, lifecycle, and failure boundaries; compare viable options; implement incrementally; add automated and representative integration tests; verify privacy, accessibility, performance, recovery, and portability; report evidence and untested assumptions.

## Shared quality gates

- Preserve data integrity and user control across failure, migration, and recovery.
- Apply least privilege, secure defaults, and privacy minimization.
- Test realistic devices, networks, formats, and lifecycle events—not only happy paths.
- Keep provider terms, data licenses, and runtime dependencies explicit.
- Require approval for destructive, production, or externally visible operations.
