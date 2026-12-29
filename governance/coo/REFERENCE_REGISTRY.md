# San3a — COO Reference Registry

**Status:** DRAFT_FOR_FOUNDER_AND_COO_REVIEW  
**Version:** 0.1  
**Owner:** COO / Risk & Controls  
**Purpose:** Identify authoritative sources and record their approval state, version and review evidence.

## 1. Precedence

1. Explicit Founder decisions and request-scoped approvals, with date, scope and effective period.
2. Approved policies and reserved-authority/security boundaries.
3. Approved role catalogue, RACI and delegation matrix.
4. Approved SOPs and workflow controls.
5. Original request and immutable request history.
6. Technical source, tests, commits and runtime evidence.

If approval status, version or precedence cannot be verified, record `CONFLICT` or `MISSING` and escalate. Drafts are not binding policy unless the Founder explicitly approves their use for a defined purpose.

## 2. Known governance references

| Ref ID | Reference | Location | Observed status/version | Required treatment |
|---|---|---|---|---|
| REF-ROLE-CATALOG | San3a Role Catalogue | `governance/roles/ROLE_CATALOG.md` | DRAFT_FOR_FOUNDER_AND_COO_REVIEW / 0.1; observed blob SHA `4c6a816299a2f85bc745a286651d7926bc1bc53e` | Use as role-design evidence; do not call final approved policy until approved. |
| REF-ROLE-ROUTING | Role Routing & Initial Operating Procedures | `governance/roles/ROLE_ROUTING_AND_PROCEDURES.md` | DRAFT_FOR_FOUNDER_AND_COO_REVIEW / 0.1; observed blob SHA `cce85b5bf5ca14329ba0540a7719e171bd867b60` | Use as proposed routing design; verify latest version before each triage. |
| REF-COO-SOP | COO Triage SOP | `governance/coo/COO_TRIAGE_SOP.md` | DRAFT_FOR_FOUNDER_AND_COO_REVIEW / 0.1 | Proposed procedure; not self-approving. |
| REF-MANUAL-TESTS | COO Triage Manual Test Plan | `governance/coo/MANUAL_TEST_PLAN.md` | DRAFT_FOR_FOUNDER_AND_COO_REVIEW / 0.1 | Test protocol and recorded outcomes. |
| REF-FOUNDER-DECISIONS | Founder decisions/delegations | Canonical Notion decision records and linked GitHub records | Canonical page IDs/approval state require confirmation and pinning | Retrieve latest applicable decision; do not infer approval from a page title or workspace search result. |
| REF-SECURITY | Security and privacy policies / audit findings | Approved Notion records and repository security artifacts | Exact canonical approved references must be pinned | Use for security boundaries; missing source blocks affected action. |
| REF-REQUEST | Original request and intake receipt | Request-specific GitHub Issue and its history | Per-request | Immutable primary statement of requested work and restrictions. |
| REF-TECH-EVIDENCE | Source, tests, PRs, workflow runs, commits | Request-linked GitHub artifacts | Per-request/current revision | Proves repository state only; does not by itself prove live application behavior. |

## 3. Notion source pinning requirement

For every Notion reference used in an actual decision, record:
- canonical page URL and page title;
- page owner and approval status;
- version/effective date or last-updated timestamp;
- exact section/block relied upon;
- retrieval timestamp (UTC);
- whether the record is a Founder decision, approved policy, draft, or informational note.

Do not rely on search snippets alone. Fetch and read the actual page. If canonical URL, approval status or effective date is not verifiable, mark it `MISSING` or `CONFLICT`.

## 4. Per-request Reference Review Log

Copy this section into each triage record:

| Ref ID | Canonical source/version | Sections reviewed | Result | Rule used / relevance | Evidence URL | Reviewer/time UTC |
|---|---|---|---|---|---|---|
| | | | REVIEWED / CONFLICT / MISSING / NOT_APPLICABLE | | | |

## 5. Registry maintenance

- Recheck the source on every new triage; never assume a cached copy is current.
- Record content SHA for GitHub files and page last-updated/version for Notion.
- Preserve prior versions and review records.
- Changes to authority, approval status or precedence require explicit Founder review.
- COO may propose registry updates but cannot promote their own draft to Founder-approved policy.
