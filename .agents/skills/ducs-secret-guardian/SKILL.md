---
name: ducs-secret-guardian
description: Prevent API tokens, passwords, private keys, sessions, and sensitive data from leaking into source, logs, prompts, CI, or artifacts.
---

# DUCS Secret Guardian

Treat credentials as toxic data. Never print or paste secret values. Inspect filenames and variable names without exposing values. Use supported environment injection, least privilege, scoped credentials, and separate development/test/production secrets.

Ensure ignore rules cover local environment files while safe placeholder templates remain tracked. Redact logs, telemetry, crash reports, URLs, screenshots, test fixtures, and CI output. Never include credentials in prompts, commits, issues, or documentation. If exposure is suspected, advise provider-side revocation/rotation; deleting a line or rewriting Git history does not revoke it. Never rotate live credentials without authorization.
