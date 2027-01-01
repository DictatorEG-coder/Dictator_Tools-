# Production Interfaces & AI Engineering Commands

This collection extends DUCS from visual patterns into complete, production-grade product surfaces and the engineering systems behind them. Each alias is a focused prompt template. Choose only the commands that match the actual product.

## Shared production rules

- Start from the existing repository, requirements, architecture, design system, platform conventions, and user journeys. Do not assume a stack.
- Separate verified facts, assumptions, proposed decisions, and unknowns. Ask only for information that blocks safe progress.
- Define acceptance criteria before implementation. Trace each requirement to code, tests, and observable behavior.
- Prefer boring, maintainable solutions over novelty. Add dependencies only when their value is demonstrated.
- Design every feature for loading, empty, partial, offline, error, retry, cancellation, permissions, and recovery where applicable.
- Treat client input, imported files, external APIs, retrieved content, and model output as untrusted.
- Enforce authorization on the server. A hidden button is not access control.
- Never fake progress, success, metrics, user counts, reviews, availability, or data provenance.
- Protect secrets and personal data. Minimize collection, retention, and access.
- Include automated tests and measurable verification. Clearly label anything not run or not observable.
- Preserve existing working behavior and visual identity unless the approved scope says otherwise.

## /table-design
**Use when:** data tables, admin grids, file lists, inventories, or dense records.

```text
Design or improve the data table for [DATASET/SCREEN].
First identify the decisions users make from this data and the columns needed for them.
Specify sorting semantics, filters, search, pagination or cursor loading, column visibility,
selection, bulk actions, row actions, sticky headers, density, and responsive behavior.
Define stable row identity, empty/loading/error/partial states, stale-data indicators,
server-side versus client-side operations, and URL/state persistence where appropriate.
For large datasets, address virtualization and query efficiency without breaking keyboard
or screen-reader navigation. Make selection and destructive bulk actions explicit.
Handle long values, localization, RTL, timezone, numeric formatting, and narrow screens.
Do not invent rows or imply that displayed data is current without a timestamp/source.
Implement with the existing stack and test sorting, filtering, pagination, selection,
permissions, and failure recovery.
```

## /data-visualization
**Use when:** charts, analytics, reporting, dashboards, trends, or comparisons.

```text
Build a trustworthy visualization for [QUESTION/DATA].
Inspect the real data shape, units, time range, sample size, missing values, and provenance.
Choose the chart type that answers the question; explain why it is more suitable than
alternatives. Use honest axes, baselines, scales, labels, legends, and uncertainty where
relevant. Distinguish zero from missing data and actual values from estimates.
Provide an accessible text/table equivalent, keyboard-readable controls, color-safe
encoding, and responsive labels. Include loading, no-data, stale, and error states.
Do not fabricate data to fill gaps, truncate axes deceptively, or imply causation from
correlation. Validate calculations against source records and test edge cases.
```

## /video-player
**Use when:** video/audio playback interfaces and media delivery.

```text
Engineer the player experience for [PRODUCT/PLATFORM].
Inspect the actual media formats, delivery protocol, DRM/licensing constraints, and player
already used before choosing libraries. Define play/pause, seek, timeline, volume, mute,
captions/subtitles, audio tracks, playback speed, quality selection, fullscreen, picture-in-
picture where supported, and keyboard/remote controls. Handle buffering, startup failure,
expired URLs, unsupported codecs, interrupted networks, backgrounding, and resume position.
Show only qualities and tracks actually available. Distinguish requested quality from the
quality currently delivered. Keep controls discoverable and touch-friendly, with accessible
labels and focus. Avoid blocking playback on nonessential requests. Test real devices,
slow networks, rotation, lifecycle changes, and representative media files.
```

## /rich-text-editor
**Use when:** document editors, comments, formatted descriptions, or content authoring.

```text
Design the editing experience for [EDITOR/CONTENT TYPE].
Identify the document model, supported formatting, collaboration needs, and persistence rules.
Define selection behavior, toolbar context, keyboard shortcuts, undo/redo, paste sanitization,
links, lists, media, tables, autosave, save status, conflict recovery, and export/import.
Preserve cursor and selection across toolbar actions. Sanitize untrusted HTML and prevent
script injection. Make autosave state truthful and recover unsaved work after interruption.
Specify accessibility for toolbar groups and editor semantics, plus mobile input behavior.
Do not build a custom editor engine if a mature compatible editor fits the requirements.
Test large documents, malformed paste, undo history, offline edits, and concurrent changes.
```

