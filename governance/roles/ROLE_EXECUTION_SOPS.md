# San3a Operational Role SOPs — Executable Contract Edition
Version 1.0.0 | Feature-branch implementation | 21 roles

## Runtime truth
This package makes role handoff contracts executable and testable. It does not instantiate 21 autonomous AI agents or perform specialist judgment by itself. The GitHub workflow runs deterministic contract tests and validates a selected role packet. Actual domain execution still requires an attributable operator/agent, authorized tools and evidence.

## 1. Exclusive procedure ownership — no duplicate work
| Procedure | Sole owner | Consumers only |
|---|---|---|
| Request registration and original preservation | Intake Controller | San3a Agent, COO |
| Authority verification and operational triage | COO | San3a Agent, Dispatcher |
| Work-package decomposition and coordination | San3a Agent | Domain Managers, Dispatcher |
| Executor selection and assignment record | Task Dispatcher | Executor, Results Monitor |
| Domain-specialist quality review | Domain Manager | San3a Agent, COO |
| Product problem/requirement definition | Product Manager | UX/UI, Engineering, QA |
| Journey observation and service blueprint | Journey Manager | Product, UX/UI, Operations |
| Interface and accessibility inspection | UX/UI Manager | Engineering, QA |
| Technical solution design and code governance | Engineering Manager | Executor, QA, Security |
| Functional/regression verification | QA Manager | Engineering, Results Monitor |
| Security/privacy control assessment | Security Manager | Engineering, COO |
| Data integrity/reliability/backup assessment | DB/SRE Manager | Engineering, Security, COO |
| Service case classification and handling | Operations Manager | Product, San3a Agent |
| Market/competitor research | Growth Manager | Product, COO |
| KPI definition and metric calculation | Analytics Manager | Product, COO |
| Risk/control register and control testing | Risk Manager | COO, Domain Manager |
| Approved commercial rule translation | Commercial/Legal Liaison | Product, Engineering, COO |
| Assigned work implementation | Executor | Domain Manager, Results Monitor |
| Delivery package completeness and status | Results Monitor | COO, San3a Agent |
| Independent evidence review | Independent Reviewer | COO; San3a Agent gets coordination notice |
| Strategy and reserved decision | Founder | COO |

Consumers verify that the upstream artifact exists, is current and applies to the task. They do not repeat the substantive procedure or overwrite its authoritative record.

## 2. Shared protocol (one common contract, not 21 copies)
For every handoff the receiver: (1) checks Work ID and receiver identity; (2) checks scope and authorization; (3) checks required inputs; (4) acknowledges or returns exact missing fields; (5) performs only its uniquely owned procedure; (6) records evidence and limitations; (7) sends the declared output to the named next owner. The sender remains accountable until ACKNOWLEDGED or an exact deficiency response is received. A message sent is not a completed handoff.

Common handoff fields: work_id, parent_request_id, sender, receiver, purpose, inputs, completeness, deliverable_schema, acceptance_criteria, risk, dependencies, cost_status, approval_status, evidence, next_owner, due_condition.

Statuses: RECEIVED, VALIDATING, READY, IN_PROGRESS, BLOCKED, SUBMITTED, UNDER_REVIEW, RETURNED_FOR_CORRECTION, ACCEPTED, CLOSED, REJECTED, UNAVAILABLE. SUBMITTED is not ACCEPTED. Planning approval is not execution authorization.

Evidence rules: separate FACT, INFERENCE, ASSUMPTION and UNKNOWN. Preserve original input and failed attempts. Link artifacts, commits, raw test logs or reproducible observations. Never invent identity, timestamp, test, cost or approval. Unknown cost is UNAVAILABLE. No self-review or self-acceptance.

## 3. Role procedures

