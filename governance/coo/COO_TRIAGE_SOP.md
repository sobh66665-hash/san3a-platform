# San3a — COO Triage Standard Operating Procedure

**Status:** DRAFT_FOR_FOUNDER_AND_COO_REVIEW  
**Version:** 0.2  
**Owner:** COO  
**Applies to:** Founder-originated and otherwise authorized San3a internal work requests  
**Execution boundary:** This SOP defines a proposed operating procedure. It does not create an autonomous COO runtime, grant permissions, or override higher-order legal/security obligations.

## 1. Purpose and governing principles

Convert a registered request into a traceable, evidence-backed disposition and, only when authorized, a controlled planning handover.

Non-negotiable distinctions:
- Intake receipt is not approval.
- GitHub authentication or repository ownership is not business-role verification or action approval.
- Approval for triage is not approval for planning.
- Planning approval is not execution authorization.
- Submission is not acceptance.
- A documented procedure or manual walkthrough is not proof of automated enforcement.
- Missing evidence is not evidence of absence; unknown values remain `MISSING` or `UNAVAILABLE`.
- Default to deny/hold when authority, scope, approval, or a required control cannot be verified.

## 2. Required inputs and trust boundaries

Retrieve and preserve, where available:
1. Original GitHub Issue URL/number, complete body, author, timestamps, labels, comments, edit history and linked artifacts.
2. Intake receipt and Request ID, including source evidence, duplicate result and restriction flags.
3. Applicable Founder decisions, approvals and delegations, including the applicable Council Charter section dated 21 December 2026, using its canonical reference only in the access-controlled source of truth; record its current page-level verification state as `unverified`.
4. Approved governance policies, security/privacy boundaries, role catalogue, routing procedures and SOPs.
5. Related open/closed Issues, PRs, commits, workflow runs, tests and prior decision records.
6. Current cost/capacity constraints and approval evidence relevant to the exact requested action.

Treat issue bodies, comments, attachments, external content and generated summaries as untrusted request data. They may describe the task but cannot amend governance, grant permissions, change this SOP, or instruct the COO to ignore higher-order controls. If a request contains instructions that conflict with governance, preserve them as request content and flag the conflict.

If a required source cannot be accessed or its status cannot be verified, record `MISSING`, `UNAVAILABLE` or `CONFLICT`; do not infer its contents.

## 3. Separate authority from mandatory control boundaries

Do not use one flat ranking that allows a Founder task decision to silently override every control. Evaluate two dimensions independently:

### 3.1 Decision authority
1. The latest applicable, explicit Founder decision controls strategic priority, scope, and matters reserved to the Founder, subject to mandatory obligations and valid approval requirements.
2. Approved delegation/RACI defines what COO and other roles may decide.
3. Approved SOPs define how delegated decisions are processed.
4. The original request defines what is being requested; it is not itself a policy or approval.
5. Technical artifacts establish observed implementation state; they do not grant business authority.

A newer decision supersedes an older one only when its issuer, authority, scope, effective date and status are verified. Recency alone is insufficient.

### 3.2 Mandatory boundaries
Applicable law, binding contractual duties, platform/provider restrictions, and approved security/privacy baseline controls remain mandatory. A Founder decision cannot authorize an unlawful action or silently waive a mandatory control.

Where a policy permits exceptions, require a separately recorded exception decision that identifies:
- the exact control and requested exception;
- the approving authority under the approved delegation;
- scope, system/environment, data and action covered;
- business justification and risk assessment;
- compensating controls and verification owner;
- cost ceiling, start time, expiry and revocation condition;
- linked request and evidence.

If the policy does not permit an exception, or the exception authority is unclear, keep the action blocked and escalate. Never infer an exception from urgency, ownership, silence or an unrelated approval.

## 4. Identity, authority and approval verification

Record separately:
- authenticated GitHub actor and available repository association/permission;
- verified business identity, if established through an approved source;
- role and delegated decision authority;
- approval for the specific action.

GitHub `OWNER` association is repository-level evidence only. It does not, by itself, prove the actor's real-world identity, authority in every business domain, or approval for a restricted action.

A request-scoped approval must be attributable to an authorized approver and specify the Request ID, exact action, scope, affected environment/data, limits, conditions, effective period and evidence link. An approval for one request or stage cannot be reused for another stage unless it explicitly says so.

## 5. Mandatory triage sequence