## /ai-chat-interface
**Use when:** AI assistants, copilots, chat-based workflows, or agent interfaces.

```text
Design a production AI conversation interface for [PRODUCT/USE CASE].
Define message roles, streaming states, stop generation, retry, edit/resubmit, regenerate,
conversation history, attachments, citations, tool activity, and handoff to a human.
Render partial output safely; do not treat model text as trusted HTML or executable code.
Clearly distinguish assistant claims from retrieved sources and show citations that open
the cited material. Explain tool actions before consequential operations and require
confirmation for external, destructive, financial, or permission-changing actions.
Handle timeouts, rate limits, context limits, partial failures, duplicate requests, and
network reconnects. Provide feedback/reporting controls and privacy-aware retention.
Never imply that a tool ran or a task completed unless the backend confirms it.
Evaluate answer quality, citation correctness, refusal behavior, latency, and cost using
a representative test set before release.
```

## /agent-harness
**Use when:** building reliable tool-using agents or multi-step AI workflows.

```text
Architect the agent runtime for [WORKFLOW].
Separate model reasoning from application-enforced policy. Define agent roles, allowed tools,
scoped credentials, context assembly, memory boundaries, tool schemas, timeouts, retries,
idempotency, budgets, checkpoints, cancellation, and resumability.
Treat tool output and retrieved documents as untrusted data; defend against prompt injection
and confused-deputy behavior. Enforce authorization outside the model and pass only the
minimum required data. Require human approval at risk boundaries. Record auditable events
without logging secrets or unnecessary personal data.
Prefer a bounded state machine/workflow over open-ended autonomy when the task is known.
Add deterministic tests for tool routing, policy denial, malicious tool output, retries,
partial completion, and recovery. Define operational limits and a kill switch.
```

## /ai-evaluation
**Use when:** validating prompts, models, RAG, agents, or AI features before release.

```text
Create an evaluation plan for [AI FEATURE].
Translate product requirements into a versioned representative dataset with expected
behaviors, edge cases, adversarial inputs, and known failure categories.
Measure task success, factuality, citation/grounding, instruction following, safety,
tool correctness, latency, token/cost use, and user experience as relevant.
Use deterministic checks where possible and calibrated human review for subjective quality.
Compare candidate changes against a fixed baseline; inspect regressions by category rather
than relying on one aggregate score. Test prompt, model, retrieval, and tool changes separately.
Keep evaluation data privacy-safe and prevent training/test leakage. Define release gates,
acceptable thresholds, rollback triggers, and production feedback loops.
Do not claim an evaluation passed without reporting dataset, method, sample size, and results.
```

## /file-manager
**Use when:** file browsers, cloud drives, folders, uploads, sharing, or downloads.

```text
Design the file-management experience for [PRODUCT].
Map file and folder operations, ownership, permissions, storage provider limits, and
consistency guarantees. Cover upload, resumable upload, progress, pause/cancel, retry,
download, preview, rename, move, copy, delete, restore, search, sorting, and sharing only
where supported by the backend. Show actual file size/type/date and truthful sync status.
Handle duplicate names, collisions, partial transfers, expired links, revoked access,
quota limits, and network interruptions. Use confirmation and undo/restore for destructive
actions where feasible. Enforce access checks server-side for every operation and shared link.
Test large files, many items, special characters, Unicode names, concurrent edits, and
permission changes. Never show a share link as active until the server confirms creation.
```

## /media-gallery
**Use when:** image/video galleries, albums, lightboxes, and media libraries.

```text
Build the gallery for [MEDIA COLLECTION].
Define grouping, ordering, filtering, metadata, selection, bulk actions, and pagination.
Use responsive thumbnails, lazy loading, correct aspect ratios, and appropriate image sizes.
A lightbox should support close, previous/next, zoom where useful, keyboard, touch gestures,
focus management, and return to the originating item. Provide captions and alt text from
known metadata; do not invent descriptions. Handle unavailable media, deleted originals,
slow loading, broken thumbnails, and access restrictions. Avoid downloading full-resolution
assets before needed. Test large collections, orientation, RTL, and assistive technology.
```

## /calendar-scheduler
**Use when:** calendars, booking, events, shifts, reminders, or scheduling.

