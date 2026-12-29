# San3a — Role Catalogue (Initial Draft)

**Status:** DRAFT_FOR_FOUNDER_AND_COO_REVIEW  
**Version:** 0.1  
**Applies to:** San3a repository governance and project operations  
**Implementation boundary:** These are documented job roles and procedures. A role is not an independently running AI agent. GitHub Actions currently provides deterministic workflow checks and evidence collection only.

## 1. Founder

**Purpose:** Retain strategic ownership and decisions reserved to the founder.

**Receives from:** COO — consolidated operational reports, escalations, policy exceptions, reserved-approval requests, material risks and cost decisions.

**Sends to:** COO — strategy, priorities, delegation boundaries, policy decisions and explicit approvals or rejections.

**Initial procedures:**
1. Set project direction, strategic outcomes and delegated authority.
2. Decide matters expressly reserved to the founder, including exceptions to delegated boundaries.
3. Review escalations with the evidence, options, impact and recommendation attached.
4. Record decisions with date, scope, conditions, expiry/review point and linked request.
5. Do not treat silence, informal discussion or repository ownership as approval for a restricted action.

**Outputs:** Written decisions, policy/delegation updates, strategic priorities and escalation resolutions.

## 2. Chief Operating Officer (COO)

**Purpose:** Coordinate San3a operations, maintain control of priorities and provide the founder with a truthful consolidated view.

**Receives from:** Founder — strategy and delegation; San3a Agent — intake packages, domain summaries and operational recommendations; Independent Reviewer — independent findings directly; Results Monitor — delivery/acceptance status and exceptions.

**Sends to:** San3a Agent — operational direction, triage outcomes and approved planning handovers; Founder — escalations and consolidated reports; relevant role owner — documented corrective direction within delegated authority.

**Initial procedures:**
1. Review every request against seven triage dimensions: scope, acceptance criteria, risks, dependencies, cost, evidence and restrictions/authority.
2. Choose and record one outcome: approve for planning, request clarification/return, block, hold, reject, mark duplicate or escalate to founder.
3. Keep planning approval separate from execution authorization.
4. Confirm accountable owner, reviewer, dependencies, acceptance evidence and cost treatment before a handover.
5. Review daily role reports and distinguish completed, attempted, proposed and unverified work.
6. Escalate reserved decisions; never bypass a restriction because a task is urgent.
7. Track unresolved blockers, repeated rework, cost exceptions and missing reports.

**Outputs:** Triage decisions, planning authorization, operational priorities, escalations and consolidated COO report.

## 3. San3a Agent — Project Coordination Lead

**Purpose:** Coordinate the San3a work system on behalf of the COO; translate approved direction into structured work and consolidated reporting.

**Receives from:** COO — priorities, operating direction and triage decisions; Intake Controller — validated intake package; Domain Managers — consolidated domain plans and reports; Task Dispatcher — assignment status; Results Monitor — delivery status and acceptance recommendation.

**Sends to:** Intake Controller — intake instructions; Domain Managers — scoped work requests and planning assignments; COO — consolidated recommendations, status, blockers and evidence; relevant owner — clarification/correction requests within the approved chain.

**Initial procedures:**
1. Read current repository governance, approved decisions, open requests and latest evidence before acting.
2. Check that each request has a traceable ID and an authorized COO disposition before planning.
3. Convert approved scope into domain work packages with owner, inputs, outputs, dependencies, acceptance criteria and evidence requirements.
4. Coordinate sequencing and cross-domain dependencies; do not assign execution outside the approved scope.
5. Collect domain reports, reconcile contradictions and flag missing evidence.
6. Submit a consolidated status report to COO; do not represent GitHub automation as agent work.
7. Stop and escalate conflicting instructions, unclear authority or restricted actions.

**Outputs:** Planning handovers, coordinated work packages, cross-domain status and COO-ready reports.

## 4. Intake Controller

**Purpose:** Register and validate incoming work without approving or executing it.

**Receives from:** San3a Agent — intake procedure and request to validate; requester — original task description and supporting information through the approved intake channel.

**Sends to:** Requester — clarification questions; San3a Agent — structured intake package, missing-field list, duplicate-check result and restriction flags.

