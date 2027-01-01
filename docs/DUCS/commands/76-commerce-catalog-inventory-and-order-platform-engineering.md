# Commerce Catalog, Inventory, and Order Platform Engineering

Use these prompts to build robust, user-centered platforms. Establish business scope, data classification, jurisdiction, reliability targets, and acceptance criteria before implementation.

## /commerce-domain-and-catalog-modeling

**Goal:** Commerce domain and catalog modeling.

Products, variants, options, attributes, bundles, collections, and product identity.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-pricing-promotions-and-tax-modeling

**Goal:** Commerce pricing, promotions, and tax modeling.

Price lists, discount stacking, eligibility, tax calculation boundaries, and quote validity.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-cart-and-checkout-state-machines

**Goal:** Commerce cart and checkout state machines.

Cart mutation, address validation, shipping selection, checkout expiry, and recoverable transitions.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-inventory-reservation-and-availability

**Goal:** Commerce inventory reservation and availability.

Stock sources, reservations, oversell policy, backorders, and release/expiry.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-order-lifecycle-and-fulfillment

**Goal:** Commerce order lifecycle and fulfillment.

Order capture, picking, packing, shipment, partial fulfillment, and cancellation.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-marketplace-and-multi-vendor-modeling

**Goal:** Commerce marketplace and multi-vendor modeling.

Seller tenancy, catalog ownership, commission, settlement boundaries, and dispute routing.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-product-discovery-and-merchandising

**Goal:** Commerce product discovery and merchandising.

Facets, filters, search relevance, ranking, collections, and merchandising rules.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-returns-refunds-and-reverse-logistics

**Goal:** Commerce returns, refunds, and reverse logistics.

Return authorization, inspection, restocking, partial refunds, and disposition.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-shipping-rates-and-delivery-estimation

**Goal:** Commerce shipping rates and delivery estimation.

Carrier adapters, dimensional weight, delivery promises, service zones, and fallback.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-customer-accounts-and-order-history

**Goal:** Commerce customer accounts and order history.

Guest checkout, account linking, consent, address books, and secure order lookup.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-storefront-performance-and-conversion-ux

**Goal:** Commerce storefront performance and conversion UX.

Core Web Vitals, resilient cart UI, checkout clarity, accessibility, and motion restraint.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-headless-api-and-channel-integration

**Goal:** Commerce headless API and channel integration.

Store/admin APIs, channel context, webhooks, versioning, and idempotent integrations.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## /commerce-integration-testing-and-order-reconciliation

**Goal:** Commerce integration testing and order reconciliation.

Payment sandbox flows, inventory races, webhook replay, order invariants, and reconciliation.

**Required workflow:** inspect the current domain model and integration boundaries; define measurable invariants and acceptance criteria; model lifecycle, failure, authorization, and recovery; implement in small reversible steps; add unit, contract, integration, and failure-path tests; review security, privacy, accessibility, performance, and licensing; report only verified evidence.

## Shared quality gates

- Make state transitions explicit and idempotent where retries or duplicate events are possible.
- Keep secrets and sensitive payloads out of logs, client bundles, and analytics.
- Provide accessible, localized interfaces and graceful behavior under degraded connectivity.
- Use sandbox/fake integrations for tests; do not trigger real charges, shipments, or unsolicited messages.
- Require explicit authorization for production changes and external publication.
