# Loqta Main — Project Overlay (Draft)

**Status:** Draft project profile; requires project-owner confirmation before it is used to configure a repository.
**Product:** Egypt-first surplus-food discovery and marketplace.

## Purpose and users
Help customers discover nearby surplus-food offers from participating restaurants, cafés, dessert businesses, home kitchens and food trucks. The platform supports discovery and transactions; food preparation, quality, safety and fulfilment remain the supplier's responsibility under the applicable operating terms.

Primary user groups:
- Customers: discover offers, place and track orders, receive relevant notifications, and contact support.
- Suppliers: onboard, manage their profile and offers, confirm availability and fulfil orders.
- Ambassadors: support supplier and customer acquisition within approved program rules.
- Operations/support: review onboarding, handle incidents and monitor service quality.
- Administrators: manage platform configuration and access under least-privilege controls.

## Initial market boundary
- Country: Egypt.
- Exact pilot zones are maintained in the Loqta project's own approved configuration, not in this shared public template repository.
- Do not infer authorization for geographic expansion from this profile.

## Core user journeys to validate
1. Customer location permission and nearby-offer discovery, including a useful fallback when location is denied.
2. Browse/search and offer detail: supplier identity, contents, quantity, price, pickup window, restrictions and availability.
3. Order placement, payment/confirmation state, cancellation/refund handling and support escalation.
4. Supplier onboarding, verification, subscription state, offer creation/editing, stock depletion and order fulfilment.
5. Optional dine-in reservation flow only where explicitly enabled for an eligible offer, with a fixed time, online payment and clearly disclosed non-refundable terms before confirmation. This is a target journey, not evidence that the payment flow is implemented.
6. Notifications for relevant offers, new suppliers and category additions, with preference and opt-out controls.
7. Loyalty balance, accrual and redemption with a transparent, auditable points ledger and clear minimum-redemption rules.
8. Ambassador attribution and commission reporting, with auditable eligibility and replacement rules.
9. Admin/support review, dispute handling and traceable changes.

## Project-specific controls
- Keep customer, supplier, ambassador and administrator permissions separate.
- Do not expose customer personal data or supplier commercial data beyond the minimum needed for a journey.
- Treat food safety, allergen information, supplier representations and fulfilment quality as supplier-owned obligations; provide clear disclosures and escalation paths.
- Offer availability windows, supplier subscriptions, commission rates, loyalty accrual/redemption values and eligibility rules must live in reviewed project configuration, not shared workflow code.
- Payment, reservation and commission states must be explicit and reconcilable; never infer a successful transaction from a UI state alone.
- No real-money or external payment action from test workflows. Use test/sandbox integrations until the required legal, financial and provider controls are verified.
- Keep secrets in approved secret storage; never commit credentials, customer records or live transaction exports.
- Keep geography, commercial terms, commission rates and policy values in reviewed configuration rather than embedding them in shared workflow code.

## Evidence and acceptance
Each journey should have:
- A named role and starting state.
- Preconditions, test data classification and expected outcome.
- Positive, negative, boundary and accessibility/responsive cases.
- Evidence tied to a commit/build and environment.
- Explicit result: PASS, FAIL, BLOCKED, NOT_RUN or UNAVAILABLE.

## Suggested outcome measures
Track only where reliable instrumentation exists:
- Offer discovery-to-order conversion.
- Offer view-to-purchase time.
- Order completion and cancellation rates.
- Supplier activation and offer availability.
- Repeat customer activity and notification opt-in/disable rates.
- Support contacts, disputes and time to resolution.
- Supplier retention and verified acquisition cost.

## Overlay boundary
This file is Loqta-specific. Do not copy its roles, geography, food-safety assumptions, marketplace states or commercial configuration into San3a or CFO Insights. The shared governance core must remain product-neutral.
