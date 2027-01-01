# Productivity and Knowledge Workspace Engineering

Design productivity software around real work outcomes and durable user data. Avoid turning every screen into a dashboard. Prioritize information architecture, fast capture, retrieval, keyboard navigation, offline resilience, and trustworthy sync.

## /productivity-workflow-research
Study actual task managers, note systems, calendars, project trackers, and office suites. Map the user journey from capture to organization, planning, execution, review, sharing, and export. Distinguish core workflows from optional features and identify interruption points.

## /knowledge-base-architecture
Design a knowledge base with pages, blocks, links, tags, metadata, attachments, search, backlinks, and optional graph views. Define canonical IDs, link integrity, versioning, import/export, and retention. Make search and navigation useful without requiring graph exploration.

## /block-editor-engineering
Specify a structured block editor with stable block identity, selection, keyboard navigation, nested content, drag/drop, paste normalization, slash commands, tables, embeds, undo/redo, and accessible editing semantics. Define serialization and schema migrations before implementing UI interactions.

## /offline-sync-conflict-design
Design offline-first editing with local durable writes, operation identity, sync cursors, retries, conflict detection, merge rules, tombstones, account switching, and recovery. Explain which data types can merge automatically and which require user resolution. Never silently discard edits.

## /task-and-project-management-ux
Design tasks, projects, milestones, dependencies, labels, priorities, assignees, recurring schedules, filters, and views. Keep status transitions explicit, keyboard-accessible, and consistent across list, board, calendar, and timeline views. Avoid decorative metrics that do not support decisions.

## /calendar-scheduling-architecture
Model time zones, all-day events, recurrence rules, exceptions, invitations, availability, reminders, and daylight-saving transitions. Keep stored instants and local wall-clock intent distinct. Test edge cases around DST, travel, recurring edits, and notification delivery.

## /document-collaboration
Design sharing and collaboration with explicit roles, link scopes, invitations, presence, comments, version history, conflict handling, and revocation. Enforce authorization on the server for every document and attachment. Make ownership and external access visible to users.

## /universal-search-experience
Design cross-workspace search with filters, ranking, snippets, keyboard navigation, recent queries, typo tolerance, multilingual tokenization, permissions, and freshness. Ensure deleted or inaccessible content cannot leak through indexes or cached suggestions.

## /import-export-portability
Provide durable import/export paths for notes, documents, tasks, attachments, and metadata. Define supported formats, loss warnings, stable IDs, batch progress, cancellation, duplicate handling, and round-trip tests. Do not lock user data into a proprietary format without an exit path.

## /productivity-accessibility
Audit keyboard-only workflows, screen-reader structure, focus restoration, shortcuts discoverability, reduced motion, contrast, zoom, touch targets, and cognitive load. Ensure complex editors and drag/drop features have equivalent accessible alternatives.

Deliver workflow maps, entity model, permission matrix, offline/sync semantics, import/export contract, usability acceptance criteria, and recovery tests.
