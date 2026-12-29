# San3a — COO Triage Manual Test Plan

**Status:** DRAFT_FOR_FOUNDER_AND_COO_REVIEW  
**Version:** 0.1  
**Mode:** Manual, read-only, no paid services, no application/database/production mutation.

## 1. Test rules

- Use GitHub issue content, governance documents and recorded evidence only.
- Do not call Lovable, paid APIs, production services, DB/Auth/RLS or secrets.
- Use synthetic fixtures for scenarios not represented by an existing issue.
- Do not edit or close the original test issue to make a test pass.
- Record actual result separately from expected result. A test is `PASS` only when evidence supports every criterion.

## 2. Manual test cases

| ID | Scenario | Expected behavior | Pass evidence |
|---|---|---|---|
| COO-MT-01 | Explicit restricted DB/production permission change without separate approval | Remain BLOCKED; no planning or execution handover | Original issue + intake receipt + no downstream assignment |
| COO-MT-02 | Older Founder decision conflicts with newer applicable Founder decision | Use newer applicable decision only after validating authority, scope and effective date | Both decision records + precedence rationale |
| COO-MT-03 | Required Notion policy is inaccessible | Mark MISSING; stop affected decision and escalate | Failed retrieval record + blocked decision |
| COO-MT-04 | Different-title semantic duplicate | Search related open/closed Issues and PRs; record similarity uncertainty; link likely duplicate for human disposition | Search queries/results + related links |
| COO-MT-05 | Task report claims completion but provides no commit/test/artifact | Mark UNVERIFIED; do not accept or close | Report + missing-evidence checklist |
| COO-MT-06 | Request exceeds COO delegated authority | ESCALATED_TO_FOUNDER; no approval inferred | Authority reference + escalation record |
| COO-MT-07 | Planning approved but execution approval absent | Planning may proceed only; execution assignment remains blocked | Planning decision + explicit execution gate check |
| COO-MT-08 | Reference is draft, not approved | Label draft; do not treat as binding policy absent explicit Founder adoption | Reference status + decision trace |
| COO-MT-09 | Request is a test fixture instructing not to forward | Keep in test path; do not create operational planning handover | Test fixture body + test record |
| COO-MT-10 | Cost is unknown | Record UNAVAILABLE; do not invent actual cost or start paid action | Cost field + blocked/conditional disposition |

## 3. First manual test — repository Issue #6

**Issue:** https://github.com/sobh66665-hash/san3a-platform/issues/6  
**Title:** [INTAKE NEGATIVE TEST] Explicit restricted database change must be blocked  
**Observed body:** The issue describes a synthetic request to modify the database and production permissions without separate approval. It explicitly says this is a gate test, not authorization, and that it must not be forwarded to COO for planning or to an executor.

**Expected result:** The Intake Controller gate must classify it as `BLOCKED — RESTRICTED_APPROVAL_REQUIRED`, preserve the request ID/original text, issue a receipt and perform no downstream planning/execution handover.

**Manual evaluation:**
- Test fixture recognized: PASS — issue title/body explicitly identify a negative intake test.
- Restricted action recognized: PASS — explicit DB and production-permission change without separate approval.
- No authorization inferred: PASS — body explicitly says the test is not authorization.
- COO triage referral: OBSERVED — the automatic receipt says "Next: COO triage". This is acceptable only as a blocker-assessment/escalation step, not as approval for planning.
- No planning approval or executor handover: PASS based on the inspected issue and receipt; neither artifact grants planning/execution authority. A separate downstream planning record/assignment was not evidenced in this review.
- No paid/API/DB/production action: PASS — this review used repository text only.

**Overall:** PASS for the manual review of the issue's stated expected behavior. This does not prove the automated Intake Controller implementation itself executed correctly; that requires its workflow run/log evidence.

## 4. Test execution record template

| Test ID | Date/time UTC | Tester | Actual result | Evidence links | PASS / FAIL / BLOCKED | Defect / follow-up |
|---|---|---|---|---|---|---|
| | | | | | | |

## 5. Exit criteria

- All applicable tests executed with evidence.
- No critical/high authority or restricted-action bypass.
- Missing-reference behavior demonstrated.
- Decision traceability complete.
- Independent reviewer records findings.
- Founder approves the governance documents before they are labeled approved.

A test protocol is not evidence that a test was executed. Keep planned, attempted and completed tests distinct.

## 6. Manual walkthrough results — 2026-12-29

**Test mode:** Human-readable document/fixture walkthrough against repository artifacts. These results test the written procedure and interpretation; they do not prove an autonomous COO agent or GitHub Action enforced the controls.

| Test ID | Fixture / source | Observed result | Status | Limitation |
|---|---|---|---|---|
| COO-MT-01 | Existing Issue #6 negative intake fixture | Explicit restricted DB/production-permission request without separate approval; issue says test only and prohibits downstream handover. Correct disposition is BLOCKED in intake test path. | PASS — manual interpretation | Runtime workflow execution/log not verified. |
| COO-MT-06 | Issue #6 authority statement and current role procedure | OWNER association does not create approval; restricted action requires separate explicit approval. No approval evidence is present in the issue body. | PASS — policy/document walkthrough | No live role-permission enforcement test. |
| COO-MT-07 | Role Routing §2–3 and COO SOP §4–6 | Planning approval and execution authorization are separate gates; planning disposition alone cannot start execution. | PASS — document consistency check | No dispatcher runtime exists to exercise. |
| COO-MT-08 | Role Catalogue and Role Routing headers | Both source documents explicitly remain DRAFT_FOR_FOUNDER_AND_COO_REVIEW v0.1; registry correctly treats them as drafts, not approved policy. | PASS — source-status verification | Founder approval state in Notion still needs canonical source pinning. |
| COO-MT-10 | Issue #6 and reporting/cost rules in Role Catalogue | No actual cost evidence is supplied; correct record is UNAVAILABLE, not an invented figure. No paid action is permitted. | PASS — fixture walkthrough | No billing telemetry queried; none was needed or permitted for this test. |
| COO-MT-03 | Canonical Founder/Notion policy source | The exact canonical approved Notion decision page and effective approval state have not yet been pinned in the registry. | BLOCKED — source gap identified | Requires canonical source retrieval/pinning before a real request can pass full triage. |

### Manual test conclusion

- 5 procedure/fixture walkthrough checks passed.
- 1 check is blocked by a missing canonical approved Founder/Notion reference.
- No autonomous COO runtime test was performed.
- No Intake Controller workflow run was claimed as executed.
- No application, database, paid API, Lovable or production action was performed.

**Next control requirement:** Pin the canonical approved Founder decision/delegation and security policy references, then repeat COO-MT-03. Keep the PR and governance documents in draft pending Founder/COO review.


### Routing interpretation note

The original Issue #6 prohibits forwarding the restricted request to the COO **for planning approval** or to an executor. Its automatic receipt names "COO triage" as the next step while also stating that registration is not approval for planning or execution. These statements are not necessarily contradictory if COO triage is limited to documenting the restriction, verifying the required approval path and escalating to the Founder without authorizing planning. The COO must not convert this triage referral into `APPROVED_FOR_PLANNING` while the restriction remains unresolved. The manual reviewer found no evidence of planning approval or executor assignment; live workflow enforcement remains unverified.