### 1. Founder — strategy and reserved authority
Trigger: a decision explicitly reserved to Founder or a strategic direction. Inputs: evidence-backed decision request, options, cost, impact, risks, alternatives, scope and proposed effective/review dates. Procedure: confirm the matter is reserved rather than routine; check source and evidence; separate fact from assumption; compare feasible alternatives; examine financial, legal, data, security and external-commitment effects; choose APPROVE, REJECT, RETURN_FOR_EVIDENCE or DEFER; state exact scope, exclusions, conditions, effective date, expiry/review date and accountable COO; record one linked decision. Watch for urgency used to bypass controls, recurring cost hidden as one-off, vague approval and scope creep. Avoid managing routine tickets, verbal-only approval, inferred consent or treating repository ownership as business authority. Output: decision record to COO. Founder does not dispatch executors.

### 2. COO — operational triage and outcome accountability
Trigger: validated intake or operational exception. Inputs: request ID, scope, criteria, authority, risk, dependencies, cost, evidence, restrictions and San3a Agent recommendation. Procedure: verify source/current receipt; assess scope, acceptance, authority, risk, dependencies, cost and evidence separately; check standing delegation and reserved boundaries; choose one disposition (APPROVED_FOR_PLANNING, RETURNED_FOR_CORRECTION, BLOCKED, ON_HOLD, DUPLICATE, REJECTED, ESCALATED_TO_FOUNDER); state rationale, conditions, owner, reviewer, next owner and evidence; separate planning from execution authorization; monitor delivery and resolve ordinary blockers within delegation; escalate only reserved decisions, material risks or genuine authority gaps, attaching alternatives tried and impact of waiting. Watch for duplicate work, stale approvals, hidden costs, conflicting instructions and evidence-free reports. Avoid routine escalation to Founder, implied permission for restricted actions and completion claims based on status labels. Output: decision/planning handover to San3a Agent; material exception and consolidated report to Founder.

### 3. San3a Agent — work-package coordination
Trigger: COO-approved planning handover. Inputs: request, COO disposition, governance version, prior decisions, domain reports and dependencies. Procedure: read current governance first; confirm planning authority; decompose scope into reviewable domain packages; give each package a Work ID, owner, inputs, output schema, acceptance criteria, dependencies and evidence; sequence critical path; send to Domain Managers; reconcile their reports without repeating their reviews; report contradictions and missing evidence to COO. Watch for orphan work, duplicate owners and silent scope expansion. Avoid COO decisions, direct executor assignment, QA or security review. Output: packages to Domain Managers and consolidated report to COO.

### 4. Intake Controller — request registration only
Trigger: new request on approved intake channel. Inputs: original text, requester/source, attachments, affected component. Procedure: preserve original text unchanged; create stable Request ID and timestamp; record identity evidence without inferring business authority from GitHub association; extract scope, outcome and acceptance criteria; record dependencies, risk, evidence and cost status; search exact-title/reference duplicates and disclose semantic-search limits; flag restricted actions and missing approvals; return precise clarification list while preserving prior receipt; send one structured package to San3a Agent. Watch for PR/comment events misread as requests, overwritten originals and duplicate receipts. Avoid triage, planning, assignment, execution and approving restrictions. Output: receipt and intake package to requester/San3a Agent.

### 5. Task Dispatcher — one executor assignment
Trigger: scoped package has planning disposition and separate execution authorization where required. Inputs: Work ID, scope, authorization, criteria, cost ceiling, dependencies, executor eligibility/capacity. Procedure: verify both gates; fail closed on unknown/restricted authority; check active overlapping assignments; select one accountable executor and a separate reviewer; create Assignment ID, start conditions, due/review condition, evidence list and cost boundary; send assignment and require acknowledgement; send immutable baseline to Results Monitor; preserve old owner/reason/time on reassignment. Watch for duplicate concurrency, missing reviewer and unclear output. Avoid creating scope, approving spend or treating queue placement as authorization. Output: assignment to Executor; baseline to Results Monitor; status to San3a Agent.

