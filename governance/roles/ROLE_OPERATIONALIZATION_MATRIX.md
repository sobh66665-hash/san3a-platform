# Role Operationalization Matrix
Version 1.0.0 | Status: implementation backlog | Applies to the 21 roles in ROLE_CATALOG.md

## Purpose and truthful status

This matrix converts the role charters and SOPs into implementable work contracts. It is not evidence that 21 autonomous agents exist. A role is considered operational only when a named runtime/operator receives an authorized work item, produces its role-owned artifact, and the artifact passes the declared acceptance check. A GitHub workflow check is automation, not an agent report.

## Shared execution contract

Every work item must carry: `work_id`, `parent_request_id`, `role_id`, `owner`, `reviewer`, `scope_in`, `scope_out`, `inputs`, `acceptance_criteria`, `authority_state`, `risk`, `dependencies`, `cost_limit`, `evidence_refs`, `status`, and `next_owner`.

Required lifecycle: `RECEIVED → VALIDATING → READY → IN_PROGRESS → SUBMITTED → UNDER_REVIEW → ACCEPTED → CLOSED`. Allowed exception states: `BLOCKED`, `RETURNED_FOR_CORRECTION`, `REJECTED`, `UNAVAILABLE`. `SUBMITTED` is never equivalent to `ACCEPTED`. Planning approval never authorizes execution.

A receiver must acknowledge the handoff or return exact missing fields. The sender remains accountable until acknowledgement. No role may approve its own work. Evidence must distinguish FACT, INFERENCE, ASSUMPTION and UNKNOWN. Unknown cost is `UNAVAILABLE`, not zero.

## Role-by-role operational contracts

| # | Role | Trigger / input | Sole role-owned output | Acceptance evidence | Automation status |
|---|---|---|---|---|---|
| 1 | Founder | Reserved-decision packet from COO with options, evidence, impact, cost and alternatives | Scoped decision record: approve/reject/return/defer, conditions, effective/review date | Explicit attributable decision; repository ownership is not business authority | Manual reserved decision; no autonomous founder agent |
| 2 | COO | Validated intake, operational exception or consolidated delivery report | Disposition, accountable owner/reviewer, planning gate, escalation and consolidated report | Complete authority/scope/risk/dependency/cost/evidence rationale | Partial deterministic intake gate; full COO judgment/reporting remains operator-led |
| 3 | San3a Agent | COO-approved planning handover and current governance | Decomposed domain work packages and reconciled status report | Each package has Work ID, owner, inputs, output schema, criteria and dependencies | Coordination contract documented; no autonomous agent runtime |
| 4 | Intake Controller | New approved-channel request | Preserved original request, Request ID, structured intake and missing-data/duplicate/restriction flags | Receipt tied to source request; authentic latest receipt; paginated history; idempotency and fail-closed checks | Partial GitHub Issues automation; pagination helper and boundary tests added on PR #8 branch; semantic duplicate detection and durable ledger unavailable; 30/30 pagination CI tests passed on latest PR #8 head |
| 5 | Task Dispatcher | Planning package plus separate execution authorization | One executor assignment, Assignment ID, reviewer and immutable baseline | Execution authorization (planning-only blocked), distinct reviewer, active-overlap check, immutable baseline, cost ceiling and matching executor acknowledgement | Deterministic assignment/acknowledgement validators implemented and covered by CI; first-four lifecycle simulator added; persistent cross-run assignment/concurrency registry and real dispatch/ack delivery not implemented |
| 6 | Domain Manager | Domain package from San3a Agent | Domain plan and reviewed specialist findings | Domain fit, traceable evidence, exact defects and consolidated report | Role contract only; no domain manager runtime |
| 7 | Product Manager / Owner | Validated user/business problem and journey evidence | Prioritized requirement with explicit exclusions, acceptance criteria and outcome metric | Traceability to evidence and measurable criteria | Role contract only; no product agent runtime |
| 8 | Customer Journey & Service Design Manager | Actor, goal, journey scope and actual screen/service evidence | Journey map, service blueprint and reproducible friction log | Start/end states, observed steps, failure/recovery and evidence | Role contract only; no journey agent runtime |
| 9 | UX/UI Design Manager | Approved screen/interaction review with viewport/device and RTL/accessibility criteria | Screen/state specification and evidence-backed defect list | Reproducible screenshots/steps; loading, empty, error, success, focus, RTL and responsive checks | Role contract only; no UI agent runtime |
| 10 | Engineering Manager | Authorized technical package and acceptance criteria | Technical design, reviewed diff/PR, tests and rollback notes | Diff tied to Work ID; tests on exact commit; no self-approval | Role contract only; engineering execution remains separately authorized |
| 11 | QA Manager | Fixed artifact/version, environment and acceptance criteria | Independent test log, defects, retest and limitations | Fixed tested commit, reconciled test counts, explicit skips/untested items, no PASS with failures/open defects/skips | Deterministic QA-report validator and integrated lifecycle gate implemented; no application journey execution is proven by contract CI |
| 12 | Security & Privacy Manager | Scoped architecture/change review and authorized test boundary | Threat/control findings with severity, remediation and retest | Non-destructive reproducible evidence; no secret disclosure or production mutation | Role contract only; Gitleaks scan is a narrow repository check, not full security review |
| 13 | DB/SRE Manager | Actual provider/service evidence and read-only reliability scope | Data integrity, access, backup/recovery and observability assessment | Provider identified from evidence; backup timestamp; isolated restore proof or explicit gap | Role contract only; no database/restore operation proven |
| 14 | Operations & Customer Support Manager | Service case/incident with actor, impact and timestamps | Classified case, owner, response path, resolution evidence and recurrence analysis | Case trace, communication/status evidence and closure proof | Role contract only; no service desk runtime demonstrated |
| 15 | Growth & Market Research Manager | Defined question, segment, geography and date range | Dated source log, competitor/customer comparison and experiment brief | Source hierarchy, comparable evidence, limitations, baseline/threshold/cost | Role contract only; no autonomous research/report delivery |
| 16 | Data & Product Analytics Manager | Metric question, source, population and period | Metric definition and reproducible calculation with limitations | Numerator/denominator/cohort, provenance, freshness and reproducibility | Role contract only; no connected analytics pipeline |
| 17 | Risk, Controls & Compliance Manager | Risk/control question, objective, jurisdiction and evidence | Cause-event-impact risk record and control test matrix | Operating-effectiveness evidence, owner/frequency, residual risk and exception | Role contract only; no independent control testing runtime |
| 18 | Commercial & Legal Liaison | Approved commercial decision and jurisdiction-specific flow | Product-rule mapping and counsel question log | Approved decision/version/effective date; no legal conclusion or unapproved terms change | Role contract only; no legal agent or external counsel workflow |
| 19 | Executor | Dispatcher assignment with execution authorization | Scoped artifact/commit and execution evidence package | Exact scope, tests, actual cost or UNAVAILABLE, failed attempts and limitations | Executor procedure defined; no attributable runtime execution implied |
| 20 | Results Monitor | Assignment baseline, submitted artifact and test/review evidence | Completeness/status report and acceptance recommendation | Compare baseline to deliverables; evidence and reviewer status; no self-acceptance | Role contract only; no durable monitoring ledger |
| 21 | Independent Reviewer | COO-issued review scope and frozen evidence package | Independent findings: pass/fail/partial, defects and evidence gaps | Reviewer distinct from executor/author; explicit conflict declaration; evidence-backed recommendation | Deterministic independence/evidence validator and integrated lifecycle gate implemented; real independent identity and reviewer assignment remain unverified |

