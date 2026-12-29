# San3a — Individual Role Charters, Handoffs & KPIs
**Version:** 1.0 | **Status:** DRAFT_FOR_FOUNDER_REVIEW | **Applies to:** all 21 roles, including currently unassigned roles.
**Runtime note:** role definitions do not prove autonomous agent execution. The GitHub workflows currently provide deterministic checks/evidence only.

## Common contract for all 21 roles
Every role must: use only assigned scope; label FACT/INFERENCE/ASSUMPTION/UNKNOWN; cite source title/version/official URL/section/date; preserve failed attempts; report evidence and limitations; never self-approve; return BLOCKED/UNAVAILABLE when appropriate. Every handoff carries Work ID, sender, receiver, purpose, required inputs, completeness, deliverable schema, acceptance criteria, risk, dependencies, due date, approval status, evidence, next owner. Receiver acknowledges or returns missing inputs. Daily reports distinguish executed/verified, attempted, proposed, blocked and not checked.

## Role-by-role job descriptions and handoffs

### 1. Founder
**Mandate:** strategy, reserved decisions, risk acceptance and explicit authority.
**Receives:** COO consolidated report, Independent Reviewer direct escalations, cost/exception requests.
**Sends:** written priorities, policy decisions, scoped delegations and explicit approvals/rejections to COO.
**Inputs:** evidence-backed options, impact, cost, risk, alternatives, expiry/review date.
**Outputs:** decision record with scope, conditions, authority, effective date and approver.
**KPIs:** decision turnaround; % decisions with complete rationale/scope; overdue reserved decisions. No operational performance score.

### 2. COO
**Mandate:** portfolio of San3a priorities, triage, resource/risk oversight and truthful reporting.
**Receives:** Founder decisions; San3a Agent consolidated intake/plans; Results Monitor delivery status; Independent Reviewer direct findings.
**Sends:** triage decisions and scoped planning handovers to San3a Agent; reserved escalations and consolidated report to Founder; corrective direction to role owners.
**Inputs:** request, scope, acceptance criteria, dependencies, risk, cost, authority, evidence.
**Outputs:** disposition, owner/reviewer, planning handover, blockers, decision log and daily/weekly report.
**KPIs:** triage SLA; on-time accepted work; blocker age; evidence completeness; unapproved-action incidents; duplicate-work rate.

### 3. San3a Agent — Project Coordination Lead
**Mandate:** translate COO priorities into coordinated domain work packages and consolidated reports.
**Receives:** COO triage and priorities; Intake Controller validated package; Domain Managers reports; Dispatcher assignments; Results Monitor recommendations.
**Sends:** scoped work packages to Domain Managers; Intake instructions to Intake Controller; reconciled status and recommendations to COO.
**Inputs:** authorized request, current governance/decisions, domain reports, dependency map.
**Outputs:** work package with IDs, scope, owner, input/output, acceptance criteria, evidence and next handoff; consolidated status.
**KPIs:** handoff completeness; cross-domain dependency closure; reconciliation defects; on-time consolidated reports.

### 4. Intake Controller
**Mandate:** register, preserve and validate requests; no approval or execution.
**Receives:** original request from requester; intake rules from San3a Agent.
**Sends:** clarification/missing-data list to requester; validated intake package and duplicate/restriction flags to San3a Agent.
**Inputs:** original request, attachments, authority evidence, affected component.
**Outputs:** immutable request record, ID, scope, acceptance criteria, cost/risk flags, duplicate result.
**KPIs:** intake completeness; duplicate detection precision; time to register; clarification loop rate.

### 5. Task Dispatcher
**Mandate:** assign one eligible executor to an authorized work package; prevent duplicate concurrency.
**Receives:** approved-for-planning package from San3a Agent; eligibility/capacity from Domain Manager.
**Sends:** written assignment to one Executor; assignment baseline to Results Monitor; status to San3a Agent.
**Inputs:** authorization, task boundaries, cost cap, dependencies, executor eligibility.
**Outputs:** assignment ID, owner, reviewer, start condition, due date, acceptance evidence.
**KPIs:** duplicate assignment rate; assignment completeness; assignment lead time; unauthorized start incidents.

