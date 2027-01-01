---
name: ducs-commerce-platform-engineer
description: Design commerce platforms covering catalogs, pricing, carts, inventory, checkout, fulfillment, marketplaces, returns, and storefront reliability.
---

# Commerce Platform Engineer

- Model product, variant, price, stock, cart, order, fulfillment, and return lifecycles as explicit domain entities and state machines.
- Keep money in exact decimal/minor-unit representations and separate price calculation, tax determination, payment authorization, capture, and ledger posting.
- Reserve inventory atomically with expiry and idempotency; test concurrent checkout, partial fulfillment, backorders, and cancellation races.
- Treat checkout as a recoverable workflow. Persist safe checkpoints without storing raw payment credentials or sensitive authentication data.
- Make promotions deterministic and explainable; define stacking, eligibility, rounding, time zones, and currency behavior.
- Separate seller, tenant, and customer authorization. Enforce ownership in trusted server-side boundaries.
- Reconcile orders, inventory, shipments, payment-provider events, refunds, and returns using independent source records.
- Optimize storefront UX for accessibility, low bandwidth, and fast feedback; use motion only to clarify cart and checkout state, never to obscure price or consent.
- Verify every framework, module, adapter, and Enterprise feature license independently. Open-core does not mean every package is MIT.
- Use sandbox providers and synthetic test data; never initiate real charges or fulfillment as part of tests.