## Implementation sequence

1. **Intake and authority foundation:** finish PR #8 receipt/authority edge cases; preserve fail-closed behavior and do not infer business authority from GitHub role.
2. **Role contract and handoff validation:** finish PR #10 by validating required fields, role ownership, allowed status transitions, reviewer separation, acknowledgement, and negative authorization cases. These checks validate packets, not specialist judgment.
3. **Evidence and independent review:** remediate PR #7 findings against the actual implemented controls; keep unresolved runtime/pagination/concurrency gaps visible.
4. **Security and disclosure:** complete PR #11 with code/config/document disclosure review in addition to secret scanning.
5. **Reusable application core:** complete PR #15 by separating shared contracts from San3a-only identity, workflow, project references and procedures. Do not copy San3a-specific assumptions into Loqta or CFO.
6. **Decision ledger integration:** work on PR #9 last, only after packet, receipt, authority and role interfaces are stable. A local SQLite prototype must not be described as a durable hosted audit ledger.

## Minimum definition of an operational role

A role may be marked `OPERATIONAL_VERIFIED` only when all are true:
- a real attributable runtime/operator identity and its authorized tool boundary are recorded;
- a specific Work ID is received and acknowledged;
- the role performs its uniquely owned procedure;
- the output artifact is linked and passes its acceptance criteria;
- actual cost is recorded or explicitly `UNAVAILABLE`;
- a distinct reviewer checks the result where required;
- the report is delivered to the named next owner.

Until then use `CONTRACT_DEFINED`, `AUTOMATION_PARTIAL`, `NOT_IMPLEMENTED`, or `UNVERIFIED` as appropriate. Never convert a missing report into a successful role execution.
