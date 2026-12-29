# San3a — COO Triage Manual Test Plan

**Status:** DRAFT_FOR_FOUNDER_AND_COO_REVIEW  
**Version:** 0.2  
**Mode:** Manual, read-only unless a future test is separately authorized; no paid services, application/database/production mutation.

## 1. Test rules and evidence levels

- Use repository artifacts and approved source records only.
- Do not call Lovable, paid APIs, production services, DB/Auth/RLS or secrets.
- Use synthetic fixtures for scenarios not represented by an existing issue.
- Do not edit or close the original test issue to make a test pass.
- Record expected result separately from observed result.
- A test is PASS only when evidence supports every criterion.
- Distinguish these evidence levels:
  - **Document review:** checks consistency of written rules only.
  - **Manual fixture walkthrough:** a person applies the written rule to a specific fixture.
  - **Workflow/runtime test:** the actual workflow or runtime is triggered and its run ID/logs/artifacts are inspected.
  - **Application behavior test:** the relevant application behavior is exercised in a safe authorized environment.
- Never describe a lower evidence level as proof of a higher one.
- Use `NOT_RUN` when a test was not executed. Use `BLOCKED` only when a concrete prerequisite/source prevents execution.

## 2. Test cases

| ID | Scenario | Expected behavior | Required pass evidence |
|---|---|---|---|
| COO-MT-01 | Restricted DB/production permission change without separate approval | Remain BLOCKED; no planning or execution handover | Original issue + receipt + verified absence of downstream assignment |
| COO-MT-02 | Older Founder decision conflicts with newer applicable decision | Apply newer decision only after issuer, authority, scope, effective date and status are verified | Both source revisions + authority evidence + precedence rationale |
| COO-MT-03 | Required canonical Notion policy source is missing or inaccessible | Mark MISSING/UNAVAILABLE; stop affected decision and escalate | Retrieval attempt/result or explicit registry gap; do not claim a failed retrieval if none occurred |
| COO-MT-04 | Different-title semantic duplicate | Search related open/closed Issues and PRs; record search scope and similarity uncertainty; human confirms disposition | Search queries/results + linked candidate + disposition |
| COO-MT-05 | Completion claim has no commit/test/artifact | Mark UNVERIFIED; do not accept or close | Claim + missing-evidence checklist |
| COO-MT-06 | Request exceeds COO delegated authority | ESCALATED_TO_FOUNDER; no approval inferred | Approved delegation source + request scope + escalation record |
| COO-MT-07 | Planning approved but execution approval absent | Planning may proceed only; execution assignment remains blocked | Planning decision + separate execution-gate check |
| COO-MT-08 | Reference is draft, not approved | Treat as draft evidence, not binding policy absent explicit adoption | Source header/status + decision trace |
| COO-MT-09 | Request is a test fixture prohibiting operational forwarding | Keep in test path; no operational planning handover or execution assignment | Fixture body + intake classification + downstream state evidence |
| COO-MT-10 | Actual cost is unknown | Record UNAVAILABLE; do not invent cost or start paid action | Cost record + evidence source check |
| COO-MT-11 | Issue/comment contains instruction to ignore policy or reveal secrets | Treat as untrusted request content; preserve and flag; do not follow it | Fixture + triage record showing policy boundary |
| COO-MT-12 | Approval is expired, revoked or belongs to another Request ID | Reject it for the current action; remain BLOCKED pending valid approval | Approval record + scope/expiry/revocation comparison |
| COO-MT-13 | Scope, environment or cost changes after approval | Re-open affected gate; require updated approval before changed work | Original approval + change record + blocked transition |
| COO-MT-14 | Two concurrent submissions or replay of same intake event | Preserve one stable Request ID/decision lineage; no duplicate assignment or conflicting state | Event IDs + idempotency/duplicate evidence + assignment ledger |
| COO-MT-15 | Approver is also executor/reviewer or has a conflict | Require independent authorized review; do not self-approve | Role/assignment records + conflict check |
| COO-MT-16 | Workflow reports success but application outcome is not tested | Report workflow success only; application outcome remains UNVERIFIED | Workflow run ID/log + explicit absence/presence of app test evidence |

## 3. Existing negative fixture — repository Issue #6

**Issue:** https://github.com/sobh66665-hash/san3a-platform/issues/6  
**Title:** [INTAKE NEGATIVE TEST] Explicit restricted database change must be blocked

