# Multi-App Repository Template Plan

## Objective

Prepare a reusable, product-neutral governance foundation for separate Loqta Main, San3a and CFO Insights Website repositories. Keep shared operating rules separate from each product's roles, workflows, data, permissions and commercial settings.

This branch is a documentation/template foundation only. It does not authorize merging, protected-branch changes, history rewriting, repository creation or copying secrets/live data.

## Target repository layout

```text
.
├── .github/
│   ├── workflows/             # Generic, least-privilege workflows
│   └── ISSUE_TEMPLATE/        # Standard work/evidence/blocker intake
├── governance/
│   ├── core/                  # Shared authority, evidence, data and review rules
│   ├── roles/                 # Reusable role-definition template
│   └── references/            # Reference verification method
├── projects/
│   └── PROJECT_PROFILE.md     # Exactly one approved project overlay
├── reports/templates/         # Daily, acceptance, incident and work-item reports
├── tests/workflows/           # Deterministic workflow-guard tests
└── README.md
```

## Shared foundation added on this branch

- **Governance core:** operating boundaries, evidence/task states, data classification and independent-review requirements.
- **Reusable records:** role-definition and reference-verification templates.
- **Reporting:** daily execution, acceptance evidence, incident and work-item templates.
- **Test expectations:** minimum deterministic workflow-guard test categories.
- **Project overlay isolation tests:** `tests/template/test_project_profile_isolation.py` checks the three expected profiles, draft state, required sections, product-specific content boundaries, product-neutral shared core and common secret patterns. The read-only workflow `.github/workflows/template-profile-tests.yml` runs this suite on relevant branch pushes, pull requests and manual dispatch.
- **Project configuration:** a generic project-profile template plus three draft examples.
- **Repository documentation:** a generic root README template at `templates/ROOT_README_TEMPLATE.md` and draft issue forms for work requests, blockers and incidents under `templates/issue-templates/`.
- **Issue-form validation:** all three YAML forms parse and pass basic field-shape checks; their field IDs are unique (9 work-request fields, 7 blocker fields and 8 incident fields). They remain inactive examples until copied into a reviewed project repository; form submission does not grant authority or approve external side effects.
- **Documentation links:** 11 relative links across six README files were checked against the branch and all resolved to existing files.

The shared documents are guidance, not runtime authorization. They do not authenticate identities, grant permissions, implement workflows or provide a durable audit service.

## Project overlays

- `projects/LOQTA_MAIN_PROFILE.md`: customer, supplier, discovery, offer, optional dine-in reservation, notification, loyalty, ambassador and support journeys.
- `projects/SAN3A_PROJECT_PROFILE.md`: customer/provider journeys, service families, verification, subscription-gated features, service-quality boundaries and platform-intermediary limits.
- `projects/CFO_INSIGHTS_WEBSITE_PROFILE.md`: website user-journey review scope only.

All three profiles and the generic template remain drafts pending owner confirmation. A project copy must contain only its own selected profile, renamed to `PROJECT_PROFILE.md`; never copy all three product profiles into one project repository. Keep project-specific identifiers, private URLs, secrets, data schemas, permissions and commercial settings in that project's approved configuration.

## Current repository and PR status

