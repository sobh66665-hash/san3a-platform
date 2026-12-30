# San3a — Project Overlay (Draft)

**Status:** Draft project profile; requires project-owner confirmation before it is used as a reusable repository configuration.
**Product:** Marketplace connecting customers with technicians and service providers for two approved service families: real-estate finishing and appliance repair/maintenance.

## Purpose and users
Connect customers who need real-estate finishing or appliance repair/maintenance with suitable technicians, service providers and contractors. The platform facilitates discovery, requests, communication and traceability; the actual service provider remains responsible for professional execution and workmanship under the applicable terms. Keep the two approved service families distinct: finishing requests may require property details, scope, measurements, materials and quotations; appliance repair may require appliance type, fault description, diagnosis and parts estimates. Do not force them into one generic form or infer that both share the same pricing or booking model.

Primary user groups:
- Customers: describe a job, review suitable providers, submit a request and track the response.
- Technicians/service providers: maintain a profile, verification status, availability and request handling.
- Contractors: manage larger or coordinated service requests within their approved account scope.
- Operations/support: review onboarding, resolve service issues and monitor platform quality.
- Administrators: manage platform configuration and access under least-privilege controls.

## Core user journeys to validate
1. First visit and service discovery, with two clearly distinguishable service families—real-estate finishing and appliance repair/maintenance—and a route to the correct category-specific request path.
2. Customer request creation with enough detail to classify the job, identify missing information and avoid unsafe assumptions.
3. Provider onboarding, identity/contact verification, profile completion and availability.
4. Provider response, customer communication, request status and completion evidence.
5. Contractor account access and subscription-gated features, where currently implemented and approved.
6. Category-specific pricing and payment/fee state visibility: finishing requests should show the approved quotation/estimate and scope basis; appliance repair should show the approved diagnostic/service-call and parts estimate where applicable. Disclose all fees before confirmation. Reconcile payment state where payment functionality exists; do not infer successful payment from UI alone.
7. Support, complaint, cancellation and dispute handling.
8. Administration, role boundaries, auditability and safe handling of identity/contact documents.

## Project-specific controls
- Keep customer, technician, contractor, support and administrator permissions separate.
- Verify identity/contact status through approved methods; do not treat a profile claim as verified evidence.
- Treat uploaded identity and criminal-record documents as restricted personal data; minimize collection, tightly restrict access and define retention/deletion controls.
- Clearly distinguish platform-intermediary responsibilities from the provider's responsibility for service quality and execution.
- Do not authorize production, database/schema, Auth/RLS, identity-document, payment or permission changes from an ordinary workflow task.
- Use synthetic test records. Never place personal documents, customer data, credentials or live payment records in Git.
- Keep subscription values, fees, eligibility rules and local legal terms in reviewed project configuration, not shared workflow code.

## Evidence and acceptance
Each journey should have:
- A named role, starting state and required permissions.
- Preconditions, test data classification and expected outcome.
- Positive, negative, boundary and accessibility/responsive cases.
- Evidence tied to a commit/build and environment.
- Explicit result: PASS, FAIL, BLOCKED, NOT_RUN or UNAVAILABLE.

## Suggested outcome measures
Track only where reliable instrumentation exists:
- Customer request completion and clarification rate.
- Time from request to first suitable provider response.
- Provider onboarding and verification completion.
- Request acceptance, completion and cancellation rates.
- Repeat customer/provider activity.
- Complaints, disputes and time to resolution.
- Support workload and verified service-quality signals.

## Overlay boundary
This file is San3a-specific. Do not copy its service-provider roles, verification requirements, job categories, commercial configuration or property-service assumptions into Loqta or CFO Insights. The shared governance core must remain product-neutral.