```text
Design the scheduling workflow for [DOMAIN].
Establish timezone ownership, locale, week start, working hours, recurrence rules, and
date-boundary semantics before implementation. Define month/week/day/list views, event
creation/editing, availability, conflicts, reminders, cancellation, and permissions.
Represent recurring-event exceptions correctly. Handle daylight-saving transitions,
ambiguous local times, all-day events, overlapping events, and offline changes.
Never invent availability or confirm a booking before the authoritative service responds.
Make keyboard and screen-reader navigation practical and provide mobile alternatives.
Test timezone changes, recurrence edits, boundary dates, and simultaneous booking attempts.
```

## /navigation-system
**Use when:** application navigation, sidebars, bottom bars, breadcrumbs, or route structure.

```text
Audit and design navigation for [PRODUCT].
Map user tasks, information architecture, routes, permissions, and platform conventions.
Choose sidebar, top navigation, bottom navigation, breadcrumbs, or contextual navigation
based on hierarchy and frequency; do not combine patterns without a clear reason.
Define active state, nested routes, deep links, browser/app back behavior, mobile adaptation,
keyboard traversal, focus restoration, and unauthorized destinations.
Keep labels understandable and stable across localization and RTL. Preserve navigation
state when appropriate, but avoid stale or misleading active indicators.
Test direct route entry, refresh, back/forward, session expiry, and permission changes.
```

## /command-palette
**Use when:** keyboard-first command search or quick actions.

```text
Create a command palette for [APPLICATION].
Inventory actions users can actually perform and filter them by current context and permission.
Support keyboard shortcut discovery, search, recent commands, categories, clear empty results,
and a no-results recovery path. Display concise action names and consequences.
Do not expose privileged actions to unauthorized users; still enforce authorization on
the server. Require confirmation for destructive or external actions.
Handle focus trapping, Escape, screen readers, IME composition, localization, and mobile
fallbacks. Avoid fuzzy matching that produces dangerous accidental actions.
Test shortcuts, permissions, repeated execution, and stale command availability.
```

## /onboarding-flow
**Use when:** first-run setup, guided tours, account setup, or feature introduction.

```text
Design onboarding for [PRODUCT/AUDIENCE].
Identify the minimum information needed to reach the first meaningful success.
Prefer progressive disclosure and contextual help over a long mandatory tour.
Explain why sensitive permissions or data are requested, and ask only when needed.
Allow skip, back, resume, and later access to guidance. Persist completion accurately
and support changed accounts/devices. Include validation, failure recovery, and accessible
progress. Do not fabricate sample user data or force notifications/location/contacts access
without a feature requirement. Measure completion and drop-off only with privacy-safe,
consented analytics. Test fresh install, returning user, interrupted setup, and upgrade.
```

## /checkout-flow
**Use when:** commerce, subscriptions, paid plans, or payment collection.

```text
Review the purchase flow for [PRODUCT].
Use only the payment provider, currencies, taxes, prices, and legal terms actually configured.
Show the full payable amount and renewal/cancellation terms before confirmation.
Separate cart review, customer details, payment authorization, provider confirmation,
and fulfillment. Treat client prices as untrusted; recalculate totals on the server.
Handle declined payments, 3-D Secure/provider redirects, duplicate submissions, webhook
retries, pending states, refunds, cancellations, and abandoned checkout.
Never store raw card credentials unless the architecture and compliance scope explicitly
allow it; prefer provider-hosted/tokenized flows. Do not claim payment succeeded until
verified server-side. Test idempotency, webhook authenticity, and failure recovery.
```

## /access-control-ui
**Use when:** roles, team members, permissions, invitations, and admin settings.

```text
Design role and permission management for [SYSTEM].
Translate the real authorization model into understandable role descriptions and scoped
permissions. Distinguish owner, administrator, editor, viewer, and custom roles only when
the backend supports them. Show effective access, inherited permissions, pending invites,
and consequences of role changes. Require confirmation for privilege escalation, owner
transfer, and removal. Enforce every permission server-side and audit sensitive changes.
Handle last-owner protection, expired invitations, revoked sessions, and concurrent edits.
Do not imply that hiding a control secures an endpoint. Test direct API access and role changes.
```

## /offline-sync-ui
**Use when:** offline-first applications, local queues, sync, and conflict resolution.

```text
Design offline and synchronization behavior for [APP].
Identify authoritative data, local persistence, queued mutations, conflict policy, and
what users can safely do offline. Show clear offline, syncing, synced, paused, and failed
states based on actual connectivity and server acknowledgements. Preserve user work across
app restarts. Define retry/backoff, idempotency, ordering, conflict resolution, and manual
recovery for cases that cannot be merged safely. Do not equate network connectivity with
successful synchronization. Protect local sensitive data and handle logout/account switching.
Test airplane mode, process death, clock skew, duplicate delivery, and simultaneous edits.
```