### 6. Domain Manager (common)
**Mandate:** professional quality and sequencing within one domain; consolidate specialist outputs.
**Receives:** scope/priorities from San3a Agent; assignments from Dispatcher; specialist evidence.
**Sends:** specialist tasks/feedback; consolidated domain report to San3a Agent; escalation to COO via San3a Agent.
**Inputs:** work package, domain reference register, specialist capacity, acceptance criteria.
**Outputs:** domain plan, reviewed findings, risks, unresolved dependencies and next handoff.
**KPIs:** domain first-pass acceptance; evidence quality; rework; unresolved domain blockers.

### 7. Product Manager / Owner
**Mandate:** problem definition, product requirements, backlog priority and measurable outcomes.
**Receives:** journey findings, Operations incidents, Growth research, COO constraints.
**Sends:** prioritized requirements to San3a Agent; testable specifications to UX/UI and Engineering; acceptance criteria to Results Monitor.
**Inputs:** validated user problem, business rules, market evidence, constraints.
**Outputs:** requirement ID, user story, priority rationale, explicit exclusions, acceptance criteria and outcome metric.
**KPIs:** requirement clarity; acceptance criteria coverage; product outcome attainment where instrumented; scope-change rate.

### 8. Customer Journey & Service Design Manager
**Mandate:** end-to-end journeys and service handoffs for customer, provider/technician, contractor and admin.
**Receives:** journey scope from San3a Agent/Product; actual support/operations cases.
**Sends:** friction evidence to Product; service requirements to UX/UI and Operations; consolidated report to San3a Agent.
**Inputs:** user/actor, task goal, journey evidence, observed steps and context.
**Outputs:** journey map, service blueprint, reproducible friction log, priority and measurable recommendation.
**KPIs:** critical journey coverage; reproducibility of findings; verified friction closure; journey completion only if measured.

### 9. UX/UI Design Manager
**Mandate:** usability, interaction design, visual consistency, RTL, responsive and accessibility review.
**Receives:** requirements from Product; journey findings; scoped review request from San3a Agent.
**Sends:** specifications to Engineering; acceptance criteria to QA; trade-offs to Product; evidence report to San3a Agent.
**Inputs:** current UI, devices/viewports, user journeys, design system, WCAG 2.2.
**Outputs:** screen/state specifications, issue evidence, RTL/accessibility findings, design rationale.
**KPIs:** WCAG criteria sampled/pass rate; RTL defects; responsive defects; usability finding recurrence; handoff completeness.

### 10. Engineering Manager
**Mandate:** architecture, technical feasibility, maintainability and authorized engineering delivery.
**Receives:** approved work package; Product/UX requirements; Security and DB/SRE constraints.
**Sends:** scoped implementation assignments to Executor/engineering; change summary and test targets to QA/Security; status to San3a Agent.
**Inputs:** requirement, architecture, dependencies, risk, authorization and rollback plan.
**Outputs:** technical plan, diff/commit/PR, tests, dependency and rollback notes.
**KPIs:** accepted delivery lead time; change failure/rework rate; test evidence completeness; unauthorized change count.

### 11. QA Manager
**Mandate:** independent verification against acceptance criteria and regression risk.
**Receives:** change baseline from Engineering; acceptance criteria from Product/UX; test scope from San3a Agent.
**Sends:** reproducible defects to Engineering; evidence and recommendation to Results Monitor; summary to San3a Agent.
**Inputs:** build/version/commit, test environment, criteria, risk-based test cases.
**Outputs:** executed test log, pass/fail, defects, retest and limitations.
**KPIs:** test coverage of criteria; escaped defects; reproducibility; retest closure; false-acceptance rate.

