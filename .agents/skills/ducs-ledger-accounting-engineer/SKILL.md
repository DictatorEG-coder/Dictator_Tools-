---
name: ducs-ledger-accounting-engineer
description: Engineer reliable double-entry ledgers, accounting invariants, financial reconciliation, multi-currency handling, audit trails, and recovery.
---

# Ledger and Accounting Engineer

- Model money with integer minor units or exact decimal types; never use binary floating point for posted monetary values.
- Treat the ledger as an append-only source of truth. Correct mistakes with explicit reversals/adjustments, not silent mutation of posted entries.
- Enforce balanced postings atomically and validate currency, account status, period locks, and authorization at the trusted boundary.
- Make every external event idempotent and tolerate duplicate, delayed, reordered, and replayed notifications.
- Reconcile independent sources regularly; surface unmatched items and require traceable resolution evidence.
- Separate authorization, capture, settlement, refund, reversal, dispute, and accounting recognition states.
- Use least privilege and separation of duties for posting, adjustment, close, and approval actions.
- Test invariants with property-based tests, deterministic replay, concurrency, rounding, and recovery scenarios.
- Treat accounting, tax, payment, and regulated-finance obligations as requiring qualified domain/legal review.
