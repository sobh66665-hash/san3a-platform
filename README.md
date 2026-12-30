# San3a Platform — Operations & Governance

## Purpose

This repository provides a temporary GitHub-based operations and governance layer for the San3a project until a dedicated always-on machine is available.

Its purpose is to organize technical activity, preserve evidence, monitor repository changes, and provide daily reports to the Portfolio COO.

## Current Operating Model

The temporary setup uses GitHub Actions and repository records to:

- Monitor repository activity.
- Track commits and pull requests.
- Review workflow execution results.
- Generate daily repository activity reports.
- Preserve evidence for the Portfolio COO's daily review.
- Identify missing reports, unresolved issues, and technical blockers.

## Reporting Integrity

**Important:** GitHub activity reports are not independent AI-agent reports.

Every report must distinguish between:

1. Work actually completed, supported by evidence.
2. Work attempted but not completed.
3. Work proposed but not executed.
4. Missing agent-authored reports.
5. Blockers requiring attention.

Never claim that an independent agent performed work unless its identity, execution, and results are verifiable.

## Daily Report Requirements

Each daily report should include:

- Project and repository name.
- Reporting date, time, and timezone.
- Agent name, if independently attributable.
- Tasks attempted.
- Completed tasks and supporting evidence.
- Commit, pull request, or workflow references.
- Test results and acceptance evidence.
- Failed or postponed tasks.
- Outstanding blockers.
- Actual execution cost, or `UNAVAILABLE`.
- Next action and responsible owner.

## Security & Operational Boundaries

The temporary operations layer must follow these restrictions:

- Use read-only GitHub permissions wherever possible.
- Do not modify production systems.
- Do not modify database schemas, migrations, authentication, or RLS policies.
- Do not deploy, publish, or execute production changes.
- Do not invoke paid AI APIs or external paid services.
- Do not consume Lovable credits.
- Do not request or expose credentials, tokens, or secrets.
- Do not merge pull requests automatically through this temporary reporting workflow.

## Cost Policy

The reporting workflow should remain within the available GitHub Actions allowance.

No paid subscriptions, external API charges, or Lovable credit consumption are authorized.

Report GitHub Actions usage separately from external service costs.

## Project Priorities

San3a is part of the active three-project portfolio:

- Loqta Main: 70% priority.
- San3a: 20% priority.
- CFO Insights Website: 10% priority.

San3a must continue to be monitored without exceeding its available resources or bypassing existing operational restrictions.

## Future Architecture

This repository is a temporary foundation, not a complete autonomous-agent runtime.

A future dedicated machine may host local agents and an orchestration runtime, subject to security, cost, and governance controls.

Until then, GitHub is used for evidence collection, technical monitoring, and daily reporting only.

## Governance Principle

**No claim without evidence. No paid execution without explicit authorization. No production changes outside approved boundaries.**


## Role catalogue and operating procedures

The initial role catalogue and reporting routes are documented here:

- [Role catalogue](governance/roles/ROLE_CATALOG.md)
- [Role routing and baseline procedures](governance/roles/ROLE_ROUTING_AND_PROCEDURES.md)
- [Detailed role execution SOPs and single-owner procedure matrix](governance/roles/ROLE_EXECUTION_SOPS.md)
- [Executable role contract runner](governance/roles/role_contract.py)
- [Role contract tests](governance/roles/test_role_contract.py)
- [Role contract GitHub Actions workflow](.github/workflows/role-contract-tests.yml)

The role SOPs and deterministic contract runner validate required handoff inputs, outputs, routing and evidence fields. They do not instantiate 21 autonomous agents or perform specialist judgment. The workflow is read-only and validates role contracts; actual professional execution still requires an attributable operator/agent, authorized tools and evidence.


## Email marketing requirements
- [Email Marketing Operating System](docs/email-marketing/EMAIL_MARKETING_OPERATING_SYSTEM.md) — separate provider, contractor and customer email journeys, permission checks, approvals, suppression and measurement. Draft-only; no external sender is connected.
