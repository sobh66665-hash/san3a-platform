# San3a — COO Reference Registry

**Status:** DRAFT_FOR_FOUNDER_AND_COO_REVIEW  
**Version:** 0.2  
**Owner:** COO / Risk & Controls  
**Purpose:** Identify authoritative sources, distinguish decision authority from mandatory controls, and preserve the exact evidence/revision used in each triage.

## 1. Registry rules

- A reference is not approved merely because it exists in GitHub or Notion.
- Record canonical location, owner/issuer, approval state, version, effective date, last-updated/retrieval timestamp and exact content revision.
- Read the actual source. Search snippets and links are discovery aids only.
- Recheck mutable sources for every material triage.
- A missing, inaccessible, ambiguous or conflicting source is not silently substituted with a draft or memory.
- Do not invent Notion URLs, page IDs, approval states or effective dates.
- A source can be authoritative for one subject and informational for another; record its scope.
- Preserve previous registry entries and decision references when sources change.

## 2. Two-axis authority model

### A. Decision authority (who may decide)
1. Applicable explicit Founder decisions and request-scoped approvals.
2. Approved delegation matrix / role charter / RACI.
3. Approved operating SOPs and workflow procedures.
4. Original request (defines requested outcome, not policy or approval).
5. Technical artifacts (establish observed system state, not business authority).

### B. Mandatory control boundaries (what cannot be bypassed)
Applicable law and binding obligations, platform/provider restrictions, and approved security/privacy baselines apply independently of the decision-authority list. A Founder decision cannot authorize unlawful conduct or silently waive a mandatory control. Policy exceptions are valid only where the governing control permits them and the approving authority, compensating controls, scope and expiry are evidenced.

If the two axes conflict, stop the affected action and escalate; do not resolve the conflict by ranking one source above the other.

## 3. Known governance references

| Ref ID | Reference | Canonical location | Observed status/version | Required treatment |
|---|---|---|---|---|
| REF-ROLE-CATALOG | San3a Role Catalogue | `governance/roles/ROLE_CATALOG.md` on `main` | DRAFT_FOR_FOUNDER_AND_COO_REVIEW / 0.1; observed blob SHA `4c6a816299a2f85bc745a286651d7926bc1bc53e` | Role-design evidence only; not final approved policy. |
| REF-ROLE-ROUTING | Role Routing & Initial Operating Procedures | `governance/roles/ROLE_ROUTING_AND_PROCEDURES.md` on `main` | DRAFT_FOR_FOUNDER_AND_COO_REVIEW / 0.1; observed blob SHA `cce85b5bf5ca14329ba0540a7719e171bd867b60` | Proposed routing design; verify latest revision before each triage. |
| REF-FOUNDER-GOVERNANCE-2026-12-21 | Council Charter — “نظام حوكمة الوكلاء” and “Portfolio AI Council” | Private workspace reference (redacted; canonical location retained in the access-controlled source of truth), sections titled “نظام حوكمة الوكلاء — إصدار تنفيذي معتمد بتفويض المؤسس، 21 ديسمبر 2026” and “Portfolio AI Council — اعتماد المؤسس 21 ديسمبر 2026” | Page last edited 2026-12-29T07:27:04Z; page verification state `unverified`; body contains explicit Founder-approval wording | Primary governance evidence for role/authority limits and manual governance delegation. Record the approval wording, but do not upgrade to VERIFIED until page verification/approval evidence is confirmed. |
| REF-AI-CONTROL-TOWER | AI Control Tower — GitHub × Notion × Lovable | Private workspace reference (redacted; canonical location retained in the access-controlled source of truth) | Page last edited 2026-12-29T07:27:04Z; page verification state `unverified` | Supporting operational/automation boundaries and current capability statements; not proof of an autonomous COO runtime. |
| REF-CEO-DECISIONS-DB | CEO Decisions databases referenced by the Council Charter | Referenced from REF-FOUNDER-GOVERNANCE-2026-12-21 | Charter notes that a prior query could not extract decisions; completeness and current records not independently verified in this review | Do not claim the decision database is empty or fully reviewed. Retrieve and inspect the actual database/data source before relying on it for conflicting or request-specific approvals. |
| REF-SAN3A-SECURITY-AUDIT-2026-10 | تدقيق أمني — San3a | Private workspace reference (redacted; canonical location retained in the access-controlled source of truth) | Page last edited 2026-10-26T13:34:28Z; page verification state `unverified`; historical audit report | Technical risk evidence only, not an approved security policy. It records that full server-route, RLS and service-role coverage could not be verified; revalidate current code before relying on it. |
| REF-COO-SOP | COO Triage SOP | `governance/coo/COO_TRIAGE_SOP.md` on this PR branch | DRAFT_FOR_FOUNDER_AND_COO_REVIEW / 0.2 | Proposed procedure; cannot approve itself. |
| REF-COO-TESTS | COO Triage Manual Test Plan | `governance/coo/MANUAL_TEST_PLAN.md` on this PR branch | DRAFT_FOR_FOUNDER_AND_COO_REVIEW / 0.2 | Distinguish test protocol, manual walkthrough and runtime evidence. |
| REF-CEO-DECISIONS-EN | CEO Decisions (English) | Private workspace database reference (redacted; canonical location retained in the access-controlled source of truth) | Current active rows query: 0; All Decisions view with archived_status=all: 0; schema fetched and inspected on 2026-12-29 | Database is accessible but contains no retrievable decision rows. Do not infer a request-specific approval from it. |
| REF-CEO-DECISIONS-AR | CEO Decisions (Arabic) | Private workspace database reference (redacted; canonical location retained in the access-controlled source of truth) | Current active rows query: 0; All Decisions view with archived_status=all: 0; schema fetched and inspected on 2026-12-29 | Second accessible decision register also returned no rows, including archived. No separate request-specific decision evidence was available there. |
| REF-CEO-ACTIONS | CEO Actions | Private workspace database reference (redacted; canonical location retained in the access-controlled source of truth) | Current active rows query: 0; All Actions view with archived_status=all: 0; schema fetched and inspected on 2026-12-29 | No action records or linked approvals were retrievable. This is a recordkeeping gap, not proof that no work exists elsewhere. |
| REF-SECURITY | Security/privacy policies and control baselines | Approved Notion records and repository security artifacts | Exact canonical approved references not yet pinned/verified | Mandatory-control source; missing source blocks affected restricted decision. |
| REF-LEGAL | Applicable legal/contractual obligations | Approved legal/commercial records and qualified counsel advice where required | Jurisdiction/scope-specific; not established by this registry | Do not make legal conclusions from drafts; escalate material legal uncertainty. |
| REF-REQUEST | Original request and intake receipt | Request-specific GitHub Issue and history | Per-request | Primary evidence of requested work and stated restrictions; not an approval source. |
| REF-TECH-EVIDENCE | Source, tests, PRs, workflow runs and commits | Request-linked GitHub artifacts | Per-request/current revision | Proves repository/workflow state only; not automatically live application behavior. |
| REF-INTAKE-WORKFLOW | San3a Intake Controller / COO decision workflow | `.github/workflows/daily-repository-activity.yml` on `main`; observed blob SHA `fb60960bc93ad4250d1a6e1eb6ddac4d4b3a70bf`; latest inspected main commit `944e2a7a70f59a1e4f738d3c327d3ccb61d72728` | Current source inspected 2026-12-29; successful run `52487393963` inspected; workflow reports multiple controls NOT_IMPLEMENTED | Authoritative evidence for current GitHub Actions implementation only. Current source review found negation-regex escaping, stale/unauthenticated receipt checks, missing event idempotency, and OWNER/business-role conflation. Draft remediation is not live until merged through separate approval. |