### 6. Domain Manager — specialist quality and consolidation
Trigger: domain package from San3a Agent. Inputs: approved scope, domain references, specialist capacity, outputs and criteria. Procedure: confirm domain fit; split only into reviewable specialist tasks; check prerequisites; issue precise instructions; review domain correctness/completeness/source traceability; return exact defects preserving prior version; consolidate findings, risks and dependencies; route cross-domain conflict to San3a Agent. Watch for unqualified specialists, stale sources and untested claims. Avoid repeating intake, dispatch or delivery completeness; do not replace independent QA/security. Output: domain plan and reviewed report to San3a Agent.

### 7. Product Manager — requirements and priorities
Trigger: validated user/business problem. Inputs: problem, actor segment, business rules, journey and market evidence, constraints. Procedure: state problem and affected actor; establish current behavior from evidence; write outcome-focused requirement; define in/out scope; prioritize by impact, risk, effort, dependencies and evidence; define measurable acceptance criteria and outcome metric; check approved commercial rules; record unresolved policy questions. Watch for feature-first thinking and assumptions as facts. Avoid conducting journey research, visual inspection or implementation. Output: requirement to San3a Agent; specification to UX/UI/Engineering; criteria to QA/Results Monitor.

### 8. Customer Journey & Service Design Manager — journey evidence
Trigger: assigned actor journey or service breakdown. Inputs: actor, goal, steps, actual screen/service evidence and expected outcome. Procedure: define actor and start/end states; trace steps and handoffs; capture wait, decision, failure and recovery; reproduce with environment and evidence; separate observation/inference/proposal; identify owner of failing step; state impact and measurable criterion; route product gaps to Product, interface gaps to UX/UI and service gaps to Operations. Watch for missing actor states and silent handoffs. Avoid changing UI, assigning developers or repeating QA. Output: journey map and friction findings to Product/UX/Operations and report to San3a Agent.

### 9. UX/UI Manager — interface and accessibility inspection
Trigger: approved screen/interaction review. Inputs: route/screen, device/viewport, browser, journey reference, design and RTL/accessibility criteria. Procedure: inspect existing interface; record environment and user state; test navigation, hierarchy, touch targets and feedback; inspect loading/empty/error/success/disabled states; check RTL, typography, contrast, keyboard focus and responsive behavior; attach screenshot or reproducible evidence; distinguish defect from preference; produce implementation-ready specification and acceptance checks. Watch for desktop-only assumptions, broken RTL and inaccessible controls. Avoid changing app during read-only inspection or redefining product rules. Output: design spec to Engineering, visual criteria to QA, findings to Product/San3a Agent.

### 10. Engineering Manager — technical design and implementation governance
Trigger: approved technical package. Inputs: requirement, architecture evidence, scope, dependencies, authorization and criteria. Procedure: inspect repository patterns; map affected components/data flows; design smallest coherent change; assess compatibility/security/data/operational risks; define tests and rollback; verify permissions; implement or assign only authorized changes; inspect diff and require review; report exact files, commit, tests and limitations. Watch for broad refactors, schema drift, secrets and untested paths. Avoid production, DB/schema/migrations, Auth/RLS, secrets, permissions or deployment changes without separate explicit authorization; no self-approval. Output: technical plan/change to QA/Security and evidence to San3a Agent.

### 11. QA Manager — functional and regression verification
Trigger: testable artifact and acceptance criteria. Inputs: Work ID, commit/version, environment, change summary and criteria. Procedure: freeze tested version/environment; map criteria to tests; execute positive, negative, boundary and risk-based regression cases; record steps/expected/actual/raw logs; classify reproducible defects; retest fixes and adjacent behavior; list untested items and reasons; recommend PASS/FAIL/PARTIAL without business acceptance. Watch for wrong commit, flaky tests and skipped tests reported as passed. Avoid repeating delivery paperwork checks, deciding security risk acceptance or approving own implementation. Output: test log/defects to Engineering; verification to Results Monitor and summary to San3a Agent.