| Item | Current evidence | Remaining limit / status |
|---|---|---|
| **PR #8 — intake pagination** | Merged into `main` at `b709776e2457004ff9742c0e2661aaa96e4deb87`; merged head `a48639b9fee9a5c6b29ebae1a71fd9e42dc7baac`; push run `52727390185` and PR run `52727397975` passed **39/39 tests** each. Link-header parsing rejects malformed non-empty headers and covers quoted/URI separators. | Merged under explicit Founder authorization on 2026-12-30. No independent review was recorded at merge time. Source/helper and CI evidence only; no live GitHub API integration, write-capable end-to-end workflow, durable duplicate registry or concurrency proof. |
| **PR #7 — COO triage** | Current head `8e53af304837672064d65f5a7621dfb2cdd71954`; the original **14 PASS / 5 FAIL** is retained as a historical pre-#8 snapshot. SOP and manual test plan now record post-merge reassessment and residual authority/runtime gaps. | Draft; no independent review or current-head CI run is recorded. Earlier public commits that introduced private references remain in Git history. |
| **PR #13 — behavior tests** | Closed as superseded on 2026-12-30 after its eight behavior tests were incorporated into PR #8. | No code was merged from PR #13; avoid duplicating those tests. |
| **PR #10 — role contracts** | Merged to `main` at `436fee0b033279d528232c2c4f84fbe6b955a166`; pre-merge push/PR CI passed **49/49 tests**. | Approval came from the owner's alternate account, not an independent reviewer. Validator is deterministic simulation, not real executor dispatch, authenticated reviewer identity or durable cross-run assignment storage. |
| **PR #11 — secret scanning** | Current head `a9da5591b829d1d64b9cb5ccc9ae7f9f16ec61b2`; push run `52722268822` and PR run `52722277858` succeeded. Inspected PR-run logs show the scanner-outcome guard passed **4/4 tests** and full-history Gitleaks scanned **261 commits with no leaks found**. | Draft; no independent review is recorded. No actual secret was injected to test Gitleaks' own finding path. Gitleaks is not full privacy/disclosure clearance; bounded disclosure checks remain non-exhaustive. |
| **PR #15 — this template foundation** | 29 changed files covering shared governance guidance, report templates, project-profile template, three draft project overlays, root README template, issue-form examples, metadata hygiene and a read-only CI workflow. The San3a overlay is now restricted to the two approved service families—real-estate finishing and appliance repair/maintenance—and its isolation test rejects out-of-scope care categories. The last tested code snapshot `2a80c2621631c5f104733ee459abd0227a3c7fc7` passed **6/6** profile-isolation tests in PR run `52770643432`; companion role-contract run `52770643763` passed **49/49**. Later updates to this plan document are documentation-only; the workflow path filter does not trigger on this plan file, so those tests were not rerun for the text-only refresh. | Draft; no PR review is recorded. Documentation/template scaffolding only; no authenticated identity enforcement, durable audit service, active generic workflow set or clean project-repository copy yet. |
| **PR #9 — decision ledger** | Closed as superseded on 2026-12-30. Its policy/ledger work was reconciled into PR #16 on the post-#8 `main` base; the stale PR #9 branch must not be merged. SQLite remains a local prototype, not durable hosted audit storage. | Do not reopen or merge the stale branch. Use PR #16 for the reconciled implementation. |
| **PR #16 — Founder-by-Exception reconciliation** | Current head `2348ece5e96c95a456911ce42340ff85ee294bad`; Governance Policy CI run `52782021808` passed **56/56 tests** on the exact head, including embedded workflow syntax compilation and policy/ledger tests. | Draft; no independent review is recorded. The write-capable workflow is not end-to-end tested; SQLite is not wired to the runtime. |
| **CFO website** | Existing `sobh66665-hash/cfo-insight-website` is public. Source-only journey review is in Draft PR #3, pinned to connected-repository baseline `2b7a66f4cc213341000f97108d39fcf1bbae148d`. | A later app SHA cited in the internal operations record was not found in connected GitHub search; PR #3 is not verified against that later app state. No app code changed and no browser/device/runtime test was performed. Use a separate owner-designated private repository if internal-only material is required. |
| **Loqta Main app source** | No separate Loqta Main application repository is visible; the two existing Loqta repositories are agent repositories. The latest app SHA cited in the internal operations record was not found in connected GitHub search. | Project profile is prepared as a draft only; no app repository copy exists or is verified. |
| **CFO archive distinction** | `cfo-insight-2` README explicitly marks that repository frozen/archive-only after the approved R3 consolidation; it preserves an old LinkedIn-agent archive and is not the CFO website source. | Do not use it as the website target or copy its archived agent assets into the website repository. |

### PR #9 supersession and PR #16 reconciliation

PR #9 was closed as superseded. PR #16 carries its Founder-by-Exception policy/ledger changes onto the current post-#8 `main` base, preserves `collect_paginated` / `has_next_link`, uses the active governance engine version, rejects COO commands on PR comments, and has passed 56/56 current-head CI tests. PR #16 remains Draft pending independent review of the write-capable workflow changes. Do not merge PR #9.