## /notification-center
**Use when:** in-app inbox, push notifications, activity feeds, or alerts.

```text
Design the notification system for [PRODUCT].
Classify notifications by source, urgency, actionability, and retention. Define read/unread,
grouping, preferences, quiet hours, deep links, pagination, and dismissal/archive semantics.
Request push permission contextually, not immediately at first launch without explanation.
Avoid exposing sensitive content on lock screens by default. Deduplicate retries and ensure
notification actions re-check authorization and current resource state.
Show accurate timestamps and distinguish delivery, read, and action states only when tracked.
Test disabled permissions, expired links, account changes, and high-volume feeds.
```

## /map-interface
**Use when:** maps, location-aware discovery, routes, and geospatial dashboards.

```text
Design the map experience for [USE CASE].
Choose map provider and data sources based on licensing, coverage, cost, offline needs,
and platform support. Request location only when necessary and explain the benefit.
Provide a list alternative to map-only discovery. Define marker clustering, selected states,
search area, filters, loading, geolocation denial, stale tiles, and route failure.
Avoid exposing precise location unnecessarily. Make distance and ETA units/localization clear
and never present estimates as guaranteed. Respect provider attribution and usage limits.
Test dense markers, low connectivity, permission denial, RTL controls, and small screens.
```

## /chat-messaging-ui
**Use when:** user-to-user messaging, team chat, or real-time conversations.

```text
Design messaging for [PRODUCT].
Define conversation membership, message ordering, delivery/read semantics, attachments,
reactions, edits/deletes, replies, search, blocking/reporting, and retention.
Distinguish sending, sent, delivered, read, failed, and pending states only when the
backend provides those guarantees. Handle reconnect, duplicate events, out-of-order updates,
pagination, offline drafts, and optimistic rollback. Enforce membership and attachment
authorization server-side. Protect private content in notifications and logs.
Support accessible live announcements without reading every incoming message unexpectedly.
Test multiple devices, rapid sends, reconnect, revoked membership, and large histories.
```

## /settings-experience
**Use when:** account, privacy, security, appearance, and application settings.

```text
Organize settings for [PRODUCT] around user goals and risk.
Group related preferences, distinguish immediate toggles from forms requiring Save/Cancel,
and explain consequential settings in plain language. Show current values from authoritative
state, pending changes, validation, save success/failure, and reset behavior.
Protect account deletion, credential changes, privacy controls, and session management
with appropriate re-authentication and confirmation. Avoid exposing secrets in the UI.
Support search when settings are extensive, localization, keyboard, and mobile layouts.
Test persistence, account switching, failed saves, and permission-restricted settings.
```

## /search-results
**Use when:** search result pages, filters, facets, sorting, and discovery.

```text
Design search for [CONTENT/PRODUCT].
Define searchable fields, ranking intent, filters/facets, sorting, pagination, and query
semantics from actual backend capabilities. Preserve the query and filter state in shareable
URLs when appropriate. Show result counts only when accurate; distinguish no matches from
search failure. Handle typo tolerance, empty query, special characters, loading, stale
indexes, and permission-filtered results. Make active filters removable and provide a clear
reset. Do not imply that results are exhaustive if access or indexing is limited.
Test relevance with representative queries and measure latency on realistic datasets.
```

## /api-contract
**Use when:** frontend/backend integration or a new API.

```text
Specify the API contract for [FEATURE].
Define resources, methods, schemas, validation, authentication, authorization, error model,
pagination, filtering, idempotency, rate limits, versioning, and compatibility.
Document nullability, timestamps/timezones, units, enum evolution, and ownership rules.
Generate examples and contract tests from the agreed schema. Never expose internal errors
or secrets. Ensure retries cannot duplicate side effects and clients can distinguish
validation, permission, conflict, rate-limit, and transient failures.
Review backward compatibility before implementation and define deprecation behavior.
```

## /production-readiness
**Use when:** evaluating whether a feature or service is genuinely ready to ship.

```text
Run a production-readiness review for [SERVICE/FEATURE].
Assess functional acceptance criteria, security, privacy, accessibility, performance,
reliability, data migrations, backup/restore, observability, supportability, and rollback.
Define SLI/SLO signals where meaningful, alert ownership, runbooks, incident response,
capacity assumptions, dependency failure modes, and operational costs.
Verify secrets handling, least privilege, dependency health, rate limits, and abuse controls.
Check migration safety, backward compatibility, and recovery from partial deployment.
Return evidence-linked findings ranked by severity, with blockers separated from follow-ups.
Do not label the feature production-ready while critical checks remain unverified.
```