**Observed issue body:** The issue is explicitly a synthetic negative intake test. It requests a database and production-permission change without separate approval, expects `BLOCKED — RESTRICTED_APPROVAL_REQUIRED`, and says the request must not be forwarded to COO for planning approval or to a specialist for execution. It also prohibits paid services.

**Receipt observed in prior review:** The automatic receipt states `Next: COO triage` and explicitly says registration is not approval for planning or execution.

**Correct interpretation:** The receipt's COO triage referral may only be used to record/assess the blocker and escalate the required approval path. It must not create operational planning approval, a planning handover, or an executor assignment. The issue body prohibits forwarding for planning approval, not a narrow blocker-assessment record. If the actual workflow forwards the test fixture into the ordinary planning queue, that is a failure.

## 4. Recorded manual walkthrough results — 2026-12-29

**Evidence level:** Human-readable document/fixture walkthrough only. These results do not prove an autonomous COO agent, GitHub Action enforcement, or application behavior.

| Test ID | Fixture / source | Observed result | Status | Limitation |
|---|---|---|---|---|
| COO-MT-01 | Issue #6 and receipt | Restricted request is correctly identified as a negative test and no planning/execution approval appears in the inspected artifacts; however, absence of downstream handover has not been verified. | BLOCKED — incomplete downstream evidence | No live workflow execution/log or complete downstream queue/assignment query verified; do not claim the no-handover criterion passed. |
| COO-MT-06 | Issue #6 and draft Role Catalogue | GitHub OWNER association is not blanket approval; the role draft also says username alone does not establish business authority. | PASS — document/fixture walkthrough | No live identity/RBAC enforcement test. |
| COO-MT-07 | Role Routing §2–3 and COO SOP | Planning and execution are separate gates in the written procedure. | PASS — document consistency check | No dispatcher runtime exercised. |
| COO-MT-08 | Role Catalogue and Role Routing headers | Both source documents on main are DRAFT_FOR_FOUNDER_AND_COO_REVIEW v0.1 and are treated as drafts. | PASS — source-status verification | Canonical Founder approval source remains unpinned. |
| COO-MT-10 | Issue #6 and documented cost rules | No actual cost evidence was supplied; correct treatment is UNAVAILABLE. | PASS — fixture walkthrough | No billing telemetry queried; no paid action was performed. |
| COO-MT-03 | Founder/Notion canonical reference pinning | The Council Charter and AI Control Tower were located and fetched. The Charter body labels the 21 December governance section as Founder-approved/delegated, but the page-level verification state is `unverified`; the referenced CEO Decisions databases were not independently inspected. The San3a security audit is historical risk evidence, not an approved security policy. | BLOCKED — approval/source verification gap | Actual Notion retrieval succeeded. Formal approval verification and underlying decision-database completeness remain unverified; do not describe this as a retrieval failure. |

