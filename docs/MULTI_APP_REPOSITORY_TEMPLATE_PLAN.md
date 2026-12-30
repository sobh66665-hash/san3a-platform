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

A reusable `projects/PROJECT_PROFILE_TEMPLATE.md` has been added, along with three draft overlays for early review:
- `projects/LOQTA_MAIN_PROFILE.md` — Loqta purpose, initial market boundary, customer/supplier/ambassador/support journeys, and project-specific controls.
- `projects/CFO_INSIGHTS_WEBSITE_PROFILE.md` — CFO website journey-only scope and boundaries; it does not authorize new modules, expanded restricted workflows, or backend expansion.
- `projects/SAN3A_PROJECT_PROFILE.md` — San3a marketplace roles, technician/customer journeys, verification and service-quality boundaries.

All three are drafts for project-owner confirmation, not approved repository configuration. They contain no secrets, production data or private workspace URLs. They are project overlays only; the shared governance core remains product-neutral. A final copy must contain only its own selected project profile plus the generic profile template, never all three product profiles.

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

- PR #8: latest verified head `36a2f15dec9d1cdd898af1630cba1508bf62d301` passed push run ID `52723830931` with **39/39 tests** and both mandatory governance assets verified. The matching PR run ID `52723836812` also succeeded; inspected logs confirm **39/39 tests** and both mandatory governance assets verified on the same candidate head. Coverage includes strict Link-header parsing, fail-closed malformed-header handling, quoted/URI separator cases and bounded pagination. This remains source/helper and CI evidence, not a live GitHub API integration or end-to-end workflow test; concurrency race control, semantic duplicate detection, and independent review remain outstanding.
- PR #9: the SQLite ledger remains a local prototype, not a durable hosted audit service; authenticated COO role mapping is not configured. Read-only check of latest head `876caa414c3a033880c38bf85d5a6ce3b05f8911` found push run ID `52548091112` successful with **16/16 tests passed**; no pull-request run is present, the PR remains `mergeable=false`, and no independent review is recorded. PR #9 was not edited and remains last in the implementation sequence.
- PR #10: merged into `main` at merge commit `436fee0b033279d528232c2c4f84fbe6b955a166` by `sobhymado50-tech` on 2026-12-30 08:52:28 UTC. Before merge, push run #61 and pull-request run #62 both passed; inspected logs confirm **49/49 tests passed**. The approving account is the repository owner's alternate account, so the approval is not independent review and does not satisfy the independent-review gate. Runtime limits remain: deterministic validator/simulation only, with no durable cross-run assignment registry, real executor dispatch, authenticated independent reviewer identity, or application QA.
- PR #11: latest head `a9da5591b829d1d64b9cb5ccc9ae7f9f16ec61b2` has successful push run #9 (`52722268822`) and PR run #10 (`52722277858`). Both inspected logs show the 4-test enforcement suite passed, the triggering-change scan succeeded, the full-history scan covered **261 commits with no leaks**, and the explicit enforcement step passed. Checkout credentials are not persisted and workflow token permissions remain read-only. Static scan of its five changed files found no private Notion URLs, workspace UUIDs, email addresses or common credential patterns. All 15 current repository issue/PR records and 33 accessible comments were scanned for email, GitHub-token, AWS-key, private-key, Notion-URL and UUID patterns with no matches; public commit metadata still contains three distinct author/committer email values in the 76 default-branch commits inspected. Private Notion URLs and workspace identifiers found in PR #7's description and changed files were redacted from the description and all four changed files on 2026-12-30; a targeted recheck found no Notion URLs, collection references or UUID-shaped workspace identifiers in those four files. This does not establish that every public comment, workflow log or historical artifact is clear. The owner reports enabling GitHub email privacy for future commits; the GitHub connector's API-created commits return null email fields and therefore do not verify the local Git author/committer configuration. A new local-Git commit showing the noreply address for both author and committer is still required. Gitleaks success is not disclosure clearance.
- PR #7: manual test plan reassessed against PR #8's latest 39/39 success on both push and pull-request runs; the original tally remains 14 PASS / 5 FAIL and no FAIL was promoted to PASS. Private Notion URLs and workspace identifiers found in the PR description and two changed files were redacted from the current description and all four changed files; accessible conversation comments for PRs #7/#8/#9/#10/#11/#12/#13/#15 and all 33 comments across the 15 current issue/PR records were checked for Notion URLs/collection refs/UUIDs without matches. A bounded static scan of all 37 changed files across PRs #7/#8/#11/#15 found no Notion URLs, UUID-shaped workspace identifiers, email addresses, private-key headers, GitHub-token patterns or AWS key patterns. Important limitation: earlier public commits that introduced the private references remain reachable in Git history, and historical author/committer email values remain; no history rewrite or force-push was performed. Broader historical/log/artifact review and any coordinated history cleanup remain separate work.
- PR #13: closed as superseded on 2026-12-30 after its eight behavior tests were incorporated into PR #8; no code was merged from PR #13.
- The current default-branch workflow and README contain repository-specific assumptions and must not be treated as a generic template unchanged. No clean copy has been cut; the three project profiles and reusable profile template remain drafts on this PR branch.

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