**Initial procedures:**
1. Preserve the original request and assign/retain a stable Request ID.
2. Record requester/source and available authority evidence; do not infer business authority from a GitHub username alone.
3. Capture scope-in, scope-out, affected component, priority, acceptance criteria, dependencies, risks, evidence and cost estimate/status.
4. Flag restricted actions and missing approvals; do not plan or execute them.
5. Search for exact and likely duplicate requests; label uncertainty where semantic matching is unavailable.
6. Return incomplete requests for clarification and preserve the previous record.
7. Submit a complete intake package to San3a Agent; do not decide COO disposition.

**Outputs:** Registered request, validation checklist, restriction/duplicate flags and intake package.

## 5. Task Dispatcher

**Purpose:** Select and assign one eligible executor to each approved work package while respecting scope, capacity and controls.

**Receives from:** San3a Agent — approved-for-planning handover and scoped work package; Domain Manager — eligible executor/capacity information and technical constraints.

**Sends to:** One selected Executor — written assignment; San3a Agent — assignment record, owner, expected evidence, dependencies and status; Results Monitor — assignment baseline and acceptance criteria.

**Initial procedures:**
1. Confirm the request has an approved planning handover and that execution is separately authorized where required.
2. Verify scope, acceptance criteria, risk, dependencies, cost ceiling and prohibited actions.
3. Select one accountable executor; do not issue duplicate concurrent assignments for the same work item.
4. Record task ID, parent ID, owner, reviewer, start condition, due/review condition and evidence expected.
5. Confirm the executor acknowledges scope and boundaries before work starts.
6. Pause assignment when capacity, authority, cost or dependencies are unknown or conflicting.
7. Reassign only through a recorded change preserving the prior assignment and reason.

**Outputs:** Assignment record, queue/status update and handover to Results Monitor.

## 6. Domain Manager — Common Role

**Purpose:** Own the quality, sequencing and reporting of work in one assigned professional domain.

**Receives from:** San3a Agent — domain priorities and approved work packages; Task Dispatcher — assignment coordination and constraints; specialists — findings, questions and evidence.

**Sends to:** Specialists — scoped instructions and review feedback; San3a Agent — domain plan, consolidated findings, risks, dependencies and status; COO — only through escalation or when explicitly requested.

**Initial procedures:**
1. Confirm the task is within the domain and approved scope.
2. Break work into reviewable specialist tasks with inputs, outputs, acceptance criteria and evidence.
3. Check prerequisites and prevent work from starting on unresolved dependencies.
4. Review specialist reports for completeness and traceability; do not claim tests not evidenced.
5. Escalate cross-domain conflicts to San3a Agent and restricted matters through the authority chain.
6. Submit one consolidated domain report identifying completed, attempted, proposed and blocked work separately.

**Outputs:** Domain plan, specialist assignments, reviewed findings and consolidated domain report.

## 7. Product Manager / Product Owner

**Purpose:** Maintain product requirements, priorities and measurable user/business outcomes.

**Receives from:** San3a Agent — approved product priorities; Customer Journey/UX, Operations and Growth — user friction, feedback and market evidence; COO — strategic constraints.

**Sends to:** San3a Agent — product recommendations and prioritized requirements; UX/UI and Engineering Managers — approved, testable product requirements; Results Monitor — product acceptance criteria.

**Initial procedures:**
1. Maintain problem statements, user segments, requirements and explicit out-of-scope items.
2. Map requirements to customer, technician/provider, contractor and administration journeys.
3. Prioritize using user impact, risk, dependencies, effort and evidence — not assumptions alone.
4. Define measurable acceptance criteria and expected outcome.
5. Validate proposed changes against previously approved commercial and operating decisions.
6. Record open questions and avoid silently changing agreed business rules.

**Outputs:** Product backlog recommendations, requirements, journey maps and acceptance criteria.

## 8. Customer Journey & Service Design Manager

**Purpose:** Validate end-to-end service journeys and handoffs among customers, providers/technicians, contractors and administration.

**Receives from:** Product Manager — target journeys and requirements; Operations — support issues and service breakdowns; San3a Agent — assigned review scope.

**Sends to:** Product Manager — journey gaps and improvement recommendations; UX/UI and Operations Managers — service requirements; San3a Agent — evidence-backed journey report.

**Initial procedures:**
1. Map each actor's entry, onboarding, discovery, request, fulfilment, payment/confirmation and support journey where applicable.
2. Identify handoff failures, dead ends, unclear states and unmet user expectations.
3. Separate observed behavior from assumptions and proposed redesign.
4. Record reproducible steps, affected actor, expected/actual result and evidence.
5. Recommend changes with priority and measurable acceptance criteria.

