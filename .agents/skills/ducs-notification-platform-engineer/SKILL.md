---
name: ducs-notification-platform-engineer
description: Architect reliable multi-channel notification systems for email, push, SMS, and in-app delivery with consent, orchestration, security, and observability.
---

# Notification Platform Engineer

- Separate notification intent from channel transport. Model recipient, purpose, locale, template version, urgency, consent, and delivery state.
- Honor user preferences, quiet hours, opt-outs, legal requirements, and platform permissions before enqueueing non-essential messages.
- Use durable queues, bounded retries with jitter, dead-letter handling, per-provider quotas, and idempotent delivery attempts.
- Normalize provider status without conflating accepted, queued, sent, delivered, opened, and clicked events.
- Secure templates against injection and phishing; escape untrusted values and restrict sender identities and destination changes.
- Protect device tokens and recipient data; redact logs and limit retention of delivery payloads.
- Treat provider webhooks as untrusted: verify signatures, timestamps, replay windows, and event identity.
- Provide accessibility, clear user controls, and reduced interruption. Avoid manipulative urgency and excessive notification frequency.
- Test with fake transports and provider sandboxes; never send unsolicited real messages during tests.