Status: DRAFT — implementation plan, product-neutral governance documentation scaffolding, reusable report templates, reusable project-profile template, and three draft project overlays. Generic workflow automation, role-to-identity enforcement, and a clean repository copy have not yet been implemented or validated.

No existing PR is approved for merge by this document. No repository copy has been created. No default-branch or production-system change is authorized by this plan.

## Execution order confirmed — 2026-12-30 (updated evidence)

The implementation order is intentionally arranged so PR #9 is handled last and can be integrated against the stabilized components, rather than being repaired early and then repeatedly rebased.

1. **PR #8 — intake workflow guard and receipt behavior.** Preserve the current verified evidence (39/39 tests on both push and pull-request triggers, including malformed Link-header and quoted/URI separator cases). Before calling this complete, expand validation beyond source/helper tests to cover actual receipt/decision branches, especially replay/concurrency, live API behavior, governance/reference fail-closed behavior, and configured COO approver handling. The current tests do not execute the write-capable intake workflow end to end.
2. **PR #7 — COO triage procedure and manual test record.** Reconcile its five source-review FAIL findings against the PR #8 changes. Retest each finding against the exact candidate source and retain FAIL/NOT_RUN where the actual workflow or external authority source has not been exercised. Keep internal Notion references and San3a-only governance details out of any shared template.
3. **PR #10 — role contract.** Merged at `436fee0b033279d528232c2c4f84fbe6b955a166` after 49/49 tests on its pre-merge head. The approval came from the owner's alternate account and is not independent review. The validator remains deterministic contract validation, not an identity provider, authorization service, or agent runtime; follow-up gaps must be handled in a new PR if required.
4. **PR #11 — security workflow and disclosure review.** Preserve the successful full-history scan (261 commits, no findings) as secret-scan evidence only. Separately inspect repository files, PR/issue comments, workflow logs and metadata for internal-only material. Confirm scanner failure semantics and that permissions remain least-privilege. The workflow now runs four deterministic tests of the enforcement script's success, failure and missing-outcome paths, continues to the full-history scan, and fails closed after scanning. No actual secret was injected to test Gitleaks' own finding path.
5. **PR #15 — template structure and clean-copy readiness.** Reconcile the stabilized shared controls, remove San3a-only assumptions from shared material, and define explicit project overlays. Do not create Loqta or CFO copies until a clean template branch passes the copy-readiness checklist.
6. **PR #9 — final integration step.** Only after steps 1–5 are stable, inspect and connect the decision-ledger work to the final request/receipt/role/evidence contracts. Verify ordering, idempotency, actor attribution, append-only behavior, recovery and persistence limits. Keep it explicitly labeled a local SQLite prototype unless durable hosted storage and operational controls are independently demonstrated.

### Integration and test-start gate

PR #9 may be linked to the other components only if the interfaces are compatible and the final integration does not weaken any fail-closed control. Prefer explicit versioned schemas and stable identifiers over direct assumptions about another PR's branch internals. Re-run the relevant component tests and then the full repository suite on the exact integrated candidate commit.

The comprehensive test begins only after:
- every candidate has current-head test evidence;
- no unresolved critical/high authority, security, integrity or duplicate-processing defect remains;
- independent review is recorded for sensitive changes;
- all unexecuted runtime/application scenarios are explicitly listed as NOT_RUN;
- the exact integrated commit and test environment are frozen in the test record.