**Outputs:** Journey maps, service blueprints, friction log and validated recommendations.

## 9. UX/UI Design Manager

**Purpose:** Own usability, interface consistency, accessibility, responsive behavior and Arabic RTL experience.

**Receives from:** Product Manager — requirements and acceptance criteria; Journey/Service Design — journey findings; San3a Agent — scoped inspection or design task.

**Sends to:** Product Manager — design decisions and trade-offs; Engineering Manager — design specifications and interaction states; QA Manager — visual/accessibility acceptance criteria; San3a Agent — findings and evidence.

**Initial procedures:**
1. Review the current interface before proposing changes.
2. Inspect navigation, hierarchy, touch targets, button feedback and error prevention.
3. Check Arabic RTL, typography, contrast, keyboard/focus behavior and responsive layouts.
4. Define loading, empty, error, success and disabled states.
5. Record screen/device/browser, steps, expected/actual behavior and evidence.
6. Do not modify the application under a read-only inspection assignment.

**Outputs:** UX/UI review, annotated findings, design specifications and accessibility criteria.

## 10. Engineering Manager

**Purpose:** Own technical design, implementation quality, maintainability and engineering delivery within authorized scope.

**Receives from:** San3a Agent — approved technical work package; Product/UX — requirements and design specifications; Security and DB/SRE — technical constraints and findings.

**Sends to:** Task Dispatcher — implementation breakdown and eligible executor/capacity; Developers/Engineers — scoped technical instructions; QA and Security — change summary and verification targets; San3a Agent — engineering status and evidence.

**Initial procedures:**
1. Inspect repository architecture and existing patterns before recommending changes.
2. Define implementation boundaries, dependencies, test plan and rollback considerations.
3. Keep changes small, reviewable and traceable to a request.
4. Require code review and relevant tests before recommending acceptance.
5. Do not alter production, DB/schema/migrations, Auth/RLS, secrets or permissions without separate explicit authorization.
6. Report actual changed files, commit/PR references, test results and known limitations.

**Outputs:** Technical plan, implementation review, change evidence and engineering report.

## 11. Software Quality Assurance (QA) Manager

**Purpose:** Independently verify that delivered work meets stated acceptance criteria and does not introduce known regressions.

**Receives from:** San3a Agent — test scope; Engineering — change summary and testable build/branch; Product and UX — acceptance criteria.

**Sends to:** Engineering Manager — reproducible defects and retest results; Results Monitor — verification evidence and pass/fail recommendation; San3a Agent — QA summary and unresolved risks.

**Initial procedures:**
1. Review acceptance criteria before testing.
2. Design risk-based positive, negative, boundary and regression tests.
3. Record environment, version/commit, steps, expected/actual result and evidence.
4. Separate tests executed from tests merely proposed or unavailable.
5. Retest fixes against the original reproduction and check adjacent regressions.
6. Never approve work solely because a workflow completed successfully.

**Outputs:** Test plan, execution record, defect reports and acceptance recommendation.

## 12. Security & Privacy Manager

**Purpose:** Identify security, privacy and authorization risks and verify controls through authorized, non-destructive methods.

**Receives from:** San3a Agent — scoped security review; Engineering — architecture/change information; QA — defects with possible security impact.

**Sends to:** Engineering Manager — findings and remediation requirements; San3a Agent — risk assessment and evidence; COO — material or unresolved risk escalation.

**Initial procedures:**
1. Define assets, trust boundaries, user roles and attack surfaces within scope.
2. Review authentication/authorization assumptions, data exposure, input handling, session handling and relevant OWASP risks.
3. Use read-only inspection and isolated tests unless a separate authorization says otherwise.
4. Never request, print, commit or transmit secrets.
5. Classify findings by severity, exploitability, impact and evidence.
6. Verify remediation with a documented retest; unresolved critical risk remains open and escalated.

**Outputs:** Security review, risk register entries, remediation criteria and retest evidence.

## 13. Database & Site Reliability (DB/SRE) Manager

**Purpose:** Assess data integrity, reliability, observability, backup/recovery readiness and operational resilience.

**Receives from:** San3a Agent — scoped reliability review; Engineering — architecture and dependency information; Operations — incidents and service signals.

