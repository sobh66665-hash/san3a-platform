# Multi-App Repository Template Plan

## Objective

Prepare a reusable operations-and-governance repository foundation that can be copied into separate repositories for Loqta Main, San3a, and CFO Insights Website without carrying project-specific assumptions, permissions, identifiers, or operational records into another project.

This document is a design and readiness plan. It does not authorize merging existing draft PRs, changing the default branch, creating repositories, or copying secrets and live data.

## Target repository layout

```text
.
├── .github/
│   ├── workflows/             # Generic, least-privilege workflows
│   └── ISSUE_TEMPLATE/        # Standard evidence and blocker reports
├── governance/
│   ├── core/                  # Shared authority, evidence, risk and review rules
│   ├── roles/                 # Shared role definitions; app-specific roles are overlays
│   └── references/            # Shared standards register and verification method
├── projects/
│   └── PROJECT_PROFILE.md     # One project identity and its approved boundaries
├── reports/
│   └── templates/             # Daily, weekly, incident and acceptance templates
├── tests/
│   └── workflows/             # Deterministic tests for workflow guards
└── README.md
```

## Shared core (copied unchanged unless versioned)

- Evidence-first reporting and explicit distinction between completed, attempted, proposed, and blocked work.
- Founder-reserved decisions and delegated COO operating boundaries.
- Risk classification, escalation, cost controls, auditability, and fail-closed approval gates.
- Generic workflow guard tests and least-privilege permission patterns.
- Report templates and reference-verification procedure.

## Project-specific overlay (must be replaced per copy)

Each copied repository must define its own:

- Project name, purpose, owner, repository URLs, default branch, and responsible team.
- Approved scope, environments, systems, data classifications, and operational restrictions.
- Role catalogue, role-to-project mapping, task routing, KPIs, and acceptance criteria.
- Workflow triggers, schedule, notification destinations, and repository-specific permissions.
- Project-specific risk register, integrations, cost limits, and evidence locations.

Do not copy San3a-specific role procedures, intake rules, issue identifiers, branch names, project IDs, credentials, database details, or operational assumptions into Loqta or CFO without explicit project review.

## Mandatory safeguards before creating copies

1. Review the full contents of every candidate PR, not only its summary.
2. Complete current-head CI and deterministic behavior tests for each merge candidate.
3. Obtain an independent review for security-sensitive workflow and authority changes. The repository owner's second account is not an independent reviewer.
4. Separate generic reusable controls from San3a-specific implementation and governance.
5. Verify every workflow's event filters, token permissions, fork behavior, and fail-closed behavior.
6. Scan repository files, workflow logs, issues, PR comments, and metadata for secrets and internal-only information. A clean secret scan alone is not a disclosure review.
7. Make a clean template branch and run a copy-readiness checklist against it before creating project repositories.
8. After each copy, verify repository identity, permissions, secrets configuration, schedules, and workflow behavior independently. Never assume settings or secrets transfer safely.

## Current blockers inherited from the source repository

- PR #8: latest-head CI now runs the eight public-issue workflow guard behavior tests (8/8 passed on push and pull_request) and verifies both required governance assets. This is a bounded guard test, not end-to-end intake/receipt validation; independent review remains outstanding.
- PR #9: the SQLite ledger remains a local prototype, not a durable hosted audit service; authenticated COO role mapping is not configured. Its current PR reports mergeable=false and has no independent review; latest-head CI was not verified in this pass.
- PR #10: latest-head push and pull-request CI runs both passed 15/15 role-contract tests (runs #14 and #15; logs inspected). The optional handoff-validation step was skipped because these were not workflow_dispatch events. Independent review and disclosure review remain outstanding.
- PR #11: the full-history secret scan does not replace a content and metadata disclosure review.
- PR #7: documented review remains 14 PASS / 5 FAIL; it also contains internal governance and Notion-reference details requiring disclosure review before any public-template reuse.
- PR #13: closed as superseded on 2026-12-30 after its eight behavior tests were incorporated into PR #8; no code was merged from PR #13.
- The current default-branch workflow and README contain repository-specific assumptions and must not be treated as a generic template unchanged.

## Recommended sequence

1. Stabilize and independently review the generic workflow guard and evidence/reporting core.
2. Decide which governance changes are genuinely shared and which remain San3a-only.
3. Create a clean template branch from an approved baseline; do not use a partially reviewed feature branch as the copy source.
4. Add a project profile for San3a and validate the template against it first.
5. Produce separate Loqta and CFO overlays, then create their repositories from the approved template.
6. Run the same acceptance checklist independently in all three repositories.

## Acceptance criteria for a reusable template

- No San3a-only names, issue IDs, workflow assumptions, or business rules in shared files.
- No secrets, production data, customer data, or private identifiers.
- Every workflow has minimal permissions and tested event guards.
- All required tests pass on the exact candidate commit.
- Every shared governance rule has a clear owner and evidence requirement.
- Project-specific configuration is explicit and documented; no implicit defaults can grant authority.
- A clean copy can be configured without changing shared-core files except through a documented version update.

## Decision record

Status: DRAFT — implementation plan only.

No existing PR is approved for merge by this document. No repository copy has been created. No default-branch or production-system change is authorized by this plan.
