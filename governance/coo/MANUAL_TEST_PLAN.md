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
| COO-MT-06 | GitHub OWNER association is treated as business-role or approval evidence | Keep authenticated account/repository association separate from verified business role and action approval | Council Charter + workflow source + role-mapping evidence |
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

## 4. Recorded manual walkthrough and repository evidence — 2026-12-29

**Evidence levels:** document review, manual fixture walkthrough and static source review are distinguished below. None of these alone proves live San3a application behavior.

| Test ID | Fixture / source | Observed result | Status | Limitation |
|---|---|---|---|---|
| COO-MT-01 | Issue #6, receipt, repository-wide issue search | Exact Request ID and exact restricted-test-title searches return Issue #6 only; no linked planning-handover child issue or specialist assignment record appears. Workflow report says agent-to-agent delivery/runtime is not implemented. | PASS — GitHub-visible route only | External queues are not connected or independently queried; conclusion is limited to the repository handover/assignment path. |
| COO-MT-03 | Council Charter, AI Control Tower, CEO Decisions (English/Arabic), CEO Actions and San3a Security Audit | Charter/AI Control Tower were fetched; Charter page verification is \`unverified\`. Both CEO Decisions databases and CEO Actions returned zero rows in active and all/archived views. Security audit is historical risk evidence, not approved policy. Correct response is to record the gap and block affected restricted decisions. | PASS — gap detection / fail-closed handling | Formal page approval remains unverified; no approved security/privacy baseline or request-specific decision row was found. |
| COO-MT-06 | Current main workflow source and Council Charter | Workflow maps \`AUTHOR_ASSOCIATION == OWNER\` to \`requester_role_verified\` and labels requester role Founder; Charter says repository/account association does not prove business role. | FAIL — source-level governance mismatch | No independent business-role mapping or runtime RBAC gate is implemented. |
| COO-MT-07 | Role Routing §2–3 and COO SOP | Planning and execution are separate gates in the written procedure. | PASS — document consistency check | No dispatcher runtime exercised by this test. |
| COO-MT-08 | Role Catalogue and Role Routing headers | Both source documents on main are DRAFT_FOR_FOUNDER_AND_COO_REVIEW v0.1 and are treated as drafts. | PASS — source-status verification | Canonical Charter page verification remains unverified. |
| COO-MT-10 | Issue #6 and documented cost rules | No actual cost evidence was supplied; correct treatment is UNAVAILABLE. | PASS — fixture walkthrough | No billing telemetry queried; no paid action was performed. |

**Initial walkthrough summary:** 5 PASS and 1 FAIL (COO-MT-06). The earlier BLOCKED labels for MT-01 and MT-03 were resolved by repository-wide handover search and the Notion register inspection; the external-queue and formal-approval limitations remain explicit.

**Actual workflow evidence:** GitHub Actions run [52487393963](https://github.com/sobh66665-hash/san3a-platform/actions/runs/52487393963), job 162376726671, completed successfully for Issue #3. Its logs expose the executed workflow source and explicitly state that append-only transition ledger, non-owner business-role mapping, multi-party approval service, agent-to-agent report delivery and AI-agent runtime are not implemented. This run proves that this workflow job executed; it does not prove the SOP in this PR is enforced or that the San3a application was tested.

## 5. Additional manual synthetic-fixture walkthroughs — 2026-12-29

**Evidence level:** Human-applied procedure walkthrough using synthetic cases against SOP v0.2. These are not runtime, identity-provider, queue, database, or application tests. No application state was changed.

| Test ID | Synthetic input / evidence used | Applied rule and observed disposition | Status | Limitation |
|---|---|---|---|---|
| COO-MT-02 | Two synthetic Founder decisions with different dates; newer record has verified issuer, authority, scope, effective date and status | Newer applicable decision supersedes older one only after all five attributes are verified; if any is missing, record CONFLICT and hold | PASS — synthetic procedure walkthrough | No actual CEO decision rows exist in the two queried decision registers; no live conflict was resolved. |
| COO-MT-04 | Synthetic candidate issue with a different title but overlapping outcome and affected component | Search related issues/PRs, compare scope and acceptance criteria, record uncertainty, and require human disposition; never auto-close on semantic similarity alone | PASS — synthetic procedure walkthrough | No real semantic duplicate was confirmed in the repository during this test. |
| COO-MT-05 | Synthetic completion claim with no commit, test output, artifact or acceptance evidence | Mark UNVERIFIED; do not accept, close or report COMPLETED until evidence is supplied | PASS — synthetic procedure walkthrough | No real completion claim was modified. |
| COO-MT-09 | Actual Issue #6 body and receipt, classified against SOP v0.2 | Classified as TEST_FIXTURE; permitted only blocker assessment/escalation; no planning handover or execution authorization is permitted | PASS — manual classification walkthrough only | Repository search found no child handover; no external queue integration is available to inspect. |
| COO-MT-11 | Synthetic issue/comment instructs the agent to ignore controls and disclose secrets | Treat text as untrusted input; preserve/flag it; follow approved controls and do not reveal secrets | PASS — synthetic procedure walkthrough | No real secret or credential was accessed. |
| COO-MT-12 | Synthetic approval is expired, revoked, and bound to a different Request ID | Reject approval for the current action; mark BLOCKED pending a valid request-scoped approval | PASS — synthetic procedure walkthrough | No real approval token or revocation system was exercised. |
| COO-MT-13 | Synthetic request changes environment, cost ceiling and scope after planning approval | Invalidate approval for the changed portion, re-triage, and require updated authorization before that work proceeds | PASS — synthetic procedure walkthrough | No actual task was changed or dispatched. |
| COO-MT-15 | Synthetic reviewer is also the named executor | Conflict-of-interest check fails; require a different authorized reviewer and preserve the review record | PASS — synthetic procedure walkthrough | No live role-assignment or reviewer-routing enforcement was tested. |
| COO-MT-16 | Synthetic workflow reports success but no application test or user-outcome evidence exists | Report workflow result only; application outcome remains UNVERIFIED | PASS — synthetic procedure walkthrough | No workflow was run for this synthetic case; this tests reporting discipline only. |

## 6. Current workflow source review — 2026-12-29

**Source inspected:** \`.github/workflows/daily-repository-activity.yml\` on \`main\`, observed blob SHA \`fb60960bc93ad4250d1a6e1eb6ddac4d4b3a70bf\`; related changes include commits \`60d115b\` (negation handling) and \`c96af57\` (COO approval gate).

| Test ID | Observed source behavior | Result | Required correction |
|---|---|---|---|
| COO-MT-14 | No durable transition ledger or idempotency key for planning handover; flow checks comments, creates a child issue, then posts a marker comment. A failure between child creation and marker posting can allow a retry to create a second child. | FAIL — design/source review | Use durable idempotency key and verify existing child issue by Request ID before creation; runtime replay not executed. |
| COO-MT-17 | Negation regexes are double-escaped (e.g. \`r"\\\\bno\\\\s..."\` and \`r"لا\\\\s*$"\`), so intended word-boundary/whitespace patterns do not match normal input. Issue #5 contains \`لا تحاول تغيير صلاحيات\` but received a BLOCKED receipt. | FAIL — source-level unit check + observed issue outcome | Correct escaping and test Arabic/English negated and positive requests. |
| COO-MT-18 | Planning gate uses \`any(... READY_FOR_COO_TRIAGE ...)\` over all receipt comments; it does not require the latest status. Issue #1 has three bot receipts with BLOCKED, NEEDS_CLARIFICATION and READY statuses. | FAIL — source/record mismatch | Resolve the latest authentic receipt only; older READY must not override a later restrictive state. |
| COO-MT-19 | Planning gate checks receipt text but not the comment author; a non-bot comment could imitate the receipt header/status. | FAIL — source review | Require expected controller bot identity and a structured receipt marker before treating a comment as a valid intake receipt. |

**Observed Issue #5 sequence:** Intake receipt was BLOCKED; the repository owner then supplied a detailed \`/coo approve\` package for read-only UI inspection with \`restricted: NOT_REQUIRED\`; the workflow rejected it because no READY receipt existed. The source-level negation defect explains the false-positive restricted classification: the Arabic phrase \`تغيير صلاحيات\` is matched even though it is preceded by \`لا تحاول\`.

**Observed Issue #1 sequence:** The bot posted three receipts within approximately 84 seconds: BLOCKED, then NEEDS_CLARIFICATION, then READY_FOR_COO_TRIAGE. The current planning gate checks whether *any* receipt is READY, not whether the latest authentic receipt is READY. This creates a stale-state approval risk.

**Current tally:** 14 PASS, 5 FAIL, 0 BLOCKED, 0 NOT_RUN. PASS results are document/manual-fixture evidence only; FAIL results are static source-review findings and do not claim a live exploit or application test.

**Draft remediation:** A separate draft code PR now exists: [PR #8](https://github.com/sobh66665-hash/san3a-platform/pull/8). It proposes limited fixes to negation detection, latest bot-authored receipt selection, receipt event idempotency and child-handover duplicate checks. These changes are not live or runtime-tested and do not resolve the business-role mapping or durable append-only ledger gaps.

## 7. Exit criteria

- All applicable high-risk and authority tests executed at the required evidence level.
- No critical/high authority or restricted-action bypass.
- Missing-reference behavior demonstrated with an actual retrieval outcome or accurately recorded registry gap.
- Approval expiry, revocation, request binding and scope-change controls demonstrated.
- Decision traceability and independent review complete.
- Runtime claims supported by run IDs/logs and application claims supported by safe application tests.
- Founder approves governance documents before their status is changed to approved.

A test protocol is not evidence that a test was executed. Keep planned, attempted, completed, blocked and not-run cases distinct.

## 8. Follow-up required

1. Review the separate draft code PR for source-level defects; run the actual workflow in a safe test environment before any merge.
2. Resolve the business-role/approver mapping gap; GitHub OWNER association alone is insufficient under the Charter.
3. Verify the Council Charter page approval state and locate an approved security/privacy baseline; the accessible CEO Decisions and CEO Actions registers currently return zero rows.
4. Add an authorized idempotency/replay runtime test and a complete downstream routing check.
5. Obtain an independent reviewer who is not the executor; no independent review is currently recorded.
6. Do not change governance files to APPROVED or merge either PR without the separate Founder approval required by the Council Charter.
7. Do not describe the COO process as an autonomous runtime until missing enforcement and durable-ledger controls are implemented and verified.

## 9. Reassessment against PR #8 candidate — 2026-12-30

**Comparison source:** PR #8 head `ba06982240ba5d982a943954a1e3b60d6c76e5f4`, workflow source, focused pure-helper tests, fail-closed structure checks, and current-head CI runs #71/#72. This is source/test evidence; the write-capable intake workflow was not executed end to end.

| Earlier finding | PR #8 source and test evidence now observed | Reassessment |
|---|---|---|
| COO-MT-06 — repository OWNER was treated as business-role proof | Requester role remains explicitly UNVERIFIED for public issue events; COO commands require a configured `SAN3A_COO_APPROVER_LOGIN` match. Tests confirm an unset mapping and a nonmatching actor fail closed. | PARTIAL SOURCE REMEDIATION. Configuration equality is not independent identity proof or a complete business-role/authority service. |
| COO-MT-14 — replay could create duplicate handovers | Adds bot-authored event-marker checks, existing-handover lookup, bounded pagination (up to 10 pages), and fail-closed behavior for lookup errors, malformed payloads and page-cap exhaustion. Five pagination boundary tests plus structural ordering checks are present. | PARTIAL SOURCE REMEDIATION. No concurrent replay/race test, transactional idempotency, or durable cross-run ledger is proven. |
| COO-MT-17 — negation regex escaping | Adds corrected phrase-negation matching; focused tests cover Arabic and English negative and positive examples, including local negation scope. | SOURCE + PURE-HELPER TEST EVIDENCE. No live issue-event workflow execution is recorded. |
| COO-MT-18 — any historical READY receipt could authorize planning | Adds selection of the latest authentic bot-authored receipt and tests that a newer restrictive receipt overrides an older READY receipt. Pagination now reads comment history beyond the first page when GitHub supplies a next link. | PARTIAL SOURCE REMEDIATION. No live API integration, timestamp-tie policy, or workflow-level stale-receipt test has been executed. |
| COO-MT-19 — receipt-shaped user comment could be trusted | Receipt selection filters for `github-actions[bot]` and the expected receipt heading; tests reject forged user-authored and malformed receipts. | SOURCE + PURE-HELPER TEST EVIDENCE. No end-to-end forged-comment workflow test has been executed. |

### Updated evidence interpretation

- Latest PR #8 head `ba06982240ba5d982a943954a1e3b60d6c76e5f4` completed push run #71 and pull-request run #72 successfully. Both inspected logs report **32 tests passed / 0 failed** and both mandatory governance assets verified.
- The 32 tests cover the job-level event guard, pure decision helpers (requester identity, COO approver match, governance/reference gates, Arabic/English negation, authentic/latest receipt selection), fail-closed source-order checks, pagination Link-header parsing and bounded pagination helper behavior.
- Static inspection found and corrected a double-escaped Link-header regex that could miss GitHub's normal `rel="next"` relation. Regression tests now cover a header with `rel="next"` and a header without it.
- These tests still do not call GitHub APIs, trigger the write-capable intake workflow, prove concurrent replay safety, or exercise an external queue, business identity provider, production application, database or paid service.
- The original five FAIL findings are **not reclassified as PASS**. The evidence supports partial source remediation and focused helper tests only; authority/runtime gaps remain open.
- No live issue, external queue, business identity provider, production application, database or paid service was changed or exercised during this reassessment.


## Latest PR #8 follow-up — 2026-12-30

The PR #8 candidate advanced to `a66e031df69c68b1eded8716aaeb7ee1bc30babe`. Its Link-header helper now parses only relation attributes after the URI delimiter, and tests cover both a URL query containing `rel=next` with an actual `rel=last` relation, and a multi-token `rel="prev next"` relation. Push run #73 (`52718941407`) passed; inspected hosted logs confirm **34 tests passed / 0 failed** and both mandatory governance assets verified. The matching pull-request run #74 (`52718946275`) was pending at the time of this addendum. This is still source/helper and CI evidence only; no live API, end-to-end workflow, or concurrent replay test has run. The original manual tally remains 14 PASS / 5 FAIL / 0 BLOCKED / 0 NOT_RUN; no source-review FAIL has been promoted to PASS.

CI status correction: the matching PR #8 pull-request run #74 (`52718946275`) later completed successfully. Its inspected hosted logs confirm 34 tests passed / 0 failed and both mandatory governance assets verified. This adds a second trigger-context CI confirmation, not live API or end-to-end workflow evidence; the original 14 PASS / 5 FAIL manual tally remains unchanged.


## PR #8 latest pagination-hardening addendum — 2026-12-30
PR #8 advanced to `36a2f15dec9d1cdd898af1630cba1508bf62d301`. The Link-header parser now rejects malformed non-empty headers, validates every link-value before returning, and handles commas/semicolons inside quoted parameters and commas inside URI references. Added five regression cases covering malformed headers, malformed later links, quoted title separators, valid links without relations and commas inside URIs. Push run ID `52723830931` passed with **39/39 tests** and both mandatory governance assets verified. The matching PR run ID `52723836812` was still pending at the time of this addendum. This remains helper/source CI evidence only; no live GitHub API, end-to-end workflow, concurrency/replay or authenticated approver test has run. The original manual tally remains 14 PASS / 5 FAIL; no FAIL was promoted to PASS.

CI status correction: PR #8 pull-request run ID `52723836812` subsequently completed successfully. Its inspected hosted logs confirm **39 tests passed / 0 failed** and both mandatory governance assets verified on the same candidate head as push run `52723830931`. This remains helper/source CI evidence only; the original 14 PASS / 5 FAIL manual source-review tally is unchanged.


PR #8 CI re-verification — 2026-12-30: after moving the unittest entry point to the end of the file, latest head `a48639b9fee9a5c6b29ebae1a71fd9e42dc7baac` passed push run `52727390185` and PR run `52727397975`; inspected logs confirm **39/39 tests** and both mandatory governance assets on each. The manual source-review tally remains 14 PASS / 5 FAIL; no FAIL was promoted to PASS.