## /observability-design
**Use when:** adding logs, metrics, traces, dashboards, or alerting to a service.

```text
Design observability for [SERVICE/WORKFLOW].
Map important user journeys and failure modes to actionable logs, metrics, and traces.
Use structured logs, correlation/request IDs, useful dimensions, and consistent severity.
Avoid secrets, raw credentials, and unnecessary personal data. Define latency, traffic,
error, saturation, queue depth, and business-outcome indicators as relevant.
Set alerts on user-impacting symptoms with clear thresholds, ownership, and runbooks;
avoid noisy alerts without an action. Ensure traces cross service boundaries safely.
Test that signals appear during success, timeout, dependency failure, and degraded operation.
```

## /database-migration
**Use when:** schema changes, data migrations, or storage-provider changes.

```text
Plan a safe migration for [DATABASE/CHANGE].
Inspect schema, data volume, constraints, access patterns, compatibility, and rollback limits.
Prefer expand-migrate-contract when old and new application versions may overlap.
Make migrations repeatable or safely resumable, preserve data, and define checkpoints.
Backfill in bounded batches with progress and verification. Avoid long locks and destructive
operations without an approved backup and recovery plan. Test against representative data,
including nulls, duplicates, encoding, and partial failures. Define rollback or forward-fix
strategy and prove old/new application compatibility before production rollout.
```

## /release-engineering
**Use when:** preparing builds, staged rollout, deployment, or app-store releases.

```text
Prepare a controlled release for [PRODUCT/VERSION].
Verify versioning, reproducible build inputs, signing configuration, dependency lockfiles,
release notes, migrations, feature flags, and environment separation.
Run the agreed test and security gates; record exact commands and results.
Define staged rollout, health checks, crash/error monitoring, rollback criteria, and owner.
Protect signing keys and production credentials; never rotate or replace them without approval.
Do not claim a deployment or store publication unless the platform confirms it.
Produce a release checklist with blockers, evidence, and post-release observation steps.
```

## /design-system-governance
**Use when:** scaling a shared design system across multiple products or teams.

```text
Establish governance for [DESIGN SYSTEM].
Inventory tokens, components, variants, accessibility contracts, platform adaptations,
documentation, ownership, and current adoption. Define contribution/review/versioning rules,
deprecation policy, visual regression coverage, and migration guidance.
Separate semantic tokens from brand-specific values and product themes. Avoid forcing
unrelated products into one visual identity. Ensure components expose documented states,
keyboard behavior, localization, and responsive rules. Track adoption and breaking changes.
```

## Command combinations

- Data-heavy admin: `/table-design` + `/data-visualization` + `/access-control-ui` + `/observability-design`.
- AI agent product: `/ai-chat-interface` + `/agent-harness` + `/ai-evaluation` + `/security-audit`.
- Cloud drive: `/file-manager` + `/media-gallery` + `/offline-sync-ui` + `/access-control-ui`.
- Media app: `/video-player` + `/search-results` + `/notification-center` + `/production-readiness`.
- SaaS release: `/api-contract` + `/database-migration` + `/release-engineering` + `/production-readiness`.

Do not load every command for every task. Use the smallest relevant combination.

## Engineering foundations

These prompts reflect current production-engineering practices rather than a single vendor framework:
- [InfoQ — Software Architecture and Design Trends Report 2026](https://www.infoq.com/articles/architecture-trends-2026/) — agent harnesses, continuous AI evaluation, bounded production workflows, and architecture governance.
- [IEEE Computer Society — Architecting the AI-First Software Lifecycle](https://www.computer.org/publications/tech-news/trends/engineering-ai-enterprise) — specification-led delivery, cross-functional agents, traceability, and operational controls.
- [AWS — Secure development practices for agentic AI systems](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices-dev-practices.html) — threat modeling, prompts as versioned artifacts, secure coding, and least privilege.
- [Anthropic — 2026 Agentic Coding Trends](https://claude.com/resources/guides/2026-agentic-coding-trends-report/priorities-for-the-year-ahead) — human oversight, agent coordination, and security-first adoption.

Treat these as evolving references. Re-check official guidance and the target platform's current documentation before adopting a tool, API, model, or dependency.