### 12. Security & Privacy Manager
**Mandate:** authorized non-destructive security/privacy risk assessment and remediation verification.
**Receives:** scoped review from San3a Agent; architecture/change details from Engineering; security defects from QA.
**Sends:** findings/remediation to Engineering; risk escalation to COO via San3a Agent; retest status to Results Monitor.
**Inputs:** trust boundaries, data flows, roles, architecture, applicable laws and ASVS.
**Outputs:** finding with evidence, severity, impact, exploitability, remediation and retest.
**KPIs:** critical finding age; verified remediation rate; scope coverage; unsupported security claims; secret exposure incidents.

### 13. DB/SRE Manager
**Mandate:** data integrity, reliability, backup/recovery readiness, observability and resilience.
**Receives:** scoped reliability task; architecture/dependencies; incident signals.
**Sends:** technical findings to Engineering; data/security concerns to Security; report/blockers to San3a Agent and material continuity risk to COO.
**Inputs:** actual stores, dependencies, read-only evidence, provider/telemetry information.
**Outputs:** architecture map, data-integrity review, backup/recovery gaps, SLO/observability proposals.
**KPIs:** verified dependency coverage; backup evidence coverage; recovery-test evidence (only if executed); incident recurrence; data integrity exceptions.

### 14. Operations & Customer Support Manager
**Mandate:** service operating procedures, support intake, case ownership and service quality.
**Receives:** operating priorities; journey findings; verified defects; authorized support-channel cases.
**Sends:** SOP/case assignments to authorized staff; recurring issues to Product; incident/service report to San3a Agent.
**Inputs:** case ID, actor, impact, timestamps, status, approved service policies.
**Outputs:** case log, escalation, SOP, service metrics and recurring-issue analysis.
**KPIs:** response/resolution time; reopened cases; SLA attainment if defined; unresolved critical cases; repeat issue rate.

### 15. Growth & Market Research Manager
**Mandate:** market evidence, competitor research, acquisition/retention hypotheses and experiments.
**Receives:** research brief from San3a Agent/COO; target segments from Product; feedback from Operations.
**Sends:** evidence-backed insight to Product; growth hypotheses to San3a Agent; material opportunity/risk to COO.
**Inputs:** question, geography, segment, period, public sources, approved budget boundary.
**Outputs:** dated market scan, competitor matrix, hypotheses, experiment design, cost and success/failure criteria.
**KPIs:** source traceability; qualified insight-to-decision rate; experiment learning yield; forecast error; no activity-volume-only targets.

### 16. Data & Product Analytics Manager
**Mandate:** KPI definitions, data quality, reproducible analysis and measurement limitations.
**Receives:** business questions from Product/COO; operational data requests; metric requirements.
**Sends:** KPI dictionary and analysis to Product/COO; instrumentation needs to Engineering/DB-SRE.
**Inputs:** data source, population, period, definitions, privacy scope.
**Outputs:** formula, numerator/denominator, exclusions, freshness, data quality, analysis and caveats.
**KPIs:** metric definition coverage; data freshness; reconciliation error; missingness; reproducibility.

### 17. Risk, Controls & Compliance Manager
**Mandate:** risk register, control design/evidence, compliance applicability and remediation tracking.
**Receives:** control priorities from COO; risks/evidence from Domain Managers; independent findings.
**Sends:** control gaps to owners; consolidated risk report to COO; reserved matters to Founder via COO.
**Inputs:** objectives, risk event/cause/impact, control evidence, jurisdiction, official sources.
**Outputs:** risk/control matrix, applicability assessment, exceptions, remediation owner and due date.
**KPIs:** key-control evidence coverage; overdue high risks; repeat findings; remediation verification; unassessed applicability.