No PR is merged by this sequencing note, and PR #9 remains deliberately deferred.



## Public metadata remediation — 2026-12-30
- Initial remediation removed internal Notion page URLs from PR #7's public description. A later, deeper review also found and redacted private references in two changed files; see the current remediation summary above. Earlier introducing commits remain in Git history.
- Added `docs/PUBLIC_METADATA_HYGIENE.md` in commit `06a3860bbbd0cc4ecd2fdd6e1b80c8c649d41196`, covering GitHub noreply email configuration, local/automation Git identity, public discussion hygiene and existing-history limitations.
- Three distinct author/committer email values remain in the existing public default-branch commit history. Future commits can use noreply metadata; retroactive removal would require a separately approved coordinated history rewrite. No rewrite was performed.


## Additional targeted disclosure remediation — 2026-12-30
- A deeper PR #7 file review found private Notion page/database URLs and workspace identifiers in `governance/coo/REFERENCE_REGISTRY.md` and one page identifier in `governance/coo/COO_TRIAGE_SOP.md`, beyond the already-redacted PR description.
- Redacted the SOP reference in commit `405b303dd74d93f19aa68a13393d07497c2fc622` and the registry references in commit `3669786b4043e018a5c2249e81daca56d0e6c697` on PR #7's branch. Rechecked all four files changed by PR #7: no Notion URLs, `collection://` references or UUID-shaped private workspace identifiers remain. Public GitHub links to this repository's own issues/PRs/actions remain.
- The current bounded review covers PR #7's four changed files, the accessible PR discussions noted above, all 15 current issue/PR records and 33 comments, and 37 files changed across PRs #7/#8/#11/#15. Unchanged files, full history, all workflow logs/artifacts, forks and caches remain outside that review.
- The owner reports enabling GitHub email privacy on 2026-12-30. No new local-Git commit has yet demonstrated noreply values for both author and committer; verification remains pending.


## PR discussion disclosure check — 2026-12-30
Accessible conversation comments for PRs #7, #8, #11 and #15 were inspected; no Notion URLs, `collection://` references or UUID-shaped private workspace identifiers were found. The review-submission and inline-review-thread endpoints returned no records for those four PRs at the time checked. This does not cover repository Issues outside those PRs, all workflow logs, release artifacts, forks, caches or historical Git objects.


## PR #8 latest-head addendum — 2026-12-30
PR #8 advanced to `a66e031df69c68b1eded8716aaeb7ee1bc30babe`. The Link-header helper now inspects only relation attributes after the URI delimiter, preventing a URL query containing `rel=next` from being mistaken for a next-page relation. Added tests for that false-positive case and a multi-token `rel="prev next"` attribute. Push run #73 (`52718941407`) succeeded with **34/34 tests** and both governance assets verified in inspected logs. Matching PR run #74 (`52718946275`) subsequently completed successfully, with 34/34 tests and both governance assets verified. This remains source/helper CI evidence, not live API, end-to-end or concurrency proof. PR #7's manual tally remains 14 PASS / 5 FAIL; no FAIL was promoted to PASS.


## Historical-reference exposure limitation — 2026-12-30
The PR #7 redactions update current branch files and PR descriptions only. Earlier public commits that introduced the private workspace references remain reachable in Git history; no history rewrite or force-push was performed. The existing author/committer email values also remain in historical commit metadata. Any history cleanup requires a separately approved, coordinated migration with collaborator/fork impact assessment. Until then, current-file redaction must not be described as complete historical removal.

CI status correction: PR #8 pull-request run #74 (`52718946275`) subsequently completed successfully. Inspected hosted logs confirm 34/34 tests and both mandatory governance assets verified on the same candidate head as push run #73. This is two-trigger-context helper/CI evidence only; live API, end-to-end workflow and concurrency behavior remain unverified.


## Changed-file secret/disclosure pattern scan — 2026-12-30
A bounded static scan of all 37 files changed across PRs #7, #8, #11 and #15 found zero matches for private Notion URLs, UUID-shaped workspace identifiers, email addresses, private-key headers, GitHub-token patterns or AWS access-key patterns. The three `collection://` matches in this plan are literal descriptions of the pattern being checked, not actual workspace references. This does not scan unchanged repository files, full historical Git objects, every workflow log/artifact, forks or caches; Gitleaks and this static pattern scan are complementary, not a full privacy clearance.


