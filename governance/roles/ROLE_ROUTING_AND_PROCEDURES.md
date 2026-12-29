# San3a — Role Routing & Initial Operating Procedures

**Status:** DRAFT_FOR_FOUNDER_AND_COO_REVIEW  
**Version:** 0.1  
**Repository:** `sobh66665-hash/san3a-platform`

## 1. Authority and reporting chain

```text
Founder
  |
  v
COO
  |-------------------------------> Independent Reviewer (direct report to COO)
  |
  v
San3a Agent — Project Coordination Lead
  |--------------------|
  v                    v
Intake Controller   Domain Managers
                       |
                       v
                   Specialists
                       |
                       v
                Task Dispatcher
                       |
                       v
                    Executor
                       |
                       v
                 Results Monitor
                       |
                       v
             Domain Manager / San3a Agent
                       |
                       v
                      COO
```

**Routing clarification:** The reporting chain above describes accountability, not an assertion that automated agent-to-agent dispatch currently exists. The Task Dispatcher assigns one executor only after an approved planning handover and the applicable execution authorization. The Executor receives the actual work instruction from the Dispatcher and domain context from the Domain Manager. The Results Monitor checks delivery completeness and status; the designated reviewer/acceptance authority makes the acceptance decision. The Independent Reviewer reports directly to COO and does not report to the executor.

## 2. Work intake and triage

1. Requester submits one request through the approved GitHub issue intake channel.
2. Intake Controller preserves the original text, registers a Request ID and checks source, scope, acceptance criteria, dependencies, risk, cost and restricted actions.
3. Intake Controller sends clarification requests to the requester and the validated package to San3a Agent.
4. San3a Agent checks completeness and sends the package/recommendation to COO.
5. COO records one disposition: `APPROVED_FOR_PLANNING`, `RETURNED_FOR_CORRECTION` / clarification, `BLOCKED`, `ON_HOLD`, `DUPLICATE`, `REJECTED` or `ESCALATED_TO_FOUNDER`.
6. Only `APPROVED_FOR_PLANNING` permits planning handover. It does not authorize execution.

## 3. Planning and assignment

1. San3a Agent turns the approved request into domain work packages.
2. Domain Manager confirms domain fit, prerequisites, specialist needs and acceptance criteria.
3. Task Dispatcher checks authority, scope, risk, dependencies, cost and capacity.
4. Task Dispatcher assigns one executor to each work item and records the assignment baseline.
5. Execution starts only when all required authorizations are evidenced. Restricted actions remain blocked pending separate explicit approval.
6. Results Monitor receives the baseline and expected evidence before delivery begins.

## 4. Execution and reporting

1. Executor acknowledges the written task and its boundaries.
2. Executor works only within the assigned scope and records actual actions.
3. Any missing prerequisite, scope conflict, cost uncertainty or restricted action stops the affected work and is escalated.
4. Executor submits the delivery package to the Domain Manager and Results Monitor.
5. Domain Manager reviews domain completeness and reports to San3a Agent.
6. Results Monitor checks status, evidence completeness, delays and cost variance; it does not replace technical QA or independent review.

## 5. Verification, independent review and acceptance

1. QA performs verification against the stated acceptance criteria when required.
2. Independent Reviewer receives review scope from COO and reports findings directly to COO; the reviewer also notifies San3a Agent.
3. Results Monitor consolidates evidence completeness and status.
4. The designated acceptance authority records `ACCEPTED` or `RETURNED_FOR_CORRECTION`. The executor cannot accept its own work.
5. A correction creates a linked follow-up task preserving the original submission, review finding, owner and rework count.
6. Closure requires linked evidence and an explicit acceptance decision.

## 6. Feedback and escalation

- Missing requester information: Intake Controller -> requester; copy status to San3a Agent.
- Technical objection: Specialist/Executor -> Domain Manager.
- Cross-domain dependency or conflict: Domain Manager -> San3a Agent.
- Incomplete planning package: COO -> San3a Agent.
- Delivery evidence gap: Results Monitor -> Executor through Task Dispatcher/Domain Manager.
- Independent-review rejection: Independent Reviewer -> COO directly; notify San3a Agent.
- Reserved authority or policy exception: San3a Agent -> COO -> Founder.
- Conflicting instructions: stop the affected task and escalate to the direct manager; reserved-policy conflict goes to Founder through COO.

## 7. Minimum task record

Every task should preserve:
- Request ID and Parent ID.
- Original request and requester/source.
- Role/authority evidence.
- Scope-in and scope-out.
- Acceptance criteria.
- Priority and rationale.
- Dependencies and risk.
- Cost estimate and actual cost (or `UNAVAILABLE`).
- Dispatcher, executor, domain owner and reviewer.
- Assignment and status history with actor and UTC timestamp.
- Evidence, test results, findings and decisions.
- Blocker, rework count and final acceptance reference.

## 8. Initial status vocabulary

- Request: `RECEIVED`, `REGISTERED`, `NEEDS_CLARIFICATION`, `READY_FOR_COO_TRIAGE`, `APPROVED_FOR_PLANNING`, `RETURNED_FOR_CORRECTION`, `BLOCKED`, `ON_HOLD`, `DUPLICATE`, `REJECTED`, `ESCALATED_TO_FOUNDER`, `HANDED_OVER`.
- Task: `QUEUED`, `ASSIGNED`, `ACKNOWLEDGED`, `IN_PROGRESS`, `BLOCKED`, `SUBMITTED`, `UNDER_REVIEW`, `RETURNED_FOR_CORRECTION`, `ACCEPTED`, `CLOSED`, `CANCELLED`.

Do not collapse `BLOCKED` into `REJECTED`, `SUBMITTED` into `ACCEPTED`, or `APPROVED_FOR_PLANNING` into execution authorization.

## 9. Initial control gates

- No task assignment without an approved planning handover.
- No execution without the applicable execution authorization.
- No restricted action without separate explicit approval.
- No second executor for the same task unless a recorded reassignment exists.
- No self-review or self-acceptance.
- No closure without evidence and a recorded acceptance decision.
- No unverified claims about independent agents or application tests.
- Unknown actual cost remains `UNAVAILABLE`; do not replace it with an estimate.
- Preserve original requests, previous reports, decisions and failed attempts.

## 10. Current technical capability boundary

Implemented repository automation may register GitHub issues, run deterministic intake checks, generate reports and collect repository/workflow evidence. It does **not** currently prove:
- independent AI-agent identities or autonomous agent-to-agent communication;
- a persistent dispatcher, executor, results-monitor or scheduler runtime;
- enforceable business-role RBAC beyond currently available GitHub permissions/identity evidence;
- a durable append-only state-transition ledger;
- live application journey testing or production telemetry.

Until those capabilities are implemented and tested, these procedures are documented operating rules and GitHub-based records, not active autonomous execution.
