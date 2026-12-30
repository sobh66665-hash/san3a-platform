# Shared Governance Core

This directory contains product-neutral governance guidance. It defines how evidence, authority boundaries, least privilege, change control and independent review are described; it does not create runtime permissions or authenticate identities.

## Current documents
- [Operating boundaries](OPERATING_BOUNDARIES.md)
- [Evidence and task states](EVIDENCE_STATES.md)
- [Data classification](DATA_CLASSIFICATION.md)
- [Independent review requirements](INDEPENDENT_REVIEW.md)

## Copy rules
- Copy these documents unchanged into a new project repository unless a versioned change is approved.
- Put product-specific roles, workflows, data classifications, systems, costs and authority mappings in that project's overlay.
- Do not copy project-specific implementation details, project IDs, customer data, credentials or operational history into another product.
- Keep the exact source commit and copied file list in the new repository's bootstrap record.

These documents are guidance, not an approval to merge, deploy, access data or perform external side effects.