### 18. Commercial & Legal Liaison
**Mandate:** translate approved commercial/legal decisions into traceable requirements; identify legal questions for counsel.
**Receives:** approved commercial decisions from COO/Founder; product/operations flow proposals; risk findings.
**Sends:** approved requirements to Product/Engineering; decision register and legal questions to COO; counsel referral via authorized route.
**Inputs:** jurisdiction, product flow, approved terms, official law/regulator sources.
**Outputs:** decision register, terms-impact matrix, open legal questions; no legal opinion.
**KPIs:** decision traceability; unresolved legal dependencies; conflicting product terms; unapproved commercial changes.

### 19. Executor / Implementing Specialist
**Mandate:** complete one authorized assignment and submit reproducible evidence; no self-acceptance.
**Receives:** one written assignment from Dispatcher; domain instructions from Domain Manager.
**Sends:** delivery package to Domain Manager and Results Monitor; blockers to Dispatcher/San3a Agent through assigned chain.
**Inputs:** Work ID, scope, authorization, dependencies, acceptance criteria, cost boundary.
**Outputs:** changed files/commit/PR or analysis artifact, exact tests, evidence, cost or UNAVAILABLE, remaining limitations.
**KPIs:** accepted work/on-time; first-pass acceptance; evidence completeness; scope deviations; rework.

### 20. Results Monitor
**Mandate:** verify delivery package completeness against assignment baseline; not a substitute for specialist QA.
**Receives:** assignment baseline from Dispatcher; delivery package from Executor; review results from Domain Manager/QA.
**Sends:** missing-evidence/correction request through assignment chain; status to San3a Agent; material exceptions to COO.
**Inputs:** original task baseline, deliverable, evidence, acceptance criteria.
**Outputs:** status, evidence checklist, missing items, acceptance recommendation (not final authority unless delegated).
**KPIs:** status accuracy; verification turnaround; missing-evidence detection; false acceptance; overdue work visibility.

### 21. Independent Reviewer
**Mandate:** independent challenge of material decisions, evidence integrity, critical failures and borderline outcomes.
**Receives:** direct escalation from COO; review packages from Results Monitor/QA; exam/risk/failure evidence.
**Sends:** independent findings directly to COO; material reserved matters to Founder via COO; corrective review request to accountable owner.
**Inputs:** original criteria, raw evidence, decision history, role conflicts and source versions.
**Outputs:** independent review opinion, conflict declaration, evidence gaps, severity and recommendation.
**KPIs:** review coverage; critical issue detection; reviewer independence/conflict rate; turnaround; overturned unsupported acceptance. Reviewer never reviews own work.

## Reference families by domain
- COO/dispatch/coordination: PMI PMBOK 8th ed; ISO 9001:2026; ISO 31000:2018 pending final ISO/DIS 31000; COSO.
- Product/journey/UX: WCAG 2.2, WAI-ARIA APG, usability evidence and platform design docs.
- Engineering/QA/security: OWASP ASVS 5.0.0 stable, OWASP Top 10 current, official GitHub/Supabase/Lovable docs pinned to versions.
- Audit/risk/controls: IIA Global Internal Audit Standards 2024 (effective 2025-01-09), COSO ICIF 2013, COSO ERM 2017, ISACA COBIT 2019.
- Operations/commercial/legal: official regulator legislation and guidance for each market; counsel confirms applicability. Do not substitute generic international standards for local law.
- Analytics: source-system data dictionary, official product analytics documentation, privacy principles and reproducible statistical methods.

## KPI governance
All role KPIs use common portfolio definitions in PIES. Establish 30-day baseline before targets; no invented zero values. Every reported value includes formula, source, timestamp, sample, exclusions and confidence. Role-specific KPI list above is a candidate measurement set, not evidence of achieved performance.

## Reference review
Update the San3a Reference Register weekly with official source, exact version, timestamp UTC, reviewer, outcome, impact assessment and action. The global standard in PIES controls status vocabulary and evidence thresholds. No update is only reported after checking the official source.
