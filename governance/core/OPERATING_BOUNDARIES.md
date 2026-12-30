# Shared Operating Boundaries

This document is product-neutral. Each repository must add its own approved project profile and authority mapping. It does not grant permissions.

## Authority
- A role name, GitHub team, repository permission or account label is not by itself proof of business authority.
- Record the source, scope, effective date and limits of every delegation.
- Founder/owner-reserved decisions remain reserved unless an explicit, current delegation says otherwise.
- A recommendation, CI result, or agent output does not create approval.
- Escalate only decisions outside the verified delegation or material risks involving data, security, permissions, external commitments or unapproved cost.

## Least privilege and separation
- Give each workflow the minimum token permissions needed for its exact task.
- Separate requester, executor, QA and independent reviewer responsibilities where the risk requires it.
- A reviewer must be a distinct, authenticated identity; comparing two user-supplied strings is not proof of identity or independence.
- Never infer that a second account owned by the same person is an independent reviewer.
- Keep project-specific identities, IDs, secrets, schemas, commercial settings and operational procedures out of the shared core.

## Change control
- Work from an explicit scope, baseline commit, acceptance criteria and rollback/containment plan.
- Prefer the smallest reversible change.
- Do not modify protected branches, production data, authentication, authorization, database schemas, secrets or external integrations without the project-specific approval gate.
- Do not repeat tests without a reason; run tests relevant to the exact change and identify tests not run.
- Do not describe source inspection, a green CI check or a draft as end-to-end validation.

## Data handling
- Classify data before collection, processing, logging or sharing.
- Use synthetic data for tests unless a documented exception authorizes another dataset.
- Do not commit credentials, personal records, customer files, private workspace URLs or internal identifiers.
- Minimize retention and access; record the approved source for any data-handling rule.

## Cost and external side effects
- Distinguish actual measured usage from estimates and unavailable balances.
- Check the project-specific cap and cost preflight before any billable action.
- Treat emails, messages, payments, bookings, public posts, deployments and permission changes as external side effects requiring the appropriate explicit authorization.

## Reporting
- Attach evidence to the exact commit, environment and test method.
- State residual risk, missing evidence, blocked work and the next owner.
- Never claim that a task or independent review occurred unless the corresponding evidence exists.