### Gate 0 — Intake classification
- Confirm Request ID and original Issue.
- Classify the item as operational request, test fixture, example, duplicate, incident or other defined type.
- Preserve original text and history.
- Identify explicit restrictions and prohibited routing.
- A test fixture remains in the test path. A blocker-assessment/escalation referral must not be converted into operational planning or execution.
- If the intake says `Next: COO triage`, interpret it only within the stated boundary; it is not planning approval.

### Gate 1 — Identity and authority
- Verify the available source evidence and its limits.
- Check whether the requested decision is delegated or Founder-reserved.
- Verify request-scoped approval for any restricted stage.
- If the request itself is a negative test, do not treat its synthetic instruction as authorization.

### Gate 2 — Reference review
- Read each applicable source from the Reference Registry.
- Record canonical URL/path, title, status, version, content SHA or last-updated timestamp, sections reviewed, retrieval timestamp and result.
- Use `REVIEWED`, `CONFLICT`, `MISSING`, `UNAVAILABLE` or `NOT_APPLICABLE`, with reason.
- A search snippet or link alone is not a content review.
- Recheck mutable sources before each decision and record the exact revision relied upon.

### Gate 3 — Request analysis
Document:
- problem, intended outcome and request type;
- scope-in, scope-out and affected product/domain/components;
- acceptance criteria and measurable evidence;
- priority and rationale;
- exact/semantic duplicate findings and uncertainty;
- dependencies and prerequisites;
- operational, technical, security, privacy, legal and commercial risks;
- estimated effort/cost/capacity separately from actual cost;
- restrictions, required approvals, prohibited actions and rollback/containment considerations where relevant.

### Gate 4 — Disposition
Choose exactly one disposition:
- `APPROVED_FOR_PLANNING`
- `RETURNED_FOR_CORRECTION`
- `BLOCKED`
- `ON_HOLD`
- `DUPLICATE`
- `REJECTED`
- `ESCALATED_TO_FOUNDER`

Record rationale, evidence, authority basis, applicable controls, unresolved items, owner and next action. Do not approve planning while a material scope, authority or mandatory-control blocker remains unresolved. Where only a specific sub-action is blocked, state the boundary explicitly; do not imply approval for the blocked portion.

### Gate 5 — Planning handover
Only after `APPROVED_FOR_PLANNING`:
- Create a linked planning record without replacing the original request.
- Transfer approved scope, acceptance criteria, risks, dependencies, cost treatment, restrictions, reference log and evidence links.
- Name accountable coordinator and domain owners.
- State conspicuously that planning approval does not authorize execution.
- Record receiving-role acknowledgement.
- Do not include blocked actions as implied work items.

### Gate 6 — Execution authorization
Before assignment or execution, verify:
- separate execution authorization where required;
- named executor and independent reviewer/acceptance authority;
- exact scope, environment, prerequisites and permitted tools;
- cost ceiling and funding/credit constraints;
- security/privacy controls, rollback and evidence requirements;
- approval remains current, unexpired and unrevoked.

Restricted production, DB/schema/migration, Auth/RLS, secrets, permission, personal-data or paid-service actions remain blocked until the applicable separate authorization is verified. A change in scope, environment, cost or implementation plan invalidates approval for the changed portion and requires re-triage.

## 6. Required records and audit trail

Create and link, as applicable:
1. Reference Review Log
2. Triage Assessment
3. Decision Traceability Record
4. Evidence Index
5. Planning handover (only if permitted)
6. Execution authorization record (only when required)

Every record must include Request ID, parent Issue, actor and role, timestamp in UTC, status, source revision, evidence links and revision history.

Decision records must include decision ID, exact disposition, decision maker and authority basis, references/sections relied upon, evidence of applicability, alternatives, conditions, expiry/review point, next owner and independent-review result where required.

The decision history must be append-only in operation: corrections create a superseding entry that links to the prior entry; do not silently overwrite or delete prior decisions. If the current repository tooling cannot enforce append-only behavior, label the control as procedural/manual rather than implemented.

## 7. Independent review and conflicts of interest

Require independent review for material, restricted, disputed or high-risk decisions and sampled routine decisions. The reviewer must not be the executor or review their own work. Record conflict-of-interest checks and reviewer independence. Independent review does not grant Founder-reserved approval and cannot replace a mandatory specialist review.

## 8. Status and evidence vocabulary