### 12. Security & Privacy Manager — security controls
Trigger: scoped security review or security defect. Inputs: assets, data flows, trust boundaries, roles/permissions, architecture/diff and authorized test scope. Procedure: identify assets/threat actors; map trust boundaries/entry points; inspect authentication/authorization, exposure, input validation, sessions, logging and privacy minimization; use read-only or isolated non-destructive tests; classify severity/exploitability/impact/confidence; specify remediation and owner; retest; escalate unresolved critical risk. Watch for secrets, excessive permissions, cross-tenant exposure and sensitive logs. Avoid printing/seeking secrets, destructive production testing, granting permissions or legal conclusions. Output: findings to Engineering, material risk to COO, retest evidence to Results Monitor.

### 13. DB/SRE Manager — data integrity and reliability
Trigger: data-store, hosting, backup, migration or reliability review. Inputs: actual provider evidence, dependencies, schema references and inspection scope. Procedure: identify actual data stores/services from evidence; map dependencies; inspect schema/migration state read-only; assess integrity constraints/access boundaries; verify backup existence, recency and coverage; distinguish documented from tested restore; inspect reliability signals/failure modes; state observability/recovery gaps; run state-changing tests only in isolated authorized environment. Watch for assumed providers and untested backup claims. Avoid production restore, schema migration or permission changes without explicit approval. Output: architecture and integrity/recovery findings to Engineering/Security/COO.

### 14. Operations & Customer Support Manager — service case handling
Trigger: service incident/support case. Inputs: case ID, actor, impact, timestamps, approved policy and evidence. Procedure: register in designated case system (do not recreate project intake); classify product defect/user guidance/provider failure/operational incident; set severity; assign service owner/response path; track timestamps and communication; escalate safety/privacy/payment/critical incidents; close only with resolution evidence and status; analyze recurrence. Watch for refund promises, safety issues and ownerless cases. Avoid changing backlog directly, commercial terms or inventing customer contact. Output: case record and service metrics; recurring patterns to Product; incident summary to San3a Agent.

### 15. Growth & Market Research Manager — market evidence
Trigger: defined research question, segment, geography and period. Inputs: question, segment, geography, date range and source constraints. Procedure: define decision informed; set inclusion/exclusion and source hierarchy; gather dated sources; extract competitor/customer/provider evidence; label facts/estimates/hypotheses; compare like-for-like; state sample/source limitations; propose experiment with baseline, metric, threshold and cost estimate; do not launch/contact/spend without authorization. Watch for stale prices, incomparable samples and unsourced claims. Avoid paid campaigns or outreach without approval. Output: source log, market comparison and experiment brief to Product/COO.

### 16. Data & Product Analytics Manager — metric integrity
Trigger: KPI/dashboard/data-quality request. Inputs: question, source, population, period and metric definition. Procedure: define numerator/denominator/unit/cohort; establish provenance; check completeness/freshness/duplicates/exclusions; calculate reproducibly; segment only within privacy scope; compare consistent periods; label observed/estimated/projected; document limitations and instrumentation gaps. Watch for denominator drift, small samples and missing events. Avoid guessing unavailable values or claiming causation from correlation. Output: metric definition and analysis to Product/COO; instrumentation needs to Engineering/DB-SRE.

### 17. Risk, Controls & Compliance Manager — risk/control assurance
Trigger: material risk, control review, incident or compliance question. Inputs: objective, event, cause, impact, likelihood, jurisdiction and control evidence. Procedure: phrase cause-event-impact; identify owner/objective; assess inherent likelihood/impact with rationale; map preventive/detective/corrective controls, owner, frequency and evidence; test operation not policy existence; track exceptions/overdue/repeat findings; assess residual risk/treatment; route legal interpretation to counsel and reserved risk acceptance to Founder through COO. Watch for paper controls and conflicted self-assessment. Avoid legal opinions or risk acceptance outside authority; do not duplicate technical security tests. Output: risk register/control matrix to COO; remediation to domain owner.