## New-repository handoff checklist

When the owner creates a separate project repository:
1. Confirm the exact `owner/repository` name and repository visibility; use private visibility for source/configuration containing internal product or customer context unless the owner explicitly chooses otherwise.
2. Grant the connected GitHub integration only the access needed for that repository. Do not assume a newly created repository is accessible until it appears in the repository listing.
3. Initialize the repository with a minimal README and default branch only. Do not copy `.env`, secrets, service-role credentials, production data, user records, or historical Git objects from San3a.
4. Copy only the approved shared-core template after its source PR has passed the required review gates; then add the relevant project overlay from `projects/PROJECT_PROFILE_TEMPLATE.md`.
5. Keep project-specific roles, route names, data schemas, integrations, commercial settings and permission mappings in that repository's overlay/configuration. Do not carry San3a IDs or assumptions across.
6. Create a short-lived feature branch and a draft PR for the initial wiring. Verify repository settings, CODEOWNERS/branch protection where available, CI, secret scanning and the project-specific test harness before any protected-branch change.
7. Record the exact source commit, target repo, copied paths, excluded paths, tests, and any unavailable checks. A repository being created is not evidence that the template is validated for that product.

The current accessible CFO website repository is `sobh66665-hash/cfo-insight-website` and GitHub reports its visibility as public; a read-only user-journey review is recorded separately in its draft PR #3. If the owner intends the website source or internal work records to be private, create or designate a private repository before copying additional internal material. No separate Loqta Main application repository was visible in the accessible repository listing during this review; the two existing Loqta agent repositories are not substitutes for the main application repository.


## PR #9 bounded disclosure check — 2026-12-30
PR #9 remains last in the implementation sequence and was not edited. Read-only static scanning of its 10 changed files and four accessible PR conversation comments found no private Notion URLs, `collection://` references, UUID-shaped workspace identifiers, email addresses, private-key headers, GitHub-token patterns or AWS access-key patterns. Its push CI passed 16/16 tests, but no pull-request-triggered run or independent review is recorded. The `governance-policy-ci.yml` workflow is not present on `main` at this time, so re-check PR-triggered validation when the PR #8 dependency is resolved and the workflow is available from the required base/default branch. The requirement to integrate PR #9 only after the preceding work is stable remains.

PR #10 was also checked read-only: its public description, eight accessible conversation comments and one review submission contained no private Notion URLs, `collection://` references or UUID-shaped workspace identifiers. This is a bounded discussion check only and does not make the review independent; the recorded approval came from the owner's alternate account.


## Current issue-body and comment scan — 2026-12-30
All 15 current repository issue/PR records (#1–#15) and their 33 accessible comments were scanned for email-address patterns, GitHub-token patterns, AWS access-key patterns, private-key headers, private Notion URLs and UUID-shaped identifiers. No matches were found. This is a bounded scan of current issue bodies/comments, not a scan of all historical edits, deleted comments or external artifacts.


## Source-repository boundary
The connected `san3a-platform` repository currently contains governance workflows, role contracts, evidence records and repository-control code; it must not be assumed to be the full San3a application source. The two application commit SHAs cited in issue #14 (`7f86db9…` and `d51917f…`) were not found by exact-commit lookup in this repository or the connected repository search. Their application-source repository and environment therefore remain unverified. Keep app-source repositories separate from the shared governance repository, and do not claim the issue #14 database migration or device behavior was verified here.


## PR #9 dependency reconciliation required
Read-only comparison of `.github/workflows/daily-repository-activity.yml` on PR #9 versus the latest PR #8 branch found that PR #9's snapshot predates the pagination hardening: it does not contain `collect_paginated` / `has_next_link` and still uses unpaginated `api()` for the issue-comment history, issue-list duplicate lookup and receipt-history reads. When PR #9 is handled last, it must be rebased/reconciled onto the latest PR #8 result and those three reads must retain the `api_paginated` fail-closed behavior. Preserve PR #9's intended Founder-by-Exception logic and governance version 1.1.0 while porting the pagination helper and updating the three reads. Do not merge PR #9 as-is or allow it to revert PR #8's pagination controls. PR #9 remains unedited.