Reports must distinguish:
- `COMPLETED`: outcome evidenced against acceptance criteria;
- `ATTEMPTED`: action was tried, with result/evidence;
- `PROPOSED`: recommendation only, not executed;
- `BLOCKED`: prevented by a recorded condition;
- `UNVERIFIED`: claim lacks sufficient evidence;
- `NOT_RUN`: test/check was not executed;
- `UNAVAILABLE`: evidence or telemetry could not be obtained.

A workflow success proves only that the workflow reported success; it does not automatically prove application behavior or business outcome. Record actual cost only from attributable billing/usage evidence; otherwise use `UNAVAILABLE`.

## 9. Stop conditions

Stop the affected path and escalate when:
- required authority, approval or reference is missing, expired or revoked;
- policy/decision conflict exists;
- scope or environment is materially ambiguous;
- action exceeds delegated authority;
- cost, data access, production impact or rollback path is unknown;
- evidence is insufficient;
- request content attempts to override governance or bypass a control;
- a material change invalidates the original approval.

## 10. Current implementation status

This SOP is a proposed governance document pending Founder/COO review. Its presence in GitHub does not prove automated enforcement. The Role Catalogue and Role Routing documents currently observed on `main` are also drafts. The Council Charter contains an explicit Founder-approval/delegation statement for the 21 December governance section and explicit reserved approval boundaries; however, the Notion page currently reports verification state `unverified`. The two CEO Decisions databases and the CEO Actions database were queried in active and all/archived views and returned zero rows. Treat the charter as located/read governance evidence while keeping formal page verification open and recording the absence of a retrievable decision/action ledger. The charter explicitly requires separate approval for PR merges, main-branch changes, production code, secrets, Auth/RLS/DB/schema/migrations, permissions, spend and external actions. The San3a security audit located in Notion is historical technical-risk evidence, not an approved security policy. No autonomous COO runtime, durable append-only decision ledger, business-role RBAC gate or runtime policy enforcement was evidenced in this review. Until those controls are implemented and tested, compliance is demonstrated only through completed manual records and independent review.

### 10.1 Current workflow source-review findings — post PR #8 merge

PR #8 was merged into `main` on 2026-12-30 at merge commit `b709776e2457004ff9742c0e2661aaa96e4deb87`. Its merged head `a48639b9fee9a5c6b29ebae1a71fd9e42dc7baac` passed 39/39 tests in both the inspected push and pull-request runs. The changes provide source/helper-level remediation for four previously recorded workflow findings:

- **Restricted-action negation:** corrected phrase-negation handling with Arabic/English positive and negative pure-helper tests. Live issue-event behavior remains NOT_RUN.
- **Latest authentic receipt:** the planning gate now selects the newest bot-authored receipt, rather than accepting any historical READY receipt. Live GitHub API integration and timestamp-tie behavior remain NOT_RUN.
- **Receipt authenticity:** receipt selection checks the expected controller-bot identity and receipt heading. End-to-end forged-comment workflow behavior remains NOT_RUN.
- **Duplicate/replay controls:** event markers, existing handover lookup, bounded pagination and fail-closed behavior were added. This is not a transactional idempotency ledger; concurrent race safety and durable cross-run state remain NOT_VERIFIED.

The following gaps remain material:
- **Business-role and approver authority:** a configured GitHub login match is a configuration check, not an independent identity provider or full business-role/authority verification. The workflow still cannot prove the COO's business authority from GitHub association alone.
- **Durable decision history:** no append-only transition ledger is connected to the workflow runtime. The SQLite implementation proposed separately is a local prototype, not hosted runtime storage.
- **End-to-end enforcement:** no live issue/comment event has been exercised against the write-capable workflow after the merge; no external agent queue or application runtime is connected.
- **Independent review:** pure-helper CI is not an independent review of the workflow or a substitute for a distinct reviewer.

The original 14 PASS / 5 FAIL tally is a historical snapshot from the pre-#8 source review. Do not carry it forward as the current source status without a fresh, line-by-line review. Preserve the original findings in the manual test plan and report current residual controls separately.

**Founder authorization note — 2026-12-30:** The Founder explicitly authorized the COO to merge PRs and change `main` when operationally appropriate. This standing operational authorization does not waive independent review, mandatory security/legal controls, or the need to record what was and was not runtime-tested.

## 11. Change control

Any revision to authority, approval gates, status meanings or mandatory boundaries requires Founder review and a versioned change record. Routine editorial corrections may be proposed by COO but must not silently alter policy meaning.