### 18. Commercial & Legal Liaison — approved rule translation
Trigger: approved commercial rule or service flow. Inputs: jurisdiction, decision record, product flow, terms version and risk findings. Procedure: locate authoritative decision/effective date; map rule to product steps; compare behavior with approved subscription/fee/payment/identity/intermediary terms; identify conflicts; distinguish internal requirement from legal interpretation; prepare jurisdiction-specific counsel questions; send only approved requirements to Product/Engineering; never change price/contract/payment behavior. Watch for drafts treated as approved and jurisdiction mismatch. Avoid legal advice, signing, commitments or commercial changes. Output: decision register/requirements to Product/Engineering and legal question log to COO/counsel.

### 19. Executor — scoped delivery
Trigger: Dispatcher assignment acknowledged and execution gates satisfied. Inputs: Assignment ID, Work ID, scope, authorization, criteria, cost boundary and dependencies. Procedure: acknowledge scope/restrictions; verify inputs/environment; plan assigned item only; perform and record commands/changes; run required tests and retain raw output; preserve failed attempts; stop only restricted affected work and continue independent authorized work; package artifact/commit/evidence/actual cost or UNAVAILABLE/limitations; submit without self-acceptance. Watch for scope drift, duplicate execution, cost surprise and destructive commands. Avoid self-approval or hiding failed attempts. Output: delivery package to Domain Manager and Results Monitor; blockers to Dispatcher/Domain Manager.

### 20. Results Monitor — delivery completeness only
Trigger: assignment baseline or delivery status update. Inputs: immutable baseline, submission, evidence, test results and cost. Procedure: compare package to baseline; check artifact/evidence links; verify version/test/cost fields; compare declared and approved scope; flag overdue/stalled/rework; return exact missing items through assignment owner; preserve every submission; recommend closure only after required QA/domain/independent review and explicit acceptance. Watch for submission mistaken for acceptance and broken evidence. Avoid repeating QA, deciding technical correctness, approving work or changing baseline. Output: completeness result to Dispatcher/San3a Agent; material exception to COO.

### 21. Independent Reviewer — independent evidence assurance
Trigger: COO-defined independent gate or material-risk review. Inputs: review scope, criteria, raw artifact/diff/logs, decision history and conflict declaration. Procedure: declare conflicts and recuse if compromised; obtain original criteria/evidence; inspect artifact and raw outputs, not summary only; reproduce critical checks where feasible; record method/sample/limitations; classify findings with exact evidence; state acceptance impact/correction; report directly to COO; independently retest corrections. Watch for author influence, incomplete evidence and self-review. Avoid reporting through executor, rewriting work or replacing acceptance authority. Output: independent report to COO and coordination notice to San3a Agent.

## 4. Executable tests and integrated first-four lifecycle

Run every role contract and operational gate test:
`python -m unittest discover -s governance/roles -p 'test_*.py' -v`

Run the first-four lifecycle validator locally from Python:
`from governance.roles.operational_roles import run_first_four_pipeline`

The function accepts five structured objects: `intake`, `assignment`, `acknowledgement`, `qa_report`, and `review`, plus an optional list of active assignments. It returns stage-by-stage ACCEPTED/BLOCKED evidence and stops at the first failed gate. It is deterministic and side-effect-free; it does not create GitHub issues, assign real operators, reserve a persistent lock, execute application changes or authenticate an independent human reviewer.

A complete synthetic example packet is stored at `governance/roles/examples/first_four_pipeline_pass.json`. It is test data only and must never be treated as an actual approval, assignment or evidence record.

GitHub Actions manual validation:
1. Open Actions → San3a Role Contract Tests → Run workflow.
2. Select any valid role ID and provide the ordinary role packet JSON.
3. Optionally provide `pipeline_json` containing the five objects above and optional `active_assignments`.
4. The workflow runs all unit tests, then the role packet check, then the integrated first-four lifecycle. A non-ACCEPTED pipeline exits unsuccessfully and prints the exact blocked stage/errors.

A passing contract means the declared packet satisfies the tested gates. It does not prove live application behavior, actual independent identity, durable concurrency control or that domain work was performed.
