# Ledger, Accounting, and Financial Reconciliation Engineering

These prompts address specialized engineering domains where correctness, auditability, safety, and lifecycle controls matter. Identify the applicable jurisdiction, operating environment, and qualified domain owners before implementation.

## /double-entry-ledger-domain-modeling

**Goal:** Double-entry ledger domain modeling.

Accounts, journal entries, debit/credit invariants, immutable postings, and account lifecycle.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /ledger-posting-and-transaction-state-machines

**Goal:** Ledger posting and transaction state machines.

Pending, authorized, posted, reversed, settled, and rejected transitions.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /ledger-idempotency-and-duplicate-prevention

**Goal:** Ledger idempotency and duplicate prevention.

Stable idempotency keys, uniqueness constraints, retries, and exactly-once illusions.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /ledger-balancing-and-invariant-enforcement

**Goal:** Ledger balancing and invariant enforcement.

Balanced entries, currency precision, atomic posting, and invariant validation.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /financial-reconciliation-and-break-management

**Goal:** Financial reconciliation and break management.

Source matching, tolerances, unmatched items, investigation queues, and resolution evidence.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /multi-currency-and-fx-accounting

**Goal:** Multi-currency and FX accounting.

Currency precision, rate sources, valuation time, realized/unrealized FX, and rounding.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /financial-period-close-and-audit-trails

**Goal:** Financial period close and audit trails.

Period locks, adjustments, immutable history, approvals, and audit evidence.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /financial-webhook-and-provider-state-sync

**Goal:** Financial webhook and provider state sync.

Signature validation, event ordering, replay, idempotent state sync, and reconciliation.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /accounting-chart-of-accounts-and-reporting

**Goal:** Accounting chart of accounts and reporting.

Account taxonomy, trial balance, journal reports, and dimensional accounting.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /financial-refund-reversal-and-chargeback-modeling

**Goal:** Financial refund, reversal, and chargeback modeling.

Compensating entries, partial refunds, disputes, and traceable references.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /financial-data-integrity-and-access-controls

**Goal:** Financial data integrity and access controls.

Separation of duties, least privilege, approvals, tamper evidence, and sensitive-data scope.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /financial-ledger-backup-and-recovery

**Goal:** Financial ledger backup and recovery.

Point-in-time recovery, replay, integrity checks, and disaster recovery evidence.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## /financial-reconciliation-testing-and-property-checks

**Goal:** Financial reconciliation testing and property checks.

Property-based tests, invariant checks, deterministic replay, and independent reconciliation.

**Required workflow:** establish scope and authority; map actors, state, data, and failure modes; define invariants and measurable acceptance criteria; implement with least privilege and reversible changes; add automated and domain-representative tests; review accessibility, security, auditability, and recovery; report only verified evidence.

## Shared quality gates

- Preserve authoritative records and traceable history; never silently rewrite consequential state.
- Use deterministic identifiers, idempotency, explicit state machines, and recovery procedures.
- Require domain-expert review for financial, educational fairness, or physical-process safety decisions.
- Separate simulation/test environments from live systems and require explicit authorization for production changes.