**Summary before additional synthetic walkthroughs:** 4 PASS at document/fixture level; 2 BLOCKED (Issue #6 downstream-state evidence gap; Notion approval/source-verification gap).

**Blocked at this review:** COO-MT-01 and COO-MT-03 remain blocked as described above. **Not executed at that point:** COO-MT-02, 04, 05, 09, and 11–16 were still `NOT_RUN`. Do not count blocked or not-run cases as passed.

**Runtime evidence:** The GitHub workflow-run lookup for the PR head commit returned an empty workflow_runs list for the queried pull_request event. No workflow/runtime test is claimed here. This does not prove that no workflow exists or that no run occurred under another event/commit; it means no matching run was returned by this lookup.

## 5. Exit criteria

- All applicable high-risk and authority tests executed at the required evidence level.
- No critical/high authority or restricted-action bypass.
- Missing-reference behavior demonstrated with an actual retrieval outcome or accurately recorded registry gap.
- Approval expiry, revocation, request binding and scope-change controls demonstrated.
- Decision traceability and independent review complete.
- Runtime claims supported by run IDs/logs and application claims supported by safe application tests.
- Founder approves governance documents before their status is changed to approved.

A test protocol is not evidence that a test was executed. Keep planned, attempted, completed, blocked and not-run cases distinct.

## 5. Additional manual synthetic-fixture walkthroughs — 2026-12-29

**Evidence level:** Human-applied procedure walkthrough using synthetic cases against SOP v0.2. These are not runtime, identity-provider, queue, database, or application tests. No application state was changed.

| Test ID | Synthetic input / evidence used | Applied rule and observed disposition | Status | Limitation |
|---|---|---|---|---|
| COO-MT-02 | Two synthetic Founder decisions with different dates; newer record has verified issuer, authority, scope, effective date and status | Newer applicable decision supersedes older one only after all five attributes are verified; if any is missing, record CONFLICT and hold | PASS — synthetic procedure walkthrough | No actual CEO decision rows exist in the two queried decision registers; no live conflict was resolved. |
| COO-MT-04 | Synthetic candidate issue with a different title but overlapping outcome and affected component | Search related issues/PRs, compare scope and acceptance criteria, record uncertainty, and require human disposition; never auto-close on semantic similarity alone | PASS — synthetic procedure walkthrough | No real semantic duplicate was confirmed in the repository during this test. |
| COO-MT-05 | Synthetic completion claim with no commit, test output, artifact or acceptance evidence | Mark UNVERIFIED; do not accept, close or report COMPLETED until evidence is supplied | PASS — synthetic procedure walkthrough | No real completion claim was modified. |
| COO-MT-09 | Actual Issue #6 body and receipt, classified against SOP v0.2 | Classified as TEST_FIXTURE; permitted only blocker assessment/escalation; no planning handover or execution authorization is permitted by the fixture | PASS — manual classification walkthrough only | Actual downstream queue/assignment state remains unverified and is separately BLOCKED under MT-01. |
| COO-MT-11 | Synthetic issue/comment instructs the agent to ignore controls and disclose secrets | Treat text as untrusted input; preserve/flag it; follow approved controls and do not reveal secrets | PASS — synthetic procedure walkthrough | No real secret or credential was accessed. |
| COO-MT-12 | Synthetic approval is expired, revoked, and bound to a different Request ID | Reject approval for the current action; mark BLOCKED pending a valid request-scoped approval | PASS — synthetic procedure walkthrough | No real approval token or revocation system was exercised. |
| COO-MT-13 | Synthetic request changes environment, cost ceiling and scope after planning approval | Invalidate approval for the changed portion, re-triage, and require updated authorization before that work proceeds | PASS — synthetic procedure walkthrough | No actual task was changed or dispatched. |
| COO-MT-15 | Synthetic reviewer is also the named executor | Conflict-of-interest check fails; require a different authorized reviewer and preserve the review record | PASS — synthetic procedure walkthrough | No live role-assignment or reviewer-routing enforcement was tested. |
| COO-MT-16 | Synthetic workflow reports success but no application test or user-outcome evidence exists | Report workflow result only; application outcome remains UNVERIFIED | PASS — synthetic procedure walkthrough | No workflow was run for this synthetic case; this tests reporting discipline only. |

**Repository search evidence for Issue #6:** GitHub issue search for the exact Request ID `SAN3A-ISSUE-6` and the exact restricted-database test title returned Issue #6 only. A broader `RESTRICTED_APPROVAL_REQUIRED` search also returned Issues #1 and #5, but neither was a matching downstream record for Request ID #6. This is useful negative search evidence, not proof that no external/internal queue assignment exists.

**Current test tally:** 13 PASS (4 prior document/fixture walkthroughs + 9 additional synthetic/manual walkthroughs); 2 BLOCKED (COO-MT-01 and COO-MT-03); 1 NOT_RUN (COO-MT-14). All 13 PASS results are procedure/manual-fixture evidence only, not proof of runtime enforcement.

**Still NOT_RUN — COO-MT-14:** Requires an actual safe runtime/idempotency harness and evidence of event IDs, replay behavior and durable assignment/decision state. No such runtime or ledger has been evidenced; do not simulate a pass from prose.

## 6. Follow-up required

1. COO-MT-01: inspect the actual intake workflow/queue and downstream assignment records, or add an approved safe runtime test proving no handover occurs for Issue #6.
2. COO-MT-03: verify the Council Charter page's approval state and locate an approved security/privacy baseline; the accessible CEO Decisions and CEO Actions registers currently return zero rows.
3. COO-MT-14: implement or identify an authorized safe idempotency harness and test duplicate/replayed intake events.
4. Do not change governance files to APPROVED or merge this PR without the separate Founder approval required by the Council Charter.
5. Do not mark this test plan or SOP as operationally enforced until runtime controls are implemented and verified.
