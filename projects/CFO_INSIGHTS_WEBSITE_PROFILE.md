# CFO Insights Website — Project Overlay (Draft)

**Status:** Draft project profile; requires project-owner confirmation before it is used to configure a repository.
**Product:** CFO Insights Website.

## Purpose and current scope
Provide a clear website experience that helps users navigate CFO Insights content and understand the available website journeys. The current work scope is limited to reviewing and validating user journeys, navigation, responsive behavior, accessibility, loading states, empty states and error handling.

Do not infer approval for new product modules, expanded professional workflows, expanded restricted workflows, or additional backend capabilities from this profile.

## Core user journeys to validate
1. First visit: understand the site's purpose, audience and available next steps.
2. Navigate between public pages and content areas without dead ends.
3. Select an available content item and understand its related information and next action.
4. Search, filter or browse where those controls already exist.
5. Handle empty, unavailable, loading and error states clearly.
6. Use the site on desktop and mobile, including keyboard navigation and accessible labels.
7. Reach the appropriate contact/help route without exposing private data.

## Project-specific controls
- Keep public website content separate from any private workspace or restricted records.
- Do not introduce new data collection, authentication, payment, database or external integrations as part of a journey-only review.
- Do not expose client, employee, financial or other confidential records in screenshots, fixtures, logs or test artifacts.
- Use synthetic test data for any demonstrations.
- Record existing behavior before proposing a change; do not represent a proposed enhancement as completed work.
- Keep website-specific design, content, routes and analytics configuration out of the shared governance core.

## Evidence and acceptance
For each existing journey, record:
- Page/route and user role (if any).
- Entry point, expected destination and success condition.
- Desktop/mobile viewport and browser.
- Keyboard/accessibility observations.
- Loading, empty and error-state behavior.
- Reproducible evidence tied to the reviewed version.
- Explicit result: PASS, FAIL, BLOCKED, NOT_RUN or UNAVAILABLE.

## Suggested outcome measures
Use only metrics supported by existing, approved instrumentation:
- Successful completion of key website journeys.
- Navigation dead-end and broken-link rate.
- Page load and interaction responsiveness.
- Accessibility defect count and severity.
- Content engagement and contact-route completion, where measured reliably.

## Overlay boundary
This file is CFO-website-specific. Do not copy its page structure, content taxonomy, journey assumptions or any private workspace references into Loqta or San3a. The shared governance core must remain product-neutral.