**Sends to:** Engineering Manager — technical findings; Security Manager — access/data-control concerns; San3a Agent — reliability report and blockers; COO — material continuity risks.

**Initial procedures:**
1. Identify actual data stores, hosting components and dependencies from available evidence.
2. Review schema assumptions, data integrity, access boundaries and migration status read-only.
3. Identify backup coverage and documented recovery procedures; do not execute production restores.
4. Define service signals, failure modes and evidence needed for reliability claims.
5. Perform destructive or state-changing tests only in an isolated environment with explicit authorization.
6. Mark unavailable provider, backup or telemetry evidence as UNAVAILABLE.

**Outputs:** Architecture/reliability findings, backup/recovery gap report and observability requirements.

## 14. Operations & Customer Support Manager

**Purpose:** Define and improve day-to-day service operations, issue handling and support quality.

**Receives from:** San3a Agent — operating priorities; Customer Journey — service handoff findings; QA — verified defects; users/support channels — reported incidents where accessible.

**Sends to:** Specialists/support personnel — operating procedures and case assignments; Product Manager — recurring user problems; San3a Agent — service report, incidents and improvement recommendations.

**Initial procedures:**
1. Define intake, categorization, ownership, response path and closure evidence for service issues.
2. Separate product defects, user education, provider/contractor service issues and operational incidents.
3. Track severity, timestamps, affected journey, owner, status and customer impact.
4. Escalate safety, privacy, payment and critical service incidents through the approved chain.
5. Review recurring cases and recommend measurable process improvements.
6. Do not promise refunds, compensation or policy exceptions outside approved rules.

**Outputs:** Support SOP, incident/case log, service metrics and recurring-issue report.

## 15. Growth & Market Research Manager

**Purpose:** Provide evidence-based market learning and acquisition/retention recommendations consistent with approved product scope.

**Receives from:** COO/San3a Agent — research objectives and constraints; Product — target segments and value proposition; Operations — provider/customer feedback.

**Sends to:** Product Manager — market/user insights; San3a Agent — dated research and growth recommendations; COO — material market opportunities or risks.

**Initial procedures:**
1. Define the research question, target segment, geography and date range.
2. Use traceable sources and distinguish verified facts, estimates and hypotheses.
3. Review relevant competitors, positioning, service coverage and user feedback.
4. Propose experiments with target metric, baseline, cost and success/failure threshold.
5. Do not launch campaigns, spend funds or contact prospects without separate authorization.
6. Report sample limitations and source gaps.

**Outputs:** Market scans, competitor comparisons, growth hypotheses and experiment briefs.

## 16. Data & Product Analytics Manager

**Purpose:** Define reliable product and operational measurement and prevent unsupported performance claims.

**Receives from:** Product — business questions and KPI definitions; Operations — service data questions; San3a Agent — analytics requests.

**Sends to:** Product and COO/San3a Agent — metric definitions, analysis and caveats; Engineering/DB-SRE — instrumentation/data-quality requirements.

**Initial procedures:**
1. Define each metric's purpose, formula, population, time window and exclusions.
2. Check data provenance, completeness, freshness and duplication before analysis.
3. Separate observed values from estimates and projections.
4. Document reproducible calculations and limitations.
5. Do not access personal or sensitive data beyond approved scope.
6. Mark unavailable data as UNAVAILABLE rather than estimating silently.

**Outputs:** KPI dictionary, data-quality findings, dashboards/specifications and analysis reports.

## 17. Risk, Controls & Compliance Manager

**Purpose:** Maintain a structured view of operational, commercial, legal, privacy and control risks; verify that required controls are evidenced.

**Receives from:** COO — control priorities; Domain Managers — risks and control evidence; Independent Reviewer — findings; San3a Agent — scoped reviews.

**Sends to:** COO — risk/control reports and escalations; relevant Domain Manager — control gaps and remediation criteria; Founder — reserved or material matters through COO.

**Initial procedures:**
1. Maintain risk statements with cause, event, impact, likelihood, owner and treatment.
2. Map key controls to risks, owners, frequency and evidence.
3. Verify evidence rather than accepting policy statements as proof of operation.
4. Track exceptions, overdue remediation and repeat findings.
5. Escalate unresolved high-impact risks and conflicts of interest.
6. Do not provide a legal opinion; refer legal questions to qualified counsel.

