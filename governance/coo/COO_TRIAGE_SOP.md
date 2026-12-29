# San3a — COO Triage Standard Operating Procedure

**Status:** DRAFT_FOR_FOUNDER_AND_COO_REVIEW  
**Version:** 0.1  
**Owner:** COO  
**Applies to:** Founder-originated and approved San3a work requests  
**Execution boundary:** This SOP defines the required human/agent procedure. It does not itself create an autonomous COO runtime or grant permissions.

## 1. Purpose

Convert a registered request into a traceable, evidence-backed disposition and, only when authorized, a controlled planning handover. Intake receipt is not approval. Planning approval is not execution authorization.

## 2. Required inputs

The COO must retrieve and preserve:
1. Original GitHub Issue URL, number, complete body, author, timestamps, labels, comments and edit history available through GitHub.
2. Intake receipt and Request ID, including source/authority evidence, duplicate result and restriction flags.
3. Current Founder decisions/delegations and relevant Notion records.
4. Current governance policies, role catalogue, routing procedures and applicable SOPs.
5. Related open/closed Issues, PRs, commits, workflow runs, tests and prior decision records.
6. Current cost/capacity constraints and any explicit approval evidence relevant to the requested action.

If a required source cannot be accessed, record `MISSING` or `UNAVAILABLE`; never infer its contents.

## 3. Reference precedence

Apply the following precedence, while honoring explicit scope and effective dates:
1. Latest explicit Founder decision or approval applicable to this request.
2. Approved policies, security boundaries and reserved-authority rules.
3. Approved role charter / RACI and delegation matrix.
4. Approved SOPs and workflow controls.
5. Original request and its immutable history.
6. Technical artifacts and test evidence describing current system state.

A lower-level document cannot override a higher-level restriction. A newer document does not automatically supersede an older one unless its authority, scope and effective date establish that it does. If status, version, authority or precedence is ambiguous, mark `CONFLICT` and escalate; do not choose whichever interpretation is convenient.

## 4. Mandatory sequence

### Gate 0 — Intake boundary
- Confirm the request ID and original Issue.
- Distinguish a real request from a test fixture, example, duplicate or automated receipt.
- Preserve original text; never replace it with a summary.
- Identify restrictions in the original request and intake receipt.
- If the request explicitly tests a gate or prohibits forwarding, keep it in the test path and do not treat it as an operational work request.

### Gate 1 — Identity and authority
- Verify requester identity/association evidence available from GitHub.
- Treat GitHub OWNER association as repository association evidence only, not blanket approval for restricted actions.
- Check whether the requested decision is delegated to COO or reserved to Founder.
- Require explicit, request-scoped approval for restricted actions. Silence, prior unrelated approval, account ownership or an intake receipt is not approval.

### Gate 2 — Reference review
- Read all applicable references from the Reference Registry.
- Record exact title, canonical URL/path, version/status, commit SHA or last-updated timestamp, sections reviewed and result.
- Use `REVIEWED`, `CONFLICT`, `MISSING`, or `NOT_APPLICABLE` with a reason.
- A link without evidence of content review does not count as reviewed.

### Gate 3 — Request analysis
Document:
- Problem and intended outcome.
- Scope-in and scope-out.
- Affected product/domain/components.
- Acceptance criteria and measurable evidence.
- Priority and rationale.
- Duplicate/related work findings.
- Dependencies and prerequisites.
- Operational, technical, security, privacy and commercial risks.
- Estimated time/cost/capacity; distinguish estimate from actual cost and use `UNAVAILABLE` when unknown.
- Restrictions, required approvals and actions expressly prohibited.

### Gate 4 — Disposition
Choose exactly one:
- `APPROVED_FOR_PLANNING`
- `RETURNED_FOR_CORRECTION`
- `BLOCKED`
- `ON_HOLD`
- `DUPLICATE`
- `REJECTED`
- `ESCALATED_TO_FOUNDER`

Record the reason, evidence, applicable policy, unresolved items, owner and next action. Do not use `APPROVED_FOR_PLANNING` if any blocking authority or policy condition is unresolved.

### Gate 5 — Planning handover
Only after `APPROVED_FOR_PLANNING`:
- Create or update a linked planning record; preserve the original request.
- Transfer the approved scope, acceptance criteria, risk/dependency register, cost treatment, constraints, reference log and evidence links.
- Name the accountable coordinator and domain owners.
- Explicitly state that planning approval does not authorize execution.
- Obtain evidence that the receiving role accepted the handover.

### Gate 6 — Execution authorization boundary
Before any execution assignment, verify separate execution authorization where required, named executor/reviewer, cost ceiling, scope, prerequisites and permitted tools. Restricted work remains blocked until the required explicit approval is linked to the request. Never perform production, DB/schema/migration, Auth/RLS, secrets, permissions or paid-service actions without the applicable separate authorization.

## 5. Required records per request

Create and link:
1. `Reference Review Log`
2. `Triage Assessment`
3. `Decision Traceability Record`
4. `Evidence Index`
5. Planning handover record, only if permitted.

Every record must carry Request ID, parent Issue URL, actor/role, timestamp in UTC, status, evidence links and revision history.

## 6. Decision traceability fields

For every decision record:
- Decision ID and Request ID.
- Exact disposition and timestamp.
- Decision maker and authority basis.
- Reference ID, version/status, section and quoted/paraphrased rule.
- Evidence that the rule applies to this request.
- Alternatives considered and reason not selected.
- Conditions, expiry/review point and next owner.
- Independent review result, where required.

## 7. Independent review

COO requests an independent review for material, restricted, disputed or high-risk decisions and for sampled routine decisions. The reviewer must not be the executor or review their own work. The reviewer reports findings directly to COO and cites the underlying artifact/evidence. The reviewer does not grant Founder-reserved approval.

## 8. Reporting and truthful status

Reports must distinguish `COMPLETED`, `ATTEMPTED`, `PROPOSED`, `BLOCKED`, and `UNVERIFIED`. Submission is not acceptance. A workflow success is not proof of application behavior. Actual cost must be evidenced; otherwise use `UNAVAILABLE`.

## 9. Stop conditions

Stop the affected path and escalate when:
- required reference or approval is missing;
- policy/decision conflict exists;
- request scope is ambiguous in a material way;
- action exceeds delegated authority;
- cost, data access or production impact is unknown;
- evidence is insufficient to support a safe disposition.

## 10. Current implementation status

This SOP is a proposed governance document pending Founder/COO review. Its presence in GitHub does not prove automated enforcement. Until a tested policy gate and durable decision log exist, compliance is demonstrated by manually completed records and independent review.