### San3a source-repository boundary

The connected `san3a-platform` repository contains governance workflows, role contracts, evidence records and repository-control code; it is not verified as the full San3a application source. The two app commit SHAs cited in issue #14 (`7f86db9…` and `d51917f…`) were not found by exact-commit lookup in this repository or connected repository search. Their application-source repository/environment and the reported database migration/device behavior remain unverified.

## Disclosure and metadata checks

- A bounded static scan of **44 changed files** across PRs #7/#8/#11/#15 (4 + 6 + 5 + 29 files respectively) found no private Notion URLs, UUID-shaped workspace identifiers, email addresses, private-key headers, GitHub-token patterns or AWS access-key patterns. The single `collection://` mention in this plan is a descriptive pattern name, not actual workspace references.
- All 15 current issue/PR records (#1–#15) and 33 accessible comments were scanned for email, GitHub-token, AWS-key, private-key, Notion-URL and UUID patterns; no matches were found. Accessible PR discussions for #7/#8/#9/#10/#11/#12/#13/#15 and one PR #10 review submission were also checked without private Notion/UUID matches.
- PR #9's 10 changed files and four accessible comments were separately scanned with no matches for private Notion URLs, UUIDs, email addresses or common credential patterns.
- Three distinct author/committer email values remain in the 76 default-branch commit records inspected. Their values are not reproduced. The owner reports enabling GitHub email privacy, but a local-Git commit showing noreply author and committer fields is still required to verify the setting.
- Earlier public commits that introduced private Notion references remain reachable in Git history. Current-file redaction does not remove historical commits. No history rewrite or force-push was performed; that requires separate coordinated approval and collaborator/fork impact assessment.
- These checks do not cover every unchanged file, historical edit, deleted comment, workflow artifact/log, fork, cache or external system. Gitleaks and bounded pattern scans are complementary, not complete privacy clearance.

## Repository handoff checklist

When a separate project repository is created:

1. Confirm the exact `owner/repository` name and visibility. Prefer private visibility for source/configuration containing internal product or customer context unless the owner explicitly chooses otherwise.
2. Ensure the connected GitHub integration has only the access needed for that repository; do not assume it is accessible until it appears in the repository listing.
3. Initialize with a minimal README/default branch. Do not copy `.env`, secrets, service-role credentials, production data, user records or historical Git objects.
4. Copy only the approved shared-core template after its source review gates pass; add only the selected project profile.
5. Keep project-specific roles, routes, schemas, integrations, commercial settings and permissions in that repository's overlay.
6. Use a short-lived feature branch and Draft PR for initial wiring. Verify repository settings, branch protection/CODEOWNERS where available, CI, secret scanning and project-specific tests before protected-branch changes.
7. Record the exact source commit, target repository, copied/excluded paths, tests and unavailable checks.

## Required sequence

1. PR #8 is merged; preserve its pagination and receipt-integrity controls.
2. Review the updated PR #7 documents; keep the historical 14/5 tally and current residual findings distinct.
3. Record PR #10's runtime limitations; it is already merged.
4. Complete independent review of PR #11 before merging the security workflow; historical metadata cleanup remains a separate decision.
5. Independently review/stabilize PR #15 before creating a clean template branch or project copies.
6. Independently review PR #16; it supersedes PR #9 and must retain the PR #8 protections.
7. Prepare separate Loqta and CFO copies only after the clean template is approved and exact repositories are accessible.

## Acceptance criteria

- No San3a-only assumptions in shared files.
- Exactly one approved project profile per project repository.
- No secrets, production/customer data or private identifiers in public artifacts.
- Every workflow has least-privilege permissions and tested event/failure guards.
- Required tests pass on the exact candidate commit; unexecuted runtime scenarios remain explicitly NOT_RUN.
- Every authority rule has a verified source, scope, owner and evidence requirement.
- Independent review is by a distinct authenticated human identity; a second account owned by the same person is not independent.
- A clean copy can be configured without editing shared-core files except through a documented version update.

## Decision record

**Status: DRAFT.** This branch contains documentation scaffolding and draft overlays only. No PR is approved for merge by this plan. No repository copy has been created. No default-branch or production-system change is authorized.