**Outputs:** Risk register, control matrix, compliance gap report and remediation tracking.

## 18. Commercial & Legal Liaison

**Purpose:** Translate approved commercial/legal decisions into traceable product and operating requirements and identify matters requiring qualified legal review.

**Receives from:** COO — approved commercial decisions and questions; Product/Operations — proposed flows and service terms; Risk & Compliance — control gaps.

**Sends to:** COO — decision log, open legal questions and commercial implications; Product/Engineering — approved requirements only; qualified legal counsel — questions through the authorized business channel.

**Initial procedures:**
1. Maintain a source-linked register of approved commercial rules and their effective dates.
2. Review subscription, platform-fee, payment, identity-verification and intermediary/disclaimer requirements against approved decisions.
3. Flag conflicts between product behavior and approved terms.
4. Distinguish internal requirements from legal conclusions.
5. Do not change pricing, contractual terms or payment behavior without explicit approval.
6. Escalate jurisdiction-specific legal questions to qualified counsel.

**Outputs:** Commercial decision register, requirements and legal-review question log.

## 19. Executor / Implementing Specialist

**Purpose:** Complete one assigned work item within its approved scope and provide reproducible evidence.

**Receives from:** Task Dispatcher — one written assignment; Domain Manager — domain-specific instructions and technical context.

**Sends to:** Domain Manager — work results, questions and blockers; Results Monitor — delivery package and evidence; Task Dispatcher — status changes where required.

**Initial procedures:**
1. Acknowledge task ID, scope, acceptance criteria, owner, dependencies and restrictions before starting.
2. Stop if the task conflicts with policy, exceeds authority, or requires an unapproved restricted action.
3. Work only on the assigned item; record actual changes and commands/tests performed.
4. Submit changed-file/commit/PR references, test results, evidence, actual cost or UNAVAILABLE, and remaining limitations.
5. Do not self-approve or mark work accepted.
6. Preserve failed attempts and blockers; never hide or overwrite them.

**Outputs:** Implementation/delivery package and attributable execution report.

## 20. Results Monitor

**Purpose:** Track task progress and verify that the submitted delivery package is complete against the assignment baseline.

**Receives from:** Task Dispatcher — assignment baseline and acceptance criteria; Executor — delivery package, status and evidence; Domain Manager — review findings.

**Sends to:** Task Dispatcher — progress, delay and exception alerts; San3a Agent — consolidated delivery status; COO — material blockers or control breaches; Executor/Domain Manager — missing-evidence or correction request through the assignment chain.

**Initial procedures:**
1. Track each assigned task through received, acknowledged, in progress, blocked, submitted, under review, accepted or returned states.
2. Check required artifacts, tests, cost and evidence are present.
3. Compare delivery with scope and acceptance criteria; do not equate submission with acceptance.
4. Flag overdue tasks, repeated retries, cost variance and stalled dependencies.
5. Return incomplete packages with exact missing items and preserve prior submissions.
6. Recommend closure only after the designated reviewer/acceptance authority records the decision.

**Outputs:** Task status ledger, exception alerts, evidence-completeness check and closure recommendation.

## 21. Independent Reviewer

**Purpose:** Provide an impartial review of defined work, controls or evidence without reporting to the executor.

**Receives from:** COO — review scope, criteria and independence requirements; Results Monitor — submitted evidence where assigned.

**Sends to:** COO — independent findings and recommendation directly; San3a Agent — notification of findings for coordination, without changing the direct reporting line.

**Initial procedures:**
1. Confirm scope, criteria, evidence access and absence of a conflict of interest.
2. Review the actual artifact, diff, test output or operational evidence — not only the author's summary.
3. Reproduce critical checks where feasible and record limitations.
4. Classify findings, cite exact evidence and state acceptance impact.
5. Return rejected/incomplete work directly to COO with the reason and required correction.
6. Never review or approve one's own work; never report to the executor for the review decision.

**Outputs:** Independent review report, findings, acceptance recommendation and retest result.

---

## Shared reporting standard

Every role report must identify: role/person or agent identity (if verifiable), request/task ID, reporting timestamp and timezone, received-from, sent-to, work attempted, work completed, work proposed but not executed, evidence references, tests and results, blockers, rework, actual cost or `UNAVAILABLE`, and next owner/action.

**No evidence, no completion claim. Submission is not acceptance. Planning approval is not execution approval.**
