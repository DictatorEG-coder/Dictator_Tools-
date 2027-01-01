# Commerce, Checkout, Orders, and Subscription Engineering

Inspect data ownership, user expectations, platform lifecycle, threat model, and failure behavior before choosing an implementation. Make state transitions explicit and observable.

## /commerce-domain-and-order-lifecycle

**Goal:** Commerce domain and order lifecycle.

Catalog, cart, checkout, payment intent, fulfillment, cancellation, and refund states.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /checkout-session-and-cart-integrity

**Goal:** Checkout session and cart integrity.

Price snapshots, inventory reservations, expiry, concurrency, and tamper resistance.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /payment-provider-integration-and-webhooks

**Goal:** Payment provider integration and webhooks.

Hosted/tokenized payment flows, provider state, signature verification, and idempotency.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /subscription-lifecycle-and-entitlements

**Goal:** Subscription lifecycle and entitlements.

Trials, renewals, grace periods, cancellation, proration, and access grants.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /tax-shipping-and-regional-commerce-rules

**Goal:** Tax, shipping, and regional commerce rules.

Jurisdiction configuration, address validation, delivery constraints, and auditability.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /inventory-reservation-and-stock-consistency

**Goal:** Inventory reservation and stock consistency.

Atomic reservations, oversell prevention, expiry, backorders, and reconciliation.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /order-fulfillment-and-status-orchestration

**Goal:** Order fulfillment and status orchestration.

State machines, warehouse integration, shipment events, and exception handling.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /refunds-disputes-and-chargeback-workflows

**Goal:** Refunds, disputes, and chargeback workflows.

Partial refunds, evidence, dispute deadlines, idempotent state changes, and audit.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /pricing-discounts-and-promotion-engineering

**Goal:** Pricing, discounts, and promotion engineering.

Price rules, stacking, eligibility, rounding, abuse prevention, and explainability.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /commerce-fraud-signals-and-risk-controls

**Goal:** Commerce fraud signals and risk controls.

Risk scoring boundaries, velocity limits, step-up checks, and false-positive handling.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /commerce-privacy-and-payment-data-minimization

**Goal:** Commerce privacy and payment data minimization.

Tokenization, PCI scope reduction, retention, access control, and data minimization.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /commerce-reconciliation-and-financial-ledgers

**Goal:** Commerce reconciliation and financial ledgers.

Provider settlement, immutable entries, refunds, fees, and discrepancy investigation.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## /commerce-accessibility-and-checkout-conversion

**Goal:** Commerce accessibility and checkout conversion.

Accessible forms, error recovery, trust signals, localization, and ethical conversion UX.

**Required workflow:** define measurable acceptance criteria; model states and failure boundaries; compare viable designs; implement incrementally; add deterministic tests and realistic integration scenarios; verify privacy, accessibility, security, recovery, and cost; report evidence and remaining uncertainty.

## Shared quality gates

- Preserve user trust, data integrity, and clear status under partial failure.
- Use idempotency, explicit state machines, and auditable transitions where work can be retried.
- Apply least privilege, consent, retention limits, and privacy minimization.
- Test duplicate events, outages, cancellation, retries, recovery, and platform lifecycle changes.
- Require explicit approval for production changes, financial side effects, destructive actions, and public releases.
