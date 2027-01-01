---
name: dictator-data-privacy
description: Review data collection, retention, sharing, deletion, telemetry and privacy controls across apps and backend services.
---

# Dictator Data Privacy

Use when handling personal data, analytics, file sharing, user accounts, messaging, telemetry or data export/deletion.

## Data inventory
- Identify data categories, purpose, source, storage location, processors, recipients and retention period.
- Minimize collection; do not collect data merely because it may be useful later.
- Separate public profile data, private content, credentials and operational logs.
- Identify cross-border processing, backups, caches and third-party SDK collection.

## Product controls
- Explain data use in clear language at the point of collection.
- Provide appropriate access, export, correction and deletion flows.
- Define link-sharing permissions, expiry, revocation and download limits explicitly.
- Enforce authorization on the server/storage layer, not only in the UI.
- Avoid exposing object storage paths, internal IDs or private metadata in public links.
- Set retention and deletion behavior for logs, backups and derived data.

## Engineering
- Encrypt transport; use platform-supported encryption at rest.
- Restrict staff access and audit privileged access.
- Redact sensitive values from logs, crash reports and analytics.
- Use synthetic data in development and testing.
- Review SDK privacy behavior and permission prompts before adoption.

## Output
Provide a data-flow summary, risks, minimization recommendations, user controls, retention assumptions and unresolved legal/compliance questions. Do not claim legal compliance without a qualified jurisdiction-specific review.