## 4. Notion source pinning requirements

For each Notion source used in a decision, record:
- canonical page URL and page ID;
- exact page title and owner/issuer;
- approval status and approving authority/evidence;
- version/effective date or last-updated timestamp;
- exact section/block relied upon;
- retrieval timestamp (UTC);
- scope and whether it is a Founder decision, approved policy, draft or informational note;
- relevant content revision/hash where available.

Do not rely on search snippets alone. Fetch and read the actual page. If canonical URL, approval status, issuer or effective date cannot be verified, mark `MISSING` or `CONFLICT`. The Council Charter and AI Control Tower pages have been fetched; both currently show page-level verification state `unverified`. The Council Charter body explicitly labels the 21 December governance section as Founder-approved/delegated, but this page-level verification state is not independently verified. The two CEO Decisions databases and CEO Actions database were queried in both active-row and all/archived views; all returned zero rows. Thus the charter is the only located source containing the relevant written delegation, while there is no retrievable decision/action ledger entry to independently confirm a specific decision or request-scoped approval. The San3a security audit is a historical risk report, not a policy baseline. The charter itself explicitly requires separate approval for PR merges, main-branch changes, production code, secrets, Auth/RLS/DB/schema/migrations, permissions, spend and external actions.

## 5. Per-request Reference Review Log

Copy into each triage record:

| Ref ID | Canonical source/revision | Issuer/status/effective date | Sections reviewed | Result | Rule and relevance | Evidence URL | Reviewer/time UTC |
|---|---|---|---|---|---|---|---|
| | | | | REVIEWED / CONFLICT / MISSING / UNAVAILABLE / NOT_APPLICABLE | | | |

## 6. Registry maintenance and change control

- Recheck applicable sources on every new triage; cached copies are not presumed current.
- Record GitHub content SHA and branch/commit; record Notion page revision/last-updated time.
- Preserve prior versions and review records; decisions must point to the revision actually relied upon.
- Changes to authority, approval state, mandatory boundaries or precedence require explicit Founder review.
- COO may propose registry updates but cannot promote a draft to Founder-approved policy.
- If a reference changes after a decision, assess whether the change is material and whether the decision must be re-opened.
