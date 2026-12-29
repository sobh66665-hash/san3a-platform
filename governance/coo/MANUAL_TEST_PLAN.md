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
- No downstream handover: PASS for this manual review; no planning/executor handover was created by this test.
